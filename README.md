# Finn im Leuchtpilzwald

Ein kleines Jump'n'Run in Pixeloptik. Finn, ein Wüstenfuchs mit Rucksack, läuft durch einen nächtlichen Pilzwald, sammelt Glühbeeren, gleitet mit seinen Ohren über Abgründe und verwandelt Gegner mit Leuchtsamen in Blumen. Drei Level bis zum Mondtor.

Alles steckt in einer einzigen Datei (`index.html`), ohne Build-Schritt und ohne Abhängigkeiten.

## Spielen

- **Computer:** Pfeiltasten oder A/D laufen, Leertaste oder ↑ springen (gedrückt halten = gleiten), X oder J werfen, P Pause, M Ton.
- **Handy:** Touch-Knöpfe unter dem Spielfeld. Quer gehalten füllt das Spiel den Bildschirm.

## Als App auf dem iPhone

1. Die GitHub-Pages-Adresse in **Safari** öffnen.
2. Auf **Teilen** tippen, dann **Zum Home-Bildschirm**.
3. Finn startet danach wie eine App im Vollbild und läuft nach dem ersten Öffnen auch offline.

## Selbst anpassen

- **Level:** In `index.html` im Abschnitt `LEVELS`. Jedes Level besteht aus kurzen Befehlen, z. B. `A.G(0,30)` für Boden von Spalte 0 bis 30, `A.P(12,9,5)` für eine Holzplanke, `A.s(22,11,'S')` für einen Gegner. Zeichen: `S` Schleim, `M` Hüpfpilz, `F` Fledermaus, `*` Beere, `H` Herz, `K` Leuchtpfosten, `^` Kristallstacheln, `E` Mondtor.
- **Sprunghöhe und Tempo:** in `stepPlay` (`p.vy=-6.1` ist die Sprungkraft, `max=1.9` die Laufgeschwindigkeit).
- **Figuren:** Die Pixelbilder stehen als Textzeilen im Code, jeder Buchstabe ist eine Farbe.

Nach einer Änderung in `sw.js` die Zeile `const CACHE = 'finn-v1'` hochzählen (`finn-v2` …), damit iPhones die neue Version laden.
