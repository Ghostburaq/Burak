# -*- coding: utf-8 -*-
"""ZRH12: vier Rechnungen im MiT-Design.

Drei Personalrechnungen September bis November und eine Nachverrechnung
Grosslastbank November bis Dezember einschliesslich Material.
"""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mit_docx import Doc
from mit_fix import nosplit, mark_placeholders, band, keep_together
import mit_brand as B
import zrh12_konf as K

OUT = "/home/user/Burak/ZRH12_Verrechnung"
MAPPE = "ZRH12_Verrechnung_Sep-Dez_2026.xlsx"


def parteien(d, nr):
    d.h1("Rechnungssteller und Rechnungsempfänger", nr)
    t = d.table([
        ["", "Rechnungssteller", "Rechnungsempfänger"],
        ["Firma", "Mobil in Time AG, An Aggreko Company", "[Firma]"],
        ["Adresse", "[Strasse Nr., PLZ Ort]", "[Strasse Nr., PLZ Ort]"],
        ["UID / MWST-Nummer", "[CHE-xxx.xxx.xxx MWST]", "[CHE-xxx.xxx.xxx MWST]"],
        ["Ansprechpartner", "Burak Ücöz, Sales Engineer Power", "[Vorname Nachname]"],
    ], widths_cm=[3.6, 6.5, 6.5], align=["l", "l", "l"])
    keep_together(mark_placeholders(t))
    d.p("Nach Artikel 26 des Mehrwertsteuergesetzes müssen Name und Ort beider Parteien, "
        "die UID des Leistungserbringers, Datum, Art und Umfang der Leistung, das Entgelt "
        "und der Steuersatz auf der Rechnung stehen. Fehlt die UID des Empfängers, ist sein "
        "Vorsteuerabzug gefährdet und die Rechnung kommt zurück.",
        bold_prefix="Pflichtangaben:")


def zahlung(d, nr):
    d.h1("Zahlung", nr)
    t = d.table([
        ["Position", "Angabe"],
        ["Zahlungsfrist", "[30 Tage netto, gegen Rahmenvertrag prüfen]"],
        ["Fälligkeit", "[Rechnungsdatum plus Frist]"],
        ["Zahlstelle", "[QR-IBAN aus dem ERP]"],
        ["Referenz", "[QR-Referenz aus dem ERP]"],
        ["Bestellnummer des Kunden", "[PO-Nr.]"],
    ], widths_cm=[5.6, 11.0], align=["l", "l"])
    keep_together(mark_placeholders(t))
    band(d, "Der Zahlteil mit QR-Code kommt aus dem ERP und gehört an die Rechnung. "
            "Ohne QR-Zahlteil kann der Empfänger sie nicht maschinell verarbeiten.",
         prefix="Zahlteil:", dark=False)


def freigabe(d, nr):
    d.h1("Freigabe vor dem Versand", nr)
    t = d.table([
        ["Schritt", "Verantwortlich", "Datum", "Visum"],
        ["Fachliche Prüfung der Positionen und Nachweise", "Burak Ücöz", "", ""],
        ["Freigabe des Rechnungsbetrags", "Roberto [Nachname]", "", ""],
        ["Freigabe des Rechnungsbetrags", "Stefan [Nachname]", "", ""],
        ["PO-Zuordnung und Versand", "Markus [Nachname]", "", ""],
    ], widths_cm=[7.8, 4.2, 2.3, 2.3], align=["l", "l", "c", "c"])
    keep_together(mark_placeholders(t))


def po_block(d, nr, zeilen):
    d.h1("Zuordnung zu den Bestellungen", nr)
    t = d.table(zeilen, widths_cm=[5.2, 3.4, 4.0, 4.0], align=["l", "l", "r", "r"],
                bold_last_row=True)
    keep_together(mark_placeholders(t))
    d.p("Jede Position dieser Rechnung ist einer der beiden Bestellungen zugeordnet. "
        "Die Zuordnung steht zeilenweise in der Mappe und zusammengefasst auf dem Blatt "
        "PO-Spiegel. Positionen ohne Zuordnung werden nicht bezahlt.",
        bold_prefix="Grundlage:")


# =============================================================== Personal 01-03
for nr, monat, kurz, von, bis in K.MONATE:
    path = os.path.join(OUT, f"ZRH12_Rechnung_{nr}_Personal_{monat}_2026.docx")
    d = Doc(path, doc_title=f"Rechnung {nr}, Personalkosten {monat} 2026, {K.PROJEKT}")
    d.cover("Mobil in Time AG · Strom Schweiz", "Rechnung",
            f"Personalkosten {monat} 2026 · {K.PROJEKT}",
            meta=[("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
                  ("Rechnungsdatum", "[TT.12.2026]"),
                  ("Leistungszeitraum", f"{von} bis {bis}"),
                  ("Projekt", K.PROJEKT_LANG),
                  ("Bestellung", "[PO-Nr.]"),
                  ("Ansprechpartner", "Burak Ücöz, Sales Engineer Power")])

    parteien(d, "1")

    d.h1("Gegenstand der Leistung", "2")
    d.p(f"Personaleinsatz vom {von} bis {bis} auf der Anlage {K.PROJEKT} für den Betrieb "
        f"der Lastbänke, die Durchführung und Begleitung der Generatorentests sowie die "
        f"zugehörige Dokumentation.")
    d.bullets([
        ("Leistungsart:", "Personaleinsatz nach Aufwand, abgerechnet nach Stundenrapport"),
        ("Leistungsort:", f"{K.PROJEKT}"),
        ("Nachweis:", "gegengezeichnete Stundenrapporte, siehe Beilagen"),
        ("Grundlage:", "Rahmenzusage für Personalkosten September bis November 2026"),
    ])

    d.h1("Aufstellung", "3")
    t = d.table([
        ["Pos.", "Mitarbeiter und Funktion", "Rapport-Nr.", "Std.", "Ansatz CHF/h", "Betrag CHF"],
        ["1", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["2", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["3", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["4", "[Name, Funktion]", "[Rapport-Nr.]", "[h]", "[CHF]", "[CHF]"],
        ["5", "Spesen, Reise und Unterkunft", "[Beleg-Nr.]", "", "", "[CHF]"],
        ["", "Nettobetrag", "", "", "", "[CHF]"],
    ], widths_cm=[1.2, 6.0, 2.8, 1.8, 2.4, 2.4], align=["c", "l", "l", "r", "r", "r"],
       bold_last_row=True)
    keep_together(mark_placeholders(t))
    d.p(f"Die Positionen und Beträge stammen aus der Mappe {MAPPE}, Blatt Personal {kurz}. "
        f"Dort rechnen sich die Beträge aus Stunden und Ansatz. Zeilen, die hier nicht "
        f"gebraucht werden, ersatzlos löschen.", bold_prefix="Quelle:")

    d.h1("Rechnungsbetrag", "4")
    t = d.table([
        ["Position", "Betrag CHF"],
        ["Nettobetrag", "[CHF]"],
        ["Mehrwertsteuer 8,1 Prozent", "[CHF]"],
        ["Rechnungsbetrag brutto", "[CHF]"],
    ], widths_cm=[11.6, 5.0], align=["l", "r"], bold_last_row=True)
    keep_together(mark_placeholders(t))
    band(d, "Der Satz von 8,1 Prozent ist der Normalsatz für Leistungen in der Schweiz. "
            "Geht die Rechnung an einen Empfänger im Ausland, ist der Satz vor dem Versand "
            "zu prüfen.", prefix="Steuersatz:", dark=False)

    po_block(d, "5", [
        ["Bestellung", "PO-Nummer", "Betrag netto CHF", "Anteil"],
        [K.PO_HLB, "[PO-Nr.]", "[CHF]", "[Prozent]"],
        [K.PO_GLB, "[PO-Nr.]", "[CHF]", "[Prozent]"],
        ["Total", "", "[CHF]", "100 %"],
    ])

    zahlung(d, "6")

    d.h1("Beilagen", "7")
    d.numbered([
        f"Stundenrapporte {monat} 2026, gegengezeichnet durch den Kunden",
        "Spesenbelege und Reisenachweise",
        f"Auszug aus der Kostenaufstellung, Blatt Personal {kurz}",
        "Bestätigung der PO-Zuordnung",
    ])
    band(d, "Ohne gegengezeichneten Stundenrapport wird eine rückwirkende Personalrechnung "
            "in der Kreditorenprüfung regelmässig zurückgestellt. Die Rapporte gehören an "
            "die Rechnung, nicht ins Archiv.", prefix="Wichtig:")

    freigabe(d, "8")
    d.signature()
    d.save()
    print("ok", os.path.basename(path))

# ================================================================= Rechnung 04
path = os.path.join(OUT, "ZRH12_Rechnung_04_Grosslastbank_Nov-Dez_2026.docx")
d = Doc(path, doc_title=f"Rechnung 04, Grosslastbank LB01206, {K.PROJEKT}")
d.cover("Mobil in Time AG · Strom Schweiz", "Rechnung",
        f"Grosslastbank LB01206 einschliesslich Material · {K.PROJEKT}",
        meta=[("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
              ("Rechnungsdatum", "[TT.12.2026]"),
              ("Leistungszeitraum", f"{K.GLB_VON} bis {K.GLB_BIS}"),
              ("Einheit", K.EINHEIT),
              ("Bestellung", "[PO-Nr. Grosslastbank]"),
              ("Ansprechpartner", "Burak Ücöz, Sales Engineer Power")])

parteien(d, "1")

d.h1("Gegenstand der Leistung", "2")
d.p(f"Nachverrechnung für die Grosslastbank LB01206 im Zeitraum {K.GLB_VON} bis {K.GLB_BIS}. "
    f"Verrechnet werden die Miete, die Nebenleistungen rund um Transport, Aufstellung und "
    f"Betreuung sowie das zusätzlich eingesetzte Material.")
d.bullets([
    ("Einheit:", K.EINHEIT),
    ("Leistungsort:", f"{K.PROJEKT}"),
    ("Nachweis:", "Lieferscheine, Rapporte und Mietnachweise, siehe Beilagen"),
])

d.h1("Miete", "3")
t = d.table([
    ["Pos.", "Leistung", "von", "bis", "Menge", "Ansatz CHF", "Betrag CHF"],
    ["1", "Miete Grosslastbank LB01206, November 2026", "[TT.11.]", "[TT.11.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["2", "Miete Grosslastbank LB01206, Dezember 2026", "[TT.12.]", "[TT.12.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["", "Total Miete", "", "", "", "", "[CHF]"],
], widths_cm=[1.1, 6.2, 1.7, 1.7, 1.5, 2.2, 2.2], align=["c", "l", "c", "c", "r", "r", "r"],
   bold_last_row=True)
keep_together(mark_placeholders(t))

d.h1("Nebenleistungen", "4")
t = d.table([
    ["Pos.", "Leistung", "Nachweis", "Menge", "Ansatz CHF", "Betrag CHF"],
    ["1", "Antransport und Abladen", "[Lieferschein-Nr.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["2", "Aufstellung, Anschluss und Inbetriebnahme", "[Rapport-Nr.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["3", "Technische Begleitung und Service während der Miete", "[Rapport-Nr.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["4", "Demontage und Rücktransport", "[Lieferschein-Nr.]", "[Anz.]", "[CHF]", "[CHF]"],
    ["", "Total Nebenleistungen", "", "", "", "[CHF]"],
], widths_cm=[1.1, 6.6, 3.0, 1.5, 2.2, 2.2], align=["c", "l", "l", "r", "r", "r"],
   bold_last_row=True)
keep_together(mark_placeholders(t))

d.h1("Material und Verbrauch", "5")
t = d.table([
    ["Pos.", "Artikel", "Nachweis", "Menge", "Einheit", "Ansatz CHF", "Betrag CHF"],
    ["1", "Anschlusskabel [Querschnitt mm²], [Länge] m", "[Lieferschein-Nr.]", "[Anz.]", "m", "[CHF]", "[CHF]"],
    ["2", "Kabelschuhe und Anschlussmaterial", "[Lieferschein-Nr.]", "[Anz.]", "Stk.", "[CHF]", "[CHF]"],
    ["3", "Kabelschutz und Verlegematerial", "[Lieferschein-Nr.]", "[Anz.]", "[Einh.]", "[CHF]", "[CHF]"],
    ["4", "Erdungs- und Potentialausgleichsmaterial", "[Lieferschein-Nr.]", "[Anz.]", "[Einh.]", "[CHF]", "[CHF]"],
    ["5", "[weiteres Material]", "[Lieferschein-Nr.]", "[Anz.]", "[Einh.]", "[CHF]", "[CHF]"],
    ["", "Total Material", "", "", "", "", "[CHF]"],
], widths_cm=[1.1, 5.4, 2.8, 1.4, 1.4, 2.1, 2.4], align=["c", "l", "l", "r", "c", "r", "r"],
   bold_last_row=True)
keep_together(mark_placeholders(t))
d.p("Bei Kabel gehören Querschnitt und Länge in die Positionsbezeichnung. Ohne diese Angabe "
    "kann die Kreditorenstelle die Position nicht gegen die Bestellung prüfen und stellt sie zurück.",
    bold_prefix="Zu Material:")

d.h1("Rechnungsbetrag", "6")
t = d.table([
    ["Position", "Betrag CHF"],
    ["Miete", "[CHF]"],
    ["Nebenleistungen", "[CHF]"],
    ["Material und Verbrauch", "[CHF]"],
    ["Nettobetrag", "[CHF]"],
    ["Mehrwertsteuer 8,1 Prozent", "[CHF]"],
    ["Rechnungsbetrag brutto", "[CHF]"],
], widths_cm=[11.6, 5.0], align=["l", "r"], bold_last_row=True)
keep_together(mark_placeholders(t))

po_block(d, "7", [
    ["Bestellung", "PO-Nummer", "Betrag netto CHF", "Anteil"],
    [K.PO_GLB, "[PO-Nr.]", "[CHF]", "[Prozent]"],
    [K.PO_HLB, "[PO-Nr.]", "[CHF]", "[Prozent]"],
    ["Total", "", "[CHF]", "100 %"],
])
band(d, "Vor dem Versand prüfen, ob der verbleibende Wert der Bestellung diese Rechnung noch "
        "trägt. Der Teil, der über den PO-Wert hinausgeht, wird nicht bezahlt. Die Deckung "
        "steht in der Mappe auf dem Blatt PO-Spiegel.", prefix="PO-Deckung:")

zahlung(d, "8")

d.h1("Beilagen", "9")
d.numbered([
    "Mietnachweis für die Grosslastbank LB01206, November und Dezember 2026",
    "Lieferscheine für Antransport und Rücktransport",
    "Rapporte zu Aufstellung, Inbetriebnahme und Service",
    "Lieferscheine zum eingesetzten Material, insbesondere Kabel",
    "Auszug aus der Kostenaufstellung, Blatt Grosslastbank Nov-Dez",
])

freigabe(d, "10")
d.signature()
d.save()
print("ok", os.path.basename(path))
