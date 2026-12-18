---
name: running-analizar
description: "Usar con \"/analizar\" o al pedir cómo fue un entrenamiento, una semana o un rango: cumplimiento, volumen, carga, fatiga, zapatillas y marcas, cruzando lo real con lo planificado. Solo lectura; si no hay periodo, lo pregunta. No para el informe de una carrera (\"/carrera\") ni para proponer la semana siguiente (\"/siguiente-semana\")."
---

# Running — Analizar

Diagnóstico de solo lectura de un día, semana o rango: cumplimiento, volumen,
carga, fatiga y salud, cruzando siempre lo real con lo planificado. No necesita un
plan activo ni las notas del atleta, aunque las usa si existen.

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos de salud, lenguaje,
prudencia clínica y fallos del MCP. Aquí solo va lo propio de esta skill.

## Principios

- **Solo lectura.** Nunca crea, edita ni borra. Si el atleta quiere cambios, se
  remite a `/siguiente-semana` (planificación) o `/actualizar-sesion` (corrección
  de sesiones). La única pregunta permitida es aclarar un dato de base, como el
  objetivo real de una semana.
- **Carreras dentro de un rango**: se analizan como cualquier otra sesión, en
  una o dos frases. El informe completo de una carrera concreta (plan frente a
  realizado, avituallamiento, lecciones) es de `/carrera`; replantear la semana
  siguiente por ella, de `/siguiente-semana`.
- **Nunca un periodo por defecto**: si no lo indica, se pregunta.
- **Cruce por fecha exacta**, con la única excepción de la sesión movida de día.
- **El plan se comprueba, no se asume**: cada tramo del rango se contrasta con las
  fechas de inicio y fin del Perfil del plan que lo cubre antes de hablar de
  ciclo, fase u objetivo.
- **Cómputo de carreras**: el de "Configuraciones por distancia". Una semana
  remodelada por una carrera no es incumplimiento si el volumen y el trabajo
  cuadran.
- **Cada sesión se juzga con el umbral de su fecha**, leído del historial de
  umbrales de la nota Atleta, nunca con el de hoy.
- **Ninguna sesión se juzga solo por su ritmo medio.** El ritmo se interpreta
  siempre con desnivel, condiciones, zonas, splits, cadencia y sensación.

---

## Paso 0 — Rango

Si el atleta indica un periodo (fechas, "ayer", "la semana pasada", "todo junio"),
convertirlo en un rango exacto. Si no lo indica o es ambiguo, preguntar qué quiere
analizar y esperar. Abrir la respuesta con el rango ("Analizando del … al …").

Los días futuros del rango son **Pendiente**: se describe lo planificado, pero no
se evalúa.

## Paso 1 — Leer

1. **Actividades reales** (`get_training_history`, `days` desde el inicio del rango
   hasta hoy, filtrado por fecha). Es solo un resumen: no trae desnivel, clima,
   splits, zonas ni sensación.
2. **Salud** (`get_wellness`) y **carga y forma** (`get_fitness`) del rango.
3. **Planificado** (`get_events`: sesiones, notas y carreras).
4. **Perfil del plan que cubre esas fechas**, localizado según la plantilla
   (`rc.py nota --fecha`): el vigente o, para un plan pasado, el de aquel plan,
   diciéndolo. Nunca un borrador. De su estructura del plan, las filas de las semanas del rango
   (número, ciclo, fase, semana de la fase, tipo, kilómetros y carreras). Sin
   Perfil del plan aplicable, se dice en una línea y se sigue sin suponer
   estructura. De la nota Atleta, lo que el análisis necesite (zapatillas,
   marcas, desnivel habitual).
5. **Umbral de esas fechas**: la fila del historial de la nota Atleta que las cubre. Si el
   rango cruza un cambio, cada tramo con su referencia. Sin historial, usar el
   umbral actual como aproximación y avisar de que la valoración es orientativa.
   Los pasos planificados por zona o porcentaje se traducen a minutos por
   kilómetro **con el umbral de la fecha de la sesión**, no con el de hoy: el
   evento puede mostrar el ritmo resuelto con el umbral actual.
6. **Detalle de cada sesión de carrera** (`get_activity_detail`, con
   `sections: ["activity", "distance_splits"]` si es larga): desnivel positivo y
   negativo, splits con ritmo, FC y altura por kilómetro, temperatura, sensación
   térmica y viento, tiempo por zonas, cadencia, sensación y RPE, desacople
   aeróbico. Con muchas sesiones (un mes), al menos las de calidad, las tiradas
   largas, las carreras y las que se desvían de lo previsto, diciendo cuáles se han
   visto solo en resumen.

### Cobertura del plan

- **Dentro de un plan**: semana del plan, ciclo (si hay varios), fase, tipo de
  semana y objetivo semanal con normalidad, leídos del Perfil del plan.
- **Fuera de todo plan** (entre el fin de un plan y el inicio del siguiente, o
  sin Perfil del plan): solo real frente a lo planificado, sin fase ni objetivo; decirlo.
- **A caballo** entre dos planes o entre plan y fuera de plan: cada tramo con su
  contexto, indicando dónde está el corte.

### Semana ya cerrada

Si el rango es una semana completa cuya nota semanal ya tiene el bloque
`✅ Cumplimiento:` (lo escribe `/siguiente-semana` al cerrarla), su volumen,
objetivo y estado de cada día se toman de ahí, contrastados con `rc.py cruce`
solo si el atleta pregunta por algo que no recoge. El análisis se centra en la
valoración (Paso 2).

### Objetivo semanal

Solo para semanas completas dentro de un plan. Contrastar la fila de esa semana en
la estructura del Perfil del plan, la suma de sesiones planificadas y la nota
semanal; si discrepan, preguntar el objetivo real
antes de valorar el cumplimiento. Para rangos que no son semanas completas, no se
fuerza un objetivo.

### Cruce real frente a planificado

La tabla y los kilómetros salen de `rc.py cruce`;
la valoración, de los datos de cada sesión.

- Sesión con actividad en su fecha → completada, con sus diferencias. Una
  diferencia de ritmo **no se califica** sin mirar antes desnivel, condiciones y
  zonas de esa sesión; si el contexto la explica, se dice en la misma frase.
- Sesión sin actividad → no realizada (o Pendiente, si es futura).
- Actividad sin sesión → no planificada.
- Sesión movida: sesión sin actividad y actividad sin sesión, dentro del rango, con
  distancias prácticamente iguales y un único emparejamiento posible → completada y
  movida. Si hay duda, no se empareja.
- Los días con nota `[RC] Descanso` son descansos planificados, no incumplimiento.
- El volumen real es la suma de todas las actividades.

Si el rango no tiene ni actividades ni sesiones planificadas, decirlo y terminar.

## Paso 2 — Valorar

**Contexto de cada sesión relevante**

- **Desnivel**: se compara con el habitual que declare la nota Atleta para ese tipo de
  sesión. Dentro de lo habitual, no es una incidencia. Si la nota Atleta no declara
  nada, se da la cifra sin suponer lo esperado. Un kilómetro rápido o lento se
  contrasta con su altura antes de juzgarlo. En calidad importa el desnivel del
  tramo de ritmo; en calentamiento y enfriamiento es esperable. En una tirada larga
  que la nota Atleta sitúa en llano, un desnivel apreciable se comenta.
- **Condiciones**: calor, humedad o viento de cara suben la FC al mismo ritmo. Se
  nombran solo cuando explican algo.
- **Avituallamiento**: en tiradas largas, sesiones de más de 75 minutos y
  carreras con caída de ritmo o subida de pulso en el tramo final, contrastar con
  la pauta planificada (párrafo `Avituallamiento:` y campo de carbohidratos por
  hora) y con lo anotado por el atleta (si tomó lo previsto, molestias
  digestivas) antes de atribuirlo a la forma. Las molestias digestivas anotadas
  se señalan como dato para el siguiente escalón, sin reprogramar nada.

**Señales de riesgo**

- Carga aguda desproporcionada respecto a la crónica, o subida de forma demasiado
  rápida.
- Fatiga sostenida o FC en reposo elevada.
- Molestias o notas del atleta en el rango.
- Bajada brusca de rendimiento o ritmo y FC que no cuadran.
- **Deriva de los rodajes fáciles hacia intensidad media**: la señal más frecuente y
  silenciosa. Se da con el dato (cuántas sesiones y cuánto tiempo fuera de zona) y
  su causa probable (ritmo elegido, desnivel o clima), porque cada una se corrige de
  forma distinta.
- Desnivel repetido distinto del declarado, o condiciones adversas sostenidas.
- Incumplimiento repetido.

Se nombra la señal con su dato. No se propone un ajuste: como mucho, qué conviene
vigilar o revisar al generar la próxima semana.

**Zapatillas** (solo con más de un par en la nota Atleta)

Km de cada par en el rango, en el plan y en total, del material de
Intervals.icu (`get_gear` para el total; `rc.py zapatillas` sobre
`get_training_history` para el rango y el plan). Solo si una
actividad no tiene material asignado se atribuye a la zapatilla de su sesión
planificada (línea `Zapatillas:`); lo que no se pueda atribuir, en una fila
"sin asignar". Aviso de desgaste con los recordatorios del material en
Intervals.icu; si no tiene, con el umbral de la nota Atleta para ese par o, si no consta, 600–800 km en rodaje y 250–350 km en competición o
placa: par, km acumulados y cuándo llegará al umbral al ritmo de uso actual.

**Marcas personales** (una línea, solo si hay)

Si alguna actividad del rango entra en el top 3 de su distancia en "Marcas
personales" de la nota Atleta (método del bloque de la plantilla, con `rc.py marcas`;
basta la estimación por kilómetros, sin afinar),
se menciona con su
tiempo y su puesto. No se registra: lo propone `/siguiente-semana`.

**Mantenimiento del calendario** (una línea, sin corregir nada)

Carreras sin descripción o con descripción fuera de formato, notas que hacen el
papel de la descripción de una carrera, sesiones cuya suma no cuadra con el
objetivo semanal (normalmente pasos por tiempo), días sin sesión ni nota de
descanso (si la Configuración las quiere), días con sesión que conservan una, o notas
semanales cuyas líneas de plan y fase u objetivo no coinciden con su fila del
Perfil del plan. Remitir a `/actualizar-sesion`.

## Paso 3 — Salida

1. Rango analizado, parte futura y cobertura del plan (nombre del plan y, por
   semana, número, ciclo si hay varios, fase y tipo).
2. Tabla día a día:

| Día | Fecha | Planificado | Real | Estado |
|---|---|---|---|---|

   Estados: Completada / No realizada / No planificada / Movida (fecha real) /
   Pendiente.

3. Debajo, en lenguaje natural:
   - Volumen real frente a objetivo, con la causa de la diferencia.
   - Contexto de las sesiones relevantes, en una o dos frases cada una.
   - Carga y forma a lo largo del rango.
   - Salud, solo si hay algo fuera de lo normal.
   - Carreras del rango y su resultado o proximidad.
   - Cambio de umbral en el rango, si lo hubo.
   - Señales de riesgo.
   - Zapatillas, si aplica.
   - Interpretación en una o dos frases y, si procede, una recomendación breve que
     remita a `/siguiente-semana`.
4. Si alguna lectura de detalle devolvió `garmin_attribution`, cerrar con esa línea
   exacta en texto secundario (si las lecturas devuelven versiones distintas, la
   más completa). Es un requisito de los términos de la API.

Si el atleta pide cifras técnicas, se dan con precisión esa vez, sin cambiar el
formato de los análisis siguientes.

---

## Fallos del MCP (además de las reglas comunes)

Decir para qué fechas falta el dato y marcar el análisis como parcial. Si falla
el detalle de una actividad, su ritmo queda sin contrastar con terreno y clima;
si viene de Strava (`strava_only: true`), avisar de que conviene conectar el
dispositivo directamente a Intervals.icu.