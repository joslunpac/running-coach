---
name: running-carrera
description: "Usar con \"/carrera\" o para preparar, reajustar el mismo día o valorar después una carrera concreta: objetivo realista, estrategia, avituallamiento, víspera y calentamiento; informe con lecciones; o decidir categoría y forma de correr una carrera nueva. Escribe solo la descripción de la carrera y, con aprobación, las notas del atleta. No para encajarla en el volumen semanal."
---

# Running — Carrera

Todo lo que rodea a una carrera concreta: antes (objetivo, estrategia,
avituallamiento, víspera), el mismo día (reajuste) y después (informe y
lecciones). También ayuda a decidir qué hacer con una carrera nueva. El encaje de
la carrera en el volumen de su semana no es de esta skill: lo hacen
`/siguiente-semana` (semana que entra) y `/actualizar-sesion` (semana ya
registrada).

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos de salud, lenguaje,
prudencia clínica y fallos del MCP. Aquí solo va lo propio de esta skill.

Referencias, por secciones: 03 (estructura, cómputo y funciones de las carreras
A, B y C), 01 (zapatillas, sección 7), 06 (nutrición de carrera), 04 (notas del atleta) y
las reglas de escritura `escritura/carreras.md` y `escritura/nutricion.md`.

## Principios

- **Un objetivo es un rango con su motivo**, no una cifra suelta. Se dice de qué
  datos sale y cuánta confianza merece.
- **Se compite como se entrena**: ningún producto, ritmo ni calzado que no se haya
  probado; en las dos semanas previas a una A o B, nada nuevo.
- **La carrera A manda**: una B o una C se plantea para que no comprometa a la A.
- **La descripción se lee como decidida desde el principio**: al rehacerla no
  aparece nada que indique cambio o corrección.
- **El dashboard no se lanza desde aquí**: recoge la descripción y el resultado
  de la carrera en su siguiente actualización programada.

---

## Paso 0 — Identificar la carrera y el modo

1. **Carrera**: por nombre o fecha con `get_events` (categoría de carrera). Si hay
   varias candidatas, preguntar. Si no está en el calendario, el modo es
   "Carrera nueva".
2. **Modo**, según lo que pida el atleta y la fecha:

| Modo | Cuándo | Qué produce |
|---|---|---|
| Preparación | Antes de la carrera; lo ideal, 2–5 días antes, con previsión fiable. Se puede repetir en la víspera | Objetivo, estrategia, avituallamiento, víspera, desayuno, calentamiento y descripción completa del evento |
| Reajuste | El mismo día o la víspera, si cambian el tiempo, las sensaciones o la logística | Objetivo y pauta ajustados y descripción reescrita |
| Informe | Después, con la actividad ya en Intervals.icu | Resultado frente a plan, lecciones, marcas y recuperación |
| Carrera nueva | El atleta se apunta o duda si correr una | Categoría, objetivo o forma de correrla, encaje recomendado |

Si el atleta no lo dice y la fecha no lo aclara, preguntar en una línea.

## Paso 1 — Leer

Lo común a todos los modos:

1. **Notas del atleta** (según la plantilla). Del Perfil del plan vigente:
   carrera A, tablas de carreras B y C, fila de la semana de la carrera (fase,
   tipo, kilómetros), ritmos del plan, zapatillas y nutrición del plan. De la
   nota Atleta: umbral, marcas personales, zapatillas, nutrición, salud y
   preferencias. De la Configuración: previsión meteorológica. Sin ellas, se
   dice y se sigue solo con lo que dé el MCP, sin escribir en ellas.
2. **Evento de la carrera**: nombre, fecha, hora si consta, distancia, categoría y
   descripción actual.
3. **Umbral vigente** (`get_athlete_profile`) y zonas que mandan.
4. **Web oficial de la carrera** (búsqueda web), si hace falta y no consta ya:
   hora de salida, perfil del recorrido y desnivel, puestos de avituallamiento
   (kilómetros y qué dan), recogida de dorsal y cierre de control. Lo que no se
   encuentre, se pregunta o queda "sin confirmar".

Lo propio de cada modo está en su paso.

---

## Paso 2A — Preparación

### Estado y objetivo

Leer de las últimas 6–8 semanas: volumen y regularidad
(`get_training_history`), forma y fatiga (`get_fitness`), sesiones de calidad y a
ritmo objetivo con su pulso, tirada larga más larga, carreras recientes y mejores
esfuerzos (`get_best_efforts`).

Estimar el tiempo **contrastando al menos dos fuentes**:

- **Carreras y marcas recientes** (últimos 3–6 meses), extrapoladas con la
  fórmula de Riegel: tiempo2 = tiempo1 × (distancia2 / distancia1) ^ 1,06. Es más
  fiable cuanto más cerca está la distancia de referencia; en maratón suele
  quedarse corta si el volumen ha sido bajo. Se calcula con `rc.py riegel`.
- **Umbral vigente**: en corredores entrenados se acerca al ritmo que se sostiene
  unos 50–60 minutos; sirve de techo para 10K y de referencia para la media.
- **Sesiones específicas**: series o tramos a ritmo objetivo con su pulso y su
  sensación.
- **Preparación de la distancia** (21K y 42K): tirada larga más larga, volumen
  medio y tolerancia del avituallamiento.

Dar un **rango** (conservador, objetivo y ambicioso) con su ritmo, corregido por
el recorrido (desnivel, curvas, tramos de viento) y por la previsión (calor,
humedad, viento). Si las fuentes discrepan, decirlo y explicar por qué se elige
cada extremo. Con calor, el objetivo pasa a ser de esfuerzo y pulso, no de ritmo.

Si el Perfil del plan ya tiene un objetivo para esa carrera y los datos lo contradicen,
decirlo con franqueza y proponer el cambio con su motivo.

### Estrategia según la categoría

- **A y B a fondo**: salida contenida los primeros kilómetros, ritmo regular o
  segunda mitad algo más rápida, el desnivel se corre por esfuerzo y no por
  ritmo, y un punto del recorrido a partir del cual se puede apretar si las
  sensaciones acompañan.
- **C**: la exigencia que tocaría ese día por fase, con el **tope de pulso** y el
  tramo final permitido que fija `running-actualizar-sesion`. Si el Perfil del plan o el
  atleta piden apretar el final, se dice cuántos kilómetros y con qué condición.
- **Tramos**: agrupados (salida, bloque central, final), con el ritmo como
  referencia en minutos por kilómetro y su relación con el umbral. Nada de ir
  kilómetro a kilómetro. Los pasos de referencia, por los carteles oficiales y
  no por el ritmo medio del reloj: el GPS suele medir algo más que la distancia
  oficial.
- **Plan B**: qué hacer si el día no acompaña (calor, viento, sensaciones): a qué
  objetivo se baja y con qué señal se decide.

### Avituallamiento, víspera y desayuno

Con la referencia de nutrición, los productos y la tolerancia de la nota Atleta, la
sudoración y la previsión a la hora de salida:

- **Carga de carbohidratos**, solo si la referencia la pide para esa distancia y
  duración (en gramos por kilo y día, traducida a comidas).
- **Víspera**: cena, hidratación y logística (recogida de dorsal, hora de
  levantarse, llegada a la salida).
- **Desayuno**: cuánto y cuántas horas antes de la salida; gel previo si aplica;
  cafeína solo si la nota Atleta dice que la tiene probada.
- **Durante**: tomas por kilómetro, pegadas a los puestos de la organización,
  con agua, sodio si aplica, y si se usan productos de la organización o
  propios, repartidas con `rc.py pauta` y los kilómetros de los puestos. Nunca
  por encima de la tolerancia probada más un escalón.
- **Después**: recuperador o comida, según la nota Atleta y la referencia.

### Calentamiento y zapatillas

Calentamiento según distancia y objetivo (más largo y con progresiones en 5K y
10K; corto y suave en maratón), fuera del cómputo. Zapatillas según la nota
Atleta (par de competición o de carrera objetivo), las excepciones del Perfil del
plan y su desgaste.

### Propuesta

1. Ficha breve: carrera, fecha y hora, categoría, función en el plan y semana del
   plan (fase y tipo).
2. Estado actual en tres o cuatro frases.
3. Objetivo en rango, con las fuentes y la confianza.
4. Estrategia por tramos y plan B.
5. Avituallamiento, víspera y desayuno (y carga, si aplica).
6. Calentamiento y zapatillas.
7. **Texto completo de la descripción** del evento, con el formato y los puntos
   de la sección "Carreras (eventos A, B y C)" de `running-actualizar-sesion`, y
   el valor del campo de carbohidratos por hora.
8. Cambios de las notas del atleta que se proponen, si los hay (objetivo de la carrera,
   avituallamiento de la carrera A).

Pregunta final: "¿Quieres que registre la descripción de la carrera en
Intervals.icu?"

## Paso 2B — Reajuste

1. Previsión por horas de la mañana de la carrera (AccuWeather con la clave de la
   Configuración, o la ubicación de la carrera) y lo que cuente el atleta (sensaciones,
   logística).
2. Comparar con lo planificado en la descripción actual.
3. Si no cambia nada relevante, decirlo en una línea y no tocar nada.
4. Si cambia: objetivo (con calor, por esfuerzo y pulso), líquido y sodio según
   la referencia, salida algo más prudente, plan B. Enseñar la descripción
   **completa reescrita** y el campo de carbohidratos si cambia, y pedir
   aprobación.

## Paso 2C — Informe

1. **Actividad** de la carrera (`get_activity_detail` con
   `sections: ["activity", "distance_splits"]`): tiempo, ritmo, parciales, pulso
   por kilómetro, desnivel, temperatura, sensación térmica y viento, cadencia,
   sensación y esfuerzo percibido, notas del atleta. Si la distancia registrada
   no cuadra con la oficial (pausa, GPS), decirlo y valorar con la oficial.
2. **Plan frente a realizado**: objetivo y tramos de la descripción frente a lo
   que pasó. Veredicto: objetivo cumplido, cerca (hasta un 1,5 % peor) o lejos.
3. **Lectura del ritmo y el pulso**: regularidad, salida demasiado rápida, deriva
   del pulso en el tramo final, caída de ritmo y su causa probable (desnivel,
   calor, viento, avituallamiento, fatiga acumulada), sin juzgar solo por el ritmo
   medio.
4. **Avituallamiento**: si tomó lo previsto y cómo le sentó. Si no consta,
   preguntarlo en una línea. Con molestias, el dato para el siguiente escalón;
   sin molestias con una cantidad nueva, proponer subir la tolerancia probada de
   la nota Atleta.
5. **Marcas personales**: con el método del bloque "Marcas personales" de la
   plantilla (por metros, con `rc.py marcas` y `rc.py tramo`), si la carrera entra en el top 3 de alguna distancia. Si entra, se
   celebra y se propone registrarla.
6. **Lecciones**: dos o tres, concretas y aplicables a la próxima carrera o a la
   carrera A (ritmo de salida, tomas, calentamiento, zapatillas, gestión del
   calor).
7. **Recuperación**: pauta de las horas siguientes (referencia de nutrición) y
   qué esperar los días siguientes según la categoría y lo exigente que fue. El
   replanteamiento de la semana es de `/siguiente-semana`, y se remite a ella.
8. Si era la **carrera A** del plan, decir que el plan termina y remitir a
   `/iniciar-plan` para el siguiente.

Propuestas de escritura, todas opcionales y con aprobación:

- **Marcas** en la nota Atleta (cambio menor). Se reordena la tabla de esa distancia,
  pero **no** se mueve "Revisadas hasta": eso lo hace `/siguiente-semana` al
  revisar la semana completa, y no vuelve a proponer una actividad que ya esté en
  la tabla. Si la marca registrada es la nueva mejor (puesto 1) de 42K, 21K, 15K,
  10K o 5K, se actualiza después el Tablero de marcas con `running-actualizar-tablero` (apartado "Actualizar"), si
  la sección "Dashboard" de la Configuración tiene la línea "Tablero de marcas". No pide
  permiso: no escribe en Intervals.icu.
- **Tolerancia probada** en la nota Atleta, si subió.
- **Comentario en la actividad** (`add_activity_comment`) con el resumen y las
  lecciones, para tenerlo en Intervals.icu. No se edita la actividad.

## Paso 2D — Carrera nueva

1. Fecha frente a la estructura del Perfil del plan: semana, fase, tipo de
   semana, distancia a la carrera A y a otras B o C cercanas.
2. **Categoría recomendada** (A, B o C) con su motivo, aplicando las funciones de
   cada categoría de "Configuraciones por distancia": una B pide alivio previo y
   recuperación posterior; varias C seguidas o una C en semana de descarga se
   desaconsejan con franqueza; una carrera con pico propio cambia la estructura y
   es de `/iniciar-plan`.
3. **Objetivo o forma de correrla**: para A y B, un primer rango (método del Paso
   2A); para C, ritmo de entrenamiento con tope de pulso o el trabajo de calidad
   que toque ese día.
4. **Siguiente paso**:
   - Si no está en el calendario, pedir al atleta que la cree en Intervals.icu
     con su nombre oficial y su categoría. Esta skill no crea eventos de carrera.
   - Proponer añadirla a la tabla de carreras del Perfil del plan (cambio menor).
   - El encaje en el volumen: `/siguiente-semana` si cae en la semana que entra,
     `/actualizar-sesion` si su semana ya está registrada, `/iniciar-plan` si
     cambia la estructura.
   - La preparación completa, con `/carrera` unos días antes.

---

## Paso 3 — Registro

Solo con aprobación clara y con las reglas de `running-actualizar-sesion`. La
descripción pasa antes `rc.py validar carrera` sin errores:

- **Descripción de la carrera**: solo `description_raw` sobre el evento existente;
  si tenía texto del atleta, se enseña y se pregunta si se sustituye o se
  completa. Nunca se renombra ni se crea la carrera.
- **Campo de carbohidratos por hora**: en una llamada aparte, sin descripción.
- **Notas del atleta**: cambios menores, cada uno en su nota (objetivo de la
  carrera, tabla de carreras y avituallamiento de la carrera A en el Perfil del
  plan; marcas y tolerancia en la nota Atleta), subiendo versión y fecha.
- **Comentario en la actividad**, si se aprobó.
- **Verificación**: releer lo escrito y comprobar que coincide con lo aprobado.

Si la carrera cae en la semana que entra y aún no está generada, avisar de que
`/siguiente-semana` respetará la estrategia escrita y solo ajustará el cómputo
semanal y, si cambia el escalón, el avituallamiento.

## Fallos del MCP (además de las reglas comunes)

Sin previsión, se planifica sin ajuste por clima y se dice. Sin la web
de la carrera, los puestos de avituallamiento quedan "sin confirmar" y se pauta
con productos propios.