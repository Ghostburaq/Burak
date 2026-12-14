# -*- coding: utf-8 -*-
"""Ergaenzt Uebersicht und PO-Spiegel und ordnet die Blaetter."""
import re
p = "make_verrechnung_xlsx.py"
s = open(p, encoding="utf-8").read()

add = '''
# ---------------------------------------------------------------- Uebersicht
WU = [6, 44, 20, 20, 20, 20, 24]
ws = b.sheet("Übersicht", "Verrechnung ZRH12 Winterthur",
             "Personalkosten September bis November 2026 und Nachverrechnung Grosslastbank November bis Dezember 2026",
             widths=WU)
r = 8
b.section(ws, r, "Rechnungsspiegel"); r += 1
top = r
rows = [
    [1, "Personalkosten September 2026", "01.09. bis 30.09.2026", "[Rg-Nr.]",
     "='Personal September'!G44", "='Personal September'!G46", "[offen]"],
    [2, "Personalkosten Oktober 2026", "01.10. bis 31.10.2026", "[Rg-Nr.]",
     "='Personal Oktober'!G44", "='Personal Oktober'!G46", "[offen]"],
    [3, "Personalkosten November 2026", "01.11. bis 30.11.2026", "[Rg-Nr.]",
     "='Personal November'!G44", "='Personal November'!G46", "[offen]"],
    [4, "Nachverrechnung Grosslastbank LB01206", "01.11. bis 31.12.2026", "[Rg-Nr.]",
     "='Grosslastbank Nov-Dez'!G43", "='Grosslastbank Nov-Dez'!G45", "[offen]"],
]
last_r = b.table(ws, ["Pos.", "Rechnung", "Leistungszeitraum", "Rechnungsnummer",
                      "Netto CHF", "Brutto CHF", "Status"], rows, top=top,
                 formats=[None, None, None, None, "chf", "chf", None],
                 align=["c", "l", "l", "l", "r", "r", "c"],
                 total={"Netto CHF": "sum", "Brutto CHF": "sum"}, total_label="Total",
                 freeze=False, autofilter=False)
r = last_r + 2

b.section(ws, r, "Abgleich gegen den freigegebenen Rahmen"); r += 1
tp = r
pers_sum = "='Personal September'!G44+'Personal Oktober'!G44+'Personal November'!G44"
rows = [
    [1, "Freigegebener Rahmen Personal, Verweis Lee", "September bis November 2026", "Zusage", RAHMEN, "[Beleg zur Zusage]"],
    [2, "Ist Personalkosten netto aus Stundenrapport", "September bis November 2026", "Rapport", pers_sum, "[Rapporte Nr.]"],
    [3, "Differenz Rahmen minus Ist", "", "Rechnung",
     "=F" + str(tp + 1) + "-F" + str(tp + 2), "Positiv: Rahmen reicht. Negativ: PO-Erhöhung nötig."],
]
last_x = b.table(ws, ["Pos.", "Position", "Zeitraum", "Grundlage", "Betrag CHF", "Nachweis"], rows,
                 top=tp, formats=[None, None, None, None, "chf", None],
                 align=["c", "l", "l", "l", "r", "l"], freeze=False, autofilter=False)
r = last_x + 2
b.note(ws, r, "Die drei Personalrechnungen bilden die tatsächlich geleisteten Stunden ab, "
              "nicht ein Drittel des Rahmens. Reicht der Rahmen nicht, geht die PO-Erhöhung "
              "über Markus an die Bestellstelle, bevor die Rechnungen den Betrag ausweisen.")
r += 2

b.section(ws, r, "Freigabe und Versandweg"); r += 1
tp = r
rows = [
    [1, "Fachliche Prüfung der Stunden und Rapporte", "Burak Ücöz", "vor Freigabe", "[Datum]", "[offen]"],
    [2, "Freigabe der Rechnungsbeträge", "Roberto [Nachname]", "nach Prüfung", "[Datum]", "[offen]"],
    [3, "Freigabe der Rechnungsbeträge", "Stefan [Nachname]", "nach Prüfung", "[Datum]", "[offen]"],
    [4, "Zuordnung zu den POs und Prüfung der PO-Positionen", "Markus [Nachname]", "nach Freigabe", "[Datum]", "[offen]"],
    [5, "Versand der Rechnungen an die Kreditorenstelle", "Markus [Nachname]", "nach PO-Zuordnung", "[Datum]", "[offen]"],
]
last_f = b.table(ws, ["Schritt", "Handlung", "Verantwortlich", "Zeitpunkt", "Datum", "Status"], rows,
                 top=tp, formats=[None, None, None, None, None, None],
                 align=["c", "l", "l", "l", "l", "c"], freeze=False, autofilter=False)
b.note(ws, last_f + 2,
       "Keine Rechnung verlässt das Haus, bevor Roberto und Stefan freigegeben haben und "
       "Markus bestätigt hat, dass die PO eine Position für Personalkosten führt. "
       "Fehlt diese Position, wird die Rechnung in der Kreditorenprüfung abgewiesen.")

# ---------------------------------------------------------------- PO-Spiegel
WP = [6, 40, 22, 20, 20, 20, 24]
ws = b.sheet("PO-Spiegel", "PO-Spiegel Heat-Load-Bank und Grosslastbank",
             "ZRH12 Winterthur · Aufteilung der Kosten auf die beiden Bestellungen", widths=WP)
r = 8
b.section(ws, r, "Bestellungen"); r += 1
tp = r
rows = [
    [1, "Heat-Load-Bank", "[PO-Nr.]", "[Datum]", "[PO-Wert CHF]", "[Positionen gemäss PO]", "[enthält Personal: ja / nein]"],
    [2, "Grosslastbank LB01206", "[PO-Nr.]", "[Datum]", "[PO-Wert CHF]", "[Positionen gemäss PO]", "[enthält Personal: ja / nein]"],
]
last_po = b.table(ws, ["Pos.", "Gegenstand", "PO-Nummer", "PO-Datum", "PO-Wert CHF",
                       "Positionen", "Personalposition vorhanden"], rows, top=tp,
                  formats=[None, None, None, None, "chf", None, None],
                  align=["c", "l", "l", "l", "r", "l", "l"], freeze=False, autofilter=False)
r = last_po + 2

b.section(ws, r, "Zuordnung der Kosten"); r += 1
tp = r
rows = [
    [1, "Personalkosten September 2026", "[CHF Heat-Load-Bank]", "[CHF Grosslastbank]",
     "='Personal September'!G44", "[Schlüssel oder zeilenweise]"],
    [2, "Personalkosten Oktober 2026", "[CHF Heat-Load-Bank]", "[CHF Grosslastbank]",
     "='Personal Oktober'!G44", "[Schlüssel oder zeilenweise]"],
    [3, "Personalkosten November 2026", "[CHF Heat-Load-Bank]", "[CHF Grosslastbank]",
     "='Personal November'!G44", "[Schlüssel oder zeilenweise]"],
    [4, "Nachverrechnung Grosslastbank inkl. Material", "0.00", "='Grosslastbank Nov-Dez'!G43",
     "='Grosslastbank Nov-Dez'!G43", "vollständig Grosslastbank"],
]
last_z = b.table(ws, ["Pos.", "Kostenblock", "Anteil Heat-Load-Bank", "Anteil Grosslastbank",
                      "Netto gesamt CHF", "Aufteilungsgrundlage"], rows, top=tp,
                 formats=[None, None, "chf", "chf", "chf", None],
                 align=["c", "l", "r", "r", "r", "l"],
                 total={"Netto gesamt CHF": "sum"}, total_label="Total netto",
                 freeze=False, autofilter=False)
b.note(ws, last_z + 2,
       "Die Aufteilung je Zeile steht in den Monatsblättern in der Spalte PO-Zuordnung. "
       "Die Summe der beiden Anteile muss dem Nettobetrag entsprechen, sonst stimmt die "
       "Zuordnung nicht und die Rechnung wird geteilt zurückgewiesen.")

# Blattreihenfolge: Übersicht zuerst, PO-Spiegel zuletzt
names = [w.title for w in b.wb.worksheets]
order = ["Übersicht", "Personal September", "Personal Oktober", "Personal November",
         "Grosslastbank Nov-Dez", "PO-Spiegel"]
b.wb._sheets = [b.wb[n] for n in order if n in names]

b.save()
'''

s = s.replace('\nb.save()\nprint("ok", OUT)', add + '\nprint("ok", OUT)')
open(p, "w", encoding="utf-8").write(s)
print("patched")
