# -*- coding: utf-8 -*-
"""Lastbank bedienen, Schritt fuer Schritt. Fuer Anfaenger ohne Technikerausbildung.
Sicherheits- und Bedieninhalte aus dem Avtron 8000 Series User Manual,
Revision 5038 V3.2, sowie dem Sigma PC Quick Start, Publikation 5164."""
import sys, os
SKILL = ("/root/.claude/skills/synced/"
         "986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/"
         "mit-praesentation/assets")
sys.path.insert(0, SKILL)
from mit_deck import (Deck, RED, DARK, DARKER, LIGHT, BLACK, WHITE, SOFT, LINE,
                      F_TITLE, F_BODY, L, R, W, BODY_TOP, BODY_BOTTOM, cols)
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

IMG = "/home/user/Burak/build/bedien_assets"
OUT = "/home/user/Burak/Lastbank_bedienen_Schritt_fuer_Schritt.pptx"
GREEN = DARKER

d = Deck(OUT, footer="MiT Strom · Lastbank bedienen · Rev. 1 · 02.12.2026")


def liste(s, x, y, w, items, step=0.80, bs=12.5, hs=13.5, size=0.52):
    for i, (head, body) in enumerate(items):
        yy = y + i * step
        d.badge(s, x, yy, size, str(i + 1), RED, 13)
        tf = d.tb(s, x + size + 0.22, yy - 0.04, w - size - 0.22, 0.42)
        p = tf.paragraphs[0]; p.line_spacing = 1.0
        d.run(p, head, hs, BLACK, F_BODY, bold=True)
        if body:
            tf = d.tb(s, x + size + 0.22, yy + 0.33, w - size - 0.22, 0.50)
            p = tf.paragraphs[0]; p.line_spacing = 1.05
            d.run(p, body, bs, DARK)


def punkte(s, x, y, w, items, step=0.62, fs=13, col=RED, fg=DARK):
    for i, t in enumerate(items):
        yy = y + i * step
        d.rect(s, x, yy + 0.10, 0.13, 0.13, col)
        tf = d.tb(s, x + 0.34, yy - 0.02, w - 0.34, 0.56)
        p = tf.paragraphs[0]; p.line_spacing = 1.08
        d.run(p, t, fs, fg)


def pic(s, name, x, y, w=None, h=None):
    kw = {}
    if w: kw['width'] = Inches(w)
    if h: kw['height'] = Inches(h)
    return s.shapes.add_picture(os.path.join(IMG, name), Inches(x), Inches(y), **kw)


# ============================================================ 1 Titel
d.cover(["Lastbank bedienen,", "Schritt für Schritt"],
        "Für alle, die das zum ersten Mal machen",
        eyebrow="Mobil in Time AG · An Aggreko Company · Strom Schweiz",
        author="Burak Ücöz · Project Manager Switzerland · 02.12.2026",
        stats=[("6", "Regeln"), ("5", "Min Lüfter")])

# ============================================================ 2 Was ist das
s = d.content("00 · Worum es geht", "Die Lastbank ist der künstliche Verbraucher")
tf = d.tb(s, L, 2.05, 11.9, 0.70)
p = tf.paragraphs[0]; p.line_spacing = 1.2
d.run(p, "Ein Generator muss zeigen, dass er Leistung liefern kann. Dazu braucht er "
          "etwas, das die Leistung abnimmt. Genau das ist die Lastbank: sie verheizt "
          "den Strom in Widerständen und bläst die Wärme als heisse Luft nach oben weg.",
      14, DARK)
pic(s, "uebersicht.png", L, 2.95, w=11.93)
d.band(s, 5.95, "Deshalb ist die Lastbank im Betrieb heiss und laut. Beides ist normal. "
                "Gefährlich wird es erst, wenn die Luft nicht wegkann.",
       bold_prefix="Merke:", fill=LIGHT, h=0.72, fs=13)

# ============================================================ 3 Sicherheit
s = d.content("01 · Sicherheit", "Sechs Regeln. Ohne die fängst du nicht an.")
xs, cw = cols(2)
for i, (titel, text) in enumerate([
  ("Leute wegschicken", "Wer nicht am Test arbeitet, bleibt weg von Lastbank und Generator."),
  ("Nichts anfassen", "Die Austrittsluft verbrennt dir die Haut. Auch noch Minuten nach dem Test."),
  ("Luft frei halten", "Oben und unten nichts davorstellen. Keine Papiere, Folien oder "
   "Plastiksäcke in der Nähe, die werden angesaugt."),
  ("Türen zu", "Alle Türen, Abdeckungen und Schutzgitter geschlossen und an Ort."),
  ("Erden", "Lastbank und Generator müssen geerdet sein. Beides, nicht nur eins."),
  ("Lüfter nachlaufen lassen", "Nach dem Test fünf Minuten weiterlaufen lassen, "
   "bevor du abschaltest."),
]):
    x = xs[i % 2]; y = 2.05 + (i // 2) * 1.55
    d.rect(s, x, y, cw, 1.38, RED if i in (1, 5) else DARK)
    d.badge(s, x + 0.30, y + 0.28, 0.52, str(i + 1),
            WHITE if i in (1, 5) else RED, 14, RED if i in (1, 5) else WHITE)
    tf = d.tb(s, x + 1.02, y + 0.26, cw - 1.30, 0.40)
    d.run(tf.paragraphs[0], titel, 15, WHITE, F_BODY, bold=True)
    tf = d.tb(s, x + 1.02, y + 0.70, cw - 1.30, 0.60)
    p = tf.paragraphs[0]; p.line_spacing = 1.08
    d.run(p, text, 11.5, WHITE if i in (1, 5) else SOFT)
d.notes(s, "Quelle: Avtron 8000 Series User Manual, Kapitel Safety First.")

# ============================================================ 4 Aufstellen
s = d.content("02 · Aufbau", "Aufstellen: vier Meter Luft auf jeder Seite")
pic(s, "aufstellen.png", L, 2.05, w=11.93)
d.band(s, 5.90, "Blickt die heisse Luft auf eine Wand oder auf die zweite Lastbank, "
                "saugt das Gerät seine eigene Abluft wieder an und geht kaputt.",
       bold_prefix="Warum vier Meter:", fill=DARK, h=0.78, fs=13)

# ============================================================ 5 Anschliessen
s = d.content("02 · Aufbau", "Kabel anschliessen und erden")
liste(s, L, 2.10, 5.90, [
 ("Kabel prüfen", "Unbeschädigt, ausreichend dimensioniert, Anschlüsse fest."),
 ("Kabel verlegen", "In weichen Bogen, nicht gespannt, nicht gequetscht. So legen, "
  "dass niemand stolpert und niemand daran ziehen kann."),
 ("Durch die Kabelverschraubung", "Kabel immer durch die vorgesehene Platte in den "
  "Klemmenraum führen, nicht daneben."),
 ("Tür des Klemmenraums schliessen", "Die muss während des Tests zu sein."),
], step=0.88)
d.rect(s, 6.60, 2.10, 5.80, 2.95, RED)
tf = d.tb(s, 6.95, 2.38, 5.10, 0.44)
d.run(tf.paragraphs[0], "Erdung ist Pflicht", 16, WHITE, F_BODY, bold=True)
punkte(s, 6.95, 2.95, 5.10, [
 "Lastbank erden.",
 "Generator erden.",
 "Querschnitt mindestens halb so gross wie die Leistungsleiter.",
], step=0.58, fs=12.5, col=WHITE, fg=WHITE)
d.band(s, 5.72, "Schliess niemals an, solange der Generator läuft oder Spannung "
                "anliegt. Erst spannungsfrei, dann anschliessen.",
       bold_prefix="Vor dem Anschliessen:", fill=DARK, h=0.72, fs=13)

# ============================================================ 6 Checkliste
s = d.content("02 · Aufbau", "Letzter Blick, bevor Spannung drauf kommt")
xs, cw = cols(2)
for i, txt in enumerate([
  "Vier Meter frei auf jeder Seite",
  "Luftein- und austritt frei, nichts davor",
  "Alle Türen und Abdeckungen zu",
  "Lastbank und Generator geerdet",
  "Kabel fest, unbeschädigt, keine Stolperstelle",
  "Nichts Brennbares in der Nähe des Luftaustritts",
  "Unbeteiligte Personen weg",
  "Feuerlöscher in der Nähe und zugänglich",
]):
    x = xs[i % 2]; y = 2.15 + (i // 2) * 1.05
    d.rect(s, x, y, 0.42, 0.42, LIGHT)
    tf = d.tb(s, x + 0.65, y - 0.02, cw - 0.80, 0.55)
    p = tf.paragraphs[0]; p.line_spacing = 1.1
    d.run(p, txt, 14, DARK)
d.band(s, 6.00, "Einer hakt ab, einer kontrolliert. Zwei Personen, nicht eine.",
       bold_prefix="Vier-Augen-Prinzip:", fill=RED, h=0.70, fs=13.5)

# ============================================================ 7 Einschalten
s = d.content("03 · Einschalten", "Am Schaltschrank der Lastbank")
pic(s, "isolator.png", 10.30, 2.20, h=2.60)
liste(s, L, 2.15, 9.60, [
 ("Hauptschalter für Lüfter und Steuerung auf I", "Der Drehschalter am Schrank. "
  "Stellung I heisst ein."),
 ("Warten, bis nur noch Stop leuchtet", "Beim Einschalten leuchten Start und Stop "
  "gemeinsam, das ist der Selbsttest. Erst wenn nur noch Stop leuchtet, weiter."),
 ("Start drücken", "Jetzt ist die Steuerung aktiv. Lüfter und Last laufen noch nicht, "
  "das kommt erst auf Befehl."),
], step=1.05)
d.band(s, 5.70, "Drückst du Start zu früh, meldet das Handgerät "
                "„Stop Pressed on Load Bank“. Dann einfach Stop drücken, warten, "
                "nochmal Start.", bold_prefix="Häufigster Anfängerfehler:",
       fill=LIGHT, h=0.85, fs=13)

# ============================================================ 8 Handgeraet Tasten
s = d.content("04 · Handgerät", "Die Tasten, mehr gibt es nicht")
pic(s, "tastatur.png", 0.90, 2.20, h=3.60)
liste(s, 5.20, 2.15, 7.20, [
 ("F1 bis F4", "Vier Tasten unter dem Bildschirm. Was sie tun, steht jeweils im "
  "Bildschirm direkt darüber. Ändert sich je nach Seite."),
 ("Plus und Minus", "Stellt den markierten Wert grösser oder kleiner."),
 ("Grünes I", "Last aufschalten. Nochmal drücken, wenn Last schon liegt: "
  "das Gerät korrigiert dann nach."),
 ("Rotes O", "Last abwerfen. Bricht auch einen laufenden Automatiktest ab."),
], step=1.05)
d.band(s, 6.00, "Dauerlicht heisst Last liegt an. Blinken im Sekundentakt heisst "
                "Automatiktest läuft. Schnelles Blinken heisst, die Last wird gerade "
                "heruntergefahren.", bold_prefix="Die grüne Lampe:", fill=DARK,
       h=0.72, fs=13)

# ============================================================ 9 Handgeraet Pruefling
s = d.content("04 · Handgerät", "Dem Gerät sagen, was für ein Generator dranhängt")
liste(s, L, 2.15, 11.90, [
 ("F1 drücken, Beschriftung Check", "Du landest auf der Seite mit den Daten des Prüflings."),
 ("Stimmen die Werte?", "Spannung, Frequenz und Leistung mit dem Typenschild des "
  "Generators vergleichen. Stimmt alles, F4 drücken, Beschriftung Test. Fertig."),
 ("Stimmen sie nicht: F2 drücken, Beschriftung New", "Das Gerät misst Spannung und "
  "Frequenz selbst und setzt die nächstliegenden Normwerte ein."),
 ("Leistung von Hand einstellen", "Mit Plus und Minus, oder mit F1 durch die "
  "Standardwerte blättern, Beschriftung Preset."),
 ("F4 drücken, Beschriftung OK", "Erst wenn die Werte mit dem Typenschild übereinstimmen."),
], step=0.88)
d.band(s, 6.05, "Steht hier die falsche Leistung, bedeutet 100 Prozent nicht 100 Prozent. "
                "Der ganze Test ist dann wertlos.", bold_prefix="Wichtig:",
       fill=RED, h=0.65, fs=13)

# ============================================================ 10 Handgeraet Last
s = d.content("04 · Handgerät", "Last aufschalten und wieder abwerfen")
liste(s, L, 2.15, 5.90, [
 ("Last vorwählen", "Mit Plus und Minus den Prozentwert einstellen, zum Beispiel 25."),
 ("Grünes I drücken", "Die Last wird aufgeschaltet. Grüne Lampe geht an."),
 ("Beobachten", "In der Statuszeile läuft die Zeit seit dem Aufschalten."),
], step=1.00)
liste(s, 6.60, 2.15, 5.80, [
 ("Nachkorrigieren", "Grünes I nochmal drücken. Das Gerät gleicht Abweichungen "
  "durch Spannung und Temperatur aus."),
 ("Nächste Stufe", "Neuen Prozentwert vorwählen, dann grünes I."),
 ("Beenden", "Rotes O drücken. Last ist weg."),
], step=1.00)
d.band(s, 5.45, "Nie von null direkt auf volle Last springen, wenn es nicht ausdrücklich "
                "im Testprogramm so steht. In Stufen hochfahren.",
       bold_prefix="Faustregel:", fill=DARK, h=0.72, fs=13)

# ============================================================ 11 Laptop verbinden
s = d.content("05 · Laptop", "Verbinden und Sigma Unity starten")
pic(s, "unity_load.png", 7.60, 2.10, h=4.00)
liste(s, L, 2.20, 7.00, [
 ("Zuerst Kabel, dann Software", "Steuerkabel von der Lastbank an das USB-Interface, "
  "Interface an den Laptop. Erst dann Unity starten."),
 ("Lastbänke erkennen lassen", "Unity sucht selbst. Die Zahl im Kreis neben Setup "
  "muss zur Anzahl angeschlossener Bänke passen."),
 ("Findet Unity nichts", "Kabel prüfen. Bei mehreren Bänken muss jede eine eigene "
  "Nummer am Drehschalter haben."),
], step=1.10)
d.band(s, 6.05, "Handgerät oder Laptop, nicht beides gleichzeitig steuern.",
       bold_prefix="Eine Steuerung aufs Mal:", fill=RED, h=0.65, fs=13.5)

# ============================================================ 12 Laptop Programm
s = d.content("05 · Laptop", "Testprogramm laden")
pic(s, "editor.png", 9.10, 2.08, w=3.30)
liste(s, L, 2.18, 8.40, [
 ("ZIP entpacken", "Nicht im ZIP arbeiten."),
 ("Datei in Notepad öffnen, alles kopieren", "Strg + A, dann Strg + C. "
  "Nie aus einer PDF oder aus Word kopieren."),
 ("In Unity: Setup, dann Create/Edit Test Script", ""),
 ("Namen vergeben, Code einsetzen", "Ins grosse Feld klicken, Strg + A, Strg + V."),
 ("Speichern und rote Zeile prüfen", "Diskettensymbol. Unten muss leer bleiben."),
], step=0.70)
d.band(s, 5.88, "Last mit Dezimalstelle und grossem W, Leistungsfaktor mit zwei "
                "Dezimalstellen. Also 187.0kW und 1.00, nie 187kw und 1.",
       bold_prefix="Schreibweise:", fill=DARK, h=0.80, fs=12.5)

# ============================================================ 13 Laptop starten
s = d.content("05 · Laptop", "Test starten und mitlaufen lassen")
pic(s, "aufnahme.png", L, 2.15, w=5.60)
pic(s, "startstop.png", 6.45, 2.15, w=4.60)
liste(s, L, 4.38, 5.80, [
 ("Aufzeichnung einschalten", "Runder Knopf oben. Die Uhr daneben muss laufen."),
 ("Netzanalysator starten", "Zweitmessung, sonst kein anerkannter Nachweis."),
], step=0.78)
liste(s, 6.45, 4.38, 5.90, [
 ("Lauf starten", "Grünes I. Das Programm arbeitet die Stufen selbst ab."),
 ("Abbruch jederzeit", "Rotes O. Last sofort weg."),
], step=0.78)
d.band(s, 5.98, "Ohne Aufzeichnung gibt es keinen Bericht. Immer zuerst aufzeichnen, "
                "dann starten.", bold_prefix="Reihenfolge:", fill=RED, h=0.72, fs=13)

# ============================================================ 14 Abschalten
s = d.content("06 · Beenden", "Abschalten in der richtigen Reihenfolge")
d.steps(s, [
 ("01", "Last weg", ["Rotes O drücken.", "Lampe geht aus."]),
 ("02", "Lüfter laufen lassen", ["Fünf Minuten.", "Nicht abkürzen."]),
 ("03", "Stop drücken", ["Steuerung aus,", "Schrank bleibt versorgt."]),
 ("04", "Hauptschalter auf 0", ["Lüfter und Steuerung", "sind jetzt stromlos."]),
])
d.band(s, 5.60, "Schaltest du den Lüfter sofort nach dem Test ab, staut sich die Hitze "
                "im Gerät. Die Lastbank hält das aus, aber beim nächsten Start kommt ein "
                "Schwall heisse Luft heraus. Halte dann den Austritt frei.",
       bold_prefix="Warum fünf Minuten:", fill=DARK, h=1.00, fs=13)

# ============================================================ 15 Not-Aus
s = d.content("07 · Notfall", "Drei Wege, die Last sofort wegzunehmen")
xs, cw = cols(3)
for i, (t1, t2, t3) in enumerate([
  ("Rotes O", "am Handgerät oder im Laptop",
   "Nimmt die Last weg. Lüfter läuft weiter. Der normale Weg."),
  ("Not-Aus-Pilz", "am Schaltschrank",
   "Last weg, Lüfter stoppt, Steuerung bleibt versorgt. Zum Entriegeln drehen."),
  ("Hauptschalter auf 0", "Lüfter und Steuerung",
   "Last weg, alles aus. Kann abgeschlossen werden."),
]):
    x = xs[i]
    d.rect(s, x, 2.05, cw, 2.60, RED if i == 0 else DARK)
    tf = d.tb(s, x + 0.32, 2.32, cw - 0.64, 0.50)
    d.run(tf.paragraphs[0], t1, 20, WHITE, F_BODY, bold=True)
    tf = d.tb(s, x + 0.32, 2.88, cw - 0.64, 0.40)
    d.run(tf.paragraphs[0], t2, 12, WHITE if i == 0 else SOFT)
    tf = d.tb(s, x + 0.32, 3.38, cw - 0.64, 1.10)
    p = tf.paragraphs[0]; p.line_spacing = 1.1
    d.run(p, t3, 12.5, WHITE if i == 0 else SOFT)
d.band(s, 4.95, "Stop-Taster und Hauptschalter trennen die Lastbank NICHT vom Generator. "
                "Teile der Verdrahtung bleiben unter Spannung. Wer in den Schrank greifen "
                "will, schaltet zuerst den Generator ab und stellt die Spannungsfreiheit fest.",
       bold_prefix="Lebenswichtig:", fill=RED, h=1.05, fs=13.5)
d.notes(s, "Quelle: Avtron 8000 Series Manual, Emergency Shutdown Procedures, Seite 3-11.")

# ============================================================ 16 Stoerungen
s = d.content("08 · Störungen", "Wenn etwas blinkt oder meldet")
d.table(s, [
 ["Was du siehst", "Was es heisst", "Was du machst"],
 ["Stop-Lampe blinkt dauernd", "Warnung, zum Beispiel zu hohe Temperatur. "
  "Das Gerät läuft weiter.", "Ursache suchen. Lüftung frei? Abluft staut sich?"],
 ["Lampe Supply-on-Test blinkt", "Warnung am Prüfling.", "Generator prüfen, Spannung "
  "und Frequenz ablesen."],
 ["„Stop Pressed on Load Bank“", "Start wurde zu früh gedrückt, oder ein Not-Aus "
  "ist noch gedrückt.", "Alle Not-Aus entriegeln. Warten bis nur Stop leuchtet, "
  "dann Start."],
 ["„No Load Banks Active“", "Das Handgerät findet keine Lastbank.",
  "Steuerkabel prüfen. Bei mehreren Bänken jede eigene Nummer geben."],
 ["„Fan Tripped“", "Der Lüfterschutz hat ausgelöst.", "Lüfter auf Blockade prüfen, "
  "dann Schutzschalter zurücksetzen."],
], colw=[3.4, 4.5, 4.3], y=2.05, h=3.55, fs=11.5)
d.band(s, 5.85, "Fehler zurücksetzen geht immer gleich: Ursache beseitigen, "
                "Stop drücken, dann Start. Läuft es dann nicht, Techniker holen.",
       bold_prefix="Immer dieselbe Reihenfolge:", fill=LIGHT, h=0.80, fs=13)

# ============================================================ 17 Schluss
d.closing("Die vier Sätze",
          ["Luft frei, Türen zu.", "Erst erden, dann Strom.",
           "Rotes O nimmt die Last.", "Lüfter fünf Minuten."],
          ["Burak Ücöz · Project Manager Switzerland",
           "Mobil in Time AG · An Aggreko Company"])

d.save(title="Lastbank bedienen, Schritt fuer Schritt",
       author="Burak Ücöz")
print("PPTX:", OUT, os.path.getsize(OUT), "Bytes")
