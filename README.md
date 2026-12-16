# Running Coach

Entrenador personal de running basado en datos reales. Lee tu historial de
Intervals.icu, te entrevista una vez (disponibilidad, objetivo, salud, material,
preferencias), diseña contigo la estructura de tu plan hasta tu carrera
objetivo, la audita con criterio experto y la construye y mantiene semana a
semana: sesiones de carrera, fuerza, pautas de avituallamiento, notas semanales,
análisis de cumplimiento y, si lo quieres, un dashboard para una pantalla fija.

Soporta **5K, 10K, 21K y 42K** en niveles Principiante, Intermedio y Avanzado, y
bloques sin carrera objetivo (base, vuelta a la actividad, mantenimiento). Nada se
escribe en tu calendario sin tu aprobación explícita.

---

## Requisitos

### Cuentas y conexiones

| Elemento | Para qué | Obligatorio |
|---|---|---|
| Cuenta de Intervals.icu | Calendario, historial y métricas | Sí |
| MCP de Intervals.icu con permisos de **lectura y escritura**: un conector remoto o un servidor MCP local en la app de escritorio de Claude (ver "MCP remoto o local") | Conexión entre Claude e Intervals.icu. Solo con lectura, no se puede registrar nada | Sí |
| Cuenta de Claude con Proyectos, plugins y ejecución de código | Alojar Running Coach | Sí |
| Conector meteorológico (por ejemplo, AccuWeather) o búsqueda web | Previsión en `/siguiente-semana` y en el dashboard. Sin ellos, la semana se planifica sin ajuste por clima | Recomendado |
| Reloj con su plataforma (Garmin, Coros, Suunto, Polar…) | Registrar entrenamientos y recibir los planificados | Recomendado |
| Artefactos de Claude y tareas programadas | El dashboard (`/actualizar-dashboard`) y la propuesta semanal automática. Con un MCP local, las tareas programadas necesitan el ordenador encendido | Opcional |

### MCP remoto o local

- **Remoto** (un servicio de terceros que conecta tu cuenta de Intervals.icu):
  funciona desde cualquier dispositivo y en las tareas programadas sin depender
  de tu ordenador, pero dependes de ese servicio.
- **Local** (un servidor MCP que corre en tu ordenador, dentro de la app de
  escritorio de Claude): no dependes de terceros, pero Intervals.icu solo está
  accesible mientras ese ordenador esté encendido, con la app de escritorio
  abierta y conectado. Eso afecta a dos cosas:
  - **Desde el móvil o la web**, el chat llega a Intervals.icu a través de tu
    ordenador. Si está apagado o dormido, Claude no puede leer ni escribir.
  - **Las tareas programadas** (el dashboard) se ejecutan en ese ordenador. Si
    está apagado a la hora prevista, esa actualización no se hace; se recupera en
    la siguiente.

### Configuración de Intervals.icu antes de empezar

1. **Plataforma del reloj conectada directamente** a Intervals.icu. Evita usar
   Strava como única fuente: sus actividades llegan con datos recortados y el
   análisis pierde calidad.
2. **Envío de entrenamientos planificados al reloj** activado en la conexión con
   tu plataforma, si quieres que las sesiones lleguen al reloj.
3. **Ritmo umbral y FC de umbral** configurados en los ajustes de carrera.
   Todas las sesiones se escriben relativas al umbral (zona o porcentaje): sin
   él, los pasos no tienen referencia. Si no lo conoces, pon una estimación y
   `/iniciar-plan` la revisa contigo.
4. **Peso** registrado. Las pautas de comida previa, recuperación y cafeína se
   calculan por kilo.
5. **Carreras** que quieras correr, creadas en el calendario con su categoría
   (A, B o C) y con el nombre que quieras ver en el dashboard. Si dudas cuál
   ponerles, `/iniciar-plan` te lo pregunta.
6. **Zapatillas** dadas de alta como material, con sus recordatorios de cambio
   si quieres avisos de desgaste.
7. A ser posible, **unas semanas de historial**. Sin él, el punto de partida se
   estima con lo que declares.

No hace falta ningún plan creado en Intervals.icu: la estructura del plan la
diseña `/iniciar-plan` y vive en el Perfil.

---

## Conceptos

| Concepto | Qué es |
|---|---|
| **Plan** | El bloque de entrenamiento hasta una carrera A. Empieza el lunes siguiente a la carrera A anterior y termina con la suya. Un año puede tener varios |
| **Ciclo** | Tramo de un plan que prepara una carrera con su propio pico. Un plan sencillo tiene uno solo |
| **Fase** | Recuperación, Base, Desarrollo o Pico |
| **Tipo de semana** | Progresión, Descarga, Recuperación, Taper o Carrera |

Detalle en `references/03-configuraciones-por-distancia.md`, sección 2.

---

## Contenido del plugin

| Carpeta | Qué hay |
|---|---|
| `skills/` | Las seis skills (tabla de abajo) |
| `core/` | `reglas-comunes.md` (reglas que aplican todas las skills) y `mcp-adaptador.md` (qué herramienta del MCP hace cada operación) |
| `references/` | Documentos 01 a 06 y las reglas de escritura por tipo (`escritura/`). Se leen por secciones con `rc.py ref` |
| `scripts/` | `rc.py` (cálculos y validador), `dashboard.py` (datos del dashboard), `icu.py` (núcleo común y adaptador del MCP) y `quitar_fondo.py` |
| `project/` | `instrucciones.md`, el texto para las instrucciones del proyecto de Claude |
| `tests/` | Pruebas de los scripts con datos de ejemplo y comprobación de que no hay datos personales |

| Skill | Disparador | Función |
|---|---|---|
| `running-plan` | `/iniciar-plan` | Configuración de un plan: fotografía, entrevista, diseño y auditoría de la estructura, Perfil, rutina y propuesta completa |
| `running-plan-siguiente-semana` | `/siguiente-semana` | Cierre de la semana que termina (con marcas nuevas) y propuesta de la siguiente |
| `running-actualizar-sesion` | `/actualizar-sesion` | Correcciones y migraciones de sesiones; índice de las reglas de escritura |
| `running-analizar` | `/analizar` | Análisis de solo lectura de un día, semana o rango |
| `running-carrera` | `/carrera` | Preparación, reajuste, informe y decisión sobre una carrera |
| `running-actualizar-dashboard` | `/actualizar-dashboard` | Crea y actualiza el Dashboard Running |
| `running-actualizar-tablero` | `/actualizar-tablero` | Crea y actualiza el Tablero de marcas (monitor vertical) |

| Referencia | Función |
|---|---|
| `01-catalogo-sesiones-de-carrera.md` | Tipos de sesión por distancia, nivel y fase; zapatillas por tipo de sesión |
| `02-catalogo-trabajo-complementario.md` | Patrones de fuerza, montajes, sesiones tipo, pliometría, modulación, salud, material y calentamiento |
| `03-configuraciones-por-distancia.md` | Niveles, estructura de un plan, volúmenes, cómputo de carreras, reparto semanal y diseño del volumen |
| `04-plantilla-perfil-del-atleta.md` | Formato, localización y mantenimiento del Perfil |
| `05-referencia-carga-manual-fuerza-movilidad.md` | Estimación manual de la carga de fuerza y movilidad |
| `06-referencia-nutricion-e-hidratacion.md` | Carbohidratos, líquidos, sodio, isotónica, cafeína y recuperación |

Los catálogos 01 y 02 y la referencia 06 son ampliables sin tocar las skills.

---

## Montaje

1. Instalar el plugin `running-coach` en tu cuenta de Claude y comprobar que
   sus seis skills quedan **activadas**.
2. Crear un proyecto en Claude llamado **Running Coach** y pegar
   `project/instrucciones.md` en sus instrucciones. No hace falta subir
   documentos: las referencias van dentro del plugin.
3. Conectar el MCP de Intervals.icu con **lectura y escritura**:
   - **Remoto**: añadirlo como conector, autorizarlo con tu cuenta de
     Intervals.icu y comprobar que está activo en los chats del proyecto.
   - **Local**: instalar el servidor MCP en la app de escritorio de Claude con la
     clave de API de Intervals.icu (ajustes de Intervals.icu, apartado de
     desarrollador) y tu identificador de atleta. Para usarlo desde el móvil, el
     ordenador tiene que quedar encendido con la app abierta.
   Si tu MCP no es el de referencia, revisa `core/mcp-adaptador.md`.
4. Activar la ejecución de código y, si los tienes, un conector meteorológico o
   la búsqueda web.
5. Completar la configuración de Intervals.icu de la sección Requisitos.
6. Comprobar la conexión: en un chat del proyecto, pedir por ejemplo "léeme mis
   últimas actividades de Intervals.icu".
7. Ejecutar `/iniciar-plan`.

---

## Desarrollo

- Cada cambio del marco se hace en el repositorio, pasa `tests/test_scripts.sh`
  y se anota en `CHANGELOG.md` con su versión, que también sube en
  `.claude-plugin/plugin.json`.
- Empaquetado: `zip -r running-coach.plugin . -x ".git/*" "tests/*" ".datos-personales"`.
- El repositorio no contiene datos de ningún atleta. `tests/sin_datos_personales.py`
  lo comprueba; los términos privados de quien mantiene el repositorio van en
  `.datos-personales`, que no se sube.

---

## Antes de `/iniciar-plan`

La entrevista es larga y solo se hace una vez por plan. Ten a mano:

- **Disponibilidad**: días en que puedes correr y cuánto tiempo, día preferido
  para la tirada larga y para la calidad, y periodos en que no podrás entrenar.
- **Carreras**: nombre, fecha, distancia, prioridad (A, B o C) y objetivo de
  tiempo o forma de correrla.
- **Salud**: lesiones o molestias de los últimos años y su estado actual.
- **Gimnasio**: días y duración que puedes dedicar a la fuerza, material
  disponible, experiencia con cargas, ejercicios que no quieras hacer y si
  introducirás tú a mano la carga de esas sesiones en Intervals.icu.
- **Zonas**: si mandan las zonas de Intervals.icu o las de tu reloj.
- **Zapatillas**: modelos que usas y kilómetros aproximados de cada par.
- **Nutrición**: geles, isotónica, sales o recuperador que uses, con su etiqueta
  (carbohidratos, sodio y cafeína por unidad); cuánto toleras por hora, si lo
  has probado; tasa de sudor, si la has medido (peso perdido, distancia,
  líquido bebido y condiciones); intolerancias o dieta.
- **Entorno**: ciudad o zona donde entrenas (para el clima) y terreno habitual.
- **Preferencias**: tipos de sesión que no quieras, datos que no deban usarse en
  el análisis (por ejemplo, el sueño) y unidades.
- **Dashboard**: si quieres un panel para una pantalla fija. Las fotos de tus
  zapatillas, sobre fondo claro, si quieres verlas en él.

Lo que no sepas queda como "no confirmado" y se pregunta más adelante. Las
marcas personales no hace falta llevarlas: se calculan de tu historial.

---

## Uso

| Cuándo | Comando |
|---|---|
| Al empezar un plan (primera vez, o tras la carrera A) | `/iniciar-plan` |
| Cada semana, cualquier día | `/siguiente-semana` |
| Corregir, mover o migrar sesiones | `/actualizar-sesion` |
| Revisar un día, semana o rango | `/analizar` |
| De 2 a 5 días antes de una carrera, para preparar objetivo, estrategia y avituallamiento | `/carrera` |
| El día de la carrera, si cambia el tiempo o las sensaciones | `/carrera` |
| Después de una carrera, para el informe y las lecciones | `/carrera` |
| Al apuntarte a una carrera nueva o dudar cómo correr una C | `/carrera` |
| Crear el dashboard, actualizarlo fuera de hora o cambiar una foto | `/actualizar-dashboard` |
| Crear o actualizar el Tablero de marcas | `/actualizar-tablero` |
| Dudas puntuales | Preguntar directamente |

Toda escritura en el calendario requiere una confirmación clara ("sí",
"adelante", "regístralo"). "Vale" u "ok" no cuentan.

La descripción que prepara `/carrera` es la estrategia vigente de esa carrera:
`/siguiente-semana` y `/actualizar-sesion` no la reescriben, solo ajustan su
cómputo semanal o su avituallamiento si cambia el escalón. El dashboard la usa en
la víspera y el día de la carrera.

**Propuesta semanal automática** (opcional): una tarea programada el domingo
puede ejecutar `/siguiente-semana` hasta la propuesta, sin escribir nada, y
avisarte con un resumen. La revisas en esa misma sesión y la registras con tu
confirmación. Con un MCP local, necesita el ordenador encendido.

El dashboard se actualiza solo con sus tareas programadas (el horario consta en
el Perfil) o cuando lo pides, y gasta lo mínimo: un script calcula todo con los
datos leídos y, si no hay nada nuevo, la ejecución termina sin publicar. El Perfil
solo se relee cuando cambia la nota semanal, y el resultado de una carrera
aparece en la primera actualización tras sincronizarla. Las demás skills no lo
actualizan al escribir. Conviene que el texto de esas tareas pida una
notificación cuando la ejecución no pueda leer Intervals.icu o no publique el
dashboard. Con un MCP local, si el ordenador está apagado, la ejecución no llega
a arrancar ni avisa; el panel se pone al día en la siguiente y, mientras tanto,
muestra en rojo cuánto tiempo lleva sin actualizarse.

---

## Arquitectura

- **Marco** (skills y documentos): metodología genérica, sin ningún dato de un
  corredor concreto.
- **Scripts** (`rc.py` y `dashboard.py`, en `scripts/`, con el núcleo común
  `icu.py`): los cálculos que siempre se
  resuelven igual (marcas personales, cruce de lo planificado con lo realizado,
  cuadre de kilómetros, predicción de Riegel, reparto de tomas y los datos del
  dashboard) y un validador de las reglas mecánicas de escritura, que se pasa a
  cada texto antes de enviarlo a Intervals.icu. Claude interpreta y decide; el
  script calcula. Solo usan Python estándar.
- **Perfil** (nota `[RC] Perfil del atleta` en Intervals.icu, en el lunes de
  inicio del plan): todo lo que cambia de un corredor a otro, incluida la
  estructura de su plan con los kilómetros de cada semana, su rutina de fuerza,
  sus productos de nutrición con su contenido y su tolerancia, sus marcas
  personales, su configuración del dashboard y sus preferencias.
- **Rutinas de referencia** (nota `[RC] Rutinas de referencia`, junto al Perfil):
  la rutina del atleta desarrollada para consultarla desde Intervals.icu.
- **Notas semanales** (una por semana, en su lunes): plan, fase, tipo de semana,
  objetivo y, al cerrarla, su cumplimiento. Son el seguimiento del plan en el
  propio calendario.
- **Dashboard Running** (opcional): un artefacto de Claude que solo lee de
  Intervals.icu y del Perfil. Nada de salud, sueño ni peso aparece en él.

Intervals.icu solo guarda datos del atleta; el historial de cambios del marco vive
en `CHANGELOG.md` y en el repositorio.

Configurar un corredor nuevo no requiere editar nada: basta `/iniciar-plan`. Como el
Perfil vive en Intervals.icu, sobrevive entre conversaciones. Cada plan conserva
su Perfil archivado, para que `/analizar` interprete fechas antiguas con la
configuración de entonces; las marcas personales y la configuración estable pasan
al Perfil siguiente. Detalle en la plantilla del Perfil.

El objetivo semanal de Intervals.icu (el total planificado de cada semana) es
opcional: el MCP no puede escribirlo, así que si lo quieres ver allí lo
introduces tú a mano con la cifra que te da Claude.

---

## Aviso técnico

Intervals.icu recalcula la duración de un evento a partir de sus pasos cada vez que
se guarda. Por eso cada sesión de fuerza lleva un único paso con la duración y sin
objetivo de pulsaciones; su texto no incluye la rutina ni unidades abreviadas, que
el calendario convertiría en pasos. Si editas una de estas sesiones a mano, revisa
que el paso siga presente.

Los ritmos de las sesiones de carrera se escriben relativos al umbral (zona de
ritmo o porcentaje del umbral), de modo que se ajustan solos al cambiarlo en
Intervals.icu. Cámbialo **con fecha de vigencia**, para no recalcular el
histórico de carga. Solo los ritmos fijados por decisión, como el ritmo maratón,
van en horquilla explícita. Las sesiones ya enviadas al reloj hay que
resincronizarlas. Reglas completas en `running-actualizar-sesion`.

Las sesiones con pauta de avituallamiento llevan además el campo de
carbohidratos por hora de Intervals.icu. La pauta se calcula en nutrientes con la
referencia 06 y se traduce a los productos del Perfil: si cambias de producto,
actualiza el Perfil y pide que se recalculen las sesiones futuras.

El MCP de Intervals.icu no da el trazado GPS de las actividades: el dashboard
muestra los parciales por kilómetro de las carreras, pero no el mapa del
recorrido.

---

## Privacidad

El Perfil guarda en una nota de tu calendario de Intervals.icu datos de salud,
peso, nutrición y preferencias. Tenlo en cuenta si compartes tu calendario o tu
cuenta con otras personas o aplicaciones. El dashboard es privado mientras no lo
compartas, y no muestra datos de salud. Con un MCP local, la clave de API de
Intervals.icu queda guardada en tu ordenador: no la compartas ni la subas al
proyecto.

---

## Límites

Running Coach no sustituye a un profesional médico ni a un entrenador presencial.
Ante dolor activo, lesión o síntomas persistentes, recomienda valoración
profesional y no progresa carga.
