# spotify-playlist-organizer

Skill para Claude que organiza playlists de Spotify por género, mood, energía, BPM o uso.

## Instalación (claude.ai)
1. Comprime la carpeta `spotify-playlist-organizer/` (con `SKILL.md` dentro).
2. En claude.ai: Settings → Skills → Upload skill (requiere plan pagado).

## Notas
- El conector de Spotify solo permite buscar, crear playlists nuevas (Premium) y guardar o quitar elementos de la biblioteca. No puede leer ni editar el contenido de una playlist existente.
- Con Claude in Chrome sí se puede leer, mover playlists entre carpetas, crear carpetas/playlists y agregar canciones en bloque (ver sección «Spotify web en Chrome» del SKILL.md).
- Para leer una playlist, expórtala a CSV con [Exportify](https://exportify.net) (web gratuita, sin instalación) y sube el archivo.

## Scripts
- `scripts/classify.py`: clasifica un CSV de Exportify por género (reglas de prioridad de la skill, Camelot, energía 1-10, destino `unknown genre` para confianza baja). Uso: `python3 -I scripts/classify.py entrada.csv salida.csv`.
