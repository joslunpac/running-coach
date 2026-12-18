#!/usr/bin/env python3
"""Utilidades del Dashboard Running: todo lo que se puede hacer sin gastar tokens.

Uso:
  dashboard.py summary DATA.json             -> resumen compacto (lo único que Claude necesita leer)
  dashboard.py build   DATA.json DIR PATCH.json -> construye el parche desde las salidas del MCP guardadas en DIR
  dashboard.py merge   DATA.json PATCH.json [PATCH2.json ...] OUT.json
  dashboard.py validate DATA.json

La zona horaria es la del atleta (variable TZ_ATLETA, por defecto Europe/Madrid).
"""
import json, os, sys
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import icu  # noqa: E402  nucleo comun y adaptador del MCP

TZ = ZoneInfo(os.environ.get("TZ_ATLETA", "Europe/Madrid"))
KEYS = ["updated", "status", "athlete", "plan", "week", "races", "raceCards", "lastRace",
        "finished", "records", "shoes", "recent", "stats", "fitness", "yearWeeks",
        "prevYear", "days", "weather", "attribution", "meta", "version", "habits", "perf"]
VERSION = 2
DISTS = ["1K", "5K", "10K", "15K", "21K", "42K"]


def now():
    return datetime.now(TZ)


def d(s):
    return date.fromisoformat(str(s)[:10])


def load(p):
    """JSON sin envoltorios (data.json, parches, fichas)."""
    return icu.cargar_json(p)


def load_mcp(p):
    """Salida del MCP guardada en in/, normalizada por el adaptador."""
    return icu.cargar_mcp(p)


def save(p, x):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(x, f, ensure_ascii=False, separators=(",", ":"))


def monday(x):
    return x - timedelta(days=x.weekday())


# ---------- comprobaciones baratas ----------



def summary(D):
    today = now().date()
    P = D.get("plan") or {}
    wk = next((w for w in P.get("weeks", []) if d(w["mon"]) <= today < d(w["mon"]) + timedelta(days=7)), None)
    cards = {c["date"][:10] for c in D.get("raceCards", [])}
    soon = [r for r in D.get("races", []) if 0 <= (d(r["date"]) - today).days <= 10]
    out = {
        "hoy": today.isoformat(),
        "lunes": today.weekday() == 0,
        "ultima": D.get("updated"),
        "semana_plan": wk and {"n": wk["n"], "fase": wk["phase"], "tipo": wk["type"], "objetivo": wk["plan"]},
        "dias_guardados_hasta": max(D.get("days", {}) or {"-": 0}),
        "carreras_10_dias": [{"date": r["date"], "name": r["name"], "cat": r["cat"], "ficha": r["date"][:10] in cards} for r in soon],
        "lastRace": D.get("lastRace") and {"date": D["lastRace"]["date"], "show": D["lastRace"].get("show"), "con_resultado": bool(D["lastRace"].get("result"))},
        "zapatillas_con_foto": [z.get("gear") for z in D.get("shoes", []) if z.get("img")],
        "leer_actividades_desde": (d(D["updated"]) if D.get("updated") else today - timedelta(days=1)).isoformat(),
    }
    return json.dumps(out, ensure_ascii=False)



# ---------- construir el parche desde las salidas del MCP ----------

import hashlib, re

def _h(x):
    return hashlib.sha1(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:12]


def _rows(x, *keys):
    """Lista de registros de una salida del MCP, venga envuelta o no."""
    return icu.lista(x, *keys)


def _opt(path):
    return load_mcp(path) if os.path.exists(path) else None


def _pace(sec, km):
    if not km:
        return None
    p = round(sec / km)
    return f"{p // 60}:{p % 60:02d}"


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def km_pasos(desc):
    """Km de los pasos estructurados de una descripción (con repeticiones)."""
    km, rep = 0.0, 1
    for ln in (desc or "").splitlines():
        t = ln.strip()
        m = re.match(r"^[A-Za-zÁÉÍÓÚáéíóúñ ]+?(\d+)x\s*$", t)
        if m:
            rep = int(m.group(1)); continue
        if t and not t.startswith("-"):
            if t in ("Warmup", "Cooldown") or t.startswith("Main Set"):
                rep = 1
            continue
        m = re.match(r"^-\s*([\d.]+)\s*km\b", t)
        if m:
            km += float(m.group(1)) * rep
    return round(km, 1) or None


def km_carrera(ev):
    m = re.search(r"[Cc]uenta como ([\d,.]+) kil", ev.get("description") or "")
    if m:
        return float(m.group(1).replace(",", "."))
    return ev.get("distance_km")


CALIDAD = re.compile(r"umbral|series|activaci|tempo|espec[ií]fica|ritmo (marat|media|10)|intervalos|fartlek|simulacro", re.I)


def clase(ev):
    cat, typ, name = ev.get("category") or "", ev.get("type") or "", ev.get("name") or ""
    if cat.startswith("RACE"):
        return "race"
    if typ in ("WeightTraining", "Workout") or re.search(r"tren (inferior|superior)|gimnasio|movilidad", name, re.I):
        return "gym"
    if re.search(r"tirada", name, re.I):
        return "long"
    if CALIDAD.search(name):
        return "quality"
    return "run"


def zapatilla(desc):
    m = re.search(r"Zapatillas:\s*(.+?)\.(?:\s|$)", desc or "", re.M) or re.search(r"Zapatillas:\s*(.+?)\s*$", desc or "", re.M)
    return m.group(1).strip() if m else None


def prep(desc):
    m = re.search(r"Avituallamiento:\s*(.+?)(?:\n|$)", desc or "")
    if not m:
        return None
    t = re.split(r"(?<=\.)\s", m.group(1))[0]
    return t[:90]


def build(D, d):
    """d: carpeta con hist.json, events.json, gear.json, fitness.json y, opcionales, summary.json y weather.json."""
    today = now().date()
    mon = monday(today)
    hist = [a for a in _rows(load_mcp(os.path.join(d, "hist.json")), "activities")]
    events = _rows(load_mcp(os.path.join(d, "events.json")))
    gear = _rows(_opt(os.path.join(d, "gear.json")) or [], "gear")
    fit = _rows(_opt(os.path.join(d, "fitness.json")) or [])
    summ = _opt(os.path.join(d, "summary.json"))
    wx = _opt(os.path.join(d, "weather.json"))
    meta = D.get("meta") or {}
    runs = [a for a in hist if (a.get("type") or "").endswith("Run")]
    gyms = [a for a in hist if a.get("type") in ("WeightTraining", "Workout")]
    P = {}

    # km por día y salidas recientes
    days = {}
    for a in runs:
        k = a["date"][:10]
        days[k] = round(days.get(k, 0) + _num(a.get("distance_km")), 2)
    P["days"] = {k: round(v, 1) for k, v in days.items()}
    rec = []
    for a in runs:
        km = _num(a.get("distance_km"))
        if km < 3:
            continue
        nm = a.get("name") or ""
        place, _, rest = nm.partition(" - ")
        rec.append({"date": a["date"][:10], "name": rest or nm, "place": place if rest else "",
                    "km": round(km, 2), "pace": (a.get("average_pace") or "").replace("/km", ""), "hr": a.get("average_hr")})
    P["recentAdd"] = rec

    # semana en curso
    wk_days, planned_runs, planned_gym = [], [], []
    target = None
    for i in range(7):
        ds = (mon + timedelta(days=i)).isoformat()
        evs = [e for e in events if (e.get("start_date_local") or "")[:10] == ds]
        for e in evs:
            if e.get("category") == "TARGET" and e.get("distance_target_km"):
                target = e["distance_target_km"]
        work = [e for e in evs if e.get("category") in ("WORKOUT",) or (e.get("category") or "").startswith("RACE")]
        race = next((e for e in work if (e.get("category") or "").startswith("RACE")), None)
        run_ev = race or next((e for e in work if clase(e) != "gym"), None)
        gym_ev = next((e for e in work if clase(e) == "gym"), None)
        done_km = days.get(ds)
        dsec = sum(a.get("moving_time_seconds") or 0 for a in runs if a["date"][:10] == ds)
        done = {"km": round(done_km, 1), "pace": _pace(dsec, done_km)} if done_km else None
        if run_ev:
            k = clase(run_ev)
            day = {"date": ds, "name": run_ev.get("name"), "kind": k,
                   "km": km_carrera(run_ev) if k == "race" else km_pasos(run_ev.get("description")),
                   "min": run_ev.get("duration_minutes"), "shoe": zapatilla(run_ev.get("description")), "done": done}
            if k == "race":
                day["cat"] = (run_ev.get("category") or "RACE_C")[-1]
            if k == "long":
                day["prep"] = prep(run_ev.get("description"))
            planned_runs.append(ds)
        elif gym_ev:
            day = {"date": ds, "name": gym_ev.get("name"), "kind": "gym", "km": None,
                   "min": gym_ev.get("duration_minutes"), "shoe": None, "done": done}
        else:
            day = {"date": ds, "name": "Descanso", "kind": "rest", "km": None, "min": None, "shoe": None, "done": done}
        if gym_ev:
            planned_gym.append(ds)
        wk_days.append(day)
    if target is None:
        w = next((w for w in (D.get("plan") or {}).get("weeks", []) if w["mon"] == mon.isoformat()), None)
        target = w and w.get("plan")
    P["set"] = {"week": {"target": target, "days": wk_days}}

    # hábitos de la semana en curso (hasta hoy)
    t = today.isoformat()
    gdone = {a["date"][:10] for a in gyms}
    past = [x for x in planned_runs if x < t or (x == t and x in days)]
    gpast = [x for x in planned_gym if x < t or (x == t and x in gdone)]
    easy = None
    if summ:
        z = (summ.get("pace_zone_distribution") or summ.get("hr_zone_distribution") or {})
        if z:
            easy = round(sum((z.get(k) or {}).get("pct", 0) for k in ("Z1", "Z2")))
    longest = max([_num(a.get("distance_km")) for a in runs if mon.isoformat() <= a["date"][:10]] or [0])
    P["weekStats"] = {"mon": mon.isoformat(), "ses": [sum(1 for x in past if x in days), len(past)],
                      "gym": [sum(1 for x in gpast if x in gdone), len(gpast)], "easy": easy,
                      "long": round(longest, 1) or None}

    # material
    if gear:
        sk = {}
        for g in gear:
            if g.get("retired") or g.get("type") not in (None, "Shoes"):
                continue
            r = {"km": round(g.get("distance_km") or 0, 1), "runs": g.get("activities")}
            for m in g.get("reminders") or []:
                lim = (m.get("limits") or {}).get("distance_km")
                if lim and "buscar" in (m.get("name") or "").lower():
                    r["limit"] = lim
                elif lim:
                    r["max"] = lim
            sk[g["name"]] = r
        P["shoesKm"] = sk

    # forma
    if fit:
        f = sorted(fit, key=lambda x: x["date"])[-1]
        tsb = (f.get("ctl") or 0) - (f.get("atl") or 0) if f.get("tsb") is None else f["tsb"]
        lab = "Muy fresco" if tsb > 10 else "Fresco" if tsb > 0 else "Equilibrado" if tsb > -10 else "Cargando" if tsb > -25 else "Muy cargado"
        det = {"Muy fresco": "Mucha frescura: buen momento para competir, poco estímulo si dura",
               "Fresco": "Llegas descansado: el cuerpo ha asimilado la carga reciente",
               "Equilibrado": "Carga y descanso compensados: zona de entrenamiento productivo",
               "Cargando": "Acumulando trabajo: normal en semanas de carga, vigila las sensaciones",
               "Muy cargado": "Mucha fatiga acumulada: prioriza el descanso"}[lab]
        P["set"]["fitness"] = {"label": lab, "detail": det}
        P["fitnessPoint"] = {"d": f["date"][:10], "v": round(f.get("ctl") or 0, 1)}

    if wx:
        P["set"]["weather"] = wx

    # carreras de los próximos 10 días cuya descripción cambió: ficha a rehacer por Claude
    hashes = meta.get("cardHash") or {}
    cards = []
    for e in events:
        if not (e.get("category") or "").startswith("RACE"):
            continue
        ds = e["start_date_local"][:10]
        if 0 <= (d_(ds) - today).days <= 10:
            hh = _h(e.get("firma") or e.get("description") or "")
            if hashes.get(ds) != hh:
                cards.append(ds)
                with open(os.path.join(d, f"carrera_{ds}.txt"), "w", encoding="utf-8") as fh:
                    fh.write(f"{e.get('name')} | {e.get('start_date_local')} | {e.get('category')} | {e.get('distance_km')} km | carbs/h {e.get('carbs_per_hour')}\n\n{e.get('description') or ''}")
            P.setdefault("meta", {}).setdefault("cardHash", {})[ds] = hh

    # nota semanal nueva: toca leer las notas del atleta (modo semanal)
    note = next((e for e in events if e.get("category") == "NOTE" and (e.get("start_date_local") or "")[:10] == mon.isoformat()
                 and "📅" in (e.get("description") or "")), None)
    wh = _h(note.get("firma") or note.get("description")) if note else None
    weekly = bool(wh and wh != meta.get("weeklyHash")) or not (D.get("plan") or {}).get("weeks")
    if wh:
        P.setdefault("meta", {})["weeklyHash"] = wh

    # ¿cambió algo?
    sig = _h({k: P.get(k) for k in ("days", "recentAdd", "set", "shoesKm", "weekStats")})
    changed = sig != meta.get("inHash") or bool(cards) or weekly
    P.setdefault("meta", {})["inHash"] = sig
    rep = {"cambios": changed, "semanal": weekly, "fichas_pendientes": cards,
           "semana": {"objetivo": target, "hecho": round(sum(v for k, v in days.items() if k >= mon.isoformat()), 1)}}
    return P, rep


def d_(s):
    return date.fromisoformat(str(s)[:10])


# ---------- fusión ----------

def upsert(lst, items, key):
    idx = {key(x): i for i, x in enumerate(lst)}
    for it in items:
        k = key(it)
        if k in idx:
            lst[idx[k]] = it
        else:
            lst.append(it)
    return lst


def merge(D, Pt):
    t = now()
    today = t.date()
    if not isinstance(D.get("meta"), dict):
        D["meta"] = {}
    # año nuevo: el año que termina pasa a prevYear y se vacían los días
    yr = D.get("stats", {}).get("year")
    if yr and today.year > int(yr):
        D["prevYear"] = {"year": int(yr), "km": round(sum(D.get("days", {}).values())), "weeks": D.get("yearWeeks", [])}
        D["days"] = {k: v for k, v in D.get("days", {}).items() if k.startswith(str(today.year))}
        D["stats"]["year"] = today.year

    for k, v in (Pt.get("meta") or {}).items():
        if isinstance(v, dict):
            D["meta"].setdefault(k, {}).update(v)
        else:
            D["meta"][k] = v
    if Pt.get("perf"):
        D["perf"] = {**(D.get("perf") or {}), **Pt["perf"]}

    # 1) bloques que se sustituyen enteros (estado actual)
    for k, v in (Pt.get("set") or {}).items():
        if k == "fitness":
            D.setdefault("fitness", {}).update({kk: vv for kk, vv in v.items() if kk != "series"})
        elif k == "stats":
            D.setdefault("stats", {}).update(v)
        else:
            D[k] = v

    # 2) km por día: se sobrescriben solo los días que llegan
    for k, v in (Pt.get("days") or {}).items():
        if v:
            D.setdefault("days", {})[k] = round(float(v), 1)
        else:
            D.setdefault("days", {}).pop(k, None)

    # 3) altas incrementales
    D["finished"] = sorted(upsert(D.get("finished", []), Pt.get("finishedAdd", []), lambda r: (r["date"], r["name"])),
                           key=lambda r: r["date"], reverse=True)
    D["raceCards"] = upsert(D.get("raceCards", []), Pt.get("raceCardsUpsert", []), lambda r: r["date"][:10])
    if Pt.get("recentAdd"):
        D["recent"] = sorted(upsert(D.get("recent", []), Pt["recentAdd"], lambda r: (r["date"], r["name"])),
                             key=lambda r: r["date"], reverse=True)[:6]
    if Pt.get("shoesKm"):
        for z in D.get("shoes", []):
            u = Pt["shoesKm"].get(z.get("gear"))
            if u:
                z.update(u)
    fp = Pt.get("fitnessPoint")
    if fp:
        s = D.setdefault("fitness", {}).setdefault("series", [])
        if s and d(s[-1]["d"]).weekday() != 0:
            s.pop()
        if not s or s[-1]["d"] != fp["d"]:
            s.append({"d": fp["d"], "v": round(float(fp["v"]), 1)})

    # 4) limpieza: carreras pasadas fuera de "próximas"; fichas solo de los próximos 10 días
    D["races"] = sorted([r for r in D.get("races", []) if d(r["date"]) >= today], key=lambda r: r["date"])
    D["raceCards"] = sorted([c for c in D["raceCards"] if 0 <= (d(c["date"]) - today).days <= 10], key=lambda c: c["date"])
    L = D.get("lastRace")
    if L and (today - d(L["date"])).days > 10:
        D["lastRace"] = None

    ws = Pt.get("weekStats")
    if ws:
        for w in (D.get("plan") or {}).get("weeks", []):
            if w["mon"] == ws["mon"]:
                w.update({k: v for k, v in ws.items() if k != "mon"})

    # 5) derivados que no necesitan a Claude
    days = D.get("days", {})
    P = D.get("plan") or {}
    for w in P.get("weeks", []):
        m = d(w["mon"])
        if m > today:
            w["done"] = None
        elif w.get("done") is None or m + timedelta(days=7) > today - timedelta(days=8):
            w["done"] = round(sum(v for k, v in days.items() if m <= d(k) < m + timedelta(days=7)), 1)
    y0 = date(today.year, 1, 1)
    mon = monday(y0) if monday(y0).year == today.year else monday(y0) + timedelta(days=7)
    yw = []
    while mon <= today:
        yw.append({"mon": mon.isoformat(), "km": round(sum(v for k, v in days.items() if mon <= d(k) < mon + timedelta(days=7) and k.startswith(str(today.year))), 1)})
        mon += timedelta(days=7)
    D["yearWeeks"] = yw
    D.setdefault("stats", {})["year"] = today.year
    D["stats"]["yearKm"] = round(sum(v for k, v in days.items() if k.startswith(str(today.year))))

    habits(D, today)
    perf(D)
    D["version"] = VERSION

    # 6) cabecera
    D["updated"] = Pt.get("updated") or t.isoformat(timespec="minutes")
    D["status"] = Pt.get("status") or {"ok": True, "moment": "ligera", "note": ""}
    D["meta"].pop("lastWeekly", None)
    D["meta"].pop("raceCron", None)
    return "OK"



def habits(D, today):
    W = [w for w in (D.get("plan") or {}).get("weeks", []) if d(w["mon"]) <= today]
    closed = [w for w in W if d(w["mon"]) + timedelta(days=7) <= today]
    streak = 0
    for w in reversed(closed):
        if w.get("plan") and (w.get("done") or 0) >= 0.9 * w["plan"]:
            streak += 1
        else:
            break
    ses = [w["ses"] for w in W if w.get("ses")]
    gym = [w["gym"] for w in W if w.get("gym")]
    easy = [w["easy"] for w in W[-4:] if w.get("easy") is not None]
    D["habits"] = {"streak": streak,
                   "sessions": {"done": sum(x[0] for x in ses), "planned": sum(x[1] for x in ses)},
                   "gym": {"done": sum(x[0] for x in gym), "planned": sum(x[1] for x in gym)},
                   "easyPct": round(sum(easy) / len(easy)) if easy else None}


def _sec(t):
    p = [int(x) for x in str(t).split(":")]
    return p[0] * 3600 + p[1] * 60 + p[2] if len(p) == 3 else p[0] * 60 + p[1]


def _hms(s):
    s = round(s)
    return f"{s // 3600}:{s % 3600 // 60:02d}:{s % 60:02d}"


def perf(D):
    R = D.get("records") or {}
    P = D.get("perf") or {}
    D["perf"] = P
    for k, km in (("21K", 21.0975), ("10K", 10), ("15K", 15)):
        if R.get(k):
            P["marathon"] = {**(P.get("marathon") or {}), "pred": _hms(_sec(R[k][0]["time"]) * (42.195 / km) ** 1.06), "from": k}
            break
    A = next((r for r in D.get("races", []) if r.get("cat") == "A"), None)
    m = re.search(r"sub-?(\d:\d\d(?::\d\d)?)", (A or {}).get("aim", "") + " " + ((D.get("plan") or {}).get("goal") or ""))
    if m and P.get("marathon"):
        g = m.group(1)
        P["marathon"]["goal"] = g if g.count(":") == 2 else g + ":00"


def validate(D):
    err = [k for k in KEYS if k not in D]
    if set(D.get("records", {}) or {}) != set(DISTS):
        err.append("records sin las 6 distancias")
    gears = {z.get("gear") for z in D.get("shoes", [])}
    for x in (D.get("week") or {}).get("days", []) + D.get("raceCards", []):
        if x.get("shoe") and x["shoe"] not in gears:
            err.append(f"zapatilla desconocida: {x['shoe']}")
    return err


if __name__ == "__main__":
    cmd, p = sys.argv[1], sys.argv[2]
    D = load(p)
    if cmd == "summary":
        print(summary(D))
    elif cmd == "build":
        Pt, rep = build(D, sys.argv[3])
        save(sys.argv[4], Pt)
        print(json.dumps(rep, ensure_ascii=False))
    elif cmd == "merge":
        D = {k: D.get(k) for k in KEYS} | {k: v for k, v in D.items() if k not in KEYS}
        for pp in sys.argv[3:-1]:
            action = merge(D, load(pp))
        D = {k: D.get(k) for k in KEYS}
        save(sys.argv[-1], D)
        e = validate(D)
        print("OK" if not e else "ERRORES: " + "; ".join(e))
    elif cmd == "validate":
        e = validate(D)
        print("OK" if not e else "ERRORES: " + "; ".join(e))
