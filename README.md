<div align="center">

# 🏃 Running Coach

**Tu entrenador personal de running, con tus datos reales de Intervals.icu.**

Diseña tu plan hasta tu carrera objetivo, lo mantiene semana a semana, analiza cómo vas y prepara cada carrera contigo.

![Versión](https://img.shields.io/badge/versión-1.0.0-blue)
![Distancias](https://img.shields.io/badge/distancias-5K%20·%2010K%20·%2021K%20·%2042K-orange)
![Intervals.icu](https://img.shields.io/badge/datos-Intervals.icu-red)
![Claude](https://img.shields.io/badge/plugin-Claude-8A63D2)

[✨ Qué hace](#-qué-hace) · [🚀 Empezar](#-empezar-en-5-pasos) · [🧭 Comandos](#-comandos) · [❓ Preguntas](#-preguntas-frecuentes)

</div>

---

## ✨ Qué hace

Running Coach lee tu historial de Intervals.icu y te entrevista **una sola vez**: disponibilidad, objetivo, salud, material y preferencias. Con eso diseña contigo la estructura de tu plan, la revisa con criterio experto y luego la construye y la mantiene cada semana.

| | |
|---|---|
| 📅 **Plan a medida** | Desde hoy hasta tu carrera objetivo, por fases y con el volumen de cada semana |
| 🏃 **Sesiones de carrera** | Con ritmos relativos a tu umbral, que se ajustan solos cuando mejoras |
| 🏋️ **Fuerza y movilidad** | Tu rutina de gimnasio integrada en la semana, con progresión y descargas |
| 📝 **Notas semanales** | Fase, objetivo y, al cerrar la semana, cómo fue el cumplimiento |
| 📊 **Análisis** | Lo planificado frente a lo realizado: volumen, carga, fatiga, zapatillas y marcas |
| 🏁 **Preparación de carreras** | Objetivo realista, estrategia, avituallamiento, víspera y calentamiento |
| 🖥️ **Dashboard de pared** | Opcional: un panel para una pantalla fija con tu semana y tus carreras |
| 🏆 **Tablero de marcas** | Opcional: tus mejores marcas a pantalla completa en un monitor vertical |

**Distancias:** 5K, 10K, 21K y 42K · **Niveles:** Principiante, Intermedio y Avanzado · **También:** bloques sin carrera objetivo (base, vuelta a la actividad, mantenimiento).

> [!IMPORTANT]
> 🔒 **Nada se escribe en tu calendario sin tu permiso.** Claude lee y propone libremente, pero para crear, cambiar o borrar algo necesita un "sí", "adelante" o "regístralo". Un "vale" u "ok" no cuenta.

---

## 🚀 Empezar en 5 pasos

1. **🧩 Instala el plugin** `running-coach` en tu cuenta de Claude y comprueba que sus siete skills están activadas.
2. **📁 Crea un proyecto** en Claude llamado *Running Coach* y pega el contenido de [`project/instrucciones.md`](project/instrucciones.md) en sus instrucciones. No hace falta subir documentos.
3. **🔌 Conecta Intervals.icu** con un MCP con permisos de **lectura y escritura** (ver [¿Remoto o local?](#-mcp-remoto-o-local)). Activa también la ejecución de código y, si los tienes, un conector del tiempo o la búsqueda web.
4. **⚙️ Prepara Intervals.icu** con la [lista de comprobación](#️-prepara-intervalsicu) de más abajo.
5. **✅ Prueba la conexión** pidiendo en un chat del proyecto *"léeme mis últimas actividades de Intervals.icu"* y, si responde, lanza **`/iniciar-plan`**.

---

## 📋 Requisitos

| | Elemento | Para qué | |
|---|---|---|---|
| 📈 | Cuenta de **Intervals.icu** | Calendario, historial y métricas | **Obligatorio** |
| 🔌 | **MCP de Intervals.icu** con lectura y escritura | Que Claude pueda leer y escribir en tu calendario. Solo con lectura, no puede registrar nada | **Obligatorio** |
| 🤖 | Cuenta de **Claude** con proyectos, plugins y ejecución de código | Donde vive Running Coach | **Obligatorio** |
| ⌚ | **Reloj** con su plataforma (Garmin, Coros, Suunto, Polar…) | Registrar entrenamientos y recibir los planificados | Recomendado |
| 🌦️ | Conector del tiempo (p. ej. AccuWeather) o búsqueda web | Ajustar la semana y el dashboard al clima | Recomendado |
| 🖥️ | Artefactos y tareas programadas de Claude | El dashboard y la propuesta semanal automática | Opcional |

### 🔌 MCP remoto o local

| | ☁️ Remoto | 💻 Local |
|---|---|---|
| **Qué es** | Un servicio de terceros conectado a tu cuenta de Intervals.icu | Un servidor MCP en tu ordenador, dentro de la app de escritorio de Claude |
| **Desde el móvil o la web** | ✅ Siempre disponible | ⚠️ Solo con el ordenador encendido y la app abierta |
| **Tareas programadas** | ✅ Funcionan sin tu ordenador | ⚠️ Si el ordenador está apagado, esa ejecución se pierde y se recupera en la siguiente |
| **Dependencia** | Del servicio externo | Ninguna externa; tu clave de API queda en tu ordenador |

> [!TIP]
> Si usas un MCP distinto del de referencia, revisa [`core/mcp-adaptador.md`](core/mcp-adaptador.md): ahí está qué herramienta hace cada operación.

---

## ⚙️ Prepara Intervals.icu

- [ ] ⌚ **Plataforma del reloj conectada directamente** a Intervals.icu. Evita Strava como única fuente: sus actividades llegan con datos recortados.
- [ ] 📲 **Envío de entrenamientos al reloj** activado en esa conexión, si quieres recibir las sesiones en la muñeca.
- [ ] 🎯 **Ritmo umbral y FC de umbral** en los ajustes de carrera. Todas las sesiones se escriben relativas a ellos; si no los conoces, pon una estimación y `/iniciar-plan` la revisa contigo.
- [ ] ⚖️ **Peso** registrado. Las pautas de comida, recuperación y cafeína se calculan por kilo.
- [ ] 🏁 **Tus carreras** en el calendario, con su categoría (A, B o C) y el nombre que quieras ver en el dashboard.
- [ ] 👟 **Zapatillas** dadas de alta como material, con recordatorios de cambio si quieres avisos de desgaste.
- [ ] 📚 **Unas semanas de historial**, si es posible. Sin él, el punto de partida se estima con lo que declares.

No necesitas crear ningún plan en Intervals.icu: lo diseña `/iniciar-plan`.

---

## 🎙️ Antes de `/iniciar-plan`

La entrevista es larga, pero **solo se hace una vez por plan**. Ten a mano:

| | Tema | Qué te va a preguntar |
|---|---|---|
| 🗓️ | **Disponibilidad** | Días y tiempo para correr, día de la tirada larga y de la calidad, periodos sin entrenar |
| 🏁 | **Carreras** | Nombre, fecha, distancia, prioridad (A, B o C) y objetivo |
| 🩺 | **Salud** | Lesiones o molestias de los últimos años y cómo están ahora |
| 🏋️ | **Gimnasio** | Días y duración, material, experiencia con cargas, ejercicios que prefieras evitar |
| 📐 | **Zonas** | Si mandan las de Intervals.icu o las de tu reloj |
| 👟 | **Zapatillas** | Qué pares tienes en Intervals.icu y para qué usas cada uno |
| 🍌 | **Nutrición** | Geles, isotónica, sales o recuperador (con su etiqueta), tolerancia por hora, tasa de sudor e intolerancias |
| 🌍 | **Entorno** | Dónde entrenas (para el clima), a qué hora sueles salir y el terreno habitual |
| ⚙️ | **Preferencias** | Sesiones que no quieres y unidades |
| 🖥️ | **Dashboard** | Si lo quieres y, si te apetece, fotos de tus zapatillas sobre fondo claro |

> [!NOTE]
> Lo que no sepas queda como "no confirmado" y se pregunta más adelante. Tus **marcas personales** no hace falta llevarlas: se calculan de tu historial.

---

## 🧭 Comandos

| Comando | Cuándo usarlo |
|---|---|
| 🚀 **`/iniciar-plan`** | La primera vez, después de tu carrera A o para reestructurar el plan |
| 📅 **`/siguiente-semana`** | Cada semana, cualquier día. Cierra la semana que termina y propone la siguiente |
| ✏️ **`/actualizar-sesion`** | Para corregir, mover o cambiar sesiones ya registradas |
| 📊 **`/analizar`** | Para revisar un día, una semana o un periodo |
| 🏁 **`/carrera`** | De 2 a 5 días antes de una carrera, el mismo día si algo cambia, después para el informe, o al apuntarte a una nueva |
| 🖥️ **`/actualizar-dashboard`** | Para crear el dashboard, actualizarlo fuera de hora o cambiar la foto de una zapatilla |
| 🏆 **`/actualizar-tablero`** | Para crear o actualizar el Tablero de marcas |
| 💬 *Pregunta directamente* | Dudas de forma, fatiga, ritmos, carga, recuperación o nutrición |

### 🔄 Así es una semana típica

```
Domingo   ─►  /siguiente-semana  ─►  Revisas la propuesta  ─►  "regístralo"  ─►  📲 Sesiones en tu reloj
                                                                                        │
Cualquier día  ◄────────────  /analizar · /actualizar-sesion · preguntas  ◄─────────────┘
```

> [!TIP]
> **Propuesta semanal automática (opcional).** Una tarea programada el domingo puede preparar `/siguiente-semana` sin escribir nada y avisarte con un resumen. La revisas y la registras con tu confirmación.

### 🖥️ Dashboard y 🏆 Tablero de marcas

- **Dashboard Running:** se actualiza solo con sus tareas programadas (el horario consta en tu nota de Configuración) o cuando lo pides. Si no hay nada nuevo, no se publica. Si lleva tiempo sin actualizarse, lo indica en rojo. Muestra también tus datos de salud, como el sueño.
- **Tablero de marcas:** tus mejores marcas en maratón, media, 15K, 10K y 5K con dígitos de siete segmentos. Se actualiza cuando `/siguiente-semana`, `/carrera` o `/iniciar-plan` registran una nueva mejor marca, o cuando lo pides. Una marca de los últimos 7 días aparece en amarillo.

Ambos son páginas de Claude: ábrelas en el navegador de tu pantalla y ponlas a pantalla completa.

---

## 🧠 Cómo funciona

```
            ┌──────────────────────┐
            │   🤖 Claude + plugin │  Interpreta y decide
            │   skills · reglas    │
            └─────────┬────────────┘
                      │  🐍 scripts: calculan siempre igual
                      ▼
            ┌──────────────────────┐
            │   📈 Intervals.icu   │  Tus datos, y solo tus datos
            │ notas del atleta ·   │
            │   sesiones · carreras│
            └──────────────────────┘
```

- 🧩 **El plugin** contiene la metodología, genérica y sin datos de ningún corredor.
- 🐍 **Los scripts** hacen los cálculos que siempre se resuelven igual: marcas personales, cumplimiento, kilómetros, predicciones, reparto de tomas y datos del dashboard. Claude interpreta; el script calcula.
- 👤 **Tus notas del atleta** viven en tu calendario de Intervals.icu, cada cosa en la suya: `[RC] Perfil del plan` (uno por plan: objetivo, carreras, estructura y rutina), `[RC] Atleta` (salud, umbral, marcas, zapatillas, nutrición y preferencias) y `[RC] Configuración` (zonas, unidades, clima y dashboard). Las dos últimas acompañan siempre al plan vigente. Como viven en Intervals.icu, **sobreviven entre conversaciones** y no dependen de ningún chat.
- 📝 **Las notas semanales** son el seguimiento del plan en tu propio calendario.

<details>
<summary>📖 <b>Vocabulario del plan</b></summary>

| Concepto | Qué es |
|---|---|
| **Plan** | El bloque de entrenamiento hasta una carrera A. Empieza el lunes después de la anterior y termina con la suya |
| **Ciclo** | Tramo de un plan que prepara una carrera con su propio pico. Un plan sencillo tiene uno |
| **Fase** | Recuperación, Base, Desarrollo o Pico |
| **Tipo de semana** | Progresión, Descarga, Recuperación, Taper o Carrera |

Detalle en [`references/03-configuraciones-por-distancia.md`](references/03-configuraciones-por-distancia.md), sección 2.

</details>

<details>
<summary>⚠️ <b>Detalles técnicos que conviene saber</b></summary>

- **Sesiones de fuerza:** Intervals.icu recalcula la duración de un evento a partir de sus pasos. Por eso cada sesión de fuerza lleva un único paso con la duración. Si la editas a mano, comprueba que el paso sigue ahí.
- **Cambio de umbral:** los ritmos se escriben relativos al umbral, así que se ajustan solos. Cámbialo **con fecha de vigencia** para no recalcular la carga histórica, y vuelve a sincronizar con el reloj las sesiones ya enviadas.
- **Ritmos fijos:** solo los decididos expresamente, como el ritmo maratón, van con horquilla explícita.
- **Avituallamiento:** las sesiones con pauta llevan también los carbohidratos por hora. Si cambias de producto, actualiza tu nota Atleta y pide que se recalculen las sesiones futuras.
- **Objetivo semanal:** el MCP no puede escribir el total semanal de Intervals.icu. Si lo quieres ver allí, introdúcelo a mano con la cifra que te da Claude.
- **Mapa de recorrido:** el MCP no da el trazado GPS. El dashboard muestra los parciales por kilómetro, pero no el mapa.
- **Estrategia de carrera:** la descripción que prepara `/carrera` es la estrategia vigente. Las demás skills no la reescriben.

</details>

---

## ❓ Preguntas frecuentes

<details>
<summary><b>¿Puede Claude cambiar mi calendario sin que me entere?</b></summary>

No. Leer y proponer es libre, pero cualquier cambio en Intervals.icu necesita un "sí", "adelante" o "regístralo" explícito. La única excepción son el dashboard y el tablero, porque no escriben en Intervals.icu.

</details>

<details>
<summary><b>¿Pierdo mi plan si borro un chat o el proyecto?</b></summary>

No. Tus notas del atleta, tus notas semanales y tus sesiones viven en Intervals.icu. Cada plan conserva su Perfil del plan y la nota Atleta guarda el historial de umbrales, así que `/analizar` puede interpretar fechas antiguas con la configuración de entonces.

</details>

<details>
<summary><b>¿Qué pasa si tengo una lesión?</b></summary>

Ante dolor activo, lesión o síntomas que no remiten, Running Coach no progresa la carga y te recomienda una valoración profesional.

</details>

<details>
<summary><b>¿Puedo usarlo sin carrera objetivo?</b></summary>

Sí. `/iniciar-plan` admite bloques de base, vuelta a la actividad o mantenimiento.

</details>

<details>
<summary><b>¿Sirve para otro corredor?</b></summary>

Sí. El plugin no contiene datos de nadie: cada corredor tiene sus propias notas en su Intervals.icu. Basta con lanzar `/iniciar-plan`.

</details>

---

## 🔐 Privacidad

- Tus notas guardan en tu calendario de Intervals.icu datos de **salud, peso, nutrición y preferencias**. Tenlo en cuenta si compartes tu calendario o tu cuenta.
- El **dashboard** es privado mientras no lo compartas. Muestra datos de salud: si lo compartes, quien tenga el enlace los verá.
- Con un **MCP local**, tu clave de API de Intervals.icu queda en tu ordenador: no la compartas ni la subas al proyecto.

> [!CAUTION]
> 🩺 Running Coach **no sustituye** a un profesional médico ni a un entrenador presencial.

---

<details>
<summary>🛠️ <b>Para desarrolladores</b></summary>

### Estructura

| Carpeta | Contenido |
|---|---|
| `skills/` | Las siete skills |
| `core/` | `reglas-comunes.md` (reglas de todas las skills) y `mcp-adaptador.md` (operaciones del MCP) |
| `references/` | Documentos 01 a 06 y reglas de escritura por tipo (`escritura/`), leídos por secciones con `rc.py ref` |
| `scripts/` | `rc.py` (cálculos y validador), `dashboard.py`, `icu.py` (núcleo y adaptador del MCP) y `quitar_fondo.py` |
| `project/` | `instrucciones.md`, el texto de las instrucciones del proyecto |
| `tests/` | Pruebas de los scripts y comprobación de que no hay datos personales |

### Skills

| Skill | Comando | Función |
|---|---|---|
| `running-plan` | `/iniciar-plan` | Fotografía, entrevista, diseño y auditoría de la estructura, notas del atleta, rutina y propuesta completa |
| `running-plan-siguiente-semana` | `/siguiente-semana` | Cierre de la semana (con marcas nuevas) y propuesta de la siguiente |
| `running-actualizar-sesion` | `/actualizar-sesion` | Correcciones y migraciones; índice de las reglas de escritura |
| `running-analizar` | `/analizar` | Análisis de solo lectura |
| `running-carrera` | `/carrera` | Preparación, reajuste, informe y decisión sobre una carrera |
| `running-actualizar-dashboard` | `/actualizar-dashboard` | Dashboard Running |
| `running-actualizar-tablero` | `/actualizar-tablero` | Tablero de marcas |

### Referencias

| Archivo | Contenido |
|---|---|
| `01-catalogo-sesiones-de-carrera.md` | Tipos de sesión por distancia, nivel y fase; zapatillas por tipo de sesión |
| `02-catalogo-trabajo-complementario.md` | Fuerza, pliometría, modulación, salud, material y calentamiento |
| `03-configuraciones-por-distancia.md` | Niveles, estructura del plan, volúmenes y reparto semanal |
| `04-plantilla-notas-del-atleta.md` | Perfil del plan, Atleta y Configuración: formato, localización y mantenimiento |
| `05-referencia-carga-manual-fuerza-movilidad.md` | Carga manual de fuerza y movilidad |
| `06-referencia-nutricion-e-hidratacion.md` | Carbohidratos, líquidos, sodio, cafeína y recuperación |

Los catálogos 01 y 02 y la referencia 06 se pueden ampliar sin tocar las skills.

### Flujo de cambios

- Cada cambio pasa `tests/test_scripts.sh`, se anota en `CHANGELOG.md` y sube la versión en `.claude-plugin/plugin.json`.
- Empaquetado: `zip -r running-coach.plugin . -x ".git/*" "tests/*" ".datos-personales"`.
- El repositorio no contiene datos de ningún atleta. `tests/sin_datos_personales.py` lo comprueba con los términos de `.datos-personales`, que no se sube.

</details>

<div align="center">

Hecho con 🧡 para correr mejor.

</div>
