# Scripts de Running Coach

`scripts/rc.py` hace los cálculos que siempre se resuelven igual y revisa las
reglas mecánicas de los textos. Solo usa la biblioteca estándar de Python.
Resultado en JSON por la salida estándar.

**Cómo se usa**: guardar en un archivo JSON la salida del MCP tal como llega (o la
parte que se indica) y pasar su ruta al script. El script calcula; Claude decide e
interpreta. Si el script no está disponible o falla, se hace el cálculo a mano y
se dice.

**Ruta**: `scripts/rc.py` en la raíz del plugin (dos carpetas por encima de
cualquier skill). Desde cualquier skill:

```bash
RC="$RAIZ/scripts/rc.py"
python3 "$RC" <subcomando> ...
```

## ref — una sección de una referencia

```bash
python3 "$RC" ref 03                      # índice de secciones
python3 "$RC" ref 03 --seccion "5."      # solo esa sección
```

Acepta el número o el nombre del archivo de `references/` (también
`escritura/notas`). Leer solo la sección necesaria ahorra contexto.

---

## validar — antes de cada escritura de texto

```bash
python3 "$RC" validar <tipo> texto.txt [--titulo "..."]
```

Tipos: `sesion` (carrera con pasos), `fuerza`, `carrera` (evento A, B o C),
`nota`, `nota-semanal`, `descanso`, `nota-rutinas`. El archivo lleva el texto
completo tal como se enviará: `description_raw` y, en sesiones con pasos, los
pasos detrás.

Comprueba: unidades abreviadas en el texto libre (incluido `10K`), líneas que
empiezan por guion fuera de los pasos, `Main Set` donde no van pasos, emojis
fuera de la nota semanal, pasos por tiempo en sesiones de carrera, el paso único
de la fuerza sin intensidad, `Zapatillas:` como última línea, bloques y emojis de
la nota semanal, y el título de las notas de descanso. Avisa (sin bloquear) de
lenguaje de cambio o corrección, horquillas explícitas, ritmos con `/km` en el
texto y descripciones de carrera que parecen ir kilómetro a kilómetro.

Sale con código 1 si hay errores. **No se escribe un texto con errores**; los
avisos se revisan con criterio. El validador no sustituye a la lectura: no sabe
si el contenido es correcto, solo si respeta el formato.

## cuadre — antes de escribir una semana

```bash
python3 "$RC" cuadre eventos.json --desde 2026-12-07 --hasta 2026-12-13 --objetivo 38
```

`eventos.json`: la salida de `get_events` de esa semana, ya con las sesiones
propuestas (si aún no están escritas, un JSON con la misma forma: `name`,
`category`, `type`, `start_date_local`, `description`). Suma los pasos de las
sesiones de carrera (repeticiones incluidas) y, en las carreras, el cómputo
escrito en su texto ("Cuenta como 21 kilómetros"); con `--carrera "Nombre=km"` si
el texto no lo dice. Devuelve el total, la diferencia con el objetivo y si cuadra
(tolerancia 0,5 kilómetros). Avisa de pasos por tiempo.

## cruce — planificado frente a realizado

```bash
python3 "$RC" cruce eventos.json actividades.json --desde 2026-11-30 --hasta 2026-12-06 [--hoy 2026-12-08]
```

`eventos.json` de `get_events` y `actividades.json` de `get_training_history`
(todos los deportes), con el rango completo. Empareja por fecha exacta y por
familia (carrera con carrera, fuerza con fuerza): Completada, No realizada, No
planificada, Pendiente o Movida (regla de la sesión movida: misma semana,
distancia casi igual y único emparejamiento posible; con varios candidatos,
marca la duda para preguntar). Una sesión de carrera suma todas las
actividades de carrera de su día. Los días sin nada salen como Descanso si
tienen nota `[RC] Descanso`, o como "Sin sesión ni nota" (aviso de
mantenimiento). Devuelve una fila por sesión y los kilómetros planificados y
reales de carrera.

## zapatillas — kilómetros de cada par

```bash
python3 "$RC" zapatillas actividades.json --desde 2026-09-07 --hasta 2026-12-06
```

Suma la distancia de las actividades de carrera por `gear_name` en el rango
(por ejemplo, la semana o desde el inicio del plan). El total acumulado de
cada par es el de `get_gear`.

## nota — las notas del atleta sin leerlas enteras

```bash
python3 "$RC" nota notas.json --secciones
python3 "$RC" nota notas.json --seccion "Marcas personales"
python3 "$RC" nota notas.json --seccion "Estructura del plan" --fecha 2026-03-02
```

`notas.json`: la salida de `get_events` categoría NOTE, o el archivo donde la
herramienta la guardó por ser demasiado grande. Busca en `[RC] Perfil del plan`
(el más reciente, o el vigente en `--fecha`), `[RC] Atleta` y
`[RC] Configuración` (o solo en la nota de `--titulo`). Devuelve, de cada nota
donde está, su título, su identificador, su fecha y el texto: entero, solo la
sección pedida, o la lista de secciones con `--secciones`. Leer solo las
secciones que hacen falta ahorra mucho contexto.

## marcas — mejores tramos y top 3

```bash
python3 "$RC" marcas detalles.json [--tabla tabla.json] [--carreras carreras.json] [--afinadas afinadas.json]
```

`detalles.json`: una lista con la salida de `get_activity_detail` (con
`distance_splits`) de cada actividad candidata. `tabla.json`: la tabla de marcas
de la nota Atleta como lista de `{"distancia", "puesto", "tiempo", "actividad"}`.
`carreras.json`: la salida de `get_events` categoría RACE del periodo; cada
carrera da su nombre a la actividad de ese día (si hay varias, a la de distancia
más próxima). `afinadas.json`: `[{"id", "distancia", "tiempo"}]` con los tiempos
medidos por metros con `tramo`.

Estima la mejor ventana de kilómetros completos en 1, 5, 10, 15, 21 y 42 km y
devuelve el top 3 sin repetir actividad. En `a_afinar` lista las estimaciones
que pueden entrar (hasta un 2 % peores que el tercer puesto) con los `rangos`
para medirlas por metros. Las afinadas llevan `metodo: "metros"`. El oro de 1K,
5K, 10K, 21K y 42K se contrasta con `get_best_efforts` periodo `all`.

## tramo — mejor tramo por metros

```bash
python3 "$RC" tramo stats.json --distancia 15K
```

`stats.json`: la salida de `get_interval_intensity_stats` con `range_basis`
`distance`, `metric` `pace` y los `rangos` de `a_afinar` (o los de `afinar`).
Devuelve el tramo más rápido (`tiempo`, `ritmo`, `inicio_m`) y, si el barrido
iba de más de 10 en 10 metros, `afinar`: los rangos de una segunda llamada
alrededor del mejor inicio. Con la segunda pasada el tiempo queda al segundo,
como Strava.

## tablero — datos del Tablero de marcas

```bash
python3 "$RC" tablero marcas.txt [--titulo "Mejores marcas"] > data.json
```

`marcas.txt`: la salida de `nota --seccion "Marcas personales"`. Toma el
puesto 1 de 42K, 21K, 15K, 10K y 5K con su fecha y su actividad y escribe el
`data.json` del Tablero (tiempos en hh:mm:ss; una distancia sin marca, con
valores nulos).

## riegel — predicción de tiempos

```bash
python3 "$RC" riegel --ref 10=40:34 --ref 21.0975=1:36:00 --objetivo 42.195
```

Una predicción por referencia y el rango. Es una fuente más, nunca la única
(método completo en `/carrera`).

## pauta — tomas de avituallamiento

```bash
python3 "$RC" pauta --gph 45 --producto "Gel A=25" --producto "Gel B=25" \
  --distancia 21.0975 --ritmo 4:29 --primera 35 --puestos 5,10,15,20
```

Con `--duracion h:mm:ss` en lugar de distancia y ritmo para sesiones por tiempo.
Reparte las unidades entre la primera toma y la última permitida (por defecto,
20 minutos antes del final), alterna los productos en el orden dado y, si hay
puestos, acerca cada toma al puesto libre más próximo dentro de media
separación; si no hay ninguno, la deja entre puestos. Los gramos por hora salen
de la referencia de nutrición y de la nota Atleta; el script no los decide. El gel
previo a la salida va aparte y no cuenta en los gramos por hora: con
`--previo <minutos antes de la salida>`, avisa si la primera toma queda a
menos de 30 minutos de él.
