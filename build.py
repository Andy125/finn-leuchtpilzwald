# Baut die Spielvarianten aus src/game.html
import json, sys, os
src = open('src/game.html', encoding='utf-8').read()
ui = open('src/merkui.html', encoding='utf-8').read()

def variant(merk, lst=None, note=''):
    h = src
    if merk:
        cfg = {'merk': True}
        if lst: cfg['list'] = lst
        h = h.replace('<!--CFG-->', '<script>window.FINN_CFG=' + json.dumps(cfg, ensure_ascii=False) + '</script>')
        h = h.replace('<!--MERKUI-->', ui.replace('__LISTNOTE__', note))
        h = h.replace('<title>Finn im Leuchtpilzwald</title>', '<title>Finn Zahlentore</title>')
        h = h.replace('<h1>Finn im Leuchtpilzwald</h1>', '<h1>Finn · Zahlentore</h1>')
        h = h.replace('href="manifest.webmanifest"', 'href="merk.webmanifest"')
        h = h.replace('content="Finn">', 'content="Finn Merk">')
        h = h.replace('<meta name="claude:search" content="', '<meta name="claude:search" content="Merk-Edition mit Zahlentoren: unterwegs fragen Tore Zahl-Bild-Paare einer eigenen 100er-Merkliste ab. ')
    else:
        h = h.replace('<!--CFG-->\n', '').replace('<!--MERKUI-->\n', '')
    return h

liste = json.load(open('src/liste.json', encoding='utf-8'))
haupt = variant(True, liste, 'Deine 100er-Liste ist schon eingetragen. Du kannst hier einzelne Bilder ändern, eines pro Zeile („1 Baum“ oder „1. Baum“). Änderungen bleiben auf diesem Gerät gespeichert.')
haupt = haupt.replace('window.FINN_CFG={"merk": true,', 'window.FINN_CFG={"merk": true, "schalter": true,', 1)
for a_, b_ in [('<title>Finn Zahlentore</title>', '<title>Finn im Leuchtpilzwald</title>'), ('<h1>Finn · Zahlentore</h1>', '<h1>Finn im Leuchtpilzwald</h1>'), ('href="merk.webmanifest"', 'href="manifest.webmanifest"'), ('content="Finn Merk">', 'content="Finn">')]:
    haupt = haupt.replace(a_, b_)
open('index.html', 'w', encoding='utf-8').write(haupt)
open('merk.html', 'w', encoding='utf-8').write(variant(True, liste,
    'Deine 100er-Liste ist schon eingetragen. Du kannst hier einzelne Bilder ändern, eines pro Zeile („1 Baum“ oder „1. Baum“). Änderungen bleiben auf diesem Gerät gespeichert.'))
def embed():
    h = src.replace('<!--CFG-->\n', '').replace('<!--MERKUI-->\n', '')
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<script>window.FINN_CFG={"embed":true}</script>', 1)
    h = h.replace('<html lang="de">', '<html lang="de" class="embed">', 1)
    # keine Anfragen ins Internet in der Lern-App (Schrift fällt auf eine Systemschrift zurück)
    for l in ['<link rel="preconnect" href="https://fonts.googleapis.com">\n', '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n', '<link href="https://fonts.googleapis.com/css2?family=Pixelify+Sans:wght@400;700&display=swap" rel="stylesheet">\n']:
        h = h.replace(l, '')
    for l in ['<link rel="manifest" href="manifest.webmanifest">\n', '<link rel="apple-touch-icon" href="icon-180.png">\n', '<link rel="icon" type="image/png" href="icon-192.png">\n']:
        h = h.replace(l, '')
    return h
def alt_safari(h):
    # Für ältere iPads: das Spielskript in eine Form übersetzen, die auch Safari 11 versteht (esbuild)
    import re, subprocess, tempfile
    m = re.search(r'<script>\n\{(.*?)\n\}\n</script>', h, re.S)
    eb = '/home/claude/werkzeug/node_modules/.bin/esbuild'
    if not m or not os.path.exists(eb):
        print('Hinweis: esbuild fehlt, Skript bleibt unübersetzt'); return h
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as f:
        f.write('{' + m.group(1) + '\n}')
    out = subprocess.run([eb, f.name, '--target=safari11', '--log-level=error'], capture_output=True, text=True, check=True).stdout
    return h[:m.start()] + '<script>\n' + out + '</script>' + h[m.end():]
os.makedirs('dist', exist_ok=True)
open('dist/eingebettet.html', 'w', encoding='utf-8').write(alt_safari(embed()))
priv = sys.argv[1] if len(sys.argv) > 1 else None
if priv:
    lst = json.load(open(priv, encoding='utf-8'))
    os.makedirs('/home/claude/privat/out', exist_ok=True)
    open('/home/claude/privat/out/index.html', 'w', encoding='utf-8').write(variant(True, lst,
        'Deine Liste aus der Datei „Baumliste.doc“ ist schon eingetragen. Du kannst einzelne Bilder hier ändern; Änderungen bleiben auf diesem Gerät.'))
print('gebaut')
