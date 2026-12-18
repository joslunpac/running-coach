# Reglas — Sesiones de fuerza

Parte de las reglas de escritura de `running-actualizar-sesion`. Tipo, texto, paso único de duración y pliometría.
Son obligatorias en cualquier escritura del proyecto, la haga la skill que la haga.

## Sesiones de fuerza

Tipo `WeightTraining`, título = nombre de la sesión del catálogo, y **los dos
campos en la misma llamada**:

- **`description_raw`**: solo las **indicaciones del momento**, en prosa breve (dos
  o tres frases), como un entrenador que te dice cómo afrontar hoy una rutina que
  ya conoces: subida o mantenimiento de carga, RIR si no es el habitual, material
  nuevo, nivel de pliometría o su retirada con el motivo, nivel de ejecución y qué
  cae, precauciones puntuales por carrera, fatiga o molestia. **Nunca** ejercicios
  con series, bloques, montajes ni explicaciones técnicas (viven en el catálogo y
  en la nota de rutinas), ni restricciones permanentes (viven en las notas del atleta).
  **Ninguna línea empieza por guion.** Si no hay nada distinto, basta una frase:
  "Sesión completa, misma carga que la semana pasada."
- **`description`**: un único paso con la duración, **sin objetivo de
  intensidad**, detrás del texto:

```
Main Set 1x
- 75m
```

Los minutos son los del Perfil del plan para esa sesión, ajustados al nivel de ejecución
según los porcentajes de la sección 6 del catálogo, redondeados a 5 minutos.

- **Por qué el paso**: Intervals.icu recalcula la duración a partir de los pasos
  cada vez que el atleta guarda el evento. Sin paso, la sesión se queda en 1
  minuto, deja de computar carga y llega vacía al reloj. `duration_seconds` solo
  no protege de esto.
- **Por qué sin intensidad**: un paso con zona se exporta al reloj como rango de
  pulsaciones y, en fuerza, la FC se sale todo el rato: avisos continuos. La carga
  se calcula igual. Si el MCP añade `intensity=interval`, es inofensivo.
- **Por qué sin rutina**: cualquier línea con guion en el texto llega al reloj
  convertida en un paso más.
- **Pliometría**: solo existe en el hueco 2 de Tren inferior A. El texto solo la
  menciona para dar el nivel vigente ("Pliometría en nivel 2"), un cambio o su
  retirada con el motivo. Los contactos se controlan en la propuesta, no se
  escriben.

Ejemplo (Tren inferior A):

```
Primera semana con carga de desarrollo: la bisagra y la sentadilla suben un escalón, siempre que las dos últimas repeticiones sigan saliendo limpias.

Pliometría en nivel 2. La tirada larga del sábado es la más larga del bloque, así que el step-up se queda con la carga de la semana pasada.

Main Set 1x
- 75m
```
