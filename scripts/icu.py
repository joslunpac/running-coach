"""Running Coach: nucleo comun de los scripts y adaptador del MCP de Intervals.icu.

Todo lo que depende del MCP concreto vive aqui. Los scripts (rc.py y
dashboard.py) leen siempre los nombres de campo canonicos, que son los del MCP
de referencia (IcuSync). Si se cambia de MCP, o de version del MCP, y sus
campos se llaman de otra forma, solo se toca ALIAS: el resto del plugin no
cambia. La tabla de operaciones (que herramienta hace cada cosa) esta en
core/mcp-adaptador.md.

Solo biblioteca estandar.
"""

import json

# Campo canonico -> lista de alternativas. Una alternativa es un nombre de campo
# o una tupla (nombre, factor) cuando hay que convertir unidades (metros a
# kilometros, segundos a minutos). Solo se rellena el canonico si falta.
ALIAS = {
    "date": ["start_date_local", "start_date"],
    "start_date_local": ["date", "start_date"],
    "distance_km": [("distance", 0.001), ("icu_distance", 0.001)],
    "distance_target_km": [("distance_target", 0.001)],
    "duration_seconds": ["elapsed_time", "moving_time"],
    "moving_time_seconds": ["moving_time"],
    "duration_minutes": [("moving_time", 1 / 60), ("duration_seconds", 1 / 60)],
    "average_hr": ["average_heartrate", "icu_average_hr"],
    "description": ["description_raw"],
}

# Campos cuyo valor puede llegar como objeto y se aplana a texto.
OBJETOS = {"gear_name": ("gear", "name")}


def _desenvolver(x):
    """Quita los envoltorios habituales de una salida guardada.

    - Resultado de herramienta guardado en archivo: [{"type": "text", "text": "<json>"}]
    - Lectura de un archivo de artefacto con el mismo formato.
    """
    if isinstance(x, list) and x and isinstance(x[0], dict) and "text" in x[0] and len(x[0]) <= 3:
        try:
            return json.loads(x[0]["text"])
        except (TypeError, ValueError):
            return x
    return x


def _registro(r):
    if not isinstance(r, dict):
        return r
    for canon, alts in ALIAS.items():
        if r.get(canon) not in (None, ""):
            continue
        for alt in alts:
            nombre, factor = alt if isinstance(alt, tuple) else (alt, None)
            v = r.get(nombre)
            if v in (None, ""):
                continue
            if factor is not None:
                try:
                    v = round(float(v) * factor, 4)
                except (TypeError, ValueError):
                    continue
            r[canon] = v
            break
    for canon, (obj, campo) in OBJETOS.items():
        if r.get(canon) in (None, "") and isinstance(r.get(obj), dict):
            r[canon] = r[obj].get(campo)
    for v in r.values():
        if isinstance(v, list):
            for e in v:
                _registro(e)
    return r


def normalizar(x):
    """Devuelve la salida del MCP con los nombres de campo canonicos."""
    x = _desenvolver(x)
    if isinstance(x, list):
        for r in x:
            _registro(r)
    elif isinstance(x, dict):
        _registro(x)
    return x


def cargar_json(ruta):
    """JSON tal cual, solo sin envoltorios (data.json, parches, tablas)."""
    with open(ruta, encoding="utf-8") as f:
        return _desenvolver(json.load(f))


def cargar_mcp(ruta):
    """Salida del MCP guardada en archivo, normalizada."""
    with open(ruta, encoding="utf-8") as f:
        return normalizar(json.load(f))


def lista(obj, *claves):
    """Lista de registros de una salida del MCP, venga envuelta o no."""
    if isinstance(obj, list):
        return obj
    if isinstance(obj, dict):
        for c in claves + ("data", "events", "activities", "gear", "items", "results"):
            if isinstance(obj.get(c), list):
                return obj[c]
    return []
