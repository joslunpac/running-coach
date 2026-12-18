---
name: running-plan
description: "Usar con \"/iniciar-plan\" o para configurar Running Coach, empezar un plan nuevo (tras la carrera A, un parón o desde cero), convertir un borrador en plan, o reestructurar o volver a auditar el plan vigente: fotografía, entrevista, diseño y auditoría de la estructura, notas del atleta y propuesta completa. No para ajustar una semana (\"/siguiente-semana\")."
---

# Running — Iniciar plan

Arranca un plan: contexto → fotografía → entrevista → diseño de la estructura →
auditoría → notas del atleta → propuesta completa → registro tras aprobación. **No hace el
ajuste fino semana a semana**: la propuesta inicial es una vista global con los
datos del arranque; los ajustes por fatiga o cumplimiento son de
`/siguiente-semana`.

No existe ningún plan de Intervals.icu del que leer fases ni volúmenes: la
estructura del plan la diseña esta skill y vive en el Perfil del plan.

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos de salud, lenguaje,
prudencia clínica y fallos del MCP. Aquí solo va lo propio de esta skill.

| Referencia | Para qué |
|---|---|
| 03 Configuraciones por distancia | Nivel; estructura de un plan; volúmenes; progresión; cómputo de carreras; reparto semanal; diseño del volumen |
| 01 Catálogo de sesiones de carrera | Tipos de sesión por distancia, nivel y fase; zapatillas |
| 02 Catálogo de trabajo complementario | Patrones, sesiones de fuerza, rutina, modulación, salud |
| 04 Plantilla de las notas del atleta | Perfil del plan, Atleta y Configuración: formato, localización y mantenimiento |
| 06 Nutrición e hidratación | Pautas y entrenamiento del intestino |
| `running-actualizar-sesion` | Reglas de escritura |

## Principios

- **La estructura se diseña, no se supone**: inicio, fin, ciclos, fases y
  kilómetros de cada semana salen de los datos reales del atleta, de la
  entrevista y de "Configuraciones por distancia", y el atleta los aprueba.
- **Límites del plan**: los de la sección 2 de "Configuraciones por distancia"
  (empieza el lunes siguiente a la carrera A anterior o al volver de un parón
  largo, y termina con su propia carrera A; sin solapes).
- **Nomenclatura fija**: fases Recuperación, Base, Desarrollo y Pico, siempre en
  español; tipos de semana Progresión, Descarga, Recuperación, Taper y Carrera. La
  palabra "temporada" no se usa.
- **Un plan no necesita carrera A** para existir (bloque de base o de
  mantenimiento con fecha de fin acordada).
- **Solo lectura hasta el final**: nada se escribe antes del Paso 10 ni sin
  aprobación explícita.

---

## Paso 1 — Situación de partida

1. **Notas del atleta** existentes (Perfil del plan vigente, Atleta y
   Configuración), localizadas según la plantilla, y cualquier nota
   `[RC] Borrador de plan`.
2. **Carreras**: `get_events` de las categorías de carrera (A, B y C) desde hoy
   hasta 12–18 meses adelante, y la última carrera A ya corrida.
3. **Parones**: eventos de lesión o vacaciones y semanas recientes sin
   actividad (`get_training_history`).

Con eso, identificar el caso:

| Caso | Qué se hace |
|---|---|
| Primera configuración | Plan nuevo desde el lunes en que se arranca |
| Plan anterior terminado (su carrera A ya pasó) | Plan nuevo desde el lunes siguiente a esa carrera A, o desde la vuelta de un parón |
| Hay un borrador de plan | Se usa como punto de partida y se confirma |
| El plan vigente sigue en curso | Reestructurar o volver a auditar ese plan, no crear otro. Cambio menor del Perfil del plan vigente |

Proponer al atleta la fecha de inicio y la carrera A (o la ausencia de carrera
A) y esperar confirmación. Si hay varias candidatas a carrera A, no elegir por
él.

## Paso 2 — Carreras del plan

Listar las carreras del calendario entre el inicio y la carrera A con nombre,
fecha y distancia. Para cada una:

- Deducir la distancia solo si el nombre es inequívoco ("media maratón"); si
  no, preguntarla.
- Preguntar la prioridad (A, B o C) si el calendario no la trae.
- Preguntar el objetivo de las A y B, y cómo se correrá cada C.
- Si el atleta menciona una carrera que no está en el calendario, pedirle que la
  cree en Intervals.icu con su nombre oficial y su prioridad.

Decidir con el atleta qué carreras tienen **fase de Pico propia** y, por tanto,
crean ciclo (sección 2 de "Configuraciones por distancia"). Con una sola, no se
habla de ciclos.

## Paso 3 — Fotografía inicial

Vía MCP: carga y volumen de las últimas 4–8 semanas con su media, cumplimiento
reciente, ritmo y FC de umbral (con su fecha de vigencia si el MCP la da), zonas
de ritmo y FC con sus horquillas, FC máxima y en reposo, peso y estatura,
métricas de salud y fatiga disponibles, historial reciente relevante y mejores
marcas personales: los 3 mejores tiempos en 1K, 5K, 10K, 15K, 21K y 42K con su
fecha y su actividad (o el nombre de la carrera), con el método del bloque
"Marcas personales" de la plantilla, por metros (si la nota Atleta ya las tiene, se parte de ellas y
solo se revisan las actividades posteriores a su "Revisadas hasta"). Lo que
no esté, "no disponible".

## Paso 4 — Resumen de la fotografía

Síntesis breve: estado de carga y forma en lenguaje natural; volumen semanal
reciente con cifras; umbral y zonas completas con cifras; marcas relevantes;
datos no disponibles.

## Paso 5 — Entrevista

Corta, una pregunta o grupo corto por bloque, esperando respuesta. Antes, enseñar
lo ya conocido y preguntar si hay algo que corregir.

**Si ya hay datos** (notas Atleta y Configuración, Perfil del plan anterior o
borrador), cada bloque parte de ellos: se enseña el valor registrado y se
pregunta si se mantiene, en lugar de preguntarlo desde cero. Por ejemplo: "Sueles
salir entre semana de 18:00 a 22:00 y el fin de semana sobre las 8:00: ¿lo
mantenemos?". Lo que el atleta confirma no se vuelve a preguntar; lo que cambia
se actualiza en su nota. Solo se pregunta en abierto lo que no consta o lo que es
propio del plan nuevo (objetivo, carreras, estructura semanal, volumen).

1. **Objetivo**: preguntarlo siempre, aunque parezca evidente por la carrera A.
   Si difiere de lo leído, manda el del atleta. Con él se fija el nivel (sección 1
   de "Configuraciones por distancia"); si no encaja, preguntar qué exigencia
   busca.
2. **Periodos no disponibles**: fechas y cómo afectan.
3. **Salud**: lesiones previas, recurrentes, molestias actuales, limitaciones.
4. **Estructura semanal**: días de carrera, día de tirada larga, día (y número) de
   sesiones de calidad, sesiones de gimnasio con días y duración, material
   disponible, y si quiere el bloque de brazos. Asignar las tres sesiones de fuerza
   con las reglas de colocación del catálogo (o su tabla de reparto si son menos
   de tres) y contrastar los días de carrera con el rango de la distancia; si
   quedan fuera, anotarlo como limitación para la auditoría.
5. **Volumen**: el pico de volumen que el atleta ve asumible, o si prefiere que
   lo proponga Claude.
6. **Rutina de fuerza**: proponer un ejercicio por hueco de cada sesión (sección 4
   del catálogo), elegido según material, experiencia, antecedentes y duración
   pactada, en una tabla breve. Preguntar si quiere cambiar alguno o si hay
   ejercicios que no quiera hacer. El atleta puede traer su propia rutina: se
   encaja en los huecos y se señala cualquier patrón que quede sin cubrir.
7. **Zapatillas**: qué pares tiene (con su nombre en Intervals.icu), si alguno
   tiene un uso reservado y si estrenará alguno durante el plan. Con un solo par no
   hay rotación. Con varios sin uso asignado, Claude propone un reparto con el
   criterio del catálogo de carrera y el atleta confirma. Su reparto propio
   prevalece siempre.
8. **Nutrición e hidratación**: qué productos usa o piensa usar (geles,
   isotónica, sales, recuperador, otros) con su contenido por unidad de
   carbohidratos, sodio y cafeína; si no lo sabe, pedir una foto de la etiqueta.
   La mayor cantidad que ha tomado sin molestias y en qué sesión; si ha medido su
   tasa de sudor (con los datos de la prueba: peso perdido, distancia o
   duración, líquido bebido y condiciones) o nota sudor salado; si usa cafeína; cómo se recupera tras las
   sesiones exigentes; si sabe qué da la organización de la carrera A; y
   restricciones alimentarias que afecten a los productos. Sin productos
   declarados se sigue adelante: la pauta se da en gramos y se completa después.
9. **Entorno y preferencias**: ubicación habitual y el lugar exacto de la
   previsión meteorológica (con AccuWeather, su clave de ubicación, que Claude
   busca con el conector y confirma con el atleta), a qué hora suele salir a
   correr entre semana y el fin de semana, terreno y desnivel habitual, tipos de
   sesión o ejercicios que quiera evitar, si quiere notas en los días sin sesión, si introducirá a
   mano el objetivo semanal en Intervals.icu, si introducirá a mano la carga de
   las sesiones de fuerza y movilidad (referencia de carga manual) y si mandan
   las zonas de Intervals.icu o las de su reloj.
10. **Dashboard**: si quiere el Dashboard Running para una pantalla fija. Es la
   única pregunta sobre él: el contenido y el diseño son siempre los de la skill
   `running-actualizar-dashboard`, y las fotos de las zapatillas las puede dar
   cuando quiera.
11. **Cierre**: "¿Algo más que deba tener en cuenta?"

Resumir todo con el formato de la "Plantilla de las notas del atleta", separado
por nota, y pedir
confirmación. Se registra en el Paso 10.

## Paso 6 — Diseño de la estructura del plan

Con la sección 7 de "Configuraciones por distancia" y todo lo reunido, Claude
diseña:

- **Nombre del plan y nombre corto** (sección 2 de "Configuraciones por
  distancia"); el nombre corto encabeza el título de las notas semanales.
- **Inicio, fin y número de semanas**.
- **Ciclos**, si hay más de uno, con su carrera objetivo.
- **Fases** de cada ciclo con sus fechas y lo que persigue cada una.
- **Tabla de semanas**: número, lunes, fase y semana de la fase, tipo, kilómetros
  objetivo y carreras, con la regla de cómputo y la comprobación de coherencia
  de la sección 5.
- **Total de kilómetros** del plan y de cada fase.

Si el atleta trae su propia estructura (de otra herramienta, de un entrenador o
diseñada por él), se usa tal cual como propuesta y pasa igualmente por la
auditoría. Si trae un borrador, se parte de él.

Enseñarla como tabla y, si ayuda, como gráfico de volumen por semana coloreado
por fase.

## Paso 7 — Auditoría estratégica (obligatoria)

Nunca se salta, aunque la estructura la haya diseñado Claude. Se revisa con
todos los datos reunidos, como lo haría un entrenador externo:

- Objetivo, nivel real e historial frente a la exigencia del plan.
- Punto de partida frente al volumen reciente real.
- Estructura y duración de ciclos y fases.
- Progresión de volumen, semanas de descarga y picos sostenibles; frente al
  plan anterior, si lo hubo.
- **Calendario de carreras**: B o C acumuladas en semanas seguidas, una carrera
  corrida a fondo seguida del mayor salto de volumen, carreras largas en semanas de
  descarga, objetivos de tiempo en B situadas en fases que no las preparan.
- **Volumen frente a carreras**: semanas donde el resto tras restar la carrera no
  cuadra, con el objetivo corregido propuesto.
- **Días de carrera frente al volumen alto**: en las semanas de más volumen,
  reservar la tirada larga según su proporción, repartir el resto entre los días
  pactados y mirar el resultado. Si la tirada supera su proporción máxima o los
  rodajes quedan desproporcionados, listar esas semanas con su reparto.
- Riesgo de lesión y realismo del objetivo.
- **Nutrición**: si la carrera A es una 21K o 42K, que haya tiempo y sesiones
  largas suficientes para entrenar el intestino hasta la pauta de carrera
  (sección 3 de la referencia de nutrición), y al menos 2–3 sesiones a ritmo
  objetivo o simulacros donde ensayarla.

Sin carrera objetivo, se evalúa la coherencia interna del bloque.

**Salida en tres bloques**:

1. **Estructura propuesta**: lo que hay, sin opinión.
2. **Evaluación profesional**: qué funciona, qué es cuestionable y por qué. Si es
   sólida, decirlo sin forzar críticas.
3. **Ajustes recomendados**: solo si hay algo relevante que mejorar; cambio
   concreto y motivo. Si no, decir que no hace falta.

## Paso 8 — Decisión estratégica

Preguntar cuál elige: **aceptar** la estructura, **modificarla** él mismo (Claude
vuelve a mostrarla y a auditar los cambios) o **aceptar los ajustes
recomendados**.

Si la auditoría detectó que faltan días de carrera en las semanas altas, plantear
además una pregunta cerrada con los datos: qué semanas, qué reparto sale ahora, qué
día se añadiría (normalmente un rodaje suave) y desde qué fase. Respuestas
posibles: activarlo desde esa fase, mantener los días (limitación asumida, diciendo
sus consecuencias) o decidirlo semana a semana. Se registra en el Perfil del plan.

Ninguna opción se asume por defecto. La decisión pasa a ser la **estructura
oficial del plan**: no se vuelve a auditar salvo que el atleta lo pida o el plan
se reestructure.

## Paso 9 — Propuesta completa

Leer con `get_events` todo el periodo del plan: lo ya existente cuenta en su semana
y no se duplica.

La propuesta incluye, semana a semana y día a día:

- **Sesiones de carrera** según la estructura semanal del Perfil del plan, con pasos por
  distancia y ritmos relativos al umbral (zona o porcentaje; horquilla
  explícita solo para los fijados por decisión), según
  `running-actualizar-sesion`, del tipo que toque por distancia, nivel y fase
  (catálogo de carrera), rotando la calidad dentro de la fase y excluyendo lo que
  las preferencias de la nota Atleta pidan evitar. Si hay que elegir entre opciones de peso similar para
  una fase, preguntarlo una vez aquí.
- **Cuadre** de cada semana con su objetivo de la tabla, con la regla de cómputo
  de carreras y descontando lo ya existente. Reducir o añadir un día de carrera
  donde el reparto lo pida, según lo decidido en el Paso 8, y marcarlo en la
  tabla.
- **Carreras** en su fecha con su función; su descripción según el formato de
  `running-actualizar-sesion`. Basta desarrollar una de cada tipo y listar el
  resto; si de alguna no se sabe cómo se afronta, preguntarlo.
- **Sesiones de fuerza** en los días del Perfil del plan, con la rutina registrada, el nivel
  de ejecución que toque por la sección 6 del catálogo y solo las indicaciones
  previsibles (primera sesión de un formato, carreras cercanas, descargas,
  tapering, nivel de pliometría de cada fase).
- **Tabla de ritmos de referencia** derivada del umbral: automáticos y fijados por
  decisión (decir de qué dato saldrá el ritmo objetivo y cuándo se revisará), con
  el paso con que se escribe cada uno en Intervals.icu (zona, porcentaje u
  horquilla).
- **Avituallamiento** en las sesiones y carreras que lo requieran (apartado "Qué
  sesiones llevan pauta" de la referencia de nutrición), con la progresión de tolerancia hacia la pauta de
  la carrera A y el campo de carbohidratos por hora, según
  `running-actualizar-sesion`. Basta desarrollar la pauta de una sesión de cada
  escalón y una de cada carrera, y resumir la progresión en una tabla por
  semanas.
- **Notas de descanso** en los días sin sesión, si la Configuración las quiere; basta
  desarrollar dos o tres como muestra.
- **Notas semanales** (bloques 1–8) de todas las semanas, con su título y su
  cabecera en el formato de la nota semanal, sin clima ni cumplimiento.
- **Notas del atleta** (Perfil del plan nuevo, nota de rutinas, y Atleta y
  Configuración con sus cambios y su nueva fecha) y la acción sobre el borrador
  (Paso 10).

Preguntar: "¿Apruebas esta propuesta completa para crearla en Intervals.icu?"

## Paso 10 — Registro en Intervals.icu

Solo con aprobación clara. Todas las reglas de `running-actualizar-sesion`, en este
orden:

1. **Perfil del plan anterior** y su nota de rutinas: no se tocan.
2. Crear `[RC] Perfil del plan` en el lunes de inicio del plan, con la
   estructura del plan completa (sección "Plan nuevo" de la plantilla).
   Si se reestructura el plan vigente, se edita esa nota como cambio menor.
3. Crear o actualizar `[RC] Rutinas de referencia` en la misma fecha.
4. **`[RC] Atleta` y `[RC] Configuración`**: moverlas a ese lunes (solo la
   fecha) y aplicar los cambios aprobados; en la primera configuración, crearlas
   allí. La nota Atleta guarda el umbral (con una fila nueva en su historial si
   cambió) y las marcas personales.
5. Si se partió de un borrador, eliminarlo.
6. Crear sesiones de carrera, de fuerza, notas semanales y notas de descanso.
7. Escribir la descripción de cada carrera sobre el evento existente.
8. Verificar todo.

Enseñar un resumen de lo creado y de cualquier ajuste. Si la Configuración dice que el
atleta introduce a mano el objetivo semanal en Intervals.icu, darle la lista de
semanas con sus kilómetros para hacerlo. Fijar como estado interno de la
conversación la decisión estratégica y la fotografía de datos; las demás skills
leen siempre las notas del atleta, no este estado.

---

Si el atleta quiere dashboard y aún no existe, ofrecer crearlo al terminar con
`running-actualizar-dashboard` (apartado "Crear el dashboard"); si ya existe, no
se toca. Si la revisión de marcas cambia la mejor marca (puesto 1) de 42K, 21K,
15K, 10K o 5K, se actualiza el Tablero de marcas con `running-actualizar-tablero`
(apartado "Actualizar"), si la sección "Dashboard" de la Configuración tiene la
línea "Tablero de marcas". No pide
permiso: no escribe en Intervals.icu.
