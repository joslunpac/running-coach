# Reglas — Carreras (eventos A, B y C)

Parte de las reglas de escritura de `running-actualizar-sesion`. Dónde vive la estrategia, formato, contenido de la descripción y estrategia ya escrita.
Son obligatorias en cualquier escritura del proyecto, la haga la skill que la haga.

## Carreras (eventos A, B y C)

La estrategia de cada carrera vive **en la descripción de su evento**, nunca en una
nota aparte: es lo que el atleta abre ese día y lo que llega al reloj. Si aparece
una nota que hace ese papel, proponer trasladar su contenido a la carrera y borrar
la nota.

- No se crean carreras que ya existan ni se renombran: manda el nombre de
  Intervals.icu.
- Solo `description_raw`. Si la carrera ya tenía texto del atleta, se le enseña y
  se pregunta si se sustituye o se completa.
- **Formato**: prosa en párrafos cortos separados por una línea en blanco. Sin
  bloques `Main Set`, sin guiones y sin ir kilómetro a kilómetro.
- **Contenido**, con lo que se sepa en ese momento:
  1. Tipo de carrera (A, B o C) y su función en el plan y en esa semana.
  2. Tiempo estimado y ritmo objetivo, o criterio de esfuerzo.
  3. Estrategia agrupada en tramos, si la distancia lo justifica, y si se puede
     apretar el final. En una carrera C corrida a ritmo de entrenamiento, un
     **tope de pulso** explícito para todo el recorrido salvo el tramo final
     permitido (orientativamente, el techo de pulso del rodaje fácil o de la
     tirada larga del atleta), con la indicación de aflojar si se supera.
  4. Nutrición e hidratación previstas, según la sección "Nutrición e
     hidratación" y la pauta por distancia de la referencia de nutrición:
     comida previa, gel previo, tomas durante la carrera y sodio si aplica.
  5. Calentamiento previsto, fuera del cómputo.
  6. Cuántos kilómetros cuenta dentro del objetivo semanal (ninguno, en la carrera
     A).
  7. Plan B: qué hacer si el día no acompaña (calor, viento, sensaciones), sin
     mencionar salud. Si el objetivo depende de una molestia o de una prueba
     previa, esa condición va en su propio párrafo, junto al punto 1 o 2, no en
     el plan B.
  8. Víspera y desayuno: cena, hidratación y logística de la víspera (dorsal,
     hora de levantarse, llegada a la salida) y cuántas horas antes de la salida
     se desayuna. En la carrera que la requiera según la referencia de nutrición,
     la carga de carbohidratos de los días previos.
  9. Consejos prácticos.
  10. `Zapatillas: [modelo].` como última línea, si hay rotación.

**Estrategia ya escrita**: si una carrera tiene una descripción completa (con
todos los puntos que le apliquen), es la estrategia vigente, la haya preparado
`/carrera` o el atleta. `/siguiente-semana`, `/iniciar-plan` y esta skill no la
reescriben: solo actualizan el punto 6 (cómputo semanal) o la pauta del punto 4
si cambió el escalón, y lo enseñan antes de escribir. Para rehacer la
estrategia, objetivo o tramos, `/carrera`.
