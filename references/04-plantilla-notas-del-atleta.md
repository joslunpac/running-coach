# Plantilla de las notas del atleta

Todo lo que las skills no pueden asumir de un corredor vive en tres notas del
calendario de Intervals.icu, cada una con lo suyo:

| Nota | Qué guarda | Cuándo cambia |
|---|---|---|
| `[RC] Perfil del plan` | El plan: objetivo y carreras, estructura del plan, semana tipo, trabajo complementario y lo que solo vale para ese plan | Una por plan; se queda para siempre en el inicio de su plan |
| `[RC] Atleta` | La persona: salud, umbral y su historial, marcas, zapatillas, nutrición, disponibilidad y preferencias | Una sola; acompaña al plan vigente |
| `[RC] Configuración` | Cómo se usa Running Coach: zonas, carga de fuerza, unidades, notas, previsión, dashboard y tablero | Una sola; acompaña al plan vigente |

Cada dato está en **una sola nota**. Las skills leen solo las secciones que
necesitan, estén en la nota que estén (`rc.py nota --seccion`). Este documento
es la **única referencia** sobre dónde viven, cómo se localizan, qué contienen y
cómo se mantienen.

Qué es un plan, un ciclo, una fase y un tipo de semana, y dónde empieza y
termina cada plan, está en la sección 2 de "Configuraciones por distancia".

Intervals.icu solo guarda datos del atleta. El historial de cambios del marco
(skills, scripts y documentos) vive en su repositorio, nunca en el calendario.

---

## Dónde viven y cómo se localizan

- **Notas del calendario** de Intervals.icu (categoría `NOTE`), no memoria de la
  conversación. Texto solo en `description_raw`, con `tags: []`.
- **Fecha**: el lunes de inicio del plan. El Perfil del plan y su nota
  `[RC] Rutinas de referencia` (formato en `running-actualizar-sesion`) se
  quedan siempre en el inicio de **su** plan. `[RC] Atleta` y
  `[RC] Configuración` están siempre en el inicio del **último** plan: al crear
  uno nuevo se mueven a su lunes.

**Para leerlas**:

1. `get_events` categoría `NOTE` desde 18 meses atrás hasta 6 meses adelante.
   Si la salida es grande y la herramienta la guarda en un archivo, extraer solo
   lo necesario con `rc.py nota` (`--seccion` busca la sección en las tres notas;
   `--secciones` las lista).
2. **Perfil del plan vigente**: el de fecha más reciente. Comprobar con su
   "Estructura del plan" qué fechas cubre. Si hoy queda después de su fin, el
   atleta está **fuera de plan**: no hay fase ni objetivo semanal hasta crear el
   plan nuevo con `/iniciar-plan`; Atleta y Configuración siguen valiendo.
3. **Para una fecha antigua** (`/analizar`): el Perfil del plan cuyo inicio y fin
   cubren esa fecha (`rc.py nota --fecha`). El umbral de entonces, en el
   historial de umbrales de la nota Atleta.

Quién las usa: `/iniciar-plan` las crea; `/siguiente-semana` y
`/actualizar-sesion` las leen siempre y no funcionan sin ellas; `/carrera` las lee
y propone cambios menores de una carrera (objetivo, tabla de carreras, marcas,
tolerancia, avituallamiento de la carrera A); `/analizar` las usa como contexto y
puede continuar sin ellas; `/actualizar-dashboard` y `/actualizar-tablero` las
leen sin escribir nunca en ellas.

---

## Plantilla del Perfil del plan

```
# [RC] Perfil del plan

**Versión**: 1
**Actualizado**: AAAA-MM-DD
**Plan**: [nombre del plan]
**Nombre corto**: [nombre corto del plan, para el título de las notas semanales]
**Inicio**: AAAA-MM-DD
**Fin**: AAAA-MM-DD

Lo que no depende del plan está en las notas [RC] Atleta y [RC] Configuración.

## Objetivo

- **Distancia**: 5K | 10K | 21K | 42K | Otro
- **Objetivo**: terminar | bajar de [tiempo] | bloque de base | vuelta a la actividad | mantenimiento
- **Nivel**: Principiante | Intermedio | Avanzado
- **Carrera A**: [nombre] — AAAA-MM-DD — [distancia] — objetivo: [tiempo, ritmo o terminar]

**Carreras B**

| Carrera | Fecha | Distancia | Objetivo |
|---|---|---|---|

**Carreras C**

| Carrera | Fecha | Distancia | Cómo se corre |
|---|---|---|---|

## Estructura del plan

- **Plan**: [nombre] — AAAA-MM-DD a AAAA-MM-DD — [n] semanas — [total] kilómetros
- **Resultado de la auditoría**: aceptado | modificado | sustituido

**Ciclos** (solo si hay más de uno)

| Ciclo | Carrera objetivo | Desde | Hasta |
|---|---|---|---|

**Fases**

| Fase | Ciclo | Desde | Hasta | Semanas | Kilómetros | Qué persigue |
|---|---|---|---|---|---|---|
| Base | — | AAAA-MM-DD | AAAA-MM-DD | [n] | [km] | [una frase] |

**Semanas**

| Semana | Lunes | Fase | Semana de la fase | Tipo | Kilómetros | Carreras |
|---|---|---|---|---|---|---|
| 1 | AAAA-MM-DD | Base | 1 de [n] | Progresión | [km] | — |

- **Notas de la estructura**: [decisiones que expliquen la tabla, p. ej. una semana remodelada por una carrera] | ninguna

## Ritmos del plan

| Tipo de sesión | Ritmo con el umbral vigente | Paso en Intervals.icu | Derivación |
|---|---|---|---|
| Regenerativo | [m:ss]–[m:ss] /km | Z1 Pace o [nn-nn]% Pace | Automática |
| Rodaje fácil | [m:ss]–[m:ss] /km | Z2 Pace o [nn-nn]% Pace | Automática |
| Rodaje medio | [m:ss]–[m:ss] /km | [nn-nn]% Pace | Automática |
| Umbral / tempo | [m:ss]–[m:ss] /km | [nn-nn]% Pace | Automática |
| Ritmo 10K | [m:ss]–[m:ss] /km | [nn-nn]% Pace | Automática |
| Ritmo media maratón | [m:ss]–[m:ss] /km | [nn-nn]% Pace | Automática |
| Ritmo maratón | [m:ss] /km | [m:ss]/km-[m:ss]/km Pace | Fijado por decisión |
| Aceleraciones | < [m:ss] /km | Z5 Pace o [nn]%+ Pace | Automática |

- **Ritmos fijados por decisión**: [cuáles y de qué dato salen, y cuándo se revisan]
- **Congelación**: el umbral no se modifica en Intervals.icu durante el tapering ni en las dos semanas previas a la carrera A

## Estructura semanal

| Día | Sesión |
|---|---|
| Lunes | ... |
| Martes | ... |
| Miércoles | ... |
| Jueves | ... |
| Viernes | ... |
| Sábado | ... |
| Domingo | ... |

- **Días de carrera**: [n] por semana
- **Tirada larga**: [día]
- **Sesiones de calidad**: [n] por semana — [día o días]
- **Día adicional de carrera**: [día y fase desde la que se activa] | decidir semana a semana | no previsto

## Trabajo complementario

- **Tren inferior A**: [día] — [duración]
- **Tren inferior B**: [día] — [duración]
- **Tren superior**: [día] — [duración] | opcional, sin día fijo — [duración] | no se hace
- **Bloque de brazos**: sí | no
- **Nivel de pliometría actual**: 1 | 2 | 3 | 4
- **Separación entre A y B**: [n] días (mínimo 72 h; si no se cumple, se anota como limitación asumida)
- **Formato de las sesiones**: activación | series de aproximación — superseries | cada ejercicio con su descanso
- **Rango de los básicos**: el del catálogo por fase | [rango propio, p. ej. 4x6 en Base y 4x5 en Desarrollo]

**Rutina elegida** (un ejercicio por hueco del catálogo)

| Sesión | Hueco | Ejercicio | Motivo, si no es el evidente |
|---|---|---|---|
| Tren inferior A | IB · Bisagra | ... | ... |
| ... | ... | ... | ... |

- **Ejercicios extra**: [por sesión: alternativas (por cuál) y añadidos; detalle en la nota de rutinas] | ninguno
- **Adaptaciones por salud**: [hueco afectado, cambio y motivo] | ninguna

## Zapatillas del plan

- **Excepciones declaradas**: [carrera o sesión y par elegido, con motivo] | ninguna
- **Pendiente de estrenar**: [par y sesión de estreno] | omitir si no aplica

## Nutrición del plan

- **Objetivo de tolerancia**: [n] gramos por hora para [carrera] | el de la referencia
- **Avituallamiento de la carrera A**: [productos de la organización y cada cuántos kilómetros] | no consultado
```

---

## Plantilla de la nota Atleta

```
# [RC] Atleta

**Versión**: 1
**Actualizado**: AAAA-MM-DD

## Salud

- **Antecedentes**: [antecedente — fecha o periodo — estado] | ninguno declarado
- **Estado actual**: ...
- **Precauciones**: ...

## Ritmos de referencia

- **Umbral vigente**: [m:ss] /km
- **FC de umbral**: [n] ppm
- **Vigente desde**: AAAA-MM-DD
- **Origen**: inicio del plan | detectado por el reloj | test o carrera | ajuste manual
- **Umbral mínimo de recálculo**: 3 s/km

**Historial de umbrales** (solo crece)

| Vigente desde | Vigente hasta | Ritmo umbral | FC umbral | Origen |
|---|---|---|---|---|
| AAAA-MM-DD | vigente | [m:ss] /km | [n] ppm | Inicio del plan |

## Marcas personales

Los 3 mejores tiempos de cada distancia, de cualquier actividad de carrera.

| Distancia | Puesto | Tiempo | Ritmo | Fecha | Actividad |
|---|---|---|---|---|---|
| 1K | 1 | [m:ss] | [m:ss] /km | AAAA-MM-DD | [nombre en Intervals.icu] |
| 1K | 2 | ... | ... | ... | ... |
| 1K | 3 | ... | ... | ... | ... |
| 5K | 1 | ... | ... | ... | ... |
| 10K | 1 | ... | ... | ... | ... |
| 15K | 1 | ... | ... | ... | ... |
| 21K | 1 | ... | ... | ... | ... |
| 42K | 1 | ... | ... | ... | ... |

- **Revisadas hasta**: AAAA-MM-DD

## Zapatillas

- **Rotación**: un solo par — sin rotación | ver tabla

| Par | Uso asignado | Umbral de desgaste |
|---|---|---|
| [nombre exacto en Intervals.icu] | rodaje y volumen / calidad / competición / carrera objetivo | [km, o el de referencia] |

## Nutrición e hidratación

**Productos**

| Producto | Tipo | Carbohidratos por unidad | Sodio por unidad | Cafeína por unidad | Uso |
|---|---|---|---|---|---|
| [nombre] | gel / isotónica / sales / recuperador / otro | [n] gramos | [n] miligramos | [n] miligramos o ninguna | [sesiones o carreras] |

- **Tolerancia probada**: [n] gramos por hora — en [duración y tipo de sesión] — AAAA-MM-DD | sin probar
- **Tasa de sudor**: [n] litros por hora — [prueba: peso perdido, distancia o duración, bebido, condiciones] — AAAA-MM-DD | no medida
- **Sudor salado**: sí | no | no lo sabe
- **Cafeína**: la usa en [sesiones o carreras] | no la usa | no probada
- **Recuperación**: [producto o comida] tras [tipo de sesión] | comida habitual
- **Restricciones alimentarias**: [dieta, intolerancias o alergias que afecten a los productos] | ninguna
- **Preferencias**: [p. ej. prefiere isotónica a geles] | ninguna

## Disponibilidad y entorno

- **Ubicación habitual**: [ciudad o zona]
- **Hora habitual de salir**: entre semana [franja] · fines de semana [franja] | variable
- **Terreno habitual**: [asfalto, trail, cinta]
- **Desnivel habitual por tipo de sesión**: [p. ej. calidad en llano; rodajes con 50–100 m] | no declarado
- **Periodos no disponibles**: [fechas y cómo afectan] | ninguno declarado
- **Material disponible**: [lista]

## Preferencias

- **Tipos de sesión a evitar**: [p. ej. cuestas, fartlek] | ninguno
- **Ejercicios a evitar**: [p. ej. short foot] | ninguno
- **Otras**: ...
```

---

## Plantilla de la nota Configuración

```
# [RC] Configuración

**Versión**: 1
**Actualizado**: AAAA-MM-DD

## Entrenamiento

- **Zonas que mandan**: las de Intervals.icu | las del reloj
- **Carga de fuerza y movilidad**: la introduce el atleta a mano en Intervals.icu, con la "Referencia — Carga manual" | la calcula Intervals.icu
- **Objetivo semanal en Intervals.icu**: lo introduce el atleta a mano | no se usa
- **Notas de día sin sesión**: sí | no
- **Unidades**: km | millas

## Previsión meteorológica

- **Lugar**: [lugar] — clave de AccuWeather [número] | sin clave, se busca por la ubicación habitual

## Dashboard

- **Dashboard**: sí | no
- **Artefacto**: [identificador del artefacto]
- **Tablero de marcas**: [identificador del artefacto]
- **Tareas programadas**: [nombres exactos y hora de las tareas de actualización]
```

La sección "Dashboard" es opcional: con "no" o sin ella, no hay dashboard. Las
líneas de artefacto y tareas solo existen cuando el dashboard ya está creado; la
de "Tablero de marcas", cuando existe ese tablero (va aquí aunque no haya
dashboard).

Ninguna nota lleva registro de cambios: su estado actual ya está en sus
secciones (salud con sus fechas, historial de umbrales, marcas, carreras) y lo
que pasó cada semana, en las notas semanales.

---

## El bloque "Estructura del plan"

Es la referencia única del plan: no existe otro plan en Intervals.icu del que
leerlo.

- **Tabla de semanas**: una fila por semana, de lunes a domingo, numeradas desde
  el inicio del plan. Su columna "Kilómetros" es el **objetivo semanal oficial**
  (con la regla de cómputo de carreras de "Configuraciones por distancia").
- **Coherencia con las notas**: cada nota semanal repite la fase, el tipo y el
  objetivo de su fila. Si alguna vez difieren, se enseñan los dos valores y se
  pregunta; nunca se elige en silencio.
- **Cambiar un objetivo semanal** (remodelación por una carrera, ajuste
  aprobado): se edita la fila y la nota semanal en la misma operación. Es un
  cambio menor.
- **Objetivo semanal en Intervals.icu**: el MCP no puede escribirlo. Si la
  Configuración dice que el atleta lo introduce a mano, al registrar o cambiar
  una semana se le recuerda la cifra.
- **Ciclos**: la tabla solo existe si hay más de uno. Con varios, las tablas de
  fases y semanas indican el ciclo de cada fila.
- **Columna "Qué persigue"** de las fases: una o dos frases según la función de
  la fase en "Configuraciones por distancia", adaptadas a ese plan.

---

## Los bloques "Ritmos de referencia" y "Ritmos del plan"

El umbral es del atleta ("Ritmos de referencia", en la nota Atleta); la
traducción a ritmos de cada tipo de sesión, del plan ("Ritmos del plan").

Los pasos de las sesiones se escriben **relativos al umbral**, para que se
adapten solos cuando el atleta lo cambie en Intervals.icu:

- **Zona de ritmo** (`Z2 Pace`): cuando la intención coincide con una zona entera
  y su anchura sirve. Por defecto en regenerativos, rodajes y tiradas fáciles.
- **Porcentaje del umbral** (`97-99% Pace`): precisión de horquilla y ajuste
  automático. Obligatorio en la calidad y en rodajes cuya zona sea demasiado ancha.
- **Horquilla explícita** (`5:00/km-5:05/km Pace`): queda congelada el día que se
  escribe. Solo para ritmos fijados por decisión y para la congelación previa a la
  carrera A.

Regla completa, cálculo del porcentaje y anchuras en la skill
`running-actualizar-sesion`. La columna "Ritmo" de "Ritmos del plan" es la
traducción a minutos por kilómetro con el umbral vigente; la columna "Paso" es lo
que se escribe en el calendario.

- **Umbral vigente** es un reflejo, no la verdad. La verdad está en el MCP
  (`get_athlete_profile`); si difieren, gana el MCP y se actúa.
- **Historial de umbrales** es la memoria del atleta: permite que `/analizar`
  juzgue una sesión antigua, de este plan o de otro, con el umbral que había
  entonces. Cada cambio añade una fila y cierra la anterior con su "Vigente
  hasta" (el día previo al cambio). Nunca se edita ni se borra una fila cerrada;
  si hubo un error, se añade otra fila con una nota. Sin huecos ni solapes: si la
  fecha real no está clara, se pregunta.
- **Ritmos del plan**: *Automática*: su paso es una zona o un porcentaje, así que
  en el calendario se ajusta solo; en la nota se recalcula la columna "Ritmo" en
  la misma proporción que el umbral. *Fijado por decisión*: sale de un dato
  concreto (simulacro, carrera de referencia, experiencia) y solo cambia si el
  atleta lo aprueba; el caso típico es el ritmo maratón.
- **Zonas que mandan** (Configuración): se decide en la entrevista inicial. Con
  "Intervals.icu", el análisis y la planificación usan las zonas de Intervals.icu
  aunque el reloj muestre otras; con "el reloj", se avisa al atleta de que debe
  mantener ambas iguales. Las zonas no se copian: duplicarían una fuente de
  verdad y mentirían en cuanto cambiase el umbral.

Conviene que el atleta cambie el umbral en Intervals.icu **con fecha de
vigencia**, para no recalcular hacia atrás el histórico de carga. Si una sesión ya
se sincronizó al reloj, cambiar el umbral no la reescribe allí: hay que volver a
sincronizar.

---

## El bloque "Marcas personales"

Los 3 mejores tiempos en 1K, 5K, 10K, 15K, 21K y 42K, una marca por actividad
(una misma actividad no ocupa dos puestos de la misma distancia). Las usa
el dashboard para su medallero y las skills como referencia de nivel.

**Cómo se calculan** (solo actividades de carrera a pie). Como Strava: el
tramo continuo más rápido de esa distancia exacta, empiece donde empiece, medido
por metros y no por kilómetros completos.

1. **Oro de 1K, 5K, 10K, 21K y 42K**: `get_best_efforts` con periodo `all`, cuando
   da esa distancia (ya mide por metros).
2. **El resto (plata, bronce y el 15K)**, en tres pasos:
   - `rc.py marcas` estima cada distancia con ventanas de kilómetros completos y
     lista en `a_afinar` las candidatas que pueden entrar en el top 3 (hasta un
     2 % peores que el tercer puesto), cada una con sus rangos de barrido.
   - Cada candidata se mide con `get_interval_intensity_stats` (`range_basis`
     `distance`, `metric` `pace`, esos rangos) y `rc.py tramo`. Si `tramo`
     devuelve `afinar`, se repite la llamada con esos rangos y se vuelve a pasar
     por `tramo`: el resultado queda al segundo.
   - `rc.py marcas` con `--afinadas` da el top 3 definitivo. Solo se registran
     tiempos medidos por metros.
3. **Candidatas**: las carreras (eventos RACE con actividad) y las 10
   actividades con mejor ritmo medio cuya distancia alcanza la de la marca.
4. **Actividad**: el nombre de la carrera (evento RACE A, B o C de ese día, con
   `--carreras`) si la hay; si no, el nombre de la actividad en Intervals.icu.

Una marca de la tabla calculada antes por kilómetros completos se vuelve a medir
por metros la próxima vez que se revisen las marcas, y se corrige su nombre si
fue una carrera.

**Cuándo se actualizan**:

- `/iniciar-plan` las calcula en la fotografía inicial si la nota Atleta no
  existe, o las revisa desde "Revisadas hasta" si ya existe.
- `/carrera`, en el informe de una carrera, propone registrar las marcas de esa
  actividad; aprobado, se reordena la tabla, pero **no** se mueve "Revisadas
  hasta".
- `/siguiente-semana` revisa las actividades de la semana que termina (y las de
  cualquier fecha posterior a "Revisadas hasta"). Si alguna entra en el top 3 de
  una distancia y no está ya en la tabla, lo propone como cambio menor con el
  resto del registro de la semana; aprobado, se reordena la tabla y se actualiza
  "Revisadas hasta".
- `/analizar` solo menciona una marca nueva que detecte; no la registra.

---

## El bloque "Zapatillas"

La nota Atleta guarda cada par en uso con su uso asignado y su umbral de
desgaste; los km totales se leen siempre de `get_gear`, nunca se copian. Los km
de un par en un periodo (un plan, una fase, una semana) se calculan filtrando las
actividades por esas fechas (`rc.py zapatillas --desde --hasta`). Un par
retirado sale de la tabla. Lo que solo vale para un plan (excepciones y estrenos)
va en "Zapatillas del plan".

---

## Los bloques de nutrición

Las cantidades (gramos por hora, líquidos, sodio, cafeína, recuperación) están en
la "Referencia — Nutrición e hidratación en carrera", no en las notas. La nota
Atleta guarda solo lo que es propio del atleta y con lo que la referencia se
convierte en una pauta concreta; el Perfil del plan, lo que solo vale para ese
plan ("Nutrición del plan"):

- **Productos** con su contenido por unidad, leído de la etiqueta. Sin el
  contenido no se puede calcular la pauta: se pregunta o se pide una foto de la
  etiqueta. Un producto nuevo se añade como cambio menor.
- **Tolerancia probada**: la mayor cantidad por hora tomada sin molestias, con la
  sesión en que se probó. Solo sube cuando el atleta confirma que la sesión fue
  bien; nunca por haberla planificado.
- **Tasa de sudor** y **sudor salado**: ajustan líquidos y sodio. Sin medir, se
  usan las horquillas generales. La prueba se registra con sus datos (peso
  perdido, distancia o duración, líquido bebido, condiciones y fecha) para poder
  recalcularla.
- Las intolerancias o problemas digestivos que sean un antecedente de salud van
  también en "Salud".

---

## Mantenimiento

### Cambio menor: se edita la nota que lo contiene

Lesión nueva o resuelta, cambio de día o duración, material, rutina, objetivo
revisado, preferencias, umbral, productos de nutrición, tolerancia probada, tasa
de sudor, marcas personales nuevas, configuración, dashboard, objetivo de una
semana o reestructuración del plan vigente (incluido un cambio de carrera A a
mitad de plan). Se edita **la nota que contiene la sección** con `edit_workout`,
subiendo su `Versión` y la fecha de `Actualizado`, siempre con aprobación
explícita. Nunca se crea una segunda nota. Un ajuste puntual de sesiones que no
cambia el objetivo de la semana no toca ninguna nota.

Un cambio de umbral supone: cerrar la fila vigente del historial, añadir la nueva
y actualizar el bloque de umbral (nota Atleta), y recalcular los ritmos
automáticos de "Ritmos del plan" (Perfil del plan vigente). Los fijados por
decisión solo cambian si el atleta lo aprueba.

### Plan nuevo: se crea el Perfil del plan y se mueven las comunes

Al iniciar un plan nuevo con `/iniciar-plan` (tras la carrera A del anterior, o
tras un parón largo), todo con aprobación explícita:

1. **El Perfil del plan anterior y su nota de rutinas no se tocan**: se quedan en
   el inicio de su plan, con su contenido, como memoria de aquel plan.
2. Se crean `[RC] Perfil del plan` y `[RC] Rutinas de referencia` en el lunes de
   inicio del plan nuevo, con versión 1. El borrador parte del Perfil del plan
   anterior: no se vuelve a preguntar lo que no cambia.
3. `[RC] Atleta` y `[RC] Configuración` se **mueven** a ese lunes con
   `edit_workout` (solo la fecha) y se revisan con el atleta por si algo cambió.
   Si no existen (primer plan), se crean allí.

### Borrador de un plan futuro

Un plan puede esbozarse antes de que empiece, por ejemplo durante el anterior:

- Nota `[RC] Borrador de plan — [nombre]`, en el lunes de inicio previsto, con
  las secciones que se conozcan (objetivo, carreras, estructura del plan).
- No es un Perfil del plan: ninguna skill planifica ni analiza con él.
- `/iniciar-plan` lo usa como punto de partida y, al registrar el plan, lo
  convierte en el Perfil del plan nuevo y elimina el borrador.

### Reglas fijas

- Un solo Perfil del plan por plan, y una sola nota Atleta y una sola
  Configuración en todo el calendario. Si aparece una de más, se avisa y se
  pregunta cuál conservar.
- Los Perfiles de planes terminados son de solo lectura y no se usan para
  planificar; solo `/analizar` los consulta para fechas de aquel plan.
- El Perfil del plan es la referencia del plan; las sesiones y notas del
  calendario se ajustan a él. Si una sesión o una nota lo contradice, se avisa y
  se propone corregirla. Sobre el umbral manda el MCP.
