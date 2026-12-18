#!/usr/bin/env python3
"""Running Coach: calculos deterministas y validador de texto.

Solo biblioteca estandar. Cada subcomando lee JSON tal como lo devuelve el MCP de
Intervals.icu (o un texto plano, en `validar`) y escribe el resultado en JSON por
la salida estandar. Uso detallado en references/escritura/scripts.md del plugin.

Subcomandos:
  marcas    Mejores tramos de 1, 5, 10, 15, 21 y 42 km y comparacion con el top 3.
  tramo     Mejor tramo por metros (como Strava) de un barrido de rangos de distancia.
  tablero   data.json del Tablero de marcas desde "Marcas personales" de la nota Atleta.
  cruce     Planificado frente a realizado por fecha (carrera y fuerza), con
            sesiones movidas y notas de descanso.
  zapatillas Kilometros de cada par en un rango.
  nota      Extrae una nota del atleta (o una seccion) de una lectura grande de notas.
  cuadre    Kilometros planificados de una semana frente a su objetivo.
  riegel    Prediccion de tiempos a partir de marcas de referencia.
  pauta     Tomas de avituallamiento por minuto y kilometro.
  validar   Reglas mecanicas de escritura de un texto del calendario.
  ref       Una seccion de una referencia del plugin, sin leerla entera.
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import date, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icu  # noqa: E402  nucleo comun y adaptador del MCP

DIST_MARCAS = {"1K": 1, "5K": 5, "10K": 10, "15K": 15, "21K": 21.0975, "42K": 42.195}


# ----------------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------------

def cargar(ruta):
    """Salida del MCP guardada en archivo, sin envoltorios y normalizada."""
    return icu.cargar_mcp(ruta)


def salida(obj):
    json.dump(obj, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")


def a_segundos(t):
    """'1:36:00', '40:34', '4:30' o un numero de segundos."""
    if isinstance(t, (int, float)):
        return float(t)
    partes = [float(p) for p in str(t).strip().split(":")]
    s = 0.0
    for p in partes:
        s = s * 60 + p
    return s


def hms(seg):
    seg = int(round(seg))
    h, r = divmod(seg, 3600)
    m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def ritmo(seg_por_km):
    seg = int(round(seg_por_km))
    return f"{seg // 60}:{seg % 60:02d}"


def num(x):
    try:
        return float(str(x).replace(",", "."))
    except (TypeError, ValueError):
        return None


def lista(obj, *claves):
    """Extrae una lista de un JSON del MCP aunque venga envuelta."""
    return icu.lista(obj, *claves)


def fecha_de(texto):
    return str(texto)[:10]


# ----------------------------------------------------------------------------
# marcas
# ----------------------------------------------------------------------------

def parciales(detalle):
    """Lista de (distancia_km, segundos) de distance_splits, en orden."""
    out = []
    for s in detalle.get("distance_splits", []) or []:
        d = num(s.get("distance_km"))
        t = num(s.get("duration_seconds"))
        if d and t:
            out.append((d, t))
    return out


def mejor_ventana(spl, km):
    """Mejor tiempo para `km` con ventanas de kilometros completos consecutivos.

    Para distancias no enteras (21,0975 y 42,195) se usa la ventana de N enteros
    y se suma la fraccion restante al ritmo de esa ventana, como fija la
    plantilla de la nota Atleta. Devuelve (segundos, km_inicio) o None.
    """
    enteros = [t for d, t in spl if abs(d - 1.0) < 0.02]
    n = int(km)
    frac = km - n
    if n == 0 or len(enteros) < n:
        return None
    mejor = None
    acum = sum(enteros[:n])
    for i in range(len(enteros) - n + 1):
        if i:
            acum += enteros[i + n - 1] - enteros[i - 1]
        total = acum + (acum / n) * frac
        if mejor is None or total < mejor[0]:
            mejor = (total, i)
    return mejor


PASO_BARRIDO = 75      # metros entre inicios en el primer barrido
MARGEN_BARRIDO = 1000  # metros a cada lado del mejor km completo
PASO_AFINADO = 10      # metros entre inicios al afinar
HOLGURA_AFINAR = 1.02  # se afinan las estimaciones hasta un 2 % peores que el 3.er puesto


def rangos_barrido(centro_m, dist_m, total_m, paso, margen):
    """Rangos {start, end} en metros para get_interval_intensity_stats."""
    tope = int(total_m - dist_m)
    if tope < 0:
        return []
    lo, hi = max(0, int(centro_m - margen)), min(tope, int(centro_m + margen))
    inicios = list(range(lo, hi + 1, paso))
    if inicios[-1] != hi:
        inicios.append(hi)
    return [{"start": i, "end": int(i + dist_m)} for i in inicios][:30]


def nombres_de_carrera(ruta, actividades):
    """{id de actividad: nombre de la carrera} con los eventos RACE (A, B o C).

    Cada carrera se asigna a la actividad de su mismo día; si ese día hay varias,
    a la de distancia más próxima a la de la carrera.
    """
    if not ruta:
        return {}
    por_dia = defaultdict(list)
    for det in actividades:
        act = det.get("activity", det)
        total = num(act.get("distance_km")) or sum(d for d, _ in parciales(det))
        por_dia[fecha_de(act.get("date", ""))].append((str(act.get("id", "")), total))
    out = {}
    for e in lista(cargar(ruta), "data", "eventos", "events"):
        if not str(e.get("category", "")).upper().startswith("RACE"):
            continue
        dia = por_dia.get(fecha_de(e.get("start_date_local", "")), [])
        if not dia:
            continue
        km = num(e.get("distance_km"))
        if len(dia) > 1 and km is None:
            continue
        ident = min(dia, key=lambda x: abs(x[1] - km))[0] if len(dia) > 1 else dia[0][0]
        out[ident] = e.get("name", "")
    return out


def cmd_marcas(a):
    datos = cargar(a.actividades)
    actividades = lista(datos, "actividades", "activities", "data")
    carreras = nombres_de_carrera(a.carreras, actividades)
    afinadas = {}
    if a.afinadas:
        for f in lista(cargar(a.afinadas), "afinadas", "data"):
            afinadas[(str(f.get("id")), f.get("distancia"))] = a_segundos(f["tiempo"])
    filas, avisos_m, totales = [], [], {}
    for det in actividades:
        act = det.get("activity", det)
        spl = parciales(det)
        if not spl:
            continue
        if not any(abs(d - 1.0) < 0.02 for d, _ in spl):
            avisos_m.append(f"{act.get('name')}: parciales que no son de 1 km (¿millas?); sin cálculo")
            continue
        total_km = num(act.get("distance_km")) or sum(d for d, _ in spl)
        fecha = fecha_de(act.get("date", ""))
        nombre = carreras.get(str(act.get("id", ""))) or act.get("name", "")
        for etiqueta, km in DIST_MARCAS.items():
            if total_km + 1e-6 < km:
                continue
            r = mejor_ventana(spl, km)
            if not r:
                continue
            seg, ini = r
            clave = (str(act.get("id", "")), etiqueta)
            fila = {
                "distancia": etiqueta,
                "tiempo": hms(seg),
                "segundos": round(seg, 1),
                "ritmo": ritmo(seg / km),
                "fecha": fecha,
                "actividad": nombre,
                "id": act.get("id", ""),
                "desde_km": ini,
            }
            if nombre != act.get("name", ""):
                fila["actividad_intervals"] = act.get("name", "")
            if clave in afinadas:
                fila.update(tiempo=hms(afinadas[clave]), segundos=round(afinadas[clave], 1),
                            ritmo=ritmo(afinadas[clave] / km), metodo="metros")
            filas.append(fila)
            totales[clave] = total_km
    tabla = defaultdict(list)
    if a.tabla:
        for f in lista(cargar(a.tabla), "marcas", "data"):
            tabla[f["distancia"]].append(f)
    resultado, a_afinar = {}, []
    for etiqueta in DIST_MARCAS:
        candidatas = sorted((f for f in filas if f["distancia"] == etiqueta),
                            key=lambda f: f["segundos"])
        actuales = [dict(f, segundos=a_segundos(f["tiempo"])) for f in tabla.get(etiqueta, [])]
        nombres = {f.get("actividad") for f in actuales}
        nuevas = []
        for c in candidatas:
            if c["actividad"] in nombres or c.get("actividad_intervals") in nombres:
                continue
            peores = sorted(actuales, key=lambda f: f["segundos"])
            if len(peores) < 3 or c["segundos"] < peores[-1]["segundos"]:
                nuevas.append(c)
        top = sorted(actuales + [n for n in nuevas], key=lambda f: f["segundos"])
        # una marca por actividad
        vistos, top3 = set(), []
        for f in top:
            if f.get("actividad") in vistos:
                continue
            vistos.add(f.get("actividad"))
            top3.append(f)
            if len(top3) == 3:
                break
        entran = [f for f in top3 if f in nuevas]
        # estimaciones por km completos que pueden entrar: se afinan por metros
        umbral = top3[-1]["segundos"] * HOLGURA_AFINAR if len(top3) == 3 else float("inf")
        km = DIST_MARCAS[etiqueta]
        for c in candidatas:
            if c.get("metodo") == "metros" or c["segundos"] > umbral:
                continue
            if c["actividad"] in nombres or c.get("actividad_intervals") in nombres:
                continue
            total_m = totales[(str(c["id"]), etiqueta)] * 1000
            a_afinar.append({
                "distancia": etiqueta, "id": c["id"], "actividad": c["actividad"],
                "fecha": c["fecha"], "tiempo_estimado": c["tiempo"],
                "rangos": rangos_barrido(c["desde_km"] * 1000, km * 1000, total_m,
                                         PASO_BARRIDO, MARGEN_BARRIDO)})
        resultado[etiqueta] = {
            "mejor_de_las_actividades": candidatas[0] if candidatas else None,
            "entran_en_top3": [dict(f, puesto=top3.index(f) + 1) for f in entran],
            "top3_resultante": [
                {k: f.get(k) for k in ("tiempo", "ritmo", "fecha", "actividad")}
                | {"puesto": i + 1} for i, f in enumerate(top3)],
        }
    salida({"marcas": resultado, "a_afinar": a_afinar, "avisos": avisos_m,
            "nota": "Los tiempos sin metodo 'metros' son estimaciones por km completos. "
                    "Cada entrada de a_afinar se mide con get_interval_intensity_stats "
                    "(range_basis distance, sus rangos) y `rc.py tramo`; luego se repite "
                    "marcas con --afinadas. El oro de 1K, 5K, 10K, 21K y 42K se contrasta "
                    "con get_best_efforts periodo all."})


def cmd_tramo(a):
    datos = cargar(a.stats)
    tramos = lista(datos, "intervals", "data")
    km = DIST_MARCAS.get(a.distancia) or num(a.distancia)
    validos = [t for t in tramos if num(t.get("duration_seconds"))
               and abs((num(t.get("end_m")) or 0) - (num(t.get("start_m")) or 0) - km * 1000) < 5]
    if not validos:
        salida({"error": "sin tramos de esa distancia en la salida"})
        sys.exit(1)
    mejor = min(validos, key=lambda t: num(t["duration_seconds"]))
    inicios = sorted(num(t["start_m"]) for t in validos)
    paso = min((b - x for x, b in zip(inicios, inicios[1:]) if b > x), default=0)
    ini = num(mejor["start_m"])
    seg = num(mejor["duration_seconds"])
    out = {"distancia": a.distancia, "tiempo": hms(seg), "segundos": seg,
           "ritmo": ritmo(seg / km), "inicio_m": ini, "fin_m": num(mejor["end_m"]), "afinar": None}
    if paso > PASO_AFINADO:
        lo, hi = max(inicios[0], ini - paso), min(inicios[-1], ini + paso)
        out["afinar"] = [{"start": int(i), "end": int(i + km * 1000)}
                         for i in range(int(lo), int(hi) + 1, PASO_AFINADO)][:30]
    salida(out)


# ----------------------------------------------------------------------------
# Tablero de marcas
# ----------------------------------------------------------------------------

FILAS_TABLERO = [("42K", "Maratón"), ("21K", "Media Maratón"), ("15K", "15 KM"),
                 ("10K", "10 KM"), ("5K", "5 KM")]
RE_TIEMPO = re.compile(r"^\d+:\d{2}(:\d{2})?$")


def cmd_tablero(a):
    with open(a.marcas, encoding="utf-8") as f:
        texto = f.read()
    oro = {}
    for linea in texto.splitlines():
        c = [x.strip() for x in linea.strip().strip("|").split("|")]
        if len(c) == 6 and c[1] == "1" and RE_TIEMPO.match(c[2]):
            seg = int(a_segundos(c[2]))
            oro[c[0]] = {"time": "%02d:%02d:%02d" % (seg // 3600, seg % 3600 // 60, seg % 60),
                         "date": fecha_de(c[4]), "activity": c[5]}
    vacio = {"time": None, "date": None, "activity": None}
    salida({"version": 1, "title": a.titulo,
            "records": [{"key": k, "label": l, **oro.get(k, vacio)} for k, l in FILAS_TABLERO]})


# ----------------------------------------------------------------------------
# Distancia planificada de un evento
# ----------------------------------------------------------------------------

RE_CABECERA_REP = re.compile(r"(\d+)\s*x\s*$", re.I)
RE_PASO_KM = re.compile(r"^-\s*(\d+(?:\.\d+)?)\s*km\b", re.I)
RE_PASO_MTR = re.compile(r"^-\s*(\d+(?:\.\d+)?)\s*mtr\b", re.I)
RE_PASO_TIEMPO = re.compile(r"^-\s*\d+(?:\.\d+)?\s*(m|s|h)\b(?!tr)", re.I)
RE_CUENTA = re.compile(r"[Cc]uenta como (\d+(?:[.,]\d+)?) kil[oó]metros")


def km_planificados(evento, km_carrera=None):
    """Kilometros de un evento: suma de pasos, o el computo escrito en carreras."""
    cat = (evento.get("category") or "").upper()
    texto = evento.get("description") or ""
    if cat.startswith("RACE"):
        if km_carrera is not None:
            return km_carrera, "indicado"
        m = RE_CUENTA.search(texto)
        if m:
            return num(m.group(1)), "texto de la carrera"
        if re.search(r"no cuenta|ninguno", texto, re.I):
            return 0.0, "texto de la carrera"
        return None, "sin computo en el texto"
    total, reps, tiempo = 0.0, 1, False
    for linea in texto.splitlines():
        l = linea.strip()
        if not l:
            continue
        if not l.startswith("-"):
            m = RE_CABECERA_REP.search(l)
            reps = int(m.group(1)) if m else 1
            continue
        m = RE_PASO_KM.match(l)
        if m:
            total += reps * float(m.group(1))
            continue
        m = RE_PASO_MTR.match(l)
        if m:
            total += reps * float(m.group(1)) / 1000
            continue
        if RE_PASO_TIEMPO.match(l):
            tiempo = True
    return round(total, 2), ("hay pasos por tiempo: distancia incompleta" if tiempo else "pasos")


def es_sesion_carrera(ev):
    cat = (ev.get("category") or "").upper()
    return (cat == "WORKOUT" and (ev.get("type") or "") in ("Run", "TrailRun", "VirtualRun")) \
        or cat.startswith("RACE")


# ----------------------------------------------------------------------------
# cruce
# ----------------------------------------------------------------------------

CARRERA_TIPOS = {"Run", "TrailRun", "VirtualRun"}


def familia(tipo):
    """Agrupa tipos de Intervals.icu para emparejar sesion y actividad."""
    if tipo in CARRERA_TIPOS:
        return "carrera"
    if tipo in ("WeightTraining", "Workout", "Yoga", "Pilates"):
        return "fuerza"
    return (tipo or "otro").lower()


def cmd_cruce(a):
    eventos = lista(cargar(a.eventos), "data", "events")
    acts = lista(cargar(a.actividades), "activities", "data")
    desde, hasta = a.desde, a.hasta
    km_carreras = dict(kv.split("=") for kv in (a.carrera or []))

    plan, notas = defaultdict(list), defaultdict(list)
    for ev in eventos:
        f = fecha_de(ev.get("start_date_local", ""))
        if not (desde <= f <= hasta):
            continue
        cat = (ev.get("category") or "").upper()
        if cat == "NOTE":
            nombre = ev.get("name") or ""
            if nombre.startswith("[RC] Descanso"):
                notas[f].append(nombre)
            continue
        if cat != "WORKOUT" and not cat.startswith("RACE"):
            continue
        fam = "carrera" if cat.startswith("RACE") else familia(ev.get("type"))
        km = None
        origen = ""
        if fam == "carrera":
            kc = num(km_carreras[ev["name"]]) if ev.get("name") in km_carreras else None
            km, origen = km_planificados(ev, kc)
        plan[f].append({"nombre": ev.get("name"), "familia": fam, "km": km,
                        "origen_km": origen, "categoria": cat})
    real = defaultdict(list)
    for ac in acts:
        f = fecha_de(ac.get("date", ""))
        if not (desde <= f <= hasta):
            continue
        fam = familia(ac.get("type"))
        real[f].append({"nombre": ac.get("name"), "familia": fam,
                        "km": (num(ac.get("distance_km")) or 0.0) if fam == "carrera" else 0.0,
                        "id": ac.get("id"), "tipo": ac.get("type"),
                        "ritmo": ac.get("average_pace"), "fc_media": ac.get("average_hr"),
                        "zapatillas": ac.get("gear_name")})

    hoy = date.fromisoformat(a.hoy) if a.hoy else date.today()
    filas = []
    d, d1 = date.fromisoformat(desde), date.fromisoformat(hasta)
    while d <= d1:
        f = d.isoformat()
        sin_par = list(real.get(f, []))
        for p in plan.get(f, []):
            par = [r for r in sin_par if r["familia"] == p["familia"]]
            if par:
                usados = par if p["familia"] == "carrera" else par[:1]
                for r in usados:
                    sin_par.remove(r)
                filas.append({"fecha": f, "planificado": p, "real": usados, "estado": "Completada"})
            else:
                filas.append({"fecha": f, "planificado": p, "real": [],
                              "estado": "Pendiente" if d >= hoy else "No realizada"})
        for r in sin_par:
            filas.append({"fecha": f, "planificado": None, "real": [r], "estado": "No planificada"})
        if not plan.get(f) and not real.get(f):
            filas.append({"fecha": f, "planificado": None, "real": [],
                          "estado": "Descanso" if notas.get(f) else "Sin sesión ni nota",
                          "nota": notas.get(f, [None])[0]})
        d += timedelta(days=1)

    # Sesion movida (solo carrera): no realizada y no planificada en la misma
    # semana, con distancia casi igual y unico emparejamiento posible.
    def km_real(fila):
        return sum(r["km"] for r in fila["real"])
    no_hechas = [x for x in filas if x["estado"] == "No realizada"
                 and x["planificado"]["familia"] == "carrera" and x["planificado"]["km"]]
    sueltas = [x for x in filas if x["estado"] == "No planificada" and x["real"][0]["familia"] == "carrera"]
    tol = a.tolerancia

    def semana(f):
        return date.fromisoformat(f).isocalendar()[:2]
    for nh in no_hechas:
        kp = nh["planificado"]["km"]
        cands = [s for s in sueltas if semana(s["fecha"]) == semana(nh["fecha"])
                 and abs(km_real(s) - kp) <= max(tol, kp * 0.05)]
        if len(cands) == 1:
            rivales = [o for o in no_hechas if o is not nh
                       and abs(km_real(cands[0]) - o["planificado"]["km"]) <= max(tol, o["planificado"]["km"] * 0.05)]
            if not rivales:
                nh["estado"] = f"Movida ({cands[0]['fecha']})"
                cands[0]["estado"] = f"Movida desde {nh['fecha']}"
                sueltas.remove(cands[0])
        elif len(cands) > 1:
            nh["duda"] = "varias actividades podrían ser esta sesión movida: preguntar"

    km_plan = round(sum((x["planificado"]["km"] or 0) for x in filas
                        if x["planificado"] and x["planificado"]["familia"] == "carrera"), 2)
    km_real_tot = round(sum(km_real(x) for x in filas), 2)
    sin_km = [x["planificado"]["nombre"] for x in filas
              if x["planificado"] and x["planificado"]["familia"] == "carrera"
              and x["planificado"]["km"] is None]
    avisos = []
    if sin_km:
        avisos.append(f"Carreras sin cómputo legible: {', '.join(sin_km)}")
    vacios = [x["fecha"] for x in filas if x["estado"] == "Sin sesión ni nota"]
    if vacios:
        avisos.append(f"Días sin sesión ni nota de descanso: {', '.join(vacios)}")
    salida({"desde": desde, "hasta": hasta, "filas": filas,
            "km_planificados": km_plan, "km_reales": km_real_tot,
            "diferencia_km": round(km_real_tot - km_plan, 2), "avisos": avisos})


# ----------------------------------------------------------------------------
# zapatillas
# ----------------------------------------------------------------------------

def cmd_zapatillas(a):
    acts = lista(cargar(a.actividades), "activities", "data")
    km = defaultdict(float)
    n = defaultdict(int)
    for ac in acts:
        f = fecha_de(ac.get("date", ""))
        if not (a.desde <= f <= a.hasta) or familia(ac.get("type")) != "carrera":
            continue
        g = ac.get("gear_name") or "sin zapatilla asignada"
        km[g] += num(ac.get("distance_km")) or 0.0
        n[g] += 1
    salida({"desde": a.desde, "hasta": a.hasta,
            "zapatillas": [{"par": g, "km": round(k, 2), "actividades": n[g]}
                           for g, k in sorted(km.items(), key=lambda x: -x[1])],
            "nota": "Km del rango según las actividades; el total acumulado de cada "
                    "par es el de get_gear."})


# ----------------------------------------------------------------------------
# nota
# ----------------------------------------------------------------------------

NOTAS = ["[RC] Perfil del plan", "[RC] Atleta", "[RC] Configuración"]


def secciones_de(texto):
    return [(p.split("\n", 1)[0].strip(), p) for p in re.split(r"(?m)^## ", texto)[1:]]


def cmd_nota(a):
    eventos = lista(cargar(a.eventos), "data", "events")
    titulos = [a.titulo] if a.titulo else NOTAS
    elegidas = []
    for t in titulos:
        hallados = [e for e in eventos if (e.get("name") or "") == t]
        if a.fecha:
            hallados = [e for e in hallados if fecha_de(e.get("start_date_local", "")) <= a.fecha]
        if not hallados:
            continue
        hallados.sort(key=lambda e: fecha_de(e.get("start_date_local", "")))
        if len(hallados) > 1 and t != NOTAS[0]:
            sys.stderr.write(f"Aviso: hay {len(hallados)} notas con el título '{t}'\n")
        elegidas.append(hallados[-1])
    if a.seccion:
        q = a.seccion.lower()
        elegidas = [e for e in elegidas
                    if any(c.lower().startswith(q) for c, _ in secciones_de(e.get("description") or ""))]
    if not elegidas:
        salida({"encontrado": False, "titulos": titulos, "seccion": a.seccion})
        sys.exit(1)
    if a.secciones:
        salida([{"titulo": e.get("name"), "id": e.get("id"), "fecha": fecha_de(e.get("start_date_local", "")),
                 "secciones": [c for c, _ in secciones_de(e.get("description") or "")]} for e in elegidas])
        return
    bloques = []
    for e in elegidas:
        texto = e.get("description") or ""
        if a.seccion:
            q = a.seccion.lower()
            texto = "\n".join("## " + p.rstrip() for c, p in secciones_de(texto) if c.lower().startswith(q))
        bloques.append(f"titulo: {e.get('name')}\nid: {e.get('id')}\nfecha: {fecha_de(e.get('start_date_local', ''))}\n\n{texto}\n")
    sys.stdout.write("\n".join(bloques))


# ----------------------------------------------------------------------------
# cuadre
# ----------------------------------------------------------------------------

def cmd_cuadre(a):
    eventos = lista(cargar(a.eventos), "data", "events")
    km_carreras = dict(kv.split("=") for kv in (a.carrera or []))
    filas, total, avisos = [], 0.0, []
    for ev in eventos:
        f = fecha_de(ev.get("start_date_local", ""))
        if not (a.desde <= f <= a.hasta) or not es_sesion_carrera(ev):
            continue
        kc = num(km_carreras[ev["name"]]) if ev.get("name") in km_carreras else None
        km, origen = km_planificados(ev, kc)
        if km is None:
            avisos.append(f"{ev.get('name')}: {origen}")
            km = 0.0
        if "tiempo" in origen:
            avisos.append(f"{ev.get('name')}: {origen}")
        filas.append({"fecha": f, "nombre": ev.get("name"), "km": km, "origen": origen})
        total += km
    total = round(total, 2)
    out = {"sesiones": filas, "total_km": total}
    if a.objetivo is not None:
        out["objetivo_km"] = a.objetivo
        out["diferencia_km"] = round(total - a.objetivo, 2)
        out["cuadra"] = abs(total - a.objetivo) <= a.tolerancia
    out["avisos"] = avisos
    salida(out)


# ----------------------------------------------------------------------------
# riegel
# ----------------------------------------------------------------------------

def cmd_riegel(a):
    objetivo = num(a.objetivo)
    preds = []
    for ref in a.ref:
        dist, tiempo = ref.split("=")
        d1, t1 = num(dist), a_segundos(tiempo)
        t2 = t1 * (objetivo / d1) ** a.exponente
        preds.append({"referencia": f"{dist} km en {tiempo}", "prediccion": hms(t2),
                      "ritmo": ritmo(t2 / objetivo), "segundos": round(t2)})
    seg = sorted(p["segundos"] for p in preds)
    salida({"objetivo_km": objetivo, "exponente": a.exponente, "predicciones": preds,
            "rango": {"rapido": hms(seg[0]), "lento": hms(seg[-1])} if seg else None,
            "nota": "Riegel es más fiable cuanto más cerca está la distancia de "
                    "referencia; en maratón suele quedarse corto con poco volumen."})


# ----------------------------------------------------------------------------
# pauta
# ----------------------------------------------------------------------------

def cmd_pauta(a):
    if a.duracion:
        dur_min = a_segundos(a.duracion) / 60
    else:
        dur_min = num(a.distancia) * a_segundos(a.ritmo) / 60
    seg_km = a_segundos(a.ritmo) if a.ritmo else None
    productos = []
    for p in a.producto:
        nombre, gramos = p.rsplit("=", 1)
        productos.append((nombre, num(gramos)))
    ultima = dur_min - a.ultima_antes
    tramo_min = max(0.0, ultima - a.primera) / 60
    # gramos necesarios en el tramo de tomas: g/h aplicado a la duracion total,
    # repartido entre la primera y la ultima toma
    g_obj = a.gph * dur_min / 60
    g_unidad = sum(g for _, g in productos) / len(productos)
    n = max(1, round(g_obj / g_unidad)) if ultima >= a.primera else 0
    puestos = sorted(num(x) for x in a.puestos.split(",")) if a.puestos else []
    tomas = []
    for i in range(n):
        minuto = a.primera if n == 1 else a.primera + i * (ultima - a.primera) / (n - 1)
        prod, g = productos[i % len(productos)]
        toma = {"n": i + 1, "minuto": round(minuto), "producto": prod, "gramos": g}
        if seg_km:
            km = minuto * 60 / seg_km
            toma["km_aprox"] = round(km, 1)
            if puestos:
                sep_min = (ultima - a.primera) / (n - 1) if n > 1 else 30
                margen_km = (sep_min / 2) * 60 / seg_km
                usados = {t.get("puesto_km") for t in tomas}
                libres = [p for p in puestos if p not in usados
                          and a.primera - 10 <= p * seg_km / 60 <= ultima
                          and abs(p - km) <= margen_km]
                if libres:
                    cerca = min(libres, key=lambda p: abs(p - km))
                    toma["puesto_km"] = cerca
                    toma["minuto"] = round(cerca * seg_km / 60)
                    toma["km_aprox"] = cerca
                else:
                    toma["puesto_km"] = None
                    toma["entre_puestos"] = True
        tomas.append(toma)
    if puestos and seg_km:
        fuera = [t["n"] for t in tomas
                 if t["minuto"] < a.primera - 10 or t["minuto"] > ultima + 0.5]
        if fuera:
            avisos_pauta = f"tomas {fuera} quedan fuera de la ventana al ajustarlas al puesto"
        else:
            avisos_pauta = None
    else:
        avisos_pauta = None
    total_g = sum(t["gramos"] for t in tomas)
    if a.previo is not None and tomas and tomas[0]["minuto"] + a.previo < 30:
        aviso_previo = (f"la primera toma queda a {tomas[0]['minuto'] + a.previo:g} minutos del gel "
                        "previo: separarlas al menos 30 minutos")
        avisos_pauta = f"{avisos_pauta}; {aviso_previo}" if avisos_pauta else aviso_previo
    salida({"duracion_min": round(dur_min), "gph_objetivo": a.gph,
            "gramos_totales": total_g,
            "gph_real": round(total_g / (dur_min / 60), 1) if dur_min else None,
            "tomas": tomas,
            "agua_por_toma_ml": "150-250 (cada gel no isotónico)",
            "aviso": avisos_pauta,
            "nota": "Cada toma se acerca al puesto de agua libre más cercano dentro de "
                    "media separación; revisar que la última quede al menos "
                    f"{a.ultima_antes:g} minutos antes del final."})


# ----------------------------------------------------------------------------
# validar
# ----------------------------------------------------------------------------

# Abreviaturas de unidad que Intervals.icu lee como pasos o que las reglas
# prohiben en el texto libre.
RE_ABREV = re.compile(
    r"(?<![\w:/])(\d+(?:[.,]\d+)?)\s?(km|mtr|m|s|w|g|ml|mg|min|h|k)\b(?!/)", re.I)
RE_SERIE = re.compile(r"\d+\s*x\s*\d", re.I)
RE_PACE_TXT = re.compile(r"\d:\d{2}\s*/\s*km", re.I)
RE_EMOJI = re.compile("[\U0001F300-\U0001FAFF\u2600-\u27BF\u2B50\u2705]")
RE_PASO = re.compile(r"^\s*-\s*\S")
RE_CABECERA = re.compile(r"^(warmup|main set|cooldown|calentamiento|enfriamiento|"
                         r"bloque|serie|.*\b\d+x)\s*$", re.I)
CORRECCION = ["ya no es", "se retira", "adelantad", "movida desde", "movido desde",
              "en lugar de lo previsto", "el plan original", "esta vez sí",
              "se corrige", "corregid", "cambiamos", "se cambia", "sustituye a",
              "se ha movido", "inicialmente"]
NOTA_SEMANAL = ["🗂️", "📅", None, "🧭", "✨", "🎯", "🏃"]
CIRCULOS = ["⚪", "🟢", "🔵", "🟠"]


RE_PASO_REAL = re.compile(r"^\s*-\s*\d")


def separar(texto):
    """Texto libre y bloque de pasos.

    El bloque de pasos empieza en la primera cabecera (linea sin guion) seguida
    de un paso real ('- 2.4km ...', '- 75m'), o en el primer paso real si no hay
    cabecera. Un guion seguido de texto no es un paso: se queda en el texto libre
    y se senala como error.
    """
    lineas = texto.splitlines()
    corte = len(lineas)
    for i, l in enumerate(lineas):
        if RE_PASO_REAL.match(l):
            corte = i
            if i > 0 and lineas[i - 1].strip() and not lineas[i - 1].lstrip().startswith("-"):
                corte = i - 1
            break
    return "\n".join(lineas[:corte]), lineas[corte:]


def cmd_validar(a):
    texto = open(a.archivo, encoding="utf-8").read() if a.archivo != "-" else sys.stdin.read()
    tipo = a.tipo
    errores, avisos = [], []

    if tipo in ("sesion", "fuerza"):
        libre, pasos = separar(texto)
    else:
        libre, pasos = texto, []

    # 1. Abreviaturas en el texto libre
    for n, linea in enumerate(libre.splitlines(), 1):
        limpia = RE_SERIE.sub(" ", linea)
        for m in RE_ABREV.finditer(limpia):
            unidad = m.group(2).lower()
            if unidad == "k" and tipo != "nota-rutinas":
                errores.append(f"línea {n}: '{m.group(0)}' → escribir \"{m.group(1)} kilómetros\"")
            elif unidad != "k":
                errores.append(f"línea {n}: unidad abreviada '{m.group(0)}': escribirla con todas las letras")
        if RE_PACE_TXT.search(linea):
            avisos.append(f"línea {n}: ritmo con '/km' en el texto; mejor \"entre 4:26 y 4:30\"")

    # 2. Guiones y bloques de pasos donde no van
    if tipo != "nota-rutinas":
        for n, linea in enumerate(libre.splitlines(), 1):
            if linea.lstrip().startswith(("-", "•", "*")):
                errores.append(f"línea {n}: empieza por guion o viñeta; llega al reloj como un paso")
    if tipo in ("carrera", "nota", "nota-semanal", "descanso"):
        if re.search(r"^\s*main set", texto, re.I | re.M):
            errores.append("bloque 'Main Set' en un texto que no lleva pasos")

    # 3. Emojis
    emojis = RE_EMOJI.findall(texto)
    if emojis and tipo != "nota-semanal":
        errores.append("emojis fuera de la nota semanal: " + " ".join(sorted(set(emojis))))

    # 4. Lenguaje de corrección
    bajo = texto.lower()
    for c in CORRECCION:
        if c in bajo:
            avisos.append(f"posible lenguaje de cambio o corrección: '{c}'")

    # 5. Reglas por tipo
    if tipo == "sesion":
        if not pasos:
            errores.append("sesión de carrera sin pasos estructurados")
        for l in pasos:
            if RE_PASO.match(l):
                if RE_PASO_TIEMPO.match(l.strip()):
                    errores.append(f"paso por tiempo: '{l.strip()}' → pasarlo a distancia")
                elif "pace" not in l.lower():
                    avisos.append(f"paso sin objetivo de ritmo: '{l.strip()}'")
                elif re.search(r"\d:\d{2}/km-\d:\d{2}/km", l):
                    avisos.append(f"horquilla explícita: '{l.strip()}'; solo para ritmos fijados por decisión o congelación")
        lineas_libres = [l for l in libre.splitlines() if l.strip()]
        zap = [i for i, l in enumerate(lineas_libres) if l.startswith("Zapatillas:")]
        if zap and zap[-1] != len(lineas_libres) - 1:
            errores.append("'Zapatillas:' debe ser la última línea del texto")
    if tipo == "fuerza":
        p = [l.strip() for l in pasos if RE_PASO.match(l)]
        if len(p) != 1:
            errores.append(f"la fuerza lleva un único paso de duración; hay {len(p)}")
        elif not re.match(r"^-\s*\d+m\s*$", p[0]):
            errores.append(f"el paso de fuerza debe ser solo la duración (p. ej. '- 75m'): '{p[0]}'")
        if not any(re.match(r"^\s*main set 1x\s*$", l, re.I) for l in pasos):
            avisos.append("falta la cabecera 'Main Set 1x' antes del paso")
    if tipo == "carrera":
        if not re.search(r"\bcarrera [ABC]\b", texto, re.I):
            avisos.append("no se nombra el tipo de carrera (A, B o C)")
        kms = set(re.findall(r"kil[oó]metro (\d+)", texto, re.I))
        if len(kms) > 6:
            avisos.append(f"menciona {len(kms)} kilómetros sueltos: ¿va kilómetro a kilómetro?")
        if not re.search(r"[Cc]uenta como|no cuenta|ninguno", texto):
            avisos.append("no dice cuántos kilómetros cuenta en el objetivo semanal")
        lineas_libres = [l for l in texto.splitlines() if l.strip()]
        zap = [i for i, l in enumerate(lineas_libres) if l.startswith("Zapatillas:")]
        if zap and zap[-1] != len(lineas_libres) - 1:
            errores.append("'Zapatillas:' debe ser la última línea")
    if tipo == "nota-semanal":
        bloques = [b.strip() for b in texto.split("\n\n") if b.strip()]
        for i, esperado in enumerate(NOTA_SEMANAL):
            if i >= len(bloques):
                errores.append(f"faltan bloques: hay {len(bloques)}")
                break
            if esperado is None:
                if not any(bloques[i].startswith(c) for c in CIRCULOS):
                    errores.append(f"bloque {i + 1} debe empezar por el círculo de su fase")
            elif not bloques[i].startswith(esperado):
                errores.append(f"bloque {i + 1} debe empezar por {esperado}")
    if tipo == "descanso" and a.titulo and not a.titulo.startswith("[RC] Descanso — "):
        errores.append("el título debe empezar por '[RC] Descanso — '")

    salida({"tipo": tipo, "valido": not errores, "errores": errores, "avisos": avisos})
    sys.exit(0 if not errores else 1)


# ----------------------------------------------------------------------------


# ----------------------------------------------------------------------------
# ref
# ----------------------------------------------------------------------------

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def cmd_ref(a):
    ruta = a.archivo
    if not os.path.exists(ruta):
        base = os.path.join(RAIZ, "references")
        cand = [os.path.join(dp, f) for dp, _, fs in os.walk(base) for f in fs
                if f.startswith(a.archivo) or os.path.relpath(os.path.join(dp, f), base).startswith(a.archivo)]
        if not cand:
            salida({"encontrado": False, "archivo": a.archivo})
            sys.exit(1)
        ruta = sorted(cand)[0]
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    cab = [(m.start(), len(m.group(1)), m.group(2).strip())
           for m in re.finditer(r"(?m)^(#{2,4}) (.+)$", texto)]
    if a.seccion is None:
        sys.stdout.write("\n".join("  " * (n - 2) + t for _, n, t in cab) + "\n")
        return
    q = a.seccion.lower()
    for k, (ini, n, t) in enumerate(cab):
        if t.lower().startswith(q) or t.lower().lstrip("0123456789. ").startswith(q):
            fin = next((i for i, m, _ in cab[k + 1:] if m <= n), len(texto))
            sys.stdout.write(texto[ini:fin].rstrip() + "\n")
            return
    salida({"encontrado": False, "seccion": a.seccion, "secciones": [t for _, _, t in cab]})
    sys.exit(1)

def main():
    p = argparse.ArgumentParser(description="Running Coach: cálculos y validador")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("marcas", help="mejores tramos y top 3")
    s.add_argument("actividades", help="JSON: lista de salidas de get_activity_detail con distance_splits")
    s.add_argument("--tabla", help="JSON: tabla actual de marcas de la nota Atleta")
    s.add_argument("--carreras", help="JSON de get_events category RACE: nombre de la carrera del día")
    s.add_argument("--afinadas", help="JSON: [{id, distancia, tiempo}] medidos por metros con `tramo`")
    s.set_defaults(f=cmd_marcas)

    s = sub.add_parser("tramo", help="mejor tramo por metros de un barrido")
    s.add_argument("stats", help="JSON de get_interval_intensity_stats con range_basis distance")
    s.add_argument("--distancia", required=True, help="1K, 5K, 10K, 15K, 21K, 42K o km")
    s.set_defaults(f=cmd_tramo)

    s = sub.add_parser("tablero", help="data.json del Tablero de marcas")
    s.add_argument("marcas", help="texto de `nota --seccion \"Marcas personales\"`")
    s.add_argument("--titulo", default="Mejores marcas", help="título de la pestaña del navegador")
    s.set_defaults(f=cmd_tablero)

    s = sub.add_parser("cruce", help="planificado frente a realizado")
    s.add_argument("eventos", help="JSON de get_events")
    s.add_argument("actividades", help="JSON de get_training_history")
    s.add_argument("--desde", required=True)
    s.add_argument("--hasta", required=True)
    s.add_argument("--hoy", help="fecha de hoy (por defecto, la del sistema)")
    s.add_argument("--carrera", action="append", help="'Nombre exacto=km' si el texto no da el cómputo")
    s.add_argument("--tolerancia", type=float, default=0.5, help="km para emparejar sesiones movidas")
    s.set_defaults(f=cmd_cruce)

    s = sub.add_parser("zapatillas", help="km por par en un rango")
    s.add_argument("actividades", help="JSON de get_training_history")
    s.add_argument("--desde", required=True)
    s.add_argument("--hasta", required=True)
    s.set_defaults(f=cmd_zapatillas)

    s = sub.add_parser("nota", help="extraer una nota del atleta (o una sección) de un get_events grande")
    s.add_argument("eventos", help="JSON de get_events category NOTE (o el archivo donde se guardó)")
    s.add_argument("--titulo", help="una nota concreta; sin él, busca en Perfil del plan, Atleta y Configuración")
    s.add_argument("--seccion", help="solo la sección que empieza por este nombre, p. ej. 'Marcas personales'")
    s.add_argument("--fecha", help="AAAA-MM-DD: el Perfil del plan vigente en esa fecha (por defecto, el último)")
    s.add_argument("--secciones", action="store_true", help="listar las secciones de cada nota")
    s.set_defaults(f=cmd_nota)

    s = sub.add_parser("cuadre", help="km planificados de una semana")
    s.add_argument("eventos", help="JSON de get_events")
    s.add_argument("--desde", required=True)
    s.add_argument("--hasta", required=True)
    s.add_argument("--objetivo", type=float)
    s.add_argument("--carrera", action="append")
    s.add_argument("--tolerancia", type=float, default=0.5)
    s.set_defaults(f=cmd_cuadre)

    s = sub.add_parser("riegel", help="predicción de tiempos")
    s.add_argument("--ref", action="append", required=True, help="'km=tiempo', p. ej. 10=40:34")
    s.add_argument("--objetivo", required=True, help="km de la carrera")
    s.add_argument("--exponente", type=float, default=1.06)
    s.set_defaults(f=cmd_riegel)

    s = sub.add_parser("pauta", help="tomas de avituallamiento")
    s.add_argument("--gph", type=float, required=True, help="gramos de carbohidratos por hora")
    s.add_argument("--producto", action="append", required=True,
                   help="'Nombre=gramos por unidad'; varios se alternan en orden")
    s.add_argument("--duracion", help="h:mm:ss")
    s.add_argument("--distancia", help="km, con --ritmo")
    s.add_argument("--ritmo", help="m:ss por km")
    s.add_argument("--primera", type=float, default=35, help="minuto de la primera toma")
    s.add_argument("--ultima-antes", type=float, default=20, help="minutos mínimos entre la última toma y el final")
    s.add_argument("--puestos", help="km de los puestos de agua, separados por comas")
    s.add_argument("--previo", type=float,
                   help="minutos antes de la salida del gel previo, si lo hay (no cuenta en los g/h)")
    s.set_defaults(f=cmd_pauta)

    s = sub.add_parser("validar", help="reglas mecánicas de escritura")
    s.add_argument("tipo", choices=["sesion", "fuerza", "carrera", "nota", "nota-semanal",
                                    "descanso", "nota-rutinas"])
    s.add_argument("archivo", help="texto completo tal como se enviará ('-' para stdin)")
    s.add_argument("--titulo")
    s.set_defaults(f=cmd_validar)

    s = sub.add_parser("ref", help="índice o una sección de una referencia del plugin")
    s.add_argument("archivo", help="ruta o prefijo del archivo de references/ (p. ej. 03)")
    s.add_argument("--seccion", help="comienzo del título de la sección (p. ej. '5.' o 'Carreras dentro')")
    s.set_defaults(f=cmd_ref)

    a = p.parse_args()
    if a.cmd == "pauta" and not a.duracion and not (a.distancia and a.ritmo):
        p.error("pauta necesita --duracion o --distancia y --ritmo")
    a.f(a)


if __name__ == "__main__":
    main()
