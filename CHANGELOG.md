# Historial del marco

Historial de cambios de Running Coach (skills, scripts y referencias). Nunca se
registra en Intervals.icu: allí solo viven datos del atleta.

| Versión | Fecha | Cambios |
|---|---|---|
| Sin publicar | — | — |
| 1.0.0 | 2026-12-16 | Primera versión: las 6 skills en un plugin. Reglas comunes en `core/reglas-comunes.md`. Scripts compartidos en la raíz, sin búsquedas por el disco. Adaptador del MCP (`core/mcp-adaptador.md` y `scripts/icu.py`). Referencias 01–06 dentro del plugin, leídas por secciones con `rc.py ref`. Descripciones de skills a la mitad. `/siguiente-semana` reutiliza una propuesta de menos de 36 horas; `/analizar` toma el cumplimiento de la nota de una semana cerrada. Formato de la nota semanal solo en `escritura/notas.md`. Pruebas de los scripts y comprobación automática de que no hay datos personales. Marcas personales por metros, como Strava: `rc.py marcas` estima por kilómetros completos y lista en `a_afinar` las candidatas al top 3; el nuevo `rc.py tramo` las mide al segundo con `get_interval_intensity_stats` por distancia, y `marcas --afinadas` da el top 3 definitivo. Las marcas de una carrera llevan el nombre del evento RACE A, B o C (`--carreras`) en lugar del de la actividad. Las marcas ya registradas por kilómetros se vuelven a medir en la siguiente revisión. Nueva skill `/actualizar-tablero`: Tablero de marcas a pantalla completa para un monitor vertical, alimentado por "Marcas personales" del Perfil con `rc.py tablero`; se actualiza solo cuando `/siguiente-semana`, `/carrera` o `/iniciar-plan` registran una nueva mejor marca |
