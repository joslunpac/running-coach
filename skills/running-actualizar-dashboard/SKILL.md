---
name: running-actualizar-dashboard
description: "Usar con \"/actualizar-dashboard\", al pedir crear, actualizar o rehacer el Dashboard Running (panel de pared), cambiar la foto de una zapatilla, o cuando lo lance su tarea programada. Actualiza su data.json desde Intervals.icu en solo lectura."
---

# Actualizar el Dashboard Running

El Dashboard Running es un artefacto de Claude: una página a pantalla completa
para una pantalla fija, en horizontal o en vertical.

| Archivo | Qué es | Cuándo cambia |
|---|---|---|
| `index.html` | La plantilla: **siempre** `assets/index.html` de esta skill | Al crear el dashboard o si el atleta pide un cambio de diseño |
| `img/*.webp` | Fotos de las zapatillas, sin fondo | Cuando el atleta da una foto |
| `data.json` | Los datos y la memoria del dashboard (contrato versión 2) | En cada actualización, solo lo que cambió |

La página calcula sola todo lo que depende de la hora: reloj, cuenta atrás,
hoy y mañana, modos (víspera de carrera, día de carrera, post-carrera, víspera
de tirada larga, semana de la A, noche), rotación y el aviso en rojo si los
datos tienen más de 26 horas. Diseño en `references/diseno.md`; contrato en
`references/contrato-datos.md`.

## Reglas

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos excluidos, lenguaje,
prudencia clínica y fallos del MCP. Esta skill es la excepción de solo lectura: publica sin pedir permiso.

- **El script calcula, Claude no.** `$RAIZ/scripts/dashboard.py build` construye el
  parche desde las lecturas guardadas en archivos; Claude solo escribe las
  fichas de carrera (cuando cambia su descripción) y, en modo semanal, lo que
  sale del Perfil.
- **`data.json` nunca pasa por el contexto**: se descarga a disco con
  `read_file` (parámetro `paths`).
- **Solo lectura sobre Intervals.icu.** Ninguna sigla técnica en textos
  visibles; ninguna atribución de fuentes.
- **Datos de salud** (sueño, variabilidad, pulso en reposo, peso, molestias):
  en el dashboard solo si el Perfil dice "Datos de salud en el dashboard: sí",
  y nunca los que el Perfil excluya. Con "no" o sin esa línea, no aparecen.
- **Ninguna tarea programada se modifica desde esta skill.**
- **Respuesta final: una línea.**

## Paso 1 — Descargar

1. `read_file` del artefacto con `paths: ["data.json"]` y copiarlo como
   `data.json` en el directorio de trabajo.
2. `python3 "$RAIZ/scripts/dashboard.py" summary data.json`: dice desde qué fecha leer
   actividades.

## Paso 2 — Leer y guardar en `in/`

Con el MCP de Intervals.icu. Si no responde, no se publica nada y se termina
diciéndolo. Cada salida se guarda en un archivo de `in/`: si la herramienta ya
la guardó en un archivo, se copia; si llegó al contexto, se escribe solo con los
campos que usa el script (los de cada archivo, abajo). En `events.json`, de cada
`description` se copian solo las líneas de pasos (las que empiezan por `-` y sus
cabeceras `Warmup`, `Main Set` y `Cooldown`), la línea `Zapatillas:`, la frase
"Cuenta como…" y la primera frase de "Avituallamiento:"; y en carreras y notas
semanales se añade `firma`: el número de caracteres de la descripción completa
y sus 40 primeros caracteres. Así no se copia texto que el script no usa.

| Archivo | Lectura | Campos |
|---|---|---|
| `hist.json` | `get_training_history`, todos los deportes, desde `leer_actividades_desde` | `date`, `name`, `type`, `distance_km`, `moving_time_seconds`, `average_pace`, `average_hr`, `gear_name` |
| `events.json` | `get_events` sin categoría, del lunes de esta semana a hoy + 10 días | `start_date_local`, `name`, `type`, `category`, `duration_minutes`, `distance_target_km`, `distance_km`, `carbs_per_hour`, `description` |
| `gear.json` | `get_gear` | `name`, `type`, `retired`, `distance_km`, `activities`, `reminders` (`name`, `limits.distance_km`) |
| `fitness.json` | `get_fitness` de ayer a hoy | `date`, `ctl`, `atl`, `tsb` |
| `summary.json` | `get_training_summary` de carrera, del lunes a hoy | `pace_zone_distribution` |
| `weather.json` | Previsión diaria de AccuWeather (clave en la tarea o en el Perfil) | Solo hoy y mañana, en el formato `weather` del contrato |

## Paso 3 — Construir

`python3 "$RAIZ/scripts/dashboard.py" build data.json in patch.json`. Imprime:

- `cambios: false` → terminar sin publicar: "Sin cambios".
- `fichas_pendientes` → por cada fecha, leer `in/carrera_<fecha>.txt` y
  escribir su ficha en `fichas.json` como `{"raceCardsUpsert": [...]}`, según
  la sección `raceCards` del contrato. Es el único texto que Claude traduce.
- `semanal: true` (hay nota semanal nueva) → leer del Perfil, con
  `rc.py perfil --seccion`, solo "Estructura del plan", "Ritmos de
  referencia", "Marcas personales" y "Zapatillas"; `get_events` RACE de hoy a
  12 meses y `get_athlete_profile`. Escribir `semanal.json` con `set` de
  `plan`, `records`, `shoes`, `races`, `athlete`, `stats` (`thresholdPace`,
  `marathonPace`, `thresholdHr`) y `perf.threshold` (historial de umbrales:
  `[{"from", "pace", "hr"}]`), y `status.moment: "semanal"`.

Si el atleta lo pide a mano y dice "completo", se hace también la parte
semanal aunque no haya nota nueva.

## Paso 4 — Fusionar y publicar

1. `python3 "$RAIZ/scripts/dashboard.py" merge data.json patch.json [fichas.json]
   [semanal.json] out.json`. Debe decir `OK`; si no, corregir el parche.
2. `get_artifact` y `publish_files` en modo `patch` solo con `data.json`
   (ruta absoluta de `out.json`). Si `get_artifact` dice que el artefacto es
   público, se pasan `shared_live: "public"` y `artifact_title` con su título. Con conflicto de versión, pedirla de nuevo y
   reintentar una vez. Nunca `index.html` ni fotos en una actualización.

## Paso 5 — Informar

Una línea: qué cambió, o "Sin cambios", o qué falló.

---

## Reconstruir desde cero

A petición del atleta: como el modo semanal, más `get_training_history` del
año en curso y del anterior y `get_events` RACE de todo el historial,
procesados con un script desde los archivos de las herramientas. Resultado: un
`data.json` completo con las 23 claves del contrato.

## Fotos de zapatillas

1. Quitar **siempre** el fondo: `python3 "$RAIZ/scripts/quitar_fondo.py" <foto>
   <salida>.webp` (modelo en minúsculas y sin espacios).
2. Comprobar el resultado sobre fondo oscuro; si el fondo no era liso y claro,
   pedir otra foto. No se publica una foto con fondo.
3. Publicar `img/<nombre>.webp` en modo `patch` y un parche que solo cambie
   `img` de ese par en `shoes`.

## Crear el dashboard

Solo a petición del atleta y si su Perfil dice "Dashboard: sí".

1. Reconstruir hasta tener `data.json`.
2. `publish_files` sin slug, título "Dashboard Running", icono "chart", con
   `index.html`, `data.json` y las fotos.
3. Proponer la sección "Dashboard" del Perfil con el identificador; se
   registra solo con aprobación, según `running-actualizar-sesion`.
4. Proponer las tareas programadas con la hora que elija el atleta (por
   defecto, tras su hora habitual de terminar de entrenar), con modelo
   económico. En su texto: esta skill, el identificador del artefacto y la
   clave de AccuWeather.
5. Explicar cómo abrirlo: la URL del artefacto a pantalla completa; la página
   relee `data.json` cada 30 minutos.
