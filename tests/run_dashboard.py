"""Ejecuta dashboard.build con una fecha fija. Uso: run_dashboard.py <dashboard.py> <data.json> <dir_in> <salida.json>"""
import importlib.util, json, sys
from datetime import datetime
spec = importlib.util.spec_from_file_location("dashboard", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.now = lambda: datetime(2027, 1, 10, 22, 0, tzinfo=m.TZ)
D = m.load(sys.argv[2])
r = m.build(D, sys.argv[3])
json.dump(r, open(sys.argv[4], "w"), ensure_ascii=False, indent=1, sort_keys=True, default=str)
