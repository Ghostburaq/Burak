# -*- coding: utf-8 -*-
"""ZRH12: Rechnung Nachverrechnung Grosslastbank Nov/Dez inkl. Material."""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mit_docx import Doc
from mit_fix import nosplit, mark_placeholders, band
from make_rechnungen import kopf, parteien, zahlung, beilagen
import mit_brand as B

OUT = "/home/user/Burak/ZRH12_Verrechnung"
path = os.path.join(OUT, "ZRH12_Rechnung_04_Grosslastbank_Nachverrechnung_Nov-Dez_2026.docx")

d = Doc(path, doc_title="Rechnung Nachverrechnung Grosslastbank LB01206")
kopf(d, "Rechnung",
     "Nachverrechnung Grosslastbank LB01206 · November und Dezember 2026 · ZRH12 Winterthur",
     meta=[("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
           ("Rechnungsdatum", "[TT.MM.JJJJ]"),
           ("Leistungszeitraum", "01.11.2026 bis 31.12.2026"),
           ("Gegenstand", "Grosslastbank LB01206, 5'000 kVA / 400 V"),
           ("Bestellung / PO", "[PO-Nr. Grosslastbank]"),
           ("Ansprechpartner", "Burak Ücöz, Sales Engineer Power")])

parteien(d)

d.h1("Gegenstand der Leistung", "2")
d.p("Nachverrechnung der Grosslastbank LB01206 für den Zeitraum vom 01.11.2026 bis zum "
    "31.12.2026 auf der Anlage ZRH12 in Winterthur, einschliesslich der Nebenleistungen "
    "für Transport, Auf- und Abbau sowie des eingesetzten Anschlussmaterials.")
d.bullets([
    ("Anlage:", "Grosslastbank LB01206, 5'000 kVA bei 400 V, zwei Leistungsschalter"),
    ("Leistungsart:", "Miete nach Einsatztagen, Nebenleistungen und Material nach Aufwand"),
    ("Leistungsort:", "ZRH12 Winterthur"),
    ("Nachweis:", "Einsatzprotokolle, Lieferscheine und Materialbelege, siehe Beilagen"),
])

d.h1("Miete und Nebenleistungen", "3")
t = d.table([
    ["Pos.", "Leistung", "Einheit", "Menge", "Ansatz CHF", "Betrag CHF"],
    ["1", "Miete Grosslastbank LB01206", "Tage", "[n]", "[CHF]", "[CHF]"],
    ["2", "Miete Steuerung und Bediengerät", "Tage", "[n]", "[CHF]", "[CHF]"],
    ["3", "Transport hin", "Pauschal", "1", "[CHF]", "[CHF]"],
    ["4", "Transport zurück", "Pauschal", "1", "[CHF]", "[CHF]"],
    ["5", "Auf- und Abbau, Inbetriebnahme", "Stunden", "[n]", "[CHF]", "[CHF]"],
    ["6", "Bereitstellung und Prüfung vor Einsatz", "Pauschal", "1", "[CHF]", "[CHF]"],
    ["", "Zwischentotal Miete und Nebenleistungen", "", "", "", "[CHF]"],
], widths_cm=[1.2, 6.2, 2.2, 1.8, 2.5, 2.7], align=["c", "l", "l", "r", "r", "r"],
   bold_last_row=True)
nosplit(mark_placeholders(t))

d.h1("Material", "4")
t = d.table([
    ["Pos.", "Material", "Einheit", "Menge", "Ansatz CHF", "Betrag CHF"],
    ["1", "Leistungskabel Lastbank, [Querschnitt], [Länge]", "[Einheit]", "[n]", "[CHF]", "[CHF]"],
    ["2", "Kabelschuhe und Anschlussmaterial", "Stück", "[n]", "[CHF]", "[CHF]"],
    ["3", "Kabelbrücken und Übergänge", "Stück", "[n]", "[CHF]", "[CHF]"],
    ["4", "Erdungsmaterial", "Satz", "[n]", "[CHF]", "[CHF]"],
    ["5", "Kabelschutz und Überfahrschutz", "[Einheit]", "[n]", "[CHF]", "[CHF]"],
    ["6", "Verbrauchsmaterial Montage", "Pauschal", "1", "[CHF]", "[CHF]"],
    ["", "Zwischentotal Material", "", "", "", "[CHF]"],
], widths_cm=[1.2, 6.2, 2.2, 1.8, 2.5, 2.7], align=["c", "l", "l", "r", "r", "r"],
   bold_last_row=True)
nosplit(mark_placeholders(t))
d.p("Jede Materialposition braucht eine Beleg- oder Lieferscheinnummer. Positionen ohne "
    "Beleg werden in der Kreditorenprüfung gestrichen, auch wenn das Material unbestritten "
    "verbaut wurde.", bold_prefix="Nachweis:")

d.h1("Rechnungsbetrag", "5")
t = d.table([
    ["Position", "Betrag CHF"],
    ["Miete und Nebenleistungen", "[CHF]"],
    ["Material", "[CHF]"],
    ["Nettobetrag", "[CHF]"],
    ["Mehrwertsteuer 8,1 Prozent", "[CHF]"],
    ["Rechnungsbetrag brutto", "[CHF]"],
], widths_cm=[11.6, 5.0], align=["l", "r"], bold_last_row=True)
nosplit(mark_placeholders(t))

d.page_break()
d.h1("Abgleich gegen die Bestellung", "6")
t = d.table([
    ["Position", "Betrag CHF", "Bemerkung"],
    ["PO-Wert Grosslastbank", "[CHF]", "[PO-Nr.]"],
    ["Bereits verrechnet bis 31.10.2026", "[CHF]", "[Rechnungen Nr.]"],
    ["Diese Rechnung netto", "[CHF]", "November und Dezember 2026"],
    ["Verbleibender PO-Rest", "[CHF]", "Negativ bedeutet PO-Erhöhung nötig"],
], widths_cm=[6.6, 3.4, 6.6], align=["l", "r", "l"], bold_last_row=True)
nosplit(mark_placeholders(t))
band(d, "Übersteigt die Summe aller Rechnungen den PO-Wert, wird der übersteigende Teil nicht "
       "bezahlt, auch wenn die Leistung erbracht ist. Die PO-Erhöhung muss vor dem Versand "
       "angestossen sein, nicht nach der Zurückweisung.", prefix="Kernaussage:")

zahlung(d, "7")
beilagen(d, "8", [
    "Einsatzprotokolle Grosslastbank November und Dezember 2026",
    "Lieferscheine Transport hin und zurück",
    "Materialbelege und Lieferscheine zu den Materialpositionen",
    "Auszug aus der Kostenaufstellung, Blatt Grosslastbank Nov-Dez",
    "Bestätigung der PO-Zuordnung durch Markus",
], hinweis="Einsatztage ohne Einsatzprotokoll und Material ohne Lieferschein werden in der "
           "Kreditorenprüfung gestrichen. Die Nachweise gehören an die Rechnung, nicht ins Archiv.")

d.h1("Freigabe vor Versand", "9")
t = d.table([
    ["Schritt", "Verantwortlich", "Datum", "Visum"],
    ["Fachliche Prüfung Einsatztage und Material", "Burak Ücöz", "", ""],
    ["Freigabe Rechnungsbetrag", "Roberto [Nachname]", "", ""],
    ["Freigabe Rechnungsbetrag", "Stefan [Nachname]", "", ""],
    ["PO-Zuordnung und Versand", "Markus [Nachname]", "", ""],
], widths_cm=[7.6, 4.4, 2.3, 2.3], align=["l", "l", "c", "c"])
nosplit(mark_placeholders(t))

d.signature()
d.save()
print("ok", path)
