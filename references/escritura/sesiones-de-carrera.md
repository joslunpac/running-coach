# Reglas — Sesiones de carrera

Parte de las reglas de escritura de `running-actualizar-sesion`. Pasos por distancia, objetivo de ritmo relativo al umbral (con su cálculo y la congelación), cuadre semanal, texto y zapatillas.
Son obligatorias en cualquier escritura del proyecto, la haga la skill que la haga.

## Sesiones de carrera

- **Todos los pasos por distancia**, nunca por tiempo: calentamiento,
  enfriamiento, intervalos, recuperaciones, bloques a ritmo, progresivos y
  aceleraciones. `2.4km 97-99% Pace intensity=interval`, nunca
  `10m 97-99% Pace`; `0.1km Z5 Pace intensity=interval`, nunca `20s Z5`.
  - *Por qué*: el objetivo semanal está en kilómetros e Intervals.icu convierte el
    tiempo a distancia con el ritmo; el resultado nunca es el número redondo
    previsto y el desvío se acumula hasta descuadrar la semana.
  - *Conversión*: minutos ÷ ritmo del paso, redondeado a un decimal (10' a 4:12 →
    2,4 km). El texto puede mencionar la duración aproximada ("2,4 kilómetros, unos
    diez minutos").
- **Objetivo de ritmo de cada paso**: siempre **relativo al umbral**, para que
  la sesión se adapte sola cuando el atleta cambie su umbral en Intervals.icu.
  Tres formatos, en este orden de preferencia:
  1. **Zona de ritmo** (`Z2 Pace`): cuando la intención de la sesión coincide con
     una zona entera y su anchura es útil para ese tipo de sesión. Es el formato
     por defecto de regenerativos, rodajes fáciles y tiradas largas en zona fácil.
  2. **Porcentaje del umbral** (`74-77% Pace`, `97-99% Pace`): cuando la zona es
     demasiado ancha para la intención o el objetivo cae entre dos zonas.
     Obligatorio en toda la calidad (umbral, tempo, series, VO2max, ritmo 10K,
     ritmo de media, activaciones a ritmo y bloques progresivos). En rodajes y
     tiradas, si la zona del atleta abarca más de unos 25–30 s/km, se usa el
     porcentaje que corresponde a su horquilla de rodaje.
  3. **Horquilla explícita** (`5:00/km-5:05/km Pace`): solo para los ritmos
     **fijados por decisión** en el Perfil del plan (típicamente el ritmo maratón), que no
     deben moverse aunque cambie el umbral, y para las sesiones que caigan en un
     periodo de congelación si el umbral se hubiese modificado (ver abajo).
  - *Cálculo del porcentaje*: Intervals.icu expresa el porcentaje sobre la
    velocidad de umbral, así que % = segundos por kilómetro del umbral ÷ segundos
    por kilómetro del ritmo buscado × 100 (más porcentaje, más rápido). Se
    redondea a enteros y se comprueba que el rango resultante cae a ±2 s/km de la
    horquilla prevista (umbral 4:15 y objetivo 4:17–4:22 → `97-99% Pace`).
  - *Anchura orientativa*: calidad, 2–3 puntos de porcentaje (unos 5–8 s/km);
    rodajes, 3–5 puntos (unos 15–25 s/km).
  - *En el texto*: se da la equivalencia en minutos por kilómetro con el umbral de
    hoy ("entre 4:17 y 4:22 con tu umbral actual"), para que se lea sin
    calcular. Si el umbral cambia, esa cifra del texto se actualiza al tocar la
    sesión; los pasos ya se habrán ajustado solos.
  - *Congelación*: durante el tapering y las dos semanas previas a la carrera A,
    el atleta no modifica el umbral en Intervals.icu. Si se modificase, las
    sesiones de ese periodo se reescriben con horquilla explícita calculada con el
    umbral anterior, con aprobación.
  - *Reloj*: una sesión ya enviada al reloj no cambia allí al cambiar el umbral;
    hay que volver a sincronizarla.
- **Cuadre semanal**: antes de escribir una semana, la suma de todos los pasos de
  todas las sesiones, más las carreras por su distancia oficial, coincide con el
  objetivo de esa semana en la estructura del Perfil del plan (regla de cómputo
  en "Configuraciones por distancia"). El ajuste se hace
  en calentamiento y enfriamiento, nunca en los bloques de calidad; si quedan
  absurdos, se redistribuye con otro día. Se repite si se edita cualquier sesión.
- **Coherencia texto-estructura**: el texto describe exactamente lo que hay en los
  pasos, con las mismas cifras. Lo que no computa como distancia (técnica, ABC,
  ejercicios en la recta) se indica como fuera del cómputo.
- **Texto**: tono de entrenador personal, cercano y profesional: objetivo de la
  sesión y, si aplica, un consejo concreto (ritmo a vigilar, sensaciones, clima).
  Sin emojis. No menciona la fase (eso va en la nota semanal).
- **Zapatillas**: solo si la nota Atleta declara más de un par, la última línea es
  `Zapatillas: [modelo].`, elegido con el criterio de la sección 7 del catálogo de
  sesiones de carrera. Una frase de motivo solo si la elección no es evidente.
- **Avituallamiento**: en las sesiones que lo requieran, según la sección
  "Nutrición e hidratación" de estas reglas.
