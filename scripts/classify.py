"""Clasifica un CSV de Exportify en las playlists de ELECTRONIC MUSIC GENRES / MUSIC GENRES.
Uso: python3 -I classify.py <entrada.csv> <salida.csv>
Reglas: skill spotify-playlist-organizer (prioridad de específico a genérico + filtros de BPM).
"""
import csv, sys

CAMELOT_MAJOR = {0:'8B',1:'3B',2:'10B',3:'5B',4:'12B',5:'7B',6:'2B',7:'9B',8:'4B',9:'11B',10:'6B',11:'1B'}
CAMELOT_MINOR = {0:'5A',1:'12A',2:'7A',3:'2A',4:'9A',5:'4A',6:'11A',7:'6A',8:'1A',9:'8A',10:'3A',11:'10A'}

FOLDER = {
 'Ambient':'Electronic · Experimental','Downtempo':'Electronic · Experimental','Synthwave':'Electronic · Experimental','Idm':'Electronic · Experimental',
 'Lo-Fi House':'House 1 · Vintage/Chill','Chill House':'House 1 · Vintage/Chill','Jazz House':'House 1 · Vintage/Chill','Kaytra House':'House 1 · Vintage/Chill',
 'Nu Disco House':'House 1 · Vintage/Chill','French House':'House 1 · Vintage/Chill','Chicago House':'House 1 · Vintage/Chill','Acid House':'House 1 · Vintage/Chill','Classic House':'House 1 · Vintage/Chill',
 'Organic House':'House 2 · Groovy/Warm','Deep House':'House 2 · Groovy/Warm','Melodic House':'House 2 · Groovy/Warm','Afro House':'House 2 · Groovy/Warm','Amapiano':'House 2 · Groovy/Warm','Latin House':'House 2 · Groovy/Warm','Tropical House':'House 2 · Groovy/Warm',
 'Tech House':'House 3 · Peak/Driving','Progressive House':'House 3 · Peak/Driving','Future House':'House 3 · Peak/Driving','Bass House':'House 3 · Peak/Driving','Electro House':'House 3 · Peak/Driving','Stutter House':'House 3 · Peak/Driving','Big Room House':'House 3 · Peak/Driving','Hard House':'House 3 · Peak/Driving',
 'Indietronica':'Indie Dance / EDM','Indie dance':'Indie Dance / EDM','EDM':'Indie Dance / EDM','Eurodance':'Indie Dance / EDM',
 'Dub Techno':'Techno','Minimal Techno':'Techno','Melodic Techno':'Techno','Techno':'Techno','Acid Techno':'Techno','Hardgroove':'Techno','Hard Techno':'Techno',
 'Trance':'Trance','Psytrance':'Trance',
 'Moombahton':'Breaks / Bass','Brasilian Bass':'Breaks / Bass','Big Beat':'Breaks / Bass','Breakbeat':'Breaks / Bass','Future Garage':'Breaks / Bass','UK Funky':'Breaks / Bass',
 'UK Garage/Bassline':'Breaks / Bass','Trap/Future Bass':'Breaks / Bass','Dubstep':'Breaks / Bass','Drum and Bass':'Breaks / Bass','Jungle Drum and Bass':'Breaks / Bass',
 'Swing':'Music · Clásica, Jazz & Blues','Jazz':'Music · Clásica, Jazz & Blues',
 'Funk':'Music · Soul, R&B & Funk','R&B':'Music · Soul, R&B & Funk','Alt R&B':'Music · Soul, R&B & Funk',
 'Hip Hop':'Music · Hip Hop','Alt Hip Hop':'Music · Hip Hop',
 'Pop':'Music · Pop, Indie & Rock','Indie Pop':'Music · Pop, Indie & Rock','Hyperpop':'Music · Pop, Indie & Rock',
 'Dancehall':'Music · Afro & Caribe',
 'unknown genre':'Sueltas (bandeja de entrada)',
}

# Estimaciones por artista para canciones SIN género útil en Spotify (nombre exacto de pista)
EST = {
 'Dang! (feat. Anderson .Paak)':('Hip Hop','media','Mac Miller / Anderson .Paak'),
 "Good Lovin'":('Nu Disco House','baja','Black Caviar (dúo de disco/funk house)'),
 'Something About You':('Deep House','baja','Hayden James (house con voz pop)'),
 'Redbone':('Funk','media','Childish Gambino; el BPM 160 de Spotify está duplicado (real ≈80)'),
 'Lovesick':('Trap/Future Bass','baja','Mura Masa; BPM 178 duplicado (real ≈89)'),
 'Down':('Alt R&B','baja','Marian Hill (minimal pop / R&B)'),
 'Pacific Coast Highway':('EDM','baja','Two Friends (electropop/EDM)'),
 'Area':('Sin clasificar','—','Artista desconocido para mí; sin género en Spotify'),
 'Black & White':('Pop','baja','Rudy Mancuso & Poo Bear (pop)'),
 'Namesake':('Indie Pop','baja','Tunde Olaniran (electropop alternativo)'),
 'Love':('Sin clasificar','—','Tilka: no tengo base para estimar'),
 'Guapa':('Downtempo','media','Álbum "Fusion Lounge", 94 BPM, estilo lounge'),
 'Coming Home - Radio Edit':('Nu Disco House','baja','Funkerman (funky/disco house)'),
 'Castle In The Snow - Feder Remix':('French House','media','The Avener + remix de Feder (french deep house)'),
 'Dear Life':('Jazz House','baja','Claptone (house jazzero con voz)'),
 'Bombay Night Story':('Sin clasificar','—','Mannequine & JAS CRW: sin base para estimar'),
 'Bambi':('Hip Hop','media','Jidenna (hip hop/R&B)'),
 'Hondo agujero':('Sin clasificar','—','Le Parody: sin base para estimar'),
 'LONG DISTANCE':('Trap/Future Bass','baja','Sam Gellaitry (future beats), 75 BPM'),
 'Get Me Down':('Hip Hop','baja','Some Guy Ty (rap/trap), BPM 170 duplicado (real ≈85)'),
 'Right By You':('Sin clasificar','—','Lincoln Jesser: sin base para estimar'),
 'Over Again':('Future House','baja','Michael Calfan en el sello Spinnin\' Deep'),
 'When Will I See You Again':('R&B','media','Shakka (R&B británico), BPM 150 duplicado (real ≈75)'),
 'You Are My Summer (feat. Coleman Hell & Jayme)':('Tropical House','baja','La+ch ft. Coleman Hell'),
 'Over':('Sin clasificar','—','Honors: sin base para estimar (BPM 62 posiblemente mitad de ≈124)'),
 'Hope (feat. Naomi Wild)':('EDM','baja','Tim Legend en Ultra Records'),
 'Good Life':('Pop','baja','Keiynan Lonsdale (pop/R&B), BPM 175 duplicado (real ≈88)'),
 'To My Soul':('Sin clasificar','—','Jerry Folk: sin base para estimar'),
 'Devil Eyes':('Alt Hip Hop','baja','Hippie Sabotage (beats/hip hop chill)'),
 'Vampire':('Sin clasificar','—','Nitemayor: sin base para estimar'),
 'Whippin (feat. Felix Snow)':('Pop','baja','Kiiara (electropop)'),
 'Holding On':('Indietronica','baja','Tourist con Josef Salvat y Niia'),
 'Drama - Recorded at Spotify Studios NYC':('Pop','media','AJR (indie pop)'),
 'Run It - Live':('Indie Pop','baja','Fitz and The Tantrums (indie pop, versión en vivo)'),
 'Here Comes The Night':('Trap/Future Bass','baja','DJ Snake ft. Mr Hudson, ≈80 BPM'),
 'Hundred Miles - Blinkie Remix':('Sin clasificar','—','YALL / Blinkie: sin base para estimar'),
 'On & On':('EDM','baja','Cartoon (NCS), BPM 174 duplicado (real ≈87)'),
 'Closer':('Indietronica','baja','Lemaitre (electropop noruego)'),
 'Breathe':('Classic House','baja','Jax Jones (UK house con voz)'),
 'Breathe - Lauv Remix':('Pop','baja','Astrid S, remix de Lauv'),
 'Fireball (feat. Broken Back)':('French House','baja','Synapson (dúo francés)'),
 'Crown':('Hip Hop','media','Sammus (rap)'),
 'Go Fuck Yourself':('Alt R&B','baja','Two Feet (alt-R&B/pop electrónico), BPM 75'),
 'Quick Musical Doodles':('Alt R&B','baja','Two Feet (alt-R&B/pop electrónico), BPM 170 duplicado (real ≈85)'),
 'Not Me (feat. Two Feet)':('Alt R&B','baja','MELVV ft. Two Feet, BPM 134 posiblemente duplicado'),
 'I Wanna Go Out':('Pop','media','American Authors (pop/indie rock)'),
 'Tied Up':('Nu Disco House','media','The Magician (french nu disco)'),
 'Solo Dance':('Tropical House','baja','Martin Jensen (dance-pop, 115 BPM)'),
 'So Close - THANKS Remix':('Indie dance','baja','Remix de THANKS a Andrew McMahon (pop-dance)'),
 'Call on Me - Ryan Riback Remix':('Tropical House','baja','Spotify dice melbourne bounce pero a 105 BPM suena a tropical/deep house'),
}
EST = {k:v for k,v in EST.items() if v}

def tagset(g):
    return {t.strip().lower() for t in g.split(',') if t.strip()}

def has(T,*ks):
    return any(k in T for k in ks)

def has_sub(T,sub):
    return any(sub in t for t in T)

def classify(name, T, b):
    """Devuelve (destino, motivo) o None. b = BPM redondeado."""
    house_ish = has_sub(T,'house') or has_sub(T,'techno') or has(T,'edm','drum and bass','dubstep','moombahton','brazilian bass','electro house','trance')
    # Hip hop puro (sin tags electrónicos aparte de trap)
    if has(T,'rap','melodic rap','hip hop') and not house_ish:
        return 'Hip Hop','tag rap/hip hop'
    # Techno específico
    if 'acid techno' in T and b>=124: return 'Acid Techno','tag acid techno'
    if 'hard techno' in T and b>=130: return 'Hard Techno','tag hard techno'
    if 'hardgroove' in T: return 'Hardgroove','tag hardgroove'
    if 'dub techno' in T: return 'Dub Techno','tag dub techno'
    if 'melodic techno' in T and (b>=124 or 'melodic house' not in T): return 'Melodic Techno','tag melodic techno'
    if has_sub(T,'psytrance') and b>=134: return 'Psytrance','tag psytrance'
    if has(T,'drum and bass','jungle') and b>=160: return 'Drum and Bass','tag DnB + BPM ≥160'
    if 'dubstep' in T and (135<=b<=155 or 67<=b<=78): return 'Dubstep','tag dubstep + BPM en rango'
    if 'moombahton' in T: return 'Moombahton','tag moombahton'
    if 'dancehall' in T and b<118: return 'Dancehall','tag dancehall + BPM <118'
    if 'stutter house' in T: return 'Stutter House','tag stutter house'
    if has(T,'bassline','rally house') and 128<=b<=142: return 'UK Garage/Bassline','tag bassline + 128–142 BPM'
    if 'uk funky' in T: return 'UK Funky','tag uk funky'
    if has(T,'trap','edm trap','italian trap','future bass','chillstep'):
        return 'Trap/Future Bass','tag '+next(t for t in ('edm trap','italian trap','trap','future bass','chillstep') if t in T)
    if 'big room' in T and b>=105: return 'Big Room House','tag big room'
    if 'melbourne bounce' in T and b>=122 and 'brazilian bass' not in T: return 'Big Room House','tag melbourne bounce'
    if has_sub(T,'trance') and b>=126: return 'Trance','tag trance + BPM ≥126'
    if 'brazilian bass' in T: return 'Brasilian Bass','tag brazilian bass'
    if 'slap house' in T and not has(T,'latin house','tech house','future house'): return 'Brasilian Bass','tag slap house'
    if has(T,'g-house','bass house'): return 'Bass House','tag g-house/bass house'
    if 'afro house' in T: return 'Afro House','tag afro house'
    if 'latin house' in T or 'reggaeton' in T or 'latin' in T: return 'Latin House','tag latin'
    if 'organic house' in T: return 'Organic House','tag organic house'
    if 'melodic house' in T: return 'Melodic House','tag melodic house'
    if 'tropical house' in T: return 'Tropical House','tag tropical house'
    if 'tech house' in T: return 'Tech House','tag tech house'
    if 'minimal techno' in T: return 'Minimal Techno','tag minimal techno'
    if 'techno' in T: return 'Techno','tag techno'
    if 'deep house' in T: return 'Deep House','tag deep house'
    if 'french house' in T: return 'French House','tag french house'
    if has(T,'nu disco','disco house','funky house'): return 'Nu Disco House','tag nu disco'
    if 'chicago house' in T: return 'Chicago House','tag chicago house'
    if 'acid house' in T: return 'Acid House','tag acid house'
    if 'hard house' in T: return 'Hard House','tag hard house'
    if 'future house' in T: return 'Future House','tag future house'
    if 'progressive house' in T: return 'Progressive House','tag progressive house'
    if 'electro house' in T: return 'Electro House','tag electro house'
    if 'eurodance' in T: return 'Eurodance','tag eurodance'
    if has(T,'indie dance','new rave'): return 'Indie dance','tag indie dance'
    if 'indie electronic' in T: return 'Indietronica','tag indie electronic'
    if 'edm' in T: return 'EDM','tag edm'
    if 'latin hip hop' in T: return 'Hip Hop','tag latin hip hop'
    if 'hyperpop' in T: return 'Hyperpop','tag hyperpop'
    if has(T,'electro swing','swing music'): return 'Swing','tag electro swing'
    if has(T,'vocal jazz','jazz'): return ('Jazz House','tag jazz + remix electrónico') if 'remix' in name.lower() and b>=110 else ('Jazz','tag jazz')
    if has(T,'alternative r&b','dark r&b'): return 'Alt R&B','tag alt/dark r&b'
    if 'uk r&b' in T: return 'R&B','tag uk r&b'
    if has(T,'dansk pop'): return 'Pop','tag dansk pop'
    if has(T,'indie pop','french indie pop'): return 'Indie Pop','tag indie pop'
    if has(T,'german hip hop'): return 'Hip Hop','tag german hip hop (BPM 140 no encaja con DnB)'
    if T == {'house'}: return 'Classic House','tag house genérico'
    if 'house' in T: return 'Classic House','tag house genérico'
    return None

GENERIC = {'house','edm','electronic','electronica','electro'}
def single_dest(T, b):
    """Cuántos destinos distintos sugieren los tags (para confianza)."""
    dests=set()
    for t in T-GENERIC:
        r = classify('', {t}, b)
        if r: dests.add(r[0])
    return len(dests)

def main(inp, out):
    rows = list(csv.DictReader(open(inp, encoding='utf-8-sig')))
    res = []
    for i,r in enumerate(rows,1):
        T = tagset(r['Genres']); b = round(float(r['Tempo'])) if r['Tempo'] else None
        name = r['Track Name']
        est = 'sí' if False else ''
        if name in EST and (not T or EST[name][0] in ('Sin clasificar',) or name in ('Closer','Breathe','Breathe - Lauv Remix','Fireball (feat. Broken Back)','Call on Me - Ryan Riback Remix','So Close - THANKS Remix')):
            dest, conf, why = EST[name]; est='sí'; motivo='Estimación por artista: '+why
        else:
            c = classify(name, T, b or 0)
            if c:
                dest, motivo = c
                n = single_dest(T, b or 0)
                conf = 'alta' if n<=1 else 'media'
                motivo = f'{motivo} · tags: {r["Genres"]}'
            elif name in EST:
                dest, conf, why = EST[name]; est='sí'; motivo='Estimación por artista: '+why
            else:
                dest, conf, motivo, est = 'Sin clasificar','—','Sin género en Spotify ni base para estimar','sí'
        if name == 'Rave':
            conf = 'media'; motivo = 'tags: drum and bass (no encaja: 140 BPM <160), german hip hop -> Hip Hop; revisar a mano'
        if conf in ('baja','—') or dest == 'Sin clasificar':
            guess = '' if dest == 'Sin clasificar' else f' (mi mejor intento: {dest})'
            motivo = 'unknown genre: confianza baja, ' + motivo.replace('Estimación por artista: ','') + guess
            dest = 'unknown genre'; est = 'sí'
        key = int(r['Key']) if r['Key'] not in ('','-1') else None
        cam = (CAMELOT_MAJOR if r['Mode']=='1' else CAMELOT_MINOR)[key] if key is not None else 'sin dato'
        en = round(float(r['Energy'])*10) if r['Energy'] else None
        ms = int(r['Duration (ms)']); dur = f'{ms//60000}:{(ms//1000)%60:02d}'
        res.append(dict(n=i, cancion=name, artista=r['Artist Name(s)'].replace(';',', '), destino=dest, carpeta=FOLDER[dest],
                        estimacion=est, confianza=conf, motivo=motivo, bpm=b, camelot=cam, energia=en, duracion=dur,
                        genres=r['Genres'], isrc=r['ISRC'], uri=r['Track URI']))
    res.sort(key=lambda x:(x['carpeta'], x['destino'], x['bpm'] or 0))
    with open(out,'w',newline='',encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(res[0].keys())); w.writeheader(); w.writerows(res)
    return res

if __name__=='__main__':
    main(sys.argv[1], sys.argv[2])
