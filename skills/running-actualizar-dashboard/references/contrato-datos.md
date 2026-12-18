# Contrato de `data.json`

La plantilla `assets/index.html` lee exactamente estas claves. Todas las de primer
nivel son obligatorias y van en este orden; si no hay dato, van vacías (`[]`,
`{}`, `null` o `""`, según el tipo). Fechas en hora local del atleta. Tiempos
siempre en movimiento (`moving_time`). `data.json` es además la memoria del
dashboard: lo cerrado se guarda y no se vuelve a pedir (ver "Parche").

```
updated, status, athlete, plan, week, races, raceCards, lastRace, finished,
records, shoes, recent, stats, fitness, yearWeeks, prevYear, days, weather,
attribution, meta, version, habits, perf
```

`attribution` se mantiene por compatibilidad y va siempre vacío.

`meta` es interno y lo mantiene el script (huellas; ver "Versión 2").

## Generales

| Clave | Formato | Fuente |
|---|---|---|
| `updated` | ISO con zona, `2026-12-13T23:31:00+01:00` | Hora de la ejecución |
| `status` | `{"ok": true, "moment": "ligera" | "semanal", "note": ""}` | Ejecución |
| `athlete` | Nombre de pila | `get_athlete_profile` |
| `attribution` | `""` | Siempre vacío: el dashboard no muestra atribución |

## `plan`

```json
{"name": "", "short": "", "start": "AAAA-MM-DD", "end": "AAAA-MM-DD",
 "goal": "", "totalKm": 0,
 "phases": [{"name": "Base", "from": "", "to": "", "weeks": 0}],
 "weeks":  [{"n": 1, "mon": "AAAA-MM-DD", "phase": "Base", "type": "Progresión",
             "plan": 42, "done": 42.1}]}
```

- Todo de la estructura del plan del Perfil. `name`: nombre del plan; `short`:
  versión de menos de 24 caracteres (es el título del dashboard); `goal`: el
  objetivo del plan en una línea.
- `phase` solo admite Recuperación, Base, Desarrollo o Pico; `type`, los tipos
  de semana de "Configuraciones por distancia".
- `done`: km de esa semana según `get_training_summary`, un decimal; `null` en
  semanas futuras; lo que lleve la semana en curso (0 si nada).
- Fuera de plan: el último plan con `end` en el pasado.

## `week`

`{"target": km objetivo de la semana en curso, "days": [7 días, lunes a domingo]}`.
Cada día:

| Campo | Contenido |
|---|---|
| `date` | `AAAA-MM-DD` |
| `name` | Nombre del evento. Un descanso es siempre "Descanso", sin el motivo tras el guion |
| `kind` | `race` (con `cat` A, B o C), `quality` (umbral, series, activación, tempo, específica, ritmo maratón), `long` (tirada larga), `run`, `gym` o `rest`. Carrera y gimnasio el mismo día: prima la carrera |
| `cat` | Solo si `kind` es `race` |
| `km` | Km planificados (de los pasos o del texto, redondeados) o `null` |
| `min` | `duration_minutes` del evento o `null` |
| `shoe` | Nombre exacto en Intervals.icu del par de la línea "Zapatillas:" de la descripción, o `null` |
| `done` | Si hay actividad de carrera ese día: `{"km": 1 decimal, "pace": "m:ss"}`; si no, `null` |

## Carreras

Las carreras salen **solo de Intervals.icu**: eventos de categoría RACE, con su
nombre tal como está en Intervals.icu y su categoría A, B o C. El atleta renombra
allí lo que quiera ver distinto.

**Distancia de una carrera**, por este orden: la distancia del evento; la de la
tabla de carreras del Perfil; la de la actividad redondeada a la distancia
estándar más cercana si está a menos del 3 % (42.2, 21.1, 15, 10, 5); si no, la
de la actividad con un decimal.

### `races` (próximas)

Carreras de hoy a 12 meses, ordenadas por fecha:
`{"date": "AAAA-MM-DDTHH:MM", "name", "cat", "km", "aim"}`. `aim`: el objetivo en
menos de 35 caracteres, de la descripción del evento o del Perfil; vacío si no
hay.

### `finished` (finalizadas)

Todas las carreras RACE ya pasadas que tengan actividad de carrera ese día, de
cualquier plan, de la más reciente a la más antigua:
`{"date": "AAAA-MM-DD", "name", "cat", "km", "time"}`. `time`: tiempo en
movimiento de la actividad, `h:mm:ss` o `mm:ss`. Una carrera sin actividad no
entra.

### `raceCards`

Una ficha por cada carrera de los próximos 10 días, traducida de su descripción a
datos visuales:

| Campo | Contenido |
|---|---|
| `date`, `name`, `cat`, `km` | Como en `races` |
| `headline` | Una frase con la función de la carrera en el plan |
| `goal` | `{"label", "time" (h:mm:ss o vacío), "pace"}` |
| `pb` | Marca de oro de esa distancia en `records`, o vacío |
| `segments` | Tramos `{"from", "to", "pace", "note"}` en km, de 0 a la distancia oficial, con los ritmos como los da la descripción |
| `hrCap` | `{"value", "untilKm", "text"}` o `null` |
| `planB` | La alternativa de la descripción ("Si el día no acompaña: …"), o vacío; sin su motivo de salud si el dashboard no muestra datos de salud |
| `fuel` | Tomas `{"km" (0 = antes de la salida), "when", "item", "caf" (true si lleva cafeína), "extra"}` |
| `carbsPerHour`, `water` | Del campo de carbohidratos y de la pauta |
| `warmup`, `after` | Calentamiento y recuperador |
| `shoe` | Nombre exacto del par en Intervals.icu |
| `breakfast` | `{"from", "to", "text"}`, con la hora de salida y las horas que indique la descripción |
| `eve` | Lista de lo que toca la víspera (comidas, cantidades, logística) |
| `bag` | Lista de la bolsa: dorsal e imperdibles, el par, los geles por tipo y número, sales, recuperador y lo que pida la descripción. Nada que el texto no justifique; nada que haya que "cargar" (relojes, móviles) |
| `load` | Solo carrera A: carga de carbohidratos por día `[{"date", "text"}]` |
| `weather` | Si empieza en menos de 12 horas: `{"temp", "feel", "text", "rain", "wind"}` a la hora de salida; si no, `null` |

### `lastRace`

La carrera más reciente de los últimos 10 días con actividad, o `null`:

- `date`, `name`, `cat`, `km`, `goal`, `segments`, `hrCap` (de su ficha o de su
  descripción).
- `result`: `{"time", "pace", "hr", "pb" (true si entra como oro en `records`),
  "prevPb" (el oro anterior)}`.
- `verdict`: `hit` (igual o mejor que `goal.time`), `close` (hasta un 1,5 % peor),
  `miss`; sin `goal.time`: `plan` si respetó `hrCap` y `over` si no.
- `delta`: diferencia con el objetivo en segundos (negativa si mejora).
- `splits`: `[{"km", "pace", "s" (segundos), "hr", "elev"}]` de
  `distance_splits`, solo kilómetros completos.
- `weather`: texto corto de la meteorología de la actividad.
- `show`: true hasta que la nota semanal de esa semana tenga su línea
  "✅ Cumplimiento" (la semana se cerró con `/siguiente-semana`) o hayan pasado 4
  días; después, false.

## `records` (medallero)

Sale **solo** de la sección "Marcas personales" del Perfil, que mantienen
`/siguiente-semana` e `/iniciar-plan`. El dashboard no calcula marcas.

```json
{"1K":  [{"time": "3:48", "pace": "3:48", "date": "AAAA-MM-DD", "name": ""}],
 "5K":  [], "10K": [], "15K": [], "21K": [], "42K": []}
```

Las seis distancias siempre presentes, en ese orden; cada una con hasta 3 marcas
ordenadas de mejor a peor (oro, plata, bronce); `name` es el nombre en
Intervals.icu de la actividad o carrera donde se hizo. Una distancia sin marcas
va vacía (la plantilla muestra "Por estrenar").

## `shoes`

Hasta 4 pares no retirados de `get_gear`, primero los de la tabla de zapatillas
del Perfil en su orden:

| Campo | Fuente |
|---|---|
| `gear` | Nombre exacto en Intervals.icu |
| `name`, `brand`, `short`, `color` | Del nombre: marca, modelo corto (sin la marca ni la línea comercial genérica) y color entre paréntesis |
| `img` | `img/<archivo>.webp` si hay foto emparejada; vacío si no |
| `role` | Uso del par en la tabla de zapatillas del Perfil |
| `km`, `runs`, `since` | `get_gear` (`since`: fecha de alta o de la primera salida) |
| `limit`, `max` | Recordatorios de `get_gear` ("buscar nuevas" y "retiro"); sin recordatorios, los del Perfil |
| `unknownPrev` | true si el Perfil dice que el par tenía km previos sin registrar |

Un par previsto en el Perfil que aún no existe en Intervals.icu va como
`{"name", "role", "pending": "texto corto de cuándo se estrena"}`.

## Actividad y forma

| Clave | Formato y fuente |
|---|---|
| `recent` | Las 6 salidas más recientes de al menos 3 km: `{"date", "name" (sin prefijo de lugar), "place", "km" (2 decimales), "pace", "hr"}` |
| `stats` | `{"year", "yearKm" (entero), "yearSessions", "yearHours", "longestRun" (la más larga del plan), "easyPct", "thresholdPace" y "marathonPace" ("m:ss /km"), "thresholdHr"}` |
| `fitness` | `{"label", "detail", "series": [{"d", "v"}]}`: `v` es la forma acumulada de cada lunes desde el inicio del plan, un decimal. `label` según la frescura de hoy: más de 10 "Muy fresco"; 0 a 10 "Fresco"; -10 a 0 "Equilibrado"; -25 a -10 "Cargando"; menos de -25 "Muy cargado". `detail`: una frase sin siglas |
| `yearWeeks` | `[{"mon", "km"}]` por cada lunes del año hasta esta semana, 0 si no hubo actividad |
| `prevYear` | `{"year", "km", "weeks"}` del año anterior, mismo formato |
| `days` | Km por día del año en curso: `{"AAAA-MM-DD": km}` |
| `weather` | `{"place", "days": [{"date", "max", "min", "icon" (código AccuWeather), "text", "rain" (%), "wind"}]}` |

## Parche

Lo que Claude escribe en `patch.json`; `scripts/dashboard.py merge` lo fusiona.
Todo es opcional: solo va lo que cambió.

| Clave | Qué hace |
|---|---|
| `set` | Sustituye bloques enteros: `week`, `weather`, `lastRace`, `races`, `plan`, `records`, `shoes`, `athlete`, `attribution`. `fitness` y `stats` se combinan campo a campo |
| `days` | `{"AAAA-MM-DD": km}` de los días leídos; 0 borra el día |
| `recentAdd` | Salidas nuevas para `recent` (se quedan las 6 más recientes) |
| `shoesKm` | `{"<gear>": {"km", "runs", "limit", "max"}}` para los pares existentes |
| `fitnessPoint` | `{"d", "v"}` de hoy; el script conserva los lunes y el último día |
| `finishedAdd` | Carreras nuevas para `finished` |
| `raceCardsUpsert` | Fichas nuevas o rehechas, por fecha |
| `status` | `{"ok", "moment", "note"}` |
| `updated` | Hora de la ejecución |

**Lo calcula el script, nunca Claude**: `done` de cada semana del plan (suma de
`days`), `yearWeeks`, `stats.yearKm`, el cambio de año (`prevYear` y limpieza de
`days`), la retirada de carreras pasadas de `races`, las fichas fuera de los 10
días y `lastRace` de más de 10 días.

**Tamaño**: crece unos 7 KB al año (`days`), y cada 1 de enero se recorta al pasar
el año a `prevYear`. Nunca se lee entero en el contexto.

## Comprobación final

- Las 23 claves, en orden; JSON válido; `version` 2.
- Salud, lesiones, molestias, sueño y peso solo con "Datos de salud en el
  dashboard: sí" en el Perfil, también dentro de `planB`, `eve`, `bag` o
  `detail`; nunca los datos que el Perfil excluya.
- Ninguna sigla técnica en textos.
- Cada `shoe` de `week` y `raceCards` coincide con un `gear` de `shoes`.
- Cada carrera de `finished` tiene `time`; ninguna de `races` está en el pasado.
- `records` con las seis distancias.

## Versión 2: hábitos y rendimiento

Lo calcula el script, nunca Claude.

| Clave | Formato |
|---|---|
| `version` | `2` |
| `habits` | `{"streak": semanas seguidas con al menos el 90 % del objetivo, "sessions": {"done", "planned"}, "gym": {"done", "planned"}, "easyPct": media de las 4 últimas semanas del tiempo en zonas 1 y 2 de ritmo}` |
| `perf` | `{"marathon": {"pred": "h:mm:ss", "from": "21K", "goal": "h:mm:ss"}, "threshold": [{"from", "pace", "hr"}]}`. La predicción sale de la mejor marca de 21K (o de 10K o 15K) con la fórmula de Riegel; el objetivo, de un "sub-h:mm" en el objetivo de la carrera A o del plan; el historial de umbrales lo escribe el modo semanal |

Cada semana de `plan.weeks` guarda además `ses` y `gym` (`[hechas, previstas]`),
`easy` (% en zonas 1 y 2) y `long` (la salida más larga, km). Los días de
`week.days` de tipo `long` llevan `prep`: la primera frase de su párrafo
"Avituallamiento:".

`meta` guarda las huellas que evitan trabajo repetido: `inHash` (si nada cambió,
no se publica), `weeklyHash` (nota semanal ya leída) y `cardHash` (descripción de
cada carrera ya convertida en ficha).

Parche, claves nuevas: `weekStats` (`{"mon", "ses", "gym", "easy", "long"}` de la
semana en curso), `perf` (se combina) y `meta` (se combina).
