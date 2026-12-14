# -*- coding: utf-8 -*-
"""ZRH12: vier Rechnungsdokumente im MiT-Design."""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mit_docx import Doc
from mit_fix import nosplit, mark_placeholders, band
import mit_brand as B
from docx.shared import RGBColor

OUT = "/home/user/Burak/ZRH12_Verrechnung"
C = lambda h: RGBColor.from_string(h)



def kopf(d, titel, untertitel, meta):
    d.cover("Mobil in Time AG · Strom Schweiz", titel, untertitel, meta=meta)


def parteien(d):
    d.h1("Rechnungssteller und Rechnungsempfänger", "1")
    t = d.table([
        ["", "Rechnungssteller", "Rechnungsempfänger"],
        ["Firma", "Mobil in Time AG, An Aggreko Company", "[Firma]"],
        ["Adresse", "[Strasse, PLZ Ort]", "[Strasse, PLZ Ort]"],
        ["UID / MWST-Nr.", "[CHE-xxx.xxx.xxx MWST]", "[CHE-xxx.xxx.xxx MWST]"],
        ["Kontakt", "Burak Ücöz, Sales Engineer Power", "[Ansprechpartner]"],
    ], widths_cm=[3.4, 6.6, 6.6], align=["l", "l", "l"])
    nosplit(mark_placeholders(t))
    d.p("Pflichtangaben nach Artikel 26 des Mehrwertsteuergesetzes. Die UID beider Parteien "
        "muss auf der Rechnung stehen, sonst ist der Vorsteuerabzug beim Empfänger gefährdet.",
        bold_prefix="Hinweis:")


def zahlung(d, nummer):
    d.h1("Zahlungsbedingungen und Zahlstelle", nummer)
    t = d.table([
        ["Position", "Angabe"],
        ["Zahlungsfrist", "[30 Tage netto, gemäss Rahmenvertrag prüfen]"],
        ["Fälligkeit", "[Rechnungsdatum plus Frist]"],
        ["Zahlstelle", "[QR-IBAN gemäss ERP]"],
        ["Referenz", "[QR-Referenz gemäss ERP]"],
        ["Bestellnummer des Kunden", "[PO-Nr.]"],
    ], widths_cm=[5.6, 11.0], align=["l", "l"])
    nosplit(mark_placeholders(t))
    band(d, "Der Zahlteil mit QR-Code wird aus dem ERP erzeugt und dieser Aufstellung "
           "beigelegt. Ohne QR-Zahlteil kann der Empfänger die Rechnung nicht maschinell "
           "verarbeiten.", prefix="Zahlteil:", dark=False)


def beilagen(d, nummer, items, hinweis=None):
    d.h1("Beilagen zur Rechnung", nummer)
    d.numbered(items)
    band(d, hinweis or
         "Ohne gegengezeichneten Stundenrapport wird eine rückwirkende Personalrechnung "
         "in der Kreditorenprüfung regelmässig zurückgestellt. Die Rapporte gehören an "
         "die Rechnung, nicht ins Archiv.", prefix="Wichtig:")


# ------------------------------------------------------------------ Personalrechnungen
MONATE = [
    ("01", "September", "01.09.2026", "30.09.2026"),
    ("02", "Oktober", "01.10.2026", "31.10.2026"),
    ("03", "November", "01.11.2026", "30.11.2026"),
]

for nr, monat, von, bis in MONATE:
    path = os.path.join(OUT, f"ZRH12_Rechnung_{nr}_Personal_{monat}_2026.docx")
    d = Doc(path, doc_title=f"Rechnung Personalkosten {monat} 2026")
    kopf(d, "Rechnung", f"Personalkosten {monat} 2026 · ZRH12 Winterthur",
         meta=[("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
               ("Rechnungsdatum", "[TT.12.2026]"),
               ("Leistungszeitraum", f"{von} bis {bis}"),
               ("Projekt", "ZRH12 Winterthur, Lastbankbetrieb und Generatorentests"),
               ("Bestellung / PO", "[PO-Nr.]"),
               ("Ansprechpartner", "Burak Ücöz, Sales Engineer Power")])

    parteien(d)

    d.h1("Gegenstand der Leistung", "2")
    d.p(f"Personaleinsatz im Zeitraum {von} bis {bis} für den Betrieb der Lastbänke, die "
        f"Durchführung und Begleitung der Generatorentests sowie die zugehörige Dokumentation "
        f"auf der Anlage ZRH12 in Winterthur.")
    d.bullets([
        ("Leistungsart:", "Personaleinsatz nach Aufwand, abgerechnet nach Stundenrapport"),
        ("Leistungsort:", "ZRH12 Winterthur"),
        ("Nachweis:", "gegengezeichnete Stundenrapporte, siehe Beilagen"),
    ])

    d.h1("Aufstellung", "3")
    t = d.table([
        ["Pos.", "Leistung", "Nachweis", "Stunden", "Ansatz CHF/h", "Betrag CHF"],
        ["1", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["2", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["3", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["4", "Spesen, Reise und Unterkunft", "[Beleg-Nr.]", "", "", "[CHF]"],
        ["", "Nettobetrag", "", "", "", "[CHF]"],
    ], widths_cm=[1.2, 5.6, 3.0, 2.0, 2.4, 2.4], align=["c", "l", "l", "r", "r", "r"],
       bold_last_row=True)
    nosplit(mark_placeholders(t))
    d.p("Die Positionen und Beträge stammen aus der Mappe ZRH12_Kostenaufstellung_Sep-Dez_2026, "
        f"Blatt Personal {monat}. Dort rechnen sich die Beträge aus Stunden und Ansatz.",
        bold_prefix="Quelle:")

    d.h1("Rechnungsbetrag", "4")
    t = d.table([
        ["Position", "Betrag CHF"],
        ["Nettobetrag", "[CHF]"],
        ["Mehrwertsteuer 8,1 Prozent", "[CHF]"],
        ["Rechnungsbetrag brutto", "[CHF]"],
    ], widths_cm=[11.6, 5.0], align=["l", "r"], bold_last_row=True)
    nosplit(mark_placeholders(t))
    band(d, "Der Steuersatz von 8,1 Prozent gilt für Leistungen in der Schweiz. Liegt ein "
           "anderer Sachverhalt vor, etwa eine Leistung an einen Empfänger im Ausland, ist "
           "der Satz vor dem Versand anzupassen.", prefix="Annahme:", dark=False)

    zahlung(d, "5")
    beilagen(d, "6", [
        f"Stundenrapporte {monat} 2026, gegengezeichnet durch den Kunden",
        "Spesenbelege und Reisenachweise",
        "Auszug aus der Kostenaufstellung, Blatt Personal " + monat,
        "Bestätigung der PO-Zuordnung durch Markus",
    ])

    d.h1("Freigabe vor Versand", "7")
    t = d.table([
        ["Schritt", "Verantwortlich", "Datum", "Visum"],
        ["Fachliche Prüfung Stunden und Rapporte", "Burak Ücöz", "", ""],
        ["Freigabe Rechnungsbetrag", "Roberto [Nachname]", "", ""],
        ["Freigabe Rechnungsbetrag", "Stefan [Nachname]", "", ""],
        ["PO-Zuordnung und Versand", "Markus [Nachname]", "", ""],
    ], widths_cm=[7.6, 4.4, 2.3, 2.3], align=["l", "l", "c", "c"])
    nosplit(mark_placeholders(t))

    d.signature()
    d.save()
    print("ok", path)
