# Running Coach: reglas del repositorio

Marco genérico de entrenamiento de running, distribuido como plugin de Claude.
Sin datos de ningún atleta: `tests/sin_datos_personales.py` lo comprueba.

## Ramas y PRs

- `main` es la próxima versión. Nunca se hace push directo a `main`.
- Cada cambio va en su propia rama desde `main` y entra con una PR. El atleta
  revisa y fusiona en GitHub, con "Combinar y fusionar" (squash). Si una PR va
  encima de otra, la de abajo se fusiona primero con "Crear una confirmación de
  fusión".
- Antes de subir, `bash tests/test_scripts.sh` tiene que pasar. La misma prueba
  corre en cada PR (`.github/workflows/pruebas.yml`).
- Si un cambio altera la salida de un script, se actualiza su archivo de
  `tests/esperado/` y se revisa la diferencia.

## Versiones y CHANGELOG

- Versionado semántico: `MAYOR.MENOR.PARCHE`. Parche, correcciones; menor,
  funciones nuevas compatibles; mayor, cambios que obligan a rehacer las notas del atleta o
  cambian el uso de las skills.
- Cada PR añade su línea a la fila "Sin publicar" de `CHANGELOG.md` y **no** toca
  la versión de `.claude-plugin/plugin.json`. Salvo las que solo cambian lo que no
  va en el zip (`CLAUDE.md`, `.github/`, `tests/`): esas no tocan el CHANGELOG.

## Releases

1. PR "Release X.Y.Z": la fila "Sin publicar" pasa a ser `X.Y.Z` con la fecha,
   se deja una fila "Sin publicar" vacía y se sube `version` en
   `.claude-plugin/plugin.json`.
2. Fusionada esa PR, **el atleta** publica la release en GitHub (Releases → Draft
   a new release → etiqueta `vX.Y.Z` sobre `main`), con un resumen de esa
   versión del CHANGELOG como notas, que Claude le prepara. Las sesiones de
   Claude no pueden crear releases.
3. `.github/workflows/release.yml` pasa las pruebas, comprueba que etiqueta,
   `plugin.json` y CHANGELOG coinciden y adjunta `running-coach-X.Y.Z.zip`.
4. El atleta descarga el zip de la release y lo sube a Claude, sustituyendo el
   plugin anterior. Fusionar en `main` no actualiza el plugin instalado.
