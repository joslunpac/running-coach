#!/usr/bin/env python3
"""Comprueba que el marco no lleva datos de ningún atleta.

Busca patrones genéricos (correos, claves de API, identificadores de atleta de
Intervals.icu, identificadores de artefactos, claves de AccuWeather) y, si
existe, la lista privada `.datos-personales` (un término por línea) en la raíz
del repositorio. Esa lista no se sube nunca: está en .gitignore.

Uso: sin_datos_personales.py <raíz del repositorio>
"""
import os
import re
import sys

RAIZ = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))
EXCLUIR_DIR = {".git", "__pycache__", "fixtures", "esperado"}
EXT = (".md", ".py", ".json", ".html", ".sh", ".txt", ".yml", ".yaml")

PATRONES = {
    "correo": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "id de atleta de Intervals.icu": re.compile(r"\bi\d{5,}\b"),
    "clave de API": re.compile(r"(?i)(api[_-]?key|token)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}"),
    "identificador de artefacto": re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"),
    "clave de AccuWeather": re.compile(r"(?i)accuweather\D{0,20}\d{5,}"),
}


def terminos_privados():
    p = os.path.join(RAIZ, ".datos-personales")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return [t.strip() for t in f if t.strip() and not t.startswith("#")]


def main():
    privados = [(t, re.compile(re.escape(t), re.I)) for t in terminos_privados()]
    hallazgos = []
    for dp, dns, fns in os.walk(RAIZ):
        dns[:] = [d for d in dns if d not in EXCLUIR_DIR]
        for fn in fns:
            if not fn.endswith(EXT) or fn == ".datos-personales":
                continue
            ruta = os.path.join(dp, fn)
            rel = os.path.relpath(ruta, RAIZ)
            with open(ruta, encoding="utf-8", errors="ignore") as f:
                for n, linea in enumerate(f, 1):
                    for nombre, rx in PATRONES.items():
                        if rx.search(linea):
                            hallazgos.append(f"{rel}:{n}: {nombre}")
                    for t, rx in privados:
                        if rx.search(linea):
                            hallazgos.append(f"{rel}:{n}: término privado")
    if hallazgos:
        print("FALLO sin datos personales:")
        print("\n".join("  " + h for h in hallazgos[:50]))
        sys.exit(1)
    print(f"ok   sin datos personales ({len(privados)} términos privados revisados)")


if __name__ == "__main__":
    main()
