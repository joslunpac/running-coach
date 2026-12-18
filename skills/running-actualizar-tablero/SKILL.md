---
name: running-actualizar-tablero
description: "Usar con \"/actualizar-tablero\", al pedir crear o actualizar el Tablero de marcas (mejores marcas a pantalla completa en un monitor vertical) o cuando /siguiente-semana, /carrera o /iniciar-plan registren una nueva mejor marca. Lee \"Marcas personales\" de la nota Atleta en solo lectura y actualiza su data.json."
---

# Actualizar el Tablero de marcas

El Tablero de marcas es un artefacto de Claude: una página a pantalla completa
para un monitor vertical, con fondo negro y la mejor marca de maratón, media
maratón, 15K, 10K y 5K en dígitos de siete segmentos. Cada 30 segundos, fila a
fila y de izquierda a derecha, las fichas se apagan y se vuelven a encender.

| Archivo | Qué es | Cuándo cambia |
|---|---|---|
| `index.html` | La plantilla: **siempre** `assets/index.html` de esta skill | Al crear el tablero o si el atleta pide un cambio de diseño |
| `data.json` | `{"version": 1, "title", "records": [{"key", "label", "time", "date", "activity"}]}` | En cada actualización |

La página decide sola lo que depende del día: una marca de los últimos 7 días
lleva las fichas en amarillo. Debajo de cada marca van, en pequeño, la carrera o
sesión donde se logró (a la izquierda) y la fecha en DD/MM/AAAA (a la derecha).
Una distancia sin marca muestra guiones fijos. Los separadores no se apagan
nunca. Relee `data.json` cada hora. Colores planos, sin degradados ni sombras.

**Cuándo se actualiza**: solo cuando se registra en la nota Atleta una nueva mejor
marca (puesto 1) de una de sus cinco distancias, al final de `/siguiente-semana`,
`/carrera` o `/iniciar-plan`, o cuando el atleta lo pide. No tiene tarea
programada y las del Dashboard Running no lo tocan.

## Reglas

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill). Es de solo lectura sobre Intervals.icu y publica sin pedir
permiso.

- **El Tablero no calcula marcas.** Salen solo de "Marcas personales" de la
  nota Atleta (puesto 1 de cada distancia), que mantienen `/siguiente-semana`,
  `/carrera` e `/iniciar-plan` con el método por metros de la plantilla. Si el
  atleta cree que falta una marca, se le propone `/siguiente-semana` o
  `/carrera`, no se corrige aquí.
- **El script calcula, Claude no**: `rc.py tablero` construye `data.json`.
- **Respuesta final: una línea.**

## Actualizar

1. `get_events` categoría `NOTE` (como indica la plantilla de las notas del
   atleta) y `python3 "$RAIZ/scripts/rc.py" nota <archivo> --seccion "Marcas
   personales" > marcas.txt`. En el mismo archivo, `rc.py nota <archivo>
   --seccion Dashboard` da el identificador del paso 3. Si el MCP no responde, no se publica nada y se dice.
2. `python3 "$RAIZ/scripts/rc.py" tablero marcas.txt --titulo "<título>" >
   data.json`. El título es el de la pestaña del navegador: el del artefacto
   (`get_artifact`).
3. Identificador del artefacto: la línea "Tablero de marcas" de la sección
   "Dashboard" de la Configuración. `get_artifact` y `publish_files` en modo `patch` solo
   con `data.json`. Si es público, `shared_live: "public"` y `artifact_title`.
   Con conflicto de versión, pedirla de nuevo y reintentar una vez.
4. Una línea: qué marcas cambiaron o "Sin cambios".

## Crear el tablero

Solo a petición del atleta.

1. Pasos 1 y 2 de "Actualizar", con el título que elija el atleta (por defecto,
   "Mejores marcas").
2. `publish_files` sin slug, con ese título, icono "clock", `index.html` de
   `assets/` y `data.json`.
3. Proponer en la sección "Dashboard" de la Configuración la línea
   `**Tablero de marcas**: [identificador]`; se registra solo con aprobación,
   según `running-actualizar-sesion`.
4. Explicar cómo verlo: la URL del artefacto en un navegador del monitor, a
   pantalla completa con doble clic o la tecla F; la R repite la animación.
