---
name: spotify-playlist-organizer
description: Usa esta skill cuando Daniel pida organizar, ordenar, limpiar, deduplicar, agrupar o crear playlists en Spotify por mood, género, energía, BPM o uso (estudio, entreno, set de DJ, casa).
---

# Organizador de playlists en Spotify

## Paso 0: revisa qué puede hacer el conector
Antes de prometer cualquier acción, revisa qué herramientas de Spotify están disponibles en esta sesión.
- Lo verificado en noviembre de 2026: el conector puede **buscar** (incluye las playlists de Daniel), **crear playlists nuevas** desde una descripción (requiere Premium) y **guardar o quitar** elementos de la biblioteca. **No puede** leer las canciones de una playlist existente ni agregar, quitar o reordenar sus canciones.
- Busca **una playlist por consulta** ("my playlist Big Room House"). Si pides varias en una sola búsqueda, el conector puede generar una playlist nueva con IA en lugar de buscar.
- Usa la búsqueda para ubicar la playlist: el resultado trae nombre, dueño, URI y `can_edit_items` (si Daniel puede editarla). No trae las canciones.
- Si no puedes leer las canciones de una playlist, no inventes su contenido. Pide a Daniel que la exporte a CSV con Exportify (ver abajo) y trabaja con ese archivo.
- Si no puedes modificar una playlist, entrega la lista final para que la edite en Spotify, u ofrece crear una playlist nueva con el conector (aclara que el conector elige las canciones desde una descripción y puede no respetar tu lista exacta).
- **Chrome (Claude in Chrome) sí puede** lo que el conector no: leer las canciones de cualquier playlist, crear carpetas y playlists dentro de carpetas, renombrar, mover playlists entre carpetas y agregar canciones en bloque a las playlists de Daniel. Ver «Spotify web en Chrome». No puede arrastrar (el drag & drop del reproductor web no responde), quitar canciones de playlists de otros, ni agregar archivos locales del dueño de una playlist (`spotify:local:…`).
- Dile siempre qué puedes y qué no puedes hacer antes de empezar.

## Leer un CSV de Exportify
Exportify es una web gratuita, sin instalación: https://exportify.net. Daniel entra, conecta su cuenta de Spotify, elige la playlist y descarga el CSV.

Columnas que trae el CSV:
`Track URI, ISRC, Track Name, Album Name, Artist Name(s), Release Date, Duration (ms), Popularity, Explicit, Added By, Added At, Genres, Record Label, Danceability, Energy, Key, Loudness, Mode, Speechiness, Acousticness, Instrumentalness, Liveness, Valence, Tempo, Time Signature`

Reglas al leerlo:
- Lee el archivo completo con código y reporta cuántas filas tiene antes de proponer nada.
- **Columnas vacías:** las de audio (Energy, Tempo, Key, etc.) pueden venir vacías, porque Spotify restringió esos datos. Si vienen vacías, dilo y no las estimes sin marcarlo como estimación.
- **Duplicados:** primero por `Track URI`; después por `ISRC` (misma grabación en otro álbum o remaster). Propón cuál conservar.
- **Duración:** convierte `Duration (ms)` a minutos:segundos.
- **BPM:** `Tempo` es el BPM. Redondéalo a entero.
- **Energía:** `Energy` va de 0 a 1. Multiplícalo por 10 para usar la escala 1-10 de la skill `djing-setlist`.
- **Género:** usa la columna `Genres`. Si está vacía, aplica las reglas de clasificación de abajo; si aun así no hay información suficiente, el destino es la playlist **unknown genre**.
- **Tonalidad a Camelot:** `Key` es la nota (0 = C … 11 = B; -1 = sin detectar) y `Mode` es 1 = mayor, 0 = menor. Convierte así:

| Key | Nota | Mayor (Mode 1) | Menor (Mode 0) |
|---|---|---|---|
| 0 | C | 8B | 5A |
| 1 | C#/Db | 3B | 12A |
| 2 | D | 10B | 7A |
| 3 | D#/Eb | 5B | 2A |
| 4 | E | 12B | 9A |
| 5 | F | 7B | 4A |
| 6 | F#/Gb | 2B | 11A |
| 7 | G | 9B | 6A |
| 8 | G#/Ab | 4B | 1A |
| 9 | A | 11B | 8A |
| 10 | A#/Bb | 6B | 3A |
| 11 | B | 1B | 10A |

- Para un set de DJ, prioriza las keys de Rekordbox si Daniel las tiene; las de Spotify son una referencia.
- Al terminar, entrega la lista nueva también como CSV con `Track URI`, para que Daniel la importe o la reconstruya en Spotify.

## Mapa de la biblioteca
- La estructura de carpetas vigente está en el doc del proyecto Djing `claude/estructura-biblioteca-spotify.md`. Léelo antes de clasificar o mover, y actualízalo después de cada cambio.
- Nombres exactos que confunden: `Breaks/Bass`, `Trap/Future Bass` y `UK Garage/Bassline` van sin espacios alrededor de la barra. La playlist de Daniel es `EDM ` (con espacio al final) y dentro de ELECTRONIC MUSIC GENRES también está `EDM` de Alberto: distínguelas por el subtítulo de carpeta (`Indie Dance/ EDM`).
- Las playlists de amigos que Daniel guarda se clasifican canción por canción y se copian a sus playlists; las de amigos nunca se modifican.

## Antes de tocar nada
1. Identifica la playlist objetivo por nombre exacto. Si hay varias parecidas, pregunta cuál.
2. Lee el contenido completo: nombre, número de tracks, artistas, duración y fecha de agregado. Si la lectura está incompleta (paginación cortada, CSV parcial), dilo y no continúes como si estuviera completa.
3. Confirma la acción antes de modificar:
   - Reordenar o eliminar duplicados: pide confirmación.
   - Crear una playlist nueva: propón nombre y lista, y pide visto bueno.
   - Nunca borres tracks sin confirmación explícita.

## Operaciones
- **Limpiar:** detectar duplicados (mismo track en versión remaster, live o explicit) y proponer cuál conservar.
- **Agrupar:** separar por mood, género, energía o uso. Propón las subplaylists y sus nombres antes de crearlas.
- **Ordenar:** por BPM o energía para uso en DJ, o por curva emocional para escuchar de corrido.
- **Crear desde cero:** a partir de una idea ("música para programar sin letra, 90 minutos"), buscar tracks y armar la lista.
- **Completar:** sugerir tracks similares a los existentes, con una razón breve.

## Reglas de clasificación por género
- Usa el género del **álbum** y de **cada artista** del track. Combínalos y elimina duplicados.
- Si no hay género en ninguna fuente y no puedes estimarlo con confianza, el destino es la playlist **unknown genre** (carpeta ELECTRONIC MUSIC GENRES). No adivines.
- Cuando un track tenga varios géneros, asígnalo al género principal y menciona los secundarios solo si Daniel lo pide.

## Clasificar canción por canción (playlists mezcladas)
1. Lee el CSV de Exportify con código, no a mano.
2. `Genres` viene **por artista**, no por canción: úsalo junto con el BPM como filtro.
   - `stutter house` → Stutter House; `bassline` o `rally house` a 128–142 BPM → UK Garage/Bassline.
   - Dubstep 135–155 (o 67–78), Drum and Bass ≥160, Trance ≥126, Psytrance ≥134, Hardstyle → Hard House solo si ≥140, Moombahton 90–115 o etiqueta explícita, Dancehall <118.
   - Prioridad de más específico a más genérico: acid/hard/melodic techno → psytrance → DnB → dubstep → trap/future bass → moombahton → dancehall → bassline/UK funky → big room/melbourne bounce → trance → brazilian bass/slap house → g-house/bass house → afro/latin/tribal/organic/melodic/tropical house → **tech house (antes que minimal techno y techno)** → minimal techno → techno → deep → french → nu disco/disco house/funky → chicago → acid house → hard house → future house → progressive house → electro house → eurodance → indie dance/new rave → edm → `house` genérico = Classic House.
3. Sin género en Spotify: estima por artista y márcalo como estimación con confianza alta/media/baja. Nunca lo presentes como dato.
   - **Información insuficiente → unknown genre.** Decide tú, sin preguntar, y manda a **unknown genre** cualquier canción en la que tu estimación sea de confianza **baja**: artista que no conoces, género de Spotify que no encaja en ninguna playlist y no tiene una cercana, o BPM que no cuadra con ningún género posible. Ponla en la Sheet con Destino "unknown genre" y en Motivo la razón corta (p. ej. "artista desconocido, sin género", "BPM 110 sin género que cuadre").
   - Solo las estimaciones de confianza alta o media van a una playlist de género. En el resumen del chat di cuántas fueron a unknown genre.
   - Agrega "unknown genre" como opción del desplegable Destino en cada Sheet, para que Daniel pueda mover ahí lo que no le convenza.
4. Entrega la propuesta como Sheet (artifact tipo Sheets): columna **Destino** con desplegable de playlists, **Estimación** (sí/vacío), **Motivo** (géneros usados o "estimación por artista (confianza X)"), BPM, Camelot, Energía, URI. Ordénala por carpeta y BPM. En el chat da solo el resumen por playlist.
5. Si un género no tiene playlist, pregunta si se fusiona con un subgénero parecido o se crea una nueva.
6. Espera el "agrega" de Daniel. Lee de nuevo la Sheet antes de agregar por si cambió algún destino.

## Spotify web en Chrome: recetas rápidas
**Arranque**
- Carga en una sola ToolSearch `tabs_context_mcp, navigate, computer, javascript_tool, browser_batch, find`. Trabaja en una pestaña nueva en open.spotify.com y ciérrala al terminar.
- El URL de una playlist sale del conector (`search`), no del DOM: leer links del DOM puede quedar bloqueado.
- Define en la página un objeto de ayuda (`window.__sp` / `window.__g`) con `sleep`, `grid`, `sc` (contenedor con scroll), `findRow`, `open`, `back`; así cada paso posterior es una línea.

**Biblioteca (barra izquierda)**
- Es una lista virtualizada: `[role="grid"][aria-label="Your Library"]`. Para listar, haz scroll del contenedor y junta filas por `aria-rowindex`.
- Abrir carpeta: clic al `[role="button"]` de la fila. Regresar: botón con aria-label "Go back".
- Centrar una fila: `scrollIntoView({block:'center'})` + agrega un espaciador de 700–800 px al final de la lista para que también se centren las últimas filas. Verifica la `y` antes de hacer clic.
- **Mover playlist a carpeta (método que sí funciona):** clic derecho **real** sobre la fila (un `contextmenu` sintético no abre el menú) → con JS: hover sintético (`pointerover/pointerenter/mouseover/mouseenter/mousemove`) sobre "Move to folder" → en el input "Find a folder" pon el texto con el setter nativo de `value` + evento `input` (encuentra subcarpetas por nombre) → `.click()` al resultado → verifica que la fila ya no está.
- Los menús cambian de tamaño y de dirección (las playlists privadas tienen menú más corto). Nunca uses coordenadas fijas para los items del menú: siempre ubícalos con JS.
- **Crear carpeta:** botón Create (+) → Folder → aparece arriba como "New Folder" → clic derecho → Rename → cmd+a → nombre → Enter.
- **Crear playlist dentro de una carpeta:** abre la carpeta primero → Create → Playlist → "Name & details". Spotify la crea **pública**: avísale a Daniel.
- El reproductor web ordena la barra por "Recents"; el orden manual (Custom order) lo hace Daniel arrastrando en la app de escritorio.

**Agregar canciones en bloque desde una playlist (p. ej. la de un amigo)**
1. Abre la playlist y arma una sola vez el índice `id de track → aria-rowindex` con un scroll completo de `main [data-testid="playlist-tracklist"]`.
2. Para encontrar un track, salta con un scroll calculado (filas de 56 px) en lugar de recorrer la lista: unos 200 ms por track.
3. Selección: el primer track con clic normal y los demás con cmd+clic sintético (`MouseEvent` con `metaKey:true` sobre `[data-testid="tracklist-row"]`). Verifica `aria-selected="true"`. Si un track ya está seleccionado, no le vuelvas a dar cmd+clic, porque lo deselecciona. La selección se mantiene al hacer scroll.
4. Cada llamada JS se corta a los 45 s: selecciona en partes de ≤15 tracks y procesa ≤3 destinos por `browser_batch`.
5. Centra el último seleccionado, da clic derecho real **sobre un área vacía de la fila** (entre "Date added" y la duración), nunca sobre el link del álbum ni del artista: ahí abre el menú del álbum y "Add to playlist" agrega el álbum completo (y varias veces si reintentas). El menú correcto trae "Remove from this playlist" y "Save to your Liked Songs". Después, con JS: hover sobre "Add to playlist" → input "Find a playlist" → elige el menuitem cuyo nombre es exacto **y** cuyo subtítulo trae la carpeta.
6. Duplicados: si aparece el diálogo, elige "Add new ones" (solo nuevas) o "Don't add" si ya estaban todas.
   - **Con 1 sola canción Spotify NO avisa y la duplica.** Antes de agregar una canción suelta, revisa la playlist destino en otra pestaña: saca su URL con `search` del conector (busca una playlist a la vez; varias juntas hacen que el conector genere una playlist con IA), haz scroll de su lista y busca la canción por título + artista (el id puede cambiar por relinking). Si ya está, no la agregues.
7. El aviso "Added to X" tarda unos 2 s, y el diálogo de duplicados puede tardar más de 1 s en salir: espera hasta ~4 s antes de dar por hecho que no hubo diálogo. Confirma el toast con el nombre exacto de la playlist (un toast anterior puede seguir en pantalla). Si sale "Some already added", elige "Add new ones"; si ya están todas, "Don't add".
8. Si un batch se corta por tiempo, revisa qué alcanzó a agregarse antes de repetir: repetir a ciegas crea duplicados.

## Reglas de guardado
- Al crear o llenar una playlist, agrega canciones en lotes de máximo 100.
- Después de cada lote, confirma cuántos se agregaron y si hubo errores.
- Si un lote falla, no reintentes en silencio: reporta qué lote falló y cuántas canciones quedaron pendientes.

## Criterios de organización
- **Mood:** energía alta, media o baja; tono (oscuro, luminoso, nostálgico).
- **Uso:** estudio (sin letra o letra mínima, ritmo estable), entreno (BPM alto, subidas claras), casa (fondo, volumen bajo), DJ (BPM y key Camelot, ver skill `djing-setlist`).
- **Duración:** cuando el uso lo requiera (25 minutos de estudio, 60 de entreno).
- **Energía y BPM:** no inventes estos datos. Si no están disponibles, dilo y ofrece estimarlos, marcados explícitamente como estimación.

## Formato de salida
Para propuestas de organización, usa tabla:

| Playlist propuesta | Criterio | Tracks | Duración aprox. |
|---|---|---|---|

Antes de ejecutar, muestra un resumen:
- Qué se va a crear, modificar o quitar.
- Cuántos tracks se afectan.
- Qué no se puede hacer con las herramientas disponibles, si aplica.

Después de ejecutar, confirma en una o dos líneas qué cambió.

## Límites honestos
- No inventes metadata (BPM, key, energía, género). Si no está disponible, dilo.
- No accedas a playlists o cuentas que no sean de Daniel.
- Si una operación no es posible con el conector, dilo y propone el paso manual en la app de Spotify.

## Qué no hacer
- No cambies el nombre de una playlist sin pedirlo.
- No reordenes una playlist entera si solo se pidió limpiar duplicados.
- No agregues tracks explícitos a una playlist marcada como familiar o similar sin preguntar.
- No uses código de terceros ni tokens de Spotify en la conversación.
