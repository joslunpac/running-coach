---
name: running-actualizar-sesion
description: "Usar con \"/actualizar-sesion\" o para crear, corregir, mover, migrar o reordenar sesiones y notas ya registradas en Intervals.icu (también la semana en curso), o al detectar una sesión incoherente. Es la referencia obligatoria de las reglas de escritura en cualquier escritura del plugin. No para generar la semana que entra ni editar actividades realizadas."
---

# Actualizar sesiones en Intervals.icu

Dos funciones:

1. **Proceso**: corregir, crear o migrar sesiones fuera de los dos procesos de
   planificación, sea una sesión o doscientas.
2. **Referencia técnica**: la parte "Reglas de escritura" (con sus archivos de
   `references/`) es obligatoria en **cualquier** escritura del proyecto, también
   desde `/iniciar-plan`, `/siguiente-semana` y `/carrera`, aunque el cambio sea
   de una línea. Si otra skill discrepa, prevalece esta.

Alcance: sesiones planificadas de semanas ya registradas, incluida la que está
en curso. La semana que entra sin generar es de `/siguiente-semana`, y las
actividades ya realizadas no son sesiones: esta skill no las edita.

Aplica `core/reglas-comunes.md` de la raíz del plugin (dos carpetas por encima
de esta skill): rutas, referencias, aprobación, datos de salud, lenguaje,
prudencia clínica y fallos del MCP. Aquí solo va lo propio de esta skill.

---

# Proceso

## Paso 1 — Leer antes de tocar

1. **Notas del atleta** (Perfil del plan vigente, Atleta y Configuración),
   localizadas según la "Plantilla de las notas del atleta". Sin Perfil del plan,
   decirlo y proponer `/iniciar-plan`.
2. **Catálogos y referencias**: la rutina base, los niveles de ejecución, la
   modulación y las cantidades de nutrición salen de los documentos, no de la
   memoria.
3. **Eventos reales** del rango con `get_events`: identificadores, fechas, tipos y
   contenido. Nunca editar un evento cuyo contenido no se haya leído en esta
   conversación.
4. **Notas semanales y de descanso** del rango: es donde suelen esconderse las
   incoherencias.

Si el MCP no está disponible, decirlo y no inventar datos.

## Paso 2 — Proponer y esperar aprobación

La propuesta incluye qué sesiones se tocan (día y nombre), qué cambia y por qué,
qué se crea y qué se queda igual, y las decisiones discutibles señaladas como
tales. Solo se escribe tras una aprobación clara; "vale", "lo veo bien" o "tiene
sentido" no bastan.

Si el volumen de cambios no cabe en un turno, trocear por semanas o fases y
acordar el reparto antes de empezar.

## Paso 3 — Escribir

Aplicando todas las "Reglas de escritura" y las referencias que toquen (índice
abajo). Antes de enviar: `rc.py cuadre` si cambian kilómetros de una semana y
`rc.py validar` con cada texto.

## Paso 4 — Verificar e informar

Releer y comprobar según "Verificación". Informar de lo escrito y lo pendiente;
si algo falló, decirlo en la misma respuesta.

## Coherencia con el resto del calendario

Al cambiar una sesión, revisar y proponer actualizar en la misma operación:

- **La nota semanal** de esa semana, si anuncia algo que ya no es cierto.
- **Otras descripciones** que se refieran a la sesión cambiada.
- **La nota del atleta que lo contenga**, si el cambio es permanente (día,
  duración, rutina y nivel de pliometría en el Perfil del plan; material y salud
  en la nota Atleta). Un ajuste de sesiones de una semana no toca ninguna; si
  cambia el **objetivo de kilómetros** de una semana, sí: se edita su fila del
  Perfil del plan en la misma operación que su nota semanal.
- **La nota `[RC] Rutinas de referencia`**, si el cambio afecta a las rutinas.
- **Las notas de descanso** de los días afectados.
- **La pauta de avituallamiento**, si cambia la duración o el ritmo de la sesión
  y con ello su necesidad (apartado "Qué sesiones llevan pauta" de la referencia de nutrición).

Si cambian los productos o la tolerancia de la nota Atleta, proponer recalcular la pauta
de las sesiones y carreras futuras que la lleven, en una sola operación.

El Perfil del plan es la referencia del plan, incluida su estructura (fechas,
ciclos, fases y objetivo de cada semana). Si una sesión o una nota lo contradice,
prevalece el Perfil del plan y se avisa.

## Reordenar una semana por una carrera

Cuando una carrera cae en un día de gimnasio no basta con mover la sesión un día.
Por este orden:

1. La carrera no se compromete: nada de fuerza pesada de piernas en las 48 h
   previas ni pliometría en las 72 h previas.
2. La tirada larga siguiente tampoco: su víspera, Tren superior o sin gimnasio.
3. Se respetan las reglas de colocación del catálogo (A tras la calidad, B lejos de
   ella, 72 h entre ambas).

Si no cabe una sesión, es preferible **suprimirla o reducirla esa semana** antes
que colocarla donde estorbe, y decirlo en la propuesta.

## Criterio de contenido

- La rutina es la **registrada en el Perfil del plan**, modulada por fase, distancia y
  nivel de ejecución según el catálogo. Nunca se copia al calendario.
- El nivel de ejecución (Completa, Reducida, Mínima, Suprimida) lo decide la
  situación real de la semana; la sesión se registra ya recortada.
- Las precauciones de salud de la nota Atleta se aplican siempre; algunas ascienden un
  hueco a núcleo.
- Sin ejercicios nuevos ni progresiones en las dos semanas previas a la carrera A.
- Ante dolor activo o lesión: no progresar carga y recomendar valoración
  profesional.

---

# Reglas de escritura

Las reglas comunes están aquí. Las de cada tipo de escritura viven en
`references/escritura/` de la raíz del plugin y se leen **antes de escribir ese tipo**, no todas a la vez. Otras
skills citan estas reglas por el nombre de su sección: el índice dice en qué
archivo está cada una.

| Sección | Archivo | Leer antes de escribir |
|---|---|---|
| Principios generales, Los dos campos de descripción, La duración, Unidades, Verificación | este archivo | cualquier cosa |
| Sesiones de carrera (pasos por distancia, Objetivo de ritmo de cada paso, Congelación, Cuadre semanal, texto, zapatillas) | `escritura/sesiones-de-carrera.md` | una sesión de carrera |
| Nutrición e hidratación (qué lleva pauta, cálculo, texto, campo `carbs_per_hour`) | `escritura/nutricion.md` | una sesión o carrera con pauta |
| Sesiones de fuerza | `escritura/fuerza.md` | una sesión de fuerza o movilidad |
| Carreras (eventos A, B y C), Estrategia ya escrita | `escritura/carreras.md` | la descripción de una carrera |
| Nota semanal, Notas de día sin sesión, Nota de rutinas de referencia | `escritura/notas.md` | cualquier nota |
| Scripts: validar, cuadre, cruce, zapatillas, nota, marcas, riegel, pauta, ref | `escritura/scripts.md` | la primera vez que se use `rc.py` en la conversación |


## Principios generales

- **Editar, nunca recrear**: `edit_workout` sobre el identificador existente para
  cambiar nombre, texto, fecha o estructura. `push_workout` solo para lo que no
  existe.
- **`tags: []`** en toda creación o edición, salvo que el atleta pida la etiqueta
  automática.
- **Mover de día** es cambiar la fecha del evento existente, nunca crear otro y
  dejar el viejo huérfano.
- **Título coherente**: si cambia el contenido, revisar el nombre. Un título que
  anuncia minutos cuando los pasos van en kilómetros, o un nombre de sesión
  antiguo, desinforma.
- **Redacción como decisión de partida**: todo texto del calendario (sesiones,
  carreras, notas semanales y notas de día sin sesión) se lee como si el plan
  se hubiera diseñado así desde el principio. Nunca se menciona que algo cambió,
  se retiró, se movió o se corrigió: ni "ya no es carrera B", ni "se retira el
  rodaje", ni "adelantado desde el sábado", ni "el plan original subía", ni
  "esta vez sí", ni "movida desde el jueves", ni "en lugar de lo previsto". Se
  describe lo que hay y su motivo ("el viernes no se corre, para que la descarga
  sea real"). Las comparaciones que describen la progresión del entrenamiento
  sí caben ("tres bloques en lugar de dos", "kilómetro y medio más que el tempo
  anterior"). La historia de los cambios vive en la conversación, no en el
  calendario. Al editar un texto, revisar también que no
  quede lenguaje de corrección de ediciones anteriores.

## Los dos campos de descripción

`description` (estructura de pasos) y `description_raw` (texto) se sobrescriben de
forma independiente:

- Enviar solo `description_raw` **borra los pasos**: la sesión de carrera pierde
  sus kilómetros y deja de llegar ejecutable al reloj.
- Enviar solo `description` **borra el texto**.

En sesiones con pasos, **enviar siempre los dos juntos**, aunque el cambio sea de
redacción. Las notas y las carreras llevan solo `description_raw`.

## La duración, en su propia llamada

`duration_seconds` enviado en la misma llamada que cualquiera de los dos campos de
descripción se graba como **0 sin devolver error**. Primero texto y pasos; después
la duración en una segunda llamada, con `duration_seconds` como único campo.

## Unidades: nunca abreviadas en el texto

Intervals.icu analiza la descripción entera buscando pasos y reconoce las
abreviaturas de unidad (`km`, `m`, `mtr`, `s`, `w`) como el objetivo de uno. Una
frase como "semana de 60 km" en el texto de una sesión de fuerza se convierte en un
paso de 60 kilómetros: la sesión pasa a durar horas y a computar esa distancia.

Por eso, en todo texto libre:

- La unidad va con todas las letras y la cifra en número: "60 kilómetros", "40
  minutos". Nunca "sesenta kilómetros": lo que rompe el análisis es la abreviatura,
  no el número.
- Incluye el formato pegado de las carreras: `10K` se escribe "10 kilómetros".
- La información no se borra al corregir: "tras el 10K de la ciudad" pasa a "tras
  los 10 kilómetros de la ciudad", no a "tras la carrera".
- Las series (`4x8`, `3x30"`) no dan problema.
- La única abreviatura permitida es la del paso estructurado.

En las notas se aplica igual, para que el texto sobreviva si el evento cambia de
tipo.

## Herramientas

`$RAIZ/scripts/rc.py` (uso en `references/escritura/scripts.md`):

- **`validar`**: con cada texto antes de enviarlo. Un texto con errores no se
  escribe; los avisos se revisan.
- **`cuadre`**: antes de escribir una semana o de cambiar kilómetros de una
  sesión, contra el objetivo de la semana.
- **`pauta`**: para repartir las tomas de una sesión o carrera con pauta.

Si el script no está disponible, se aplican las reglas a mano y se dice.

## Verificación

Antes de escribir, `rc.py validar` sin errores en cada texto. Tras cualquier
escritura, releer con `get_events` y comprobar evento a evento:

- `name`, `type` y fecha correctos.
- `duration_minutes` el previsto, y no 0, 1 ni nulo.
- El texto sigue presente.
- **Carrera**: conserva sus kilómetros y sus pasos, y la suma semanal cuadra.
- **Fuerza**: sin distancia asignada (si aparecen kilómetros, el texto tiene una
  unidad abreviada) y con un único paso de duración, sin objetivo de FC.
- **Avituallamiento**: `carbs_per_hour` con el valor previsto en las sesiones y
  carreras con pauta (0 o nulo en las demás), y los pasos sin pasos extra creados
  por el párrafo de avituallamiento.
- **Notas**: título, fecha y texto correctos. En las notas semanales, las líneas
  de plan, semana, fase y tipo, el título y el objetivo coinciden con la
  cabecera y la fila del Perfil del plan, y el círculo y el `color` del evento son los de
  su fase.
- **Notas del atleta**: en cada una que se editó, la versión y la fecha
  subieron y las tablas siguen completas.

Una respuesta de éxito del MCP no basta: hay al menos dos fallos que devuelven
éxito sin grabar lo pedido. Si la verificación falla, corregir y verificar de nuevo
antes de informar.