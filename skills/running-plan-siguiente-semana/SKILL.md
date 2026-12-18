---
name: running-plan-siguiente-semana
description: "Usar con \"/siguiente-semana\" o al pedir la próxima semana de entrenamiento, también tras una carrera B o C: cierra la semana que termina (cumplimiento y marcas) y propone y registra la siguiente según el Perfil del plan. No para revisar sin proponer (\"/analizar\"), cambiar una semana ya registrada (\"/actualizar-sesion\") ni reestructurar el plan (\"/iniciar-plan\")."
---

# Running — Siguiente semana

Cierra la semana que termina y propone la que entra, dentro de la estructura del
plan registrada en el Perfil del plan.

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos de salud, lenguaje,
prudencia clínica y fallos del MCP. Aquí solo va lo propio de esta skill.

Referencias, por secciones: 03 (estructura del plan,
cómputo de carreras, reparto, desviación aceptable), 01 (tipos y zapatillas), 02
(modulación por fatiga y fase), 04 (notas del atleta) y 06 (pautas de avituallamiento).

## Propuesta ya preparada

Si en esta conversación, o en la sesión de la tarea programada del domingo, ya
hay una propuesta de la misma semana con menos de 36 horas, no se rehace: se
releen solo las actividades y eventos posteriores a ella y, si nada cambia lo
propuesto, se pasa directamente a la pregunta de registro. Si algo cambia, se
ajusta solo lo afectado y se dice qué.

## Principios

- **El plan no se rediseña aquí**: ciclos, fases, carrera A y volumen objetivo
  salen de la estructura del plan del Perfil del plan y no se tocan; solo se generan o
  ajustan sesiones. Cambiar el objetivo de una semana (por ejemplo, al
  remodelarla por una carrera) se propone con su motivo y, si se aprueba, se
  actualiza también la fila de esa semana en el Perfil del plan. Reestructurar el plan
  es de `/iniciar-plan`.
- **Sin Perfil del plan no hay semana**: si no existe, decirlo y proponer `/iniciar-plan`.
- **Solo para la semana que entra**: si el atleta solo quiere saber cómo fue
  una semana, sin propuesta de la siguiente, es `/analizar`; preparar una
  carrera o su informe posterior, `/carrera`; si quiere cambiar sesiones de una
  semana ya registrada (también la que está en curso), es `/actualizar-sesion`.
- **Fuera de plan no hay semana**: si la semana que entra queda después del fin
  del Perfil del plan vigente (su carrera A ya pasó), se cierra la semana que termina,
  se dice que empieza un plan nuevo y se propone `/iniciar-plan`. Si existe un
  borrador de plan, se menciona.
- **Prioridad ante conflicto**: 1) seguridad y salud, 2) instrucción actual del
  atleta, 3) plan y fase, 4) estructura del Perfil del plan, 5) reglas de carreras B y C,
  6) preferencias del atleta, 7) optimización deportiva.
- **Todo queda al día**: en cada ejecución se actualizan la nota de la semana que
  termina (se añade el cumplimiento) y la de la que entra (previsión), haya o no
  cambios en las sesiones; y ninguna descripción queda desfasada respecto a lo
  aprobado.

---

## Paso 0 — Fijar las dos semanas

Siempre semanas naturales de lunes a domingo, con independencia del día en que se
ejecute:

- **Semana que termina**: si hoy es domingo, la que acaba hoy; cualquier otro día,
  la última semana completa (la que terminó el domingo anterior). Los días ya
  transcurridos de la semana en curso no cuentan como "semana que termina".
- **Semana que entra**: la siguiente a la que termina, aunque ya haya empezado.

Ejemplo: tanto el domingo 12 como el lunes 13 o el miércoles 15, la semana que
termina es la del 6 al 12 y la que entra, la del 13 al 19. Si hoy no es domingo,
indicarlo al abrir la respuesta con las fechas usadas.

Usar esas fechas exactas en todas las lecturas. `get_training_history` solo admite
`days` hacia atrás: pedir desde el lunes de la semana que termina hasta hoy y
filtrar después por fecha exacta.

## Paso 1 — Leer

**Primero lo que ocurrió, después lo planificado.** Nunca deducir qué se hizo un día
a partir de datos agregados o por parecido de cifras.

1. **Actividades reales** de la semana que termina (`get_training_history`,
   filtrado por fecha): fecha, tipo, distancia, duración, carga, FC media. Todas,
   estén o no planificadas.
2. **Salud** (`get_wellness`) y **carga y forma** (`get_fitness`) de esa semana.
3. **Planificado** de la semana que termina y de la que entra (`get_events`:
   sesiones, notas y carreras).
4. **Notas del atleta**, localizadas según la plantilla: el Perfil del plan
   vigente (no los de planes terminados ni los borradores), Atleta y
   Configuración. De la estructura del plan, las filas de la semana que
   termina y de la que entra: número de semana, ciclo, fase, semana de la fase,
   tipo, kilómetros y carreras.
5. **Umbral vigente** (`get_athlete_profile`) frente al de la nota Atleta. Si difieren
   menos que el mínimo de recálculo, se ignora sin mencionarlo. Si difieren más,
   se trata en los Pasos 3 y 6. Si no responde, se mantienen los ritmos escritos y
   se dice; nunca se deduce el umbral de las actividades.
6. **Avituallamiento**: en las sesiones de la semana que termina que llevaban
   pauta, lo anotado por el atleta (notas y sensación de la actividad). Si no
   consta cómo le sentó, preguntarlo en una línea antes de proponer el siguiente
   escalón.
7. **Marcas personales**: de cada actividad de carrera posterior a "Revisadas
   hasta" de la nota Atleta, sus mejores tramos de 1, 5, 10, 15, 21 y 42 km con el
   método del bloque "Marcas personales" de la plantilla: por metros, como
   Strava, con `rc.py marcas` y `rc.py tramo`. Si alguno entra en el top 3 de su distancia y no está ya en
   la tabla, se enseña en el cierre de la semana y se propone como
   cambio de la nota Atleta.
8. **Logros**: nueva marca, fin de fase, hito de volumen, buena racha o una
   carrera superada. Si los hay, se celebran al principio con tono cercano; si no,
   no se fuerza.

Si es la primera semana del plan, usar las notas del atleta y la fotografía de `/iniciar-plan`.

### Volumen objetivo de cada semana

Contrastar tres fuentes, no usarlas en cascada:

- **A** — la fila de esa semana en la estructura del Perfil del plan.
- **B** — la suma de las sesiones planificadas.
- **C** — la nota semanal, si menciona un objetivo.

Si coinciden, se usa ese valor. Si discrepan, falta alguna o hay duda, se enseña lo
encontrado y se pregunta el objetivo real. Si el Perfil del plan trabaja en horas o carga
en lugar de kilómetros, se usa esa unidad sin convertir. En semanas con carrera,
aplicar la regla de cómputo y la comprobación de coherencia de "Configuraciones
por distancia".

### Cruce real frente a planificado

Con `rc.py cruce`, que aplica
estas reglas y suma los kilómetros. Por **fecha exacta**:

- Sesión con actividad en su fecha → completada (señalar diferencias).
- Sesión sin actividad → posiblemente no realizada.
- Actividad sin sesión → no planificada.
- El volumen real es la suma de **todas** las actividades.

**Sesión movida de día** (única excepción, dentro de la misma semana): si hay una
sesión sin actividad y una actividad sin sesión con distancias prácticamente
iguales, y es el único emparejamiento posible, se cuenta como completada y movida
(fecha prevista → real). Si hay duda o varios candidatos, no se empareja y se
pregunta.

## Paso 2 — Contexto y clima

Identificar, con la estructura del Perfil del plan, el número de semana, el ciclo
(si hay varios), la fase, la semana de la fase y el tipo de las dos semanas;
volumen objetivo y real de la semana que termina con la causa de la diferencia;
carreras de la semana que entra; vacaciones, molestias y señales de fatiga. Si
la semana que entra cambia de fase o de ciclo, decirlo.

**Clima**: consultar la previsión de la semana que entra con la sección
"Previsión meteorológica" de la Configuración (con AccuWeather, su clave de
ubicación), a la hora habitual de salir de la nota Atleta; si no consta, con la
ubicación habitual, y
si tampoco, preguntarla. Solo se usa si importa: ante lluvia intensa,
tormenta o peligro en una sesión clave, proponer cambio de día, cinta o ajuste;
ante calor, recomendar franja fresca y avisar de que la FC subirá al mismo ritmo.
Si no se puede consultar, se dice y se sigue sin ajuste.

## Paso 3 — Evaluar y ajustar la semana que entra

Partir de lo ya planificado: si sigue siendo adecuado, se mantiene. Si no, se
indica qué cambia y por qué.

**Sesiones de carrera**

- Estructura semanal del Perfil del plan: días, tirada larga, días y número de sesiones de calidad.
  Se cambia solo por instrucción del atleta, seguridad, clima o volumen de esa
  semana, explicándolo.
- Tipo de sesión según distancia, nivel y fase (catálogo de carrera), rotando la
  calidad dentro de la fase y excluyendo lo que las preferencias de la nota Atleta pidan evitar. Si hay
  opciones de peso similar y nada decide, se puede preguntar.
- Ritmo como guía principal y FC como validación. Si en los datos recientes no
  cuadran, señalar la causa probable (fatiga, calor, terreno, deriva cardíaca).
- Sin dos días duros seguidos ni kilómetros de relleno con fatiga.
- **Reparto y días**: aplicar la sección 6 de "Configuraciones por distancia" para
  reducir o añadir un día de carrera. El día adicional sigue lo acordado en el
  Perfil del plan; si no hay acuerdo, se propone el que menos interfiera.

**Semanas con carrera**

- Remodelar solo esa semana para cuadrar el volumen (sección 5 de
  "Configuraciones por distancia"). Si la carrera aporta menos que la sesión que
  ocupa su lugar, mover la tirada larga, añadir rodaje alrededor del dorsal o
  repartir lo que falta; si aporta más, descontarlo de los días previos.
- **Carrera B**: alivio en la semana previa, proporcional a la ambición del
  objetivo; comprobar que el resto tras la carrera es un mini-taper coherente;
  puede sustituir la calidad o la tirada larga. La semana posterior a una B corrida
  a fondo es de recuperación real.
- **Carrera C**: entrenamiento con dorsal, con el trabajo y la exigencia que
  tocarían ese día por fase y el ritmo objetivo concreto en su descripción. Sin
  taper. Si se corre a esfuerzo alto, es la calidad de la semana. Avisar con
  franqueza si se acumulan varias C seguidas o si una cae en semana de descarga.

**Ritmos de los pasos**: siempre relativos al umbral (zona de ritmo o
porcentaje), según la regla "Objetivo de ritmo de cada paso" de
`running-actualizar-sesion`. Solo los ritmos fijados por decisión van en horquilla
explícita.

**Cambio de umbral** (solo si el Paso 1 lo detectó)

- Los pasos por zona o porcentaje de todas las sesiones futuras ya se han ajustado
  solos: no se reescriben.
- Se revisan las sesiones de la semana que entra que aún tengan horquillas
  explícitas de ritmos automáticos (sesiones antiguas) y se proponen pasar a zona
  o porcentaje. Las que se alcancen más adelante se migran al prepararlas.
- Se actualiza en su texto la equivalencia en minutos por kilómetro de las
  sesiones de la semana que entra.
- Los ritmos automáticos de "Ritmos del plan" se recalculan en proporción, a segundos
  completos. Los fijados por decisión no se tocan: si conviene revisarlos, se dice
  con el motivo y decide el atleta.
- En el tapering y las dos semanas previas a la carrera A, el umbral no se cambia
  en Intervals.icu. Si el atleta lo hubiera cambiado, se aplica la regla de
  congelación de `running-actualizar-sesion`.
- Los pasos van por distancia, así que el cuadre semanal no cambia; sí la duración
  estimada de cada sesión.

**Fuerza**

- Rutina del Perfil del plan, carga y pliometría según fase y distancia (secciones 7 y 8
  del catálogo), y nivel de ejecución según la situación real de la semana
  (sección 6), decidido antes de redactar.
- Si una sesión ya existe en el formato correcto y sigue valiendo, se deja; si
  lleva la rutina escrita o un paso con objetivo de FC, se propone corregirla.

**Avituallamiento**

- Pauta en las sesiones y carreras de la semana que la requieran (apartado "Qué
  sesiones llevan pauta" de la referencia de nutrición), calculada con los productos y la tolerancia de la nota Atleta
  y redactada según `running-actualizar-sesion`. Las tomas se reparten con
  `rc.py pauta`.
- **Progresión del intestino**: el escalón sube solo si el atleta confirmó la
  semana anterior sin molestias; con molestias, se baja al escalón anterior. Si
  la tolerancia queda por detrás de lo necesario para la carrera A, se dice.
- **Clima**: con calor previsto, líquido hacia el extremo alto y sodio según la
  referencia; con frío, beber por horario.
- Tras una carrera B o C larga, la pauta de recuperación en su descripción o en
  la nota del día siguiente, si la nota Atleta indica cómo se recupera.

**Notas del atleta**: si aparece un cambio permanente (molestia nueva, día,
duración, material, rutina, preferencias, nombre de una carrera, producto de
nutrición nuevo o tolerancia probada que sube), o cambia el objetivo de la semana
que entra, proponer editar la nota que lo contiene. Esta skill nunca crea, mueve
ni reestructura notas del atleta.

## Paso 4 — Señales de riesgo

Carga aguda desproporcionada respecto a la crónica, fatiga sostenida, FC en reposo
elevada, malas sensaciones o molestias repetidas, dolor que altera la técnica o
crece al correr, bajada brusca de rendimiento, exceso de intensidad en rodajes
fáciles, incumplimiento por cansancio o necesidad de compensar kilómetros.

Ajuste mínimo necesario, en este orden: mantener si es seguro → reducir intensidad
→ reducir volumen → calidad por rodaje fácil → carrera por descanso → recomendar
valoración profesional. Explicar siempre la señal y el ajuste.

## Paso 5 — Propuesta

1. Si hoy no es domingo, la línea con las fechas usadas.
2. **Semana que termina**, para que el atleta detecte cualquier error de lectura:

| Día | Planificado | Real | Estado |
|---|---|---|---|

   Estados: Completada / No realizada / No planificada / Movida (fecha real).
   Debajo, volumen real frente a objetivo y su causa, y cómo llega el atleta.

3. **Semana que entra**, una fila por día:

| Día | Tipo de sesión | Detalle | Km | Objetivo |
|---|---|---|---:|---|

   Los descansos, con el título de su nota. La fuerza en nivel reducido, con el
   motivo en pocas palabras.

4. Debajo: total estimado frente a objetivo y diferencia, semana del plan, fase
   y tipo de semana (y ciclo, si hay varios), sesiones clave,
   pauta de avituallamiento de la semana (escalón y si sube, se mantiene o baja),
   riesgos y ajustes, cambios respecto a lo planificado con su motivo, cambio de
   umbral si lo hubo (anterior, nuevo, sesiones afectadas, ritmos pendientes de
   decisión y aviso de resincronizar el reloj) y la lógica de la semana.
5. El texto completo de la nota que entra, el bloque de cumplimiento, la
   descripción de las carreras y las notas de descanso que se crean, cambian o
   eliminan.

Pregunta final: "¿Quieres que registre esta semana en Intervals.icu?"

## Paso 6 — Registro

Solo con aprobación clara, con todas las reglas de `running-actualizar-sesion`.
Antes de enviar, `rc.py cuadre` de la semana que entra contra su objetivo y
`rc.py validar` con cada texto; nada con errores se escribe:

- Sesiones nuevas o modificadas, con sus descripciones al día.
- Descripción de las carreras de la semana. Si una ya tiene la estrategia
  completa (preparada con `/carrera` o por el atleta), no se reescribe: solo se
  actualiza su cómputo semanal o su avituallamiento si cambió el escalón, como
  fija `running-actualizar-sesion`.
- Notas de descanso creadas, movidas o eliminadas.
- **Nota de la semana que entra**: bloques 1–8, sustituyendo cualquier previsión
  anterior de esa semana, con las dos primeras líneas en el formato de plan y
  fase (semana del plan, ciclo si hay varios, fase, semana de la fase y tipo)
  tomadas de la fila del Perfil del plan.
- **Nota de la semana que termina**: se **añade** el bloque `✅ Cumplimiento:` sin
  tocar los bloques 1–8. Si la nota no existe, decirlo y preguntar si se crea una
  mínima con los datos disponibles.
- **Notas del atleta**, si se aprobó un cambio: marcas personales nuevas en la
  nota Atleta (reordenar la tabla y actualizar "Revisadas hasta", también si no
  hubo ninguna); cambio de umbral según la plantilla (historial en la nota
  Atleta y ritmos automáticos en el Perfil del plan, subiendo la versión de cada
  una; la vigencia es la del cambio real, y si no está clara se pregunta);
  objetivo de una semana (su fila del Perfil del plan, en la misma operación que
  su nota semanal).
- **Tablero de marcas**, solo si se registró una nueva mejor marca (puesto 1) de
  42K, 21K, 15K, 10K o 5K: tras escribir la nota Atleta, se actualiza
  el Tablero de marcas con `running-actualizar-tablero` (apartado "Actualizar"), si
  la sección "Dashboard" de la Configuración tiene la línea "Tablero de marcas". No pide
  permiso: no escribe en Intervals.icu.
- **Nota de rutinas**, si cambian fase y pliometría o algo de la rutina.
- Verificación completa.
- Si la Configuración dice que el atleta introduce a mano el objetivo semanal en
  Intervals.icu, recordarle la cifra de la semana que entra (y la de cualquier
  semana cuyo objetivo haya cambiado).

Después, actualizar el estado interno: semana generada, cambios aprobados,
cumplimiento registrado y previsión consultada.

---
