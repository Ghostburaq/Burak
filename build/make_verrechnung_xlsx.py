# -*- coding: utf-8 -*-
"""ZRH12: Kostenaufstellung Personal Sep-Nov und Nachverrechnung Grosslastbank Nov-Dez."""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
from mit_xlsx import Book, FILL, HAIR, BOTTOM, FMT
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter
import mit_brand as B

OUT = "/home/user/Burak/ZRH12_Verrechnung/ZRH12_Kostenaufstellung_Sep-Dez_2026.xlsx"
REF = "ZRH12 Winterthur"
RAHMEN = 350000.0
MWST = 0.081

W = [6, 30, 30, 14, 10, 13, 16, 34, 11]
HDR = ["Pos.", "Mitarbeiter / Funktion", "Leistung", "Rapport-Nr.", "Stunden",
       "Ansatz CHF/h", "Betrag CHF", "PO-Zuordnung", "Status"]
FMTS = [None, None, None, None, "dec1", "chf", "chf", None, None]
ALIGN = ["c", "l", "l", "l", "r", "r", "r", "l", "c"]


def summary(b, ws, top, pairs, label_col=2, val_col=7, bold_last=True):
    """Zusammenzug: Label links, Betrag in der Betragsspalte, CHF-Format."""
    r = top
    for i, (label, formula, strong) in enumerate(pairs):
        a = ws.cell(row=r, column=label_col, value=label)
        a.font = Font(name=B.F_BODY, size=10, bold=strong,
                      color=B.BLACK if strong else B.GREY_DARK)
        a.alignment = Alignment(vertical="center", indent=1)
        c = ws.cell(row=r, column=val_col, value=formula)
        c.number_format = FMT["chf"]
        c.font = Font(name=B.F_BODY, size=10, bold=strong,
                      color=B.BLACK if strong else B.GREY_DARK)
        c.alignment = Alignment(horizontal="right", vertical="center")
        for col in range(label_col, val_col + 1):
            cc = ws.cell(row=r, column=col)
            if strong and i == len(pairs) - 1 and bold_last:
                cc.border = Border(top=Side(style="thin", color=B.GREY), bottom=BOTTOM)
                cc.fill = FILL(B.LIGHT)
            else:
                cc.border = Border(bottom=HAIR)
        ws.row_dimensions[r].height = 20
        r += 1
    return r - 1



def note(b, ws, row, text, prefix="Hinweis:", span=None):
    """Wie Book.note, aber die Zeilenhoehe folgt der Textlaenge."""
    span = span or ws._mit_ncols
    b.note(ws, row, text, prefix=prefix, span=span)
    breite = sum(ws.column_dimensions[get_column_letter(i)].width for i in range(1, span + 1))
    zeichen = max(int(breite * 1.05), 40)
    zeilen = max(1, -(-len(f"{prefix} {text}") // zeichen))
    ws.row_dimensions[row].height = 14 * zeilen + 10
    return row


def personalblatt(b, name, titel, von, bis, nzeilen=10, nspesen=5):
    ws = b.sheet(name, titel, f"{REF} · Personalkosten · Leistungszeitraum {von} bis {bis}",
                 widths=W)
    r = 8
    b.section(ws, r, "Stammdaten"); r += 1
    end = b.kv(ws, r, [
        ("Projekt", f"{REF}, Lastbankbetrieb und Generatorentests"),
        ("Leistungszeitraum", f"{von} bis {bis}"),
        ("Rechnungsempfänger", "[Firma, Ort, UID]"),
        ("Bestellung / PO", "[PO-Nr. Heat-Load-Bank] / [PO-Nr. Grosslastbank]"),
        ("Freigegebener Rahmen", f"CHF {RAHMEN:,.2f} für September bis November, Verweis Lee".replace(",", "'")),
        ("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
        ("Rechnungsdatum", "[TT.12.2026]"),
        ("Verantwortlich", "Burak Ücöz, Sales Engineer Power"),
    ], label_col=2, value_col=3, value_to=8)
    r = end + 2

    b.section(ws, r, "Personalaufwand nach Stundenrapport"); r += 1
    top = r
    rows = []
    for i in range(1, nzeilen + 1):
        dr = top + i
        rows.append([i, "[Name, Funktion]", "[Leistung, z.B. Lastbankbetrieb]", "[Rapport-Nr.]",
                     None, None, f"=IF(COUNT(E{dr}:F{dr})=2,E{dr}*F{dr},\"\")",
                     "[Heat-Load-Bank / Grosslastbank]", "[offen]"])
    last_a = b.table(ws, HDR, rows, top=top, formats=FMTS, align=ALIGN,
                     total={"Betrag CHF": "sum"}, total_label="Total Personalaufwand",
                     freeze=False, autofilter=False)
    sum_a = last_a
    r = last_a + 2

    b.section(ws, r, "Spesen, Reise und Unterkunft"); r += 1
    top = r
    rows = []
    for i in range(1, nspesen + 1):
        dr = top + i
        rows.append([i, "[Reise / Unterkunft / Verpflegung]", "[Beleg-Nr.]", "[Datum]",
                     None, None, f"=IF(COUNT(E{dr}:F{dr})=2,E{dr}*F{dr},\"\")",
                     "[Heat-Load-Bank / Grosslastbank]", "[offen]"])
    last_b = b.table(ws, ["Pos.", "Art", "Beleg-Nr.", "Datum", "Menge", "Ansatz CHF", "Betrag CHF",
                          "PO-Zuordnung", "Status"], rows, top=top,
                     formats=[None, None, None, None, "dec1", "chf", "chf", None, None],
                     align=ALIGN, total={"Betrag CHF": "sum"}, total_label="Total Spesen",
                     freeze=False, autofilter=False)
    sum_b = last_b
    r = last_b + 2

    b.section(ws, r, "Zusammenzug"); r += 1
    end = summary(b, ws, r, [
        ("Personalaufwand", f"=G{sum_a}", False),
        ("Spesen, Reise und Unterkunft", f"=G{sum_b}", False),
        ("Nettobetrag", f"=G{sum_a}+G{sum_b}", False),
        (f"MWST {MWST*100:.1f} Prozent".replace(".", ","), f"=ROUND((G{sum_a}+G{sum_b})*{MWST},2)", False),
        ("Rechnungsbetrag brutto", f"=ROUND((G{sum_a}+G{sum_b})*(1+{MWST}),2)", True),
    ])
    netto_row = r + 2
    note(b, ws, end + 2,
           "Weisse Felder in Stunden und Ansatz füllen, die Beträge rechnen sich selbst. "
           "Rot kursive Felder sind offen und müssen vor dem Versand ersetzt sein. "
           "Jede Zeile braucht eine PO-Zuordnung, sonst kann die Kreditorenbuchhaltung die Position nicht abrechnen.")
    return ws, netto_row


b = Book(OUT, title="ZRH12 Kostenaufstellung")

# ---------------------------------------------------------------- Monatsblätter
mon = [("Personal September", "Personalkosten September 2026", "01.09.2026", "30.09.2026"),
       ("Personal Oktober", "Personalkosten Oktober 2026", "01.10.2026", "31.10.2026"),
       ("Personal November", "Personalkosten November 2026", "01.11.2026", "30.11.2026")]
netto = {}
for name, titel, von, bis in mon:
    _, nr = personalblatt(b, name, titel, von, bis)
    netto[name] = nr

# ---------------------------------------------------------------- Grosslastbank
ws = b.sheet("Grosslastbank Nov-Dez", "Nachverrechnung Grosslastbank LB01206",
             f"{REF} · Miete, Nebenleistungen und Material · 01.11.2026 bis 31.12.2026", widths=W)
r = 8
b.section(ws, r, "Stammdaten"); r += 1
end = b.kv(ws, r, [
    ("Projekt", f"{REF}, Grosslastbank LB01206, 5'000 kVA / 400 V"),
    ("Leistungszeitraum", "01.11.2026 bis 31.12.2026"),
    ("Rechnungsempfänger", "[Firma, Ort, UID]"),
    ("Bestellung / PO", "[PO-Nr. Grosslastbank]"),
    ("PO-Wert", "[CHF gemäss PO]"),
    ("Rechnungsnummer", "[Rg-Nr. aus ERP]"),
    ("Rechnungsdatum", "[TT.MM.JJJJ]"),
    ("Verantwortlich", "Burak Ücöz, Sales Engineer Power"),
], label_col=2, value_col=3, value_to=8)
r = end + 2

b.section(ws, r, "Miete und Nebenleistungen"); r += 1
top = r
ml = [("Miete Grosslastbank LB01206", "[Tage]", "Tage"),
      ("Miete Steuerung und Bediengerät", "[Tage]", "Tage"),
      ("Transport hin", "[1]", "Pauschal"),
      ("Transport zurück", "[1]", "Pauschal"),
      ("Auf- und Abbau, Inbetriebnahme", "[h]", "Stunden"),
      ("Bereitstellung und Prüfung vor Einsatz", "[1]", "Pauschal"),
      ("[weitere Nebenleistung]", "[Menge]", "[Einheit]")]
rows = []
for i, (bez, mng, einh) in enumerate(ml, 1):
    dr = top + i
    rows.append([i, bez, einh, "[Zeitraum]", None, None,
                 f"=IF(COUNT(E{dr}:F{dr})=2,E{dr}*F{dr},\"\")", "[Grosslastbank]", "[offen]"])
last_m = b.table(ws, ["Pos.", "Leistung", "Einheit", "Zeitraum", "Menge", "Ansatz CHF",
                      "Betrag CHF", "PO-Zuordnung", "Status"], rows, top=top,
                 formats=[None, None, None, None, "dec1", "chf", "chf", None, None],
                 align=ALIGN, total={"Betrag CHF": "sum"}, total_label="Total Miete und Nebenleistungen",
                 freeze=False, autofilter=False)
r = last_m + 2

b.section(ws, r, "Material"); r += 1
top = r
mat = ["Leistungskabel Lastbank, [Querschnitt], [Länge]",
       "Kabelschuhe und Anschlussmaterial",
       "Kabelbrücken und Übergänge",
       "Erdungsmaterial",
       "Kabelschutz und Überfahrschutz",
       "Verbrauchsmaterial Montage",
       "[weiteres Material]"]
rows = []
for i, bez in enumerate(mat, 1):
    dr = top + i
    rows.append([i, bez, "[Einheit]", "[Beleg-Nr.]", None, None,
                 f"=IF(COUNT(E{dr}:F{dr})=2,E{dr}*F{dr},\"\")", "[Grosslastbank]", "[offen]"])
last_mat = b.table(ws, ["Pos.", "Material", "Einheit", "Beleg-Nr.", "Menge", "Ansatz CHF",
                        "Betrag CHF", "PO-Zuordnung", "Status"], rows, top=top,
                   formats=[None, None, None, None, "dec1", "chf", "chf", None, None],
                   align=ALIGN, total={"Betrag CHF": "sum"}, total_label="Total Material",
                   freeze=False, autofilter=False)
r = last_mat + 2

b.section(ws, r, "Zusammenzug"); r += 1
glb_netto = r + 2
end = summary(b, ws, r, [
    ("Miete und Nebenleistungen", f"=G{last_m}", False),
    ("Material", f"=G{last_mat}", False),
    ("Nettobetrag", f"=G{last_m}+G{last_mat}", False),
    ("MWST 8,1 Prozent", f"=ROUND((G{last_m}+G{last_mat})*{MWST},2)", False),
    ("Rechnungsbetrag brutto", f"=ROUND((G{last_m}+G{last_mat})*(1+{MWST}),2)", True),
])
note(b, ws, end + 2,
       "Material nur mit Beleg verrechnen. Positionen ohne Beleg-Nr. werden von der "
       "Kreditorenbuchhaltung in der Regel gestrichen. Nettobetrag gegen den PO-Wert prüfen, "
       "siehe Blatt PO-Spiegel.")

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
     "=E" + str(tp + 1) + "-E" + str(tp + 2), "Positiv: Rahmen reicht. Negativ: PO-Erhöhung nötig."],
]
last_x = b.table(ws, ["Pos.", "Position", "Zeitraum", "Grundlage", "Betrag CHF", "Nachweis"], rows,
                 top=tp, formats=[None, None, None, None, "chf", None],
                 align=["c", "l", "l", "l", "r", "l"], freeze=False, autofilter=False)
r = last_x + 2
note(b, ws, r, "Die drei Personalrechnungen bilden die tatsächlich geleisteten Stunden ab, "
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
note(b, ws, last_f + 2,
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
    [4, "Nachverrechnung Grosslastbank inkl. Material", 0, "='Grosslastbank Nov-Dez'!G43",
     "='Grosslastbank Nov-Dez'!G43", "vollständig Grosslastbank"],
]
last_z = b.table(ws, ["Pos.", "Kostenblock", "Anteil Heat-Load-Bank", "Anteil Grosslastbank",
                      "Netto gesamt CHF", "Aufteilungsgrundlage"], rows, top=tp,
                 formats=[None, None, "chf", "chf", "chf", None],
                 align=["c", "l", "r", "r", "r", "l"],
                 total={"Netto gesamt CHF": "sum"}, total_label="Total netto",
                 freeze=False, autofilter=False)
note(b, ws, last_z + 2,
       "Die Aufteilung je Zeile steht in den Monatsblättern in der Spalte PO-Zuordnung. "
       "Die Summe der beiden Anteile muss dem Nettobetrag entsprechen, sonst stimmt die "
       "Zuordnung nicht und die Rechnung wird geteilt zurückgewiesen.")

# Blattreihenfolge: Übersicht zuerst, PO-Spiegel zuletzt
names = [w.title for w in b.wb.worksheets]
order = ["Übersicht", "Personal September", "Personal Oktober", "Personal November",
         "Grosslastbank Nov-Dez", "PO-Spiegel"]
b.wb._sheets = [b.wb[n] for n in order if n in names]

b.save()

print("ok", OUT)
print("netto rows:", netto, "glb:", glb_netto)
