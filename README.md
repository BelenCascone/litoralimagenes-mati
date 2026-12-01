# Litoral Imágenes · publicaciones de Instagram

Repositorio de trabajo de BC Informática para @litoralimagenes.

- `kit/` (con `kit/img/`, ilustraciones aprobadas por Belén): dibuja las piezas del tablero «Litoral Lab · Contenidos» (`python3 kit/render.py kit/index.html pieza.json salida/`). Carruseles en JPG 1080×1350 y reels en MP4 1080×1920.
- `instagram/<id-de-pieza>/`: los archivos que se publican. Instagram los toma desde el link público de cada archivo.

Solo se suben piezas aprobadas por el Dr. Matías Carrero. Nunca imágenes ni datos de pacientes.

## Publicación automática (Make)

- `calendario/AAAA-MM.json`: qué se publica cada día (19:30, hora de Argentina), con caption y hashtags.
- Estados: `validar` (falta el OK de Matías, no se publica) → `aprobado` (se publica en su fecha) → `publicado`.
- Al pasar una pieza a `aprobado` se suben sus archivos a `instagram/<id>/`. La GitHub Action corre `make/build.py` y deja `make/hoy/<fecha>.json`.
- El escenario de Make «Litoral · Publicar post del día (calendario GitHub)» lee ese archivo todos los días a las 19:28 y publica en la cuenta de Litoral (17841426335527747).
