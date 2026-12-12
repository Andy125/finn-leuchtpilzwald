# Finn im Leuchtpilzwald

Ein Jump'n'Run in Pixeloptik. Finn, ein Wüstenfuchs mit Rucksack, reist durch 23 Level in vierzehn Welten, sammelt Glühbeeren, gleitet mit seinen Ohren über Abgründe und verwandelt Gegner mit Leuchtsamen in Blumen. Zwei Bosse warten: der Glibberkönig und die Schattenmotte.

| Nr. | Level | Neue Idee |
|---|---|---|
| 1 | Moosweg | Grundlagen |
| 2 | Kristallhöhle | Kristallstacheln |
| 3 | Mondbrücken | Planken über Schluchten |
| 4 | Pilzfedern | Federpilze schleudern hoch |
| 5 | Frostpfad | Rutschiges Eis, Bröckelplanken, Panzerkäfer |
| 6 | Wolkenlift | Fahrende Wolken, Aufwinde |
| 7 | Schlüsselturm | Senkrechter Turm, Schlüssel und Tore |
| 8 | Giftsumpf | Giftpfützen, Sporenpflanzen |
| 9 | Dunkelwald | Dunkelheit, Irrlichter |
| 10 | Windschlucht | Segeln von Aufwind zu Aufwind |
| 11 | Die Flut | Steigendes Gift, Wettklettern |
| 12 | Glutkammern | Lava, Feuerpflanzen, Plattformen |
| 13 | Thron des Glibberkönigs | Bosskampf |
| 14 | Mondkrater | Wenig Schwerkraft |
| 15 | Schalterwerk | Hebel für rote und blaue Blöcke |
| 16 | Sturmküste | Windböen, Meer |
| 17 | Tropfsteingrotte | Fallende Tropfsteine, Schlüssel |
| 18 | Portalgarten | Leuchtringe als Teleporter |
| 19 | Förderwerk | Förderbänder |
| 20 | Kanonenfeste | Kanonen |
| 21 | Lawine | Wettlauf gegen die Lawine |
| 22 | Sternenpfad | Leichte Sprünge, Plattformen, Aufwinde |
| 23 | Nest der Schattenmotte | Zweiter Bosskampf |

## Zahlentore

Auch die normale App (`index.html`) hat die Zahlentore. Auf dem Titelbild schaltet der Samen-Knopf durch: alle Zahlen, einzelne Bereiche, die schwachen Bilder und «aus».

## Zahlentore-Edition (merk.html)

Eine zweite Variante zum Üben einer 100er-Merkliste (Zahl → Bild). Zahlentore und das Mondtor fragen unterwegs Zahl-Bild-Paare ab. Die 100er-Liste steht in `src/liste.json` und ist fest eingebaut. Einzelne Bilder lassen sich unten auf der Seite ändern; solche Änderungen bleiben im Browser des Geräts gespeichert. Auf dem iPhone: `merk.html` in Safari öffnen und ebenfalls „Zum Home-Bildschirm“ wählen.

Alles steckt in einer einzigen Datei (`index.html`), ohne Build-Schritt und ohne Abhängigkeiten.

## Spielen

- **Computer:** Pfeiltasten oder A/D laufen, Leertaste oder ↑ springen (gedrückt halten = gleiten), X oder J werfen, P Pause, M Ton.
- **Handy:** Touch-Knöpfe unter dem Spielfeld. Quer gehalten füllt das Spiel den Bildschirm.

## Als App auf dem iPhone

1. Die GitHub-Pages-Adresse in **Safari** öffnen.
2. Auf **Teilen** tippen, dann **Zum Home-Bildschirm**.
3. Finn startet danach wie eine App im Vollbild und läuft nach dem ersten Öffnen auch offline.

## Selbst anpassen

- **Bauen:** Der Quelltext liegt in `src/game.html`. Nach Änderungen `python3 build.py` ausführen, das erzeugt `index.html` und `merk.html`.
- **Level:** In `src/game.html` im Abschnitt `LEVELS`. Jedes Level besteht aus kurzen Befehlen, z. B. `A.G(0,30)` für Boden von Spalte 0 bis 30, `A.P(12,9,5)` für eine Holzplanke, `A.s(22,11,'S')` für einen Gegner. Zeichen: `S` Schleim, `M` Hüpfpilz, `F` Fledermaus, `R` Panzerkäfer, `X` Sporenpflanze, `O` Irrlicht, `Y` Glibberkönig, `*` Beere, `H` Herz, `k` Schlüssel, `K` Leuchtpfosten, `^` Stacheln, `J` Federpilz, `E` Mondtor, `W` Schattenmotte, `Q` Hebel, `T` Tropfstein, `V` Kanone, `1`–`6` Leuchtringe (1↔2, 3↔4, 5↔6). Weitere Befehle: `A.I()` Eisboden, `A.L()` Gift- oder Lavabecken, `A.C()` Bröckelplanken, `A.D()` Tor, `A.U()` Aufwind, `A.mp()` fahrende Plattform, `A.fill(x,y,b,h,'r')` rote bzw. `'u'` blaue Schalterblöcke, `'<'` `'>'` Förderbänder. Level-Optionen: `grav`/`jv` Schwerkraft und Sprungkraft, `wind`, `scroll` (Lawine), `flood`. Jedes Level hat eine Welt (`th`): wald, hoehle, abend, eis, sumpf, himmel, dunkel, vulkan, thron, mond, werk, kueste, garten, burg, sterne.
- **Sprunghöhe und Tempo:** in `stepPlay` (`p.vy=-6.1` ist die Sprungkraft, `max=1.9` die Laufgeschwindigkeit).
- **Figuren:** Die Pixelbilder stehen als Textzeilen im Code, jeder Buchstabe ist eine Farbe.

Nach einer Änderung in `sw.js` die Zeile `const CACHE = 'finn-v1'` hochzählen (`finn-v2` …), damit iPhones die neue Version laden.
