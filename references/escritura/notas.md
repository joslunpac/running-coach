# Reglas — Notas del calendario

Parte de las reglas de escritura de `running-actualizar-sesion`. Nota semanal, notas de día sin sesión y nota de rutinas de referencia.
Son obligatorias en cualquier escritura del proyecto, la haga la skill que la haga.

## Nota semanal

Evento `Note` en el lunes de cada semana, texto en `description_raw`, `tags: []`
y `color` con el de su fase: Recuperación `#9e9e9e`, Base `#4caf50`, Desarrollo
`#2196f3`, Pico `#ff9800` (tabla "Color de cada fase" en la sección 2 de
"Configuraciones por distancia"). El color se envía en la misma llamada que el
texto y se vuelve a enviar si la semana cambia de fase. Ningún otro evento lleva
color de fase.

Título `[nombre corto del plan] · [fase] · Semana [n]`, con el nombre corto de la
cabecera del Perfil del plan y `n` contado desde el inicio del plan; por ejemplo
`Maratón Primavera 2027 · Base · Semana 7`.
Redactada como la escribirían juntos un entrenador y un fisioterapeuta, sin decir
"el entrenador dice". Habla de la **semana**; si hay carrera, la menciona en una
línea y el detalle va en su descripción.

Es el único texto del proyecto con emojis, siempre los mismos y solo al inicio de
cada bloque, separados por una línea en blanco:

1. `🗂️ Plan: [nombre del plan]` — solo el nombre, para que la línea no se parta en la columna de notas
2. `📅 Semana [n] de [total] del plan`, por ejemplo `📅 Semana 7 de 24 del plan`
   Con varios ciclos, a continuación `🔁 Ciclo: [carrera]`
3. `[círculo] Fase [fase]: semana [n] de [total de la fase]`, por ejemplo `🟢 Fase Base: semana 7 de 11`. Círculo de fase: Recuperación ⚪, Base 🟢, Desarrollo 🔵, Pico 🟠
4. `🧭 [tipo]: [explicación]`, con la explicación fija de cada tipo: Progresión «sube el volumen», Descarga «baja el volumen para asimilar», Recuperación «semana suave tras una carrera a fondo», Taper «baja el volumen para llegar fresco», Carrera «semana de carrera»
5. `✨ [título breve que resuma el enfoque de la semana]`
6. `🎯 [objetivo semanal: km, horas o carga]`
7. `🏃 [máximo dos líneas: objetivo de la semana en la fase, carrera si la hay con su función y un consejo, clima si aplica]`
8. `🩺 [máximo dos líneas: precauciones de sobrecarga o lesión]` — solo si hay algo relevante
9. `✅ Cumplimiento: [máximo tres líneas: qué se hizo frente a lo planificado, volumen real frente a objetivo y su causa, cómo llega el atleta]` — se **añade** al cerrar la semana, sin tocar los bloques 1–8

Los bloques 1 a 4 y el 6, y el título, copian la cabecera y la fila de esa semana
en la estructura del Perfil del plan: nombre y nombre corto del plan, número de
semana, ciclo, fase, semana de la fase, tipo y objetivo. Las
fases son siempre Recuperación, Base, Desarrollo o Pico, y los tipos Progresión,
Descarga, Recuperación, Taper o Carrera (sección 2 de "Configuraciones por
distancia"). Con un solo ciclo no se menciona el ciclo.

La previsión (bloques 1–8) se sustituye entera cada vez que se actualiza; el bloque
9 solo se añade, nunca sustituye nada. Sin siglas técnicas salvo que el atleta las
pida.

## Notas de día sin sesión

Salvo que la Configuración indique lo contrario, **ningún día del plan activo queda vacío**:
todo día sin sesión de carrera, sin fuerza y sin carrera lleva una nota que explica
por qué y qué conviene hacer. Un día con solo gimnasio sí tiene sesión. Las notas
semanal, las notas del atleta y la de rutinas no cuentan como sesión.

- Tipo `Note`, fecha exacta, `tags: []`, texto solo en `description_raw`.
- Título `[RC] Descanso — [motivo breve]`: "tras la tirada larga", "llegar fresco a
  la calidad", "semana de descarga", "víspera de carrera".
- Dos o tres frases, sin emojis ni guiones: primero el porqué (qué asimila o qué
  prepara ese descanso), después qué hacer (descanso total o actividad muy suave)
  y, si aporta, una indicación práctica.
- Específica de ese día y esa semana; si es el descanso habitual de la estructura,
  basta una frase.
- No pauta movilidad como sesión ni actividad que sume carga.
- Con un evento de vacaciones (`HOLIDAY`) o lesión (`INJURED`) ese día, se adapta a
  él; en lesión, nada que cargue la zona y remitir a valoración profesional.
- **Mantenimiento**: si el día pasa a tener sesión, la nota se elimina en la misma
  operación; si una sesión se mueve, la nota pasa al día que queda libre (editando,
  no recreando). Nunca dos notas de descanso el mismo día.

## Nota de rutinas de referencia

`[RC] Rutinas de referencia`, tipo `Note`, en el lunes de inicio del plan, junto al
Perfil del plan y localizada igual. Solo `description_raw`, `tags: []`. Al ser una nota, no
llega al reloj y puede llevar listas y guiones.

**Contenido**, en este orden:

1. Cabecera con la versión del Perfil del plan a la que corresponde y la fecha.
2. Las tres rutinas del atleta —los ejercicios elegidos en su Perfil del plan para cada
   hueco—, sesión a sesión, con series, repeticiones, RIR, descansos, día y
   duración, y una línea de ejecución por ejercicio.
3. El montaje de cualquier formato compuesto que use (los montajes compuestos del
   catálogo o el propio del atleta), tomado del catálogo o del Perfil del plan.
4. El nivel de pliometría vigente y sus ejercicios.
5. Una línea final: la nota no es una sesión y no se envía al reloj.

Sin cargas en kilos: la progresión la indica cada sesión.

**Se actualiza** (misma nota, con aprobación) cuando cambian la rutina, el material,
las precauciones, un día o duración, el bloque de brazos, o la fase trae otro nivel
de pliometría.
