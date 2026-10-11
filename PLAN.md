# Musik-Visualizer in Python: Lernplan

Ziel: Ein eigener Musik-Visualizer, der Audio einliest, die Frequenzen analysiert und dazu etwas zeichnet.
Du schreibst den Code selbst. Claude ist dein Tutor: erklärt, beantwortet Fragen und hilft beim Debuggen.

## So arbeiten wir

- **Du schreibst, Claude erklärt.** Claude schreibt keine fertigen Lösungen, sondern gibt Hinweise, Erklärungen und kleine Beispiele.
- **Fragen ist erwünscht.** Auch die einfachen. Schreib einfach, was du nicht verstehst.
- **Debuggen zusammen.** Kopiere die komplette Fehlermeldung und den passenden Code in den Chat.
- **Kleine Schritte.** Nach jeder Stufe läuft etwas Sichtbares. Das hält die Motivation oben.
- **Regelmäßig speichern.** Nach jeder Stufe ein Commit nach GitHub.

## Offene Entscheidungen

Bitte bei Gelegenheit festlegen. Bis dahin gelten die Standardwerte.

| Frage | Standard | Alternativen |
|---|---|---|
| Fenster und Zeichnen | `pygame` | `matplotlib`, `tkinter` |
| Audioquelle | WAV-Datei | Mikrofon, Systemsound |
| Look | Frequenzbalken | Wellenform, Kreis, Partikel |
| Wie viel selbst bauen? | `numpy` für die FFT | FFT später selbst schreiben |

## Stufe 0: Setup

- [ ] Python-Version prüfen: `python3 --version`
- [ ] Virtuelle Umgebung anlegen: `python3 -m venv .venv`, dann `source .venv/bin/activate`
- [ ] Pakete installieren: `pip install numpy pygame`
- [ ] `main.py` anlegen, das `print("Hallo")` ausgibt
- [ ] Erster Commit und Push zu GitHub

Du lernst: Terminal, Umgebungen, Pakete, Dateien ausführen.

## Stufe 1: Python-Grundlagen (so viel wie nötig)

- [ ] Variablen, Zahlen, Text
- [ ] Listen und Schleifen (`for`, `while`)
- [ ] Funktionen (`def`)
- [ ] Mini-Übung: Eine Liste von Zahlen durchlaufen und das Maximum finden

Du lernst genau das, was der Visualizer später braucht. Mehr nicht.

## Stufe 2: Ein Fenster mit Bewegung

- [ ] Ein `pygame`-Fenster öffnen
- [ ] Die Game-Loop verstehen: Events lesen, zeichnen, aktualisieren, mit 60 FPS
- [ ] Ein Rechteck zeichnen, das sich bewegt
- [ ] Fenster sauber schließen

Ergebnis: Ein Rechteck hüpft über den Bildschirm.

## Stufe 3: Audio verstehen und einlesen

- [ ] Was ist Audio? Samples, Samplerate (zum Beispiel 44100 pro Sekunde), Kanäle
- [ ] Eine WAV-Datei mit dem Modul `wave` einlesen
- [ ] Die Samples in ein `numpy`-Array umwandeln
- [ ] Die Wellenform als Linie zeichnen

Ergebnis: Du siehst die Wellenform deines Songs.

## Stufe 4: Musik abspielen und synchron zeichnen

- [ ] Den Song mit `pygame.mixer` abspielen
- [ ] Die aktuelle Abspielposition bestimmen
- [ ] Immer den passenden kleinen Ausschnitt der Samples zeichnen

Ergebnis: Die Wellenform läuft passend zur Musik.

## Stufe 5: Frequenzen mit der FFT

- [ ] Idee der FFT: Aus Wellenform wird "wie viel Bass, Mitten, Höhen"
- [ ] Mit `numpy.fft.rfft` ein Frequenzspektrum berechnen
- [ ] Fensterfunktion (Hann), damit das Spektrum sauber wird
- [ ] Beträge berechnen und logarithmisch skalieren
- [ ] Frequenzen in Bänder gruppieren (zum Beispiel 32 Balken)

Ergebnis: Eine Liste von Zahlen, eine pro Balken.

## Stufe 6: Der erste echte Visualizer

- [ ] Die Bänder als Balken zeichnen
- [ ] Werte glätten, damit es nicht flackert (Abfallgeschwindigkeit)
- [ ] Farben abhängig von Höhe oder Frequenz

Ergebnis: Dein erster funktionierender Visualizer.

## Stufe 7: Eigener Stil und Extras

Such dir aus, was dich reizt:

- [ ] Bass-Erkennung: Beat löst einen Effekt aus (Pulsieren, Flash)
- [ ] Kreisförmiger Visualizer
- [ ] Partikel, die zur Musik reagieren
- [ ] Mikrofon-Eingang statt Datei
- [ ] Datei per Drag-and-drop laden
- [ ] **Challenge:** Die FFT selbst schreiben statt `numpy.fft` zu nutzen

## Stufe 8: Aufräumen

- [ ] Code in Funktionen und Dateien aufteilen
- [ ] Kommentare und eine kurze `README.md`
- [ ] Einstellungen oben in der Datei sammeln (Farben, Anzahl Balken)

## Wenn du feststeckst

1. Fehlermeldung von unten nach oben lesen. Die letzte Zeile sagt, was schiefging.
2. Die Zeilennummer in der Meldung zeigt, wo.
3. Mit `print(...)` Werte ausgeben und prüfen.
4. Dann Claude fragen: Fehlermeldung, Code und was du erwartet hast.
