# Diseño del Dashboard Running

Este documento describe lo que implementa `assets/index.html`. La plantilla es la
fuente de verdad: en una ejecución normal no se reescribe ni se retoca. Si el
atleta pide un cambio de diseño, se cambia la plantilla de la skill, se actualiza
este documento y se republica `index.html`.

## Concepto

Marcador de estadio nocturno colgado en la pared: se lee de un vistazo desde la
cama, sin tocar nada. Lo fijo a un lado, lo que rota como un videomarcador. El día
de carrera la pantalla entera se convierte en la carrera.

## Lienzo

- Lienzo fijo de **1920×1080** (horizontal) o **1080×1920** (vertical), escalado
  con `transform: scale` para llenar la pantalla sin scroll y centrado.
- Vertical cuando el alto supera en un 5 % al ancho.
- Horizontal: cabecera arriba; zona fija a la izquierda (640 px); zona que rota a
  la derecha; pie abajo.
- Vertical: cabecera; zona fija en dos columnas; zona que rota debajo; pie en dos
  líneas.
- Márgenes de 40 px y separaciones de 24 px; tarjetas con radio de 18 px y borde
  de 1 px.

## Color

| Uso | Valor |
|---|---|
| Fondo | `#0b0e13` |
| Tarjeta | `#131922` |
| Líneas | `#242d3a` |
| Texto | `#f3f5f8` |
| Texto secundario | `#8f9aab` |
| Acento (tartán) | `#ff5a1f` |
| Fase Base | `#3ecf8e` |
| Fase Desarrollo | `#3d8bff` |
| Fase Pico | `#ffa62b` |
| Fase Recuperación | `#9aa3b2` |
| Carrera A / oro | `#f5c542` |
| Carrera B / plata | `#c9d1d9` |
| Carrera C / bronce | `#cd7f32` |
| Tope de pulso, ritmo lento | `#ff4d6d` |
| Gel con cafeína | `#a56cff` |
| Gimnasio | `#a07cff` |

La letra de cada carrera (A, B, C) va siempre en un círculo de su color, en el
texto que sea. El medallero usa los mismos oro, plata y bronce.

## Tipografía

- Cifras y titulares: **Barlow Condensed** 600–800 (respaldo "Arial Narrow").
- Texto: **Barlow** 400–600.
- Ambas de Google Fonts. Cifras con `tabular-nums` donde se alinean.

## Zona fija

1. **Cuenta atrás**: días hasta la carrera A, enorme en acento. En los 7 últimos
   días añade las horas ("4 días y 20 h").
2. **Próxima carrera**: letra, nombre, "En N días / Mañana / ¡Hoy!", fecha, hora,
   km y objetivo.
3. **Hoy**: sesión de hoy con su punto de color por tipo, km, minutos y
   zapatilla; o lo hecho si ya hay actividad. Debajo, la de mañana.
4. **Posición en el plan**: "Semana N de M", fase y número de semana dentro de la
   fase, tipo de semana, una pista de cuadritos (uno por semana, color de su fase,
   la actual con contorno) y km hechos sobre el total del plan.

## Zona que rota

Cambia cada **15 segundos** con fundido; una barra de progreso en acento cuenta
el tiempo. Tocarla o las flechas del teclado pasan a la siguiente. Puntos de
posición arriba a la derecha. Orden:

1. **Medallero de marcas**: seis columnas (1K, 5K, 10K, 15K, 21K, 42K) con oro,
   plata y bronce; cada medalla con mes y año, tiempo grande y nombre de la
   actividad. Distancia vacía: "Por estrenar". En vertical, 3×2.
2. **Carreras**: a la izquierda, las finalizadas en pequeño (letra, nombre,
   fecha, km, tiempo); a la derecha, las próximas en grande (día y mes, letra,
   nombre, km y objetivo, días que faltan). La carrera A se resalta con un
   degradado dorado. En vertical, finalizadas arriba en dos columnas.
3. **El plan, semana a semana**: barras de km por semana (gris el planificado, el
   color de la fase el hecho), cifra encima, la semana actual con contorno en
   acento y "HOY" en el eje, letras de las carreras sobre su semana y franja de
   fases debajo.
4. **Esta semana**: siete días con barra de color por tipo, nombre, previsión
   (icono, máxima y mínima) y km planificados o "✓ km" si está hecho. Hoy con
   contorno en acento; los días pasados atenuados. En vertical, una fila por día.
5. **Mis zapatillas**: hasta 4 tarjetas con la foto sin fondo y una sombra
   (nunca recuadro blanco), modelo, marca y color, uso, km grandes, barra de
   desgaste (verde, naranja desde el 80 % del aviso, rojo al pasarlo) con la marca
   del aviso, salidas, fecha de alta y próximo uso en la semana. Par pendiente:
   tarjeta discontinua con "?".
6. **Últimas salidas**: 6 filas con día, nombre, lugar, barra de km, ritmo y
   pulso.
7. **El año, día a día**: cuatro cifras (días corriendo, km del año, día más
   largo, comparación con el año anterior) y un mapa de calor de lunes a domingo
   en verdes según km (0, <8, <12, <16, <21, 21+).
8. **Mi año en números**: curva de km acumulados del año frente al anterior,
   evolución del fondo desde el inicio del plan (con mini gráfica), umbral y
   ritmo maratón.

## Modos

La página elige el modo cada minuto, por este orden:

| Modo | Cuándo | Qué cambia |
|---|---|---|
| Noche | De 23:30 a 6:30, salvo desde 3 horas antes de la salida de una carrera de hoy. Tocar la pantalla la despierta 1 minuto | Negro casi total: reloj grande en gris, días a la carrera A y la sesión de hoy o mañana |
| Post-carrera | `lastRace.show` es true y han pasado entre 0 y 4 días (el día de la carrera, desde una hora después de la salida) | Toda la pantalla: tiempo enorme, sello "NUEVA MARCA" si `pb`, veredicto en color (oro cumplido, naranja cerca, gris no salió, verde dentro del plan, rojo por encima del tope), ritmo, pulso, objetivo y marca anterior, y barras por kilómetro coloreadas contra el ritmo previsto de su tramo (verde en ritmo o mejor, naranja hasta 5 s más lento, rojo más lento). Confeti si se cumple o hay marca |
| Día de carrera | Hay una `raceCard` hoy | Toda la pantalla: letra y nombre, horas y minutos a la salida, objetivo, marca, desayuno, tiempo, zapatilla con foto y calentamiento; a la derecha, la franja de estrategia y las notas (tope de pulso, plan B, agua, carbohidratos por hora, al terminar) |
| Víspera | Hay una `raceCard` mañana | La zona que rota se sustituye por el panel de preparación: franja de estrategia, lista de la bolsa con casillas, lo de hoy y mañana (comidas, desayuno, calentamiento, tiempo) y la zapatilla |
| Semana A | Faltan 7 días o menos para la carrera A, y el día de carrera A | El acento pasa de tartán a oro en toda la página |
| Normal | El resto | Zona fija + zona que rota |

**Franja de estrategia**: los tramos de `segments` como bloques sobre la
distancia (azul, tartán, oro, verde por orden) con ritmo y nota; debajo, las
tomas de `fuel` (gel naranja, con cafeína morado) en su km; la línea discontinua
roja del tope de pulso hasta su km.

## Otros comportamientos

- Recarga `data.json` cada 30 minutos; redibuja cada minuto.
- Pie: "Datos de Intervals.icu · actualizado el …" y la atribución de Garmin.
- Si `data.json` falla, mantiene lo último y lo dice en la cabecera.
- Modo demostración para revisar diseños: `#demo-eve`, `#demo-race`,
  `#demo-post`, `#demo-night`, `#demo-aweek` en la URL simulan la hora.
- Respeta `prefers-reduced-motion`.

## Diapositivas de la versión 2

- **Mis hábitos**: racha de semanas, % de sesiones de carrera hechas, % de fuerza hecha y % en zonas 1 y 2. Verde, ámbar o naranja según el umbral; neutro sin datos.
- **Rendimiento**: predicción de maratón frente al objetivo, umbral con su evolución, forma en semáforo y tirada más larga semana a semana.
- **Víspera de tirada larga**: desde las 15:00 del día anterior, la línea de mañana pasa a destacar km, zapatilla y la primera frase de su avituallamiento.
- **Pie**: solo la hora de la última actualización; en naranja y con "Sin actualizar desde" si tiene más de 26 horas.
