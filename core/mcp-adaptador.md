# Adaptador del MCP de Intervals.icu

Qué herramienta hace cada operación. Las skills nombran la operación o la
herramienta de esta tabla; si se cambia de MCP, se actualiza esta tabla y el
diccionario `ALIAS` de `scripts/icu.py` (nombres de campo), y nada más.

MCP de referencia: **IcuSync**, conector de Claude en la nube: responde también
en las tareas programadas, sin depender de ningún ordenador encendido.

## Lectura

| Operación | Herramienta | Notas |
|---|---|---|
| Actividades realizadas | `get_training_history` | Solo admite `days` hacia atrás: pedir desde la fecha más antigua hasta hoy y filtrar por fecha. Es un resumen: sin desnivel, clima, parciales ni zonas |
| Detalle de una actividad | `get_activity_detail` | `sections: ["activity", "distance_splits"]` para parciales por kilómetro |
| Eventos del calendario | `get_events` | Sesiones, notas y carreras. Filtrable por categoría (`NOTE`, `WORKOUT`, `RACE_A`, `RACE_B`, `RACE_C`) y rango |
| Notas del atleta (Perfil del plan, Atleta, Configuración) | `get_events` categoría `NOTE` + `rc.py nota` | Si la salida se guarda en archivo, extraer solo las secciones necesarias |
| Umbral, zonas, peso | `get_athlete_profile` | |
| Forma y fatiga | `get_fitness` | |
| Salud | `get_wellness` | Sueño, variabilidad, pulso en reposo, peso, sensaciones |
| Distribución por zonas | `get_training_summary` | |
| Mejores esfuerzos | `get_best_efforts` | Periodo `all` para el oro de las marcas |
| Tramo por metros | `get_interval_intensity_stats` | `range_basis` `distance`, `metric` `pace` y hasta 30 rangos: tiempo exacto de un tramo para las marcas (`rc.py tramo`) |
| Material (zapatillas) | `get_gear` | Km totales y recordatorios de desgaste |

## Escritura (siempre con aprobación y con las reglas de escritura)

| Operación | Herramienta | Notas |
|---|---|---|
| Crear sesión o nota | `push_workout` | Solo para lo que no existe; `tags: []` |
| Modificar, mover o renombrar | `edit_workout` | Sobre el identificador existente; nunca recrear |
| Eliminar | `delete_workout` | Solo con confirmación explícita |
| Comentario en una actividad | `add_activity_comment` | La actividad no se edita |
| Mover una nota del atleta a otra fecha | `edit_workout` | Solo la fecha (Atleta y Configuración, al iniciar un plan) |

Particularidades que afectan a la escritura (descripción y pasos en campos
separados, duración en su propia llamada, unidades abreviadas que crean pasos)
están en la skill `running-actualizar-sesion`, apartados "Los dos campos de
descripción", "La duración, en su propia llamada" y "Unidades".

## Formato de las salidas para los scripts

Los scripts leen archivos JSON con la salida tal como llega (también el
envoltorio `[{"type": "text", "text": ...}]` de un resultado guardado). El
adaptador (`scripts/icu.py`) normaliza los nombres de campo; las pruebas
comprueban que el cruce, las zapatillas y el dashboard dan el mismo resultado
con un formato alternativo.
