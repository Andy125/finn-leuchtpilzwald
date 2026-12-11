# Finn im Leuchtpilzwald

Ein Jump'n'Run in Pixeloptik. Finn, ein Wüstenfuchs mit Rucksack, reist durch 13 Level in acht Welten, sammelt Glühbeeren, gleitet mit seinen Ohren über Abgründe und verwandelt Gegner mit Leuchtsamen in Blumen. Am Ende wartet der Glibberkönig.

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

Alles steckt in einer einzigen Datei (`index.html`), ohne Build-Schritt und ohne Abhängigkeiten.

## Spielen

- **Computer:** Pfeiltasten oder A/D laufen, Leertaste oder ↑ springen (gedrückt halten = gleiten), X oder J werfen, P Pause, M Ton.
- **Handy:** Touch-Knöpfe unter dem Spielfeld. Quer gehalten füllt das Spiel den Bildschirm.

## Als App auf dem iPhone

1. Die GitHub-Pages-Adresse in **Safari** öffnen.
2. Auf **Teilen** tippen, dann **Zum Home-Bildschirm**.
3. Finn startet danach wie eine App im Vollbild und läuft nach dem ersten Öffnen auch offline.

## Selbst anpassen

- **Level:** In `index.html` im Abschnitt `LEVELS`. Jedes Level besteht aus kurzen Befehlen, z. B. `A.G(0,30)` für Boden von Spalte 0 bis 30, `A.P(12,9,5)` für eine Holzplanke, `A.s(22,11,'S')` für einen Gegner. Zeichen: `S` Schleim, `M` Hüpfpilz, `F` Fledermaus, `R` Panzerkäfer, `X` Sporenpflanze, `O` Irrlicht, `Y` Glibberkönig, `*` Beere, `H` Herz, `k` Schlüssel, `K` Leuchtpfosten, `^` Stacheln, `J` Federpilz, `E` Mondtor. Weitere Befehle: `A.I()` Eisboden, `A.L()` Gift- oder Lavabecken, `A.C()` Bröckelplanken, `A.D()` Tor, `A.U()` Aufwind, `A.mp()` fahrende Plattform. Jedes Level hat eine Welt (`th`): wald, hoehle, abend, eis, sumpf, himmel, dunkel, vulkan, thron.
- **Sprunghöhe und Tempo:** in `stepPlay` (`p.vy=-6.1` ist die Sprungkraft, `max=1.9` die Laufgeschwindigkeit).
- **Figuren:** Die Pixelbilder stehen als Textzeilen im Code, jeder Buchstabe ist eine Farbe.

Nach einer Änderung in `sw.js` die Zeile `const CACHE = 'finn-v1'` hochzählen (`finn-v2` …), damit iPhones die neue Version laden.
