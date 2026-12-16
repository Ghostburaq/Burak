# -*- coding: utf-8 -*-
"""ZRH12: Verrechnungsmappe Sep bis Dez 2026.

Sieben Blaetter. Blatt 1 sammelt jede offene Angabe genau einmal, alle anderen
Blaetter verweisen darauf. Jede Summe ist eine Formel, kein getippter Wert.
"""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from mit_xlsx import Book, FILL, HAIR, BOTTOM, FMT
from openpyxl.styles import Font, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
import mit_brand as B
import zrh12_konf as K

OUT = "/home/user/Burak/ZRH12_Verrechnung/ZRH12_Verrechnung_Sep-Dez_2026.xlsx"
E = "Eingaben"          # Blattname, auf den alles verweist

# --------------------------------------------------------------------- Helfer
def fit(ws, row, text, prefix, span):
    """Hinweiszeile mit Hoehe nach Textlaenge."""
    breite = sum(ws.column_dimensions[get_column_letter(i)].width for i in range(1, span + 1))
    zeichen = max(int(breite * 1.05), 40)
    zeilen = max(1, -(-len(f"{prefix} {text}") // zeichen))
    ws.row_dimensions[row].height = 14 * zeilen + 12


def hinweis(b, ws, row, text, prefix="Hinweis:", dark=False):
    span = ws._mit_ncols
    b.note(ws, row, text, prefix=prefix, span=span, dark=dark)
    fit(ws, row, text, prefix, span)
    return row


def zusammenzug(ws, top, zeilen, label_col, val_col):
    """Label links, Betrag rechts, letzte Zeile hervorgehoben."""
    r = top
    for i, (label, formel, stark) in enumerate(zeilen):
        a = ws.cell(row=r, column=label_col, value=label)
        a.font = Font(name=B.F_BODY, size=10, bold=stark,
                      color=B.BLACK if stark else B.GREY_DARK)
        a.alignment = Alignment(vertical="center", indent=1)
        c = ws.cell(row=r, column=val_col, value=formel)
        c.number_format = FMT["chf"]
        c.font = Font(name=B.F_BODY, size=10, bold=stark,
                      color=B.BLACK if stark else B.GREY_DARK)
        c.alignment = Alignment(horizontal="right", vertical="center")
        letzte = (i == len(zeilen) - 1)
        for col in range(label_col, val_col + 1):
            cc = ws.cell(row=r, column=col)
            if letzte:
                cc.border = Border(top=Side(style="thin", color=B.GREY), bottom=BOTTOM)
                cc.fill = FILL(B.LIGHT)
            else:
                cc.border = Border(bottom=HAIR)
        ws.row_dimensions[r].height = 20
        r += 1
    return r - 1


def dropdown(ws, spalte, von, bis, liste):
    dv = DataValidation(type="list", formula1=liste, allow_blank=True, showDropDown=False)
    ws.add_data_validation(dv)
    dv.add(f"{spalte}{von}:{spalte}{bis}")


def eingabefeld(ws, row, col):
    """Weisses Eingabefeld mit Rahmen, damit sichtbar ist, wo etwas hingehoert."""
    c = ws.cell(row=row, column=col)
    c.fill = FILL(B.WHITE)
    c.border = Border(left=HAIR, right=HAIR, top=HAIR, bottom=HAIR)
    return c


b = Book(OUT, title=f"{K.PROJEKT}: Verrechnung September bis Dezember 2026")

# ===================================================================== Blatt 1
W_E = [4, 34, 30, 46]
ws = b.sheet(E, "Eingaben", f"{K.PROJEKT} · jede offene Angabe genau einmal · Stand {K.STAND}",
             widths=W_E)

r = 8
b.section(ws, r, "1  Rechnungsempfänger"); r += 1
EMP = {}
for label, vorgabe, bem in [
    ("Firma",            "[Firma des Rechnungsempfängers]", "exakt wie im Handelsregister"),
    ("Adresse",          "[Strasse Nr.]",                    ""),
    ("PLZ und Ort",      "[PLZ Ort]",                        ""),
    ("Land",             "[Land]",                           "bei Sitz im Ausland den MWST-Satz prüfen"),
    ("UID / MWST-Nummer","[CHE-xxx.xxx.xxx MWST]",           "Pflichtangabe nach MWSTG Art. 26, sonst kein Vorsteuerabzug"),
    ("Ansprechpartner",  "[Vorname Nachname]",               "Kreditorenstelle oder Projektleitung"),
    ("E-Mail Rechnung",  "[rechnung@...]",                   "Adresse, an die die Rechnung geht"),
]:
    ws.cell(row=r, column=2, value=label).font = Font(name=B.F_BODY, size=9, color=B.GREY)
    c = ws.cell(row=r, column=3, value=vorgabe)
    c.font = Font(name=B.F_BODY, size=10, color=B.RED, italic=True)
    eingabefeld(ws, r, 3)
    ws.cell(row=r, column=4, value=bem).font = Font(name=B.F_BODY, size=8.5, color=B.GREY)
    for col in (2, 4):
        ws.cell(row=r, column=col).border = Border(bottom=HAIR)
        ws.cell(row=r, column=col).alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 19
    EMP[label] = f"{E}!$C${r}"
    r += 1

r += 1
b.section(ws, r, "2  Bestellungen und Rahmen"); r += 1
PO = {}
po_zeilen = [
    ("PO-Nummer Heat-Load-Bank",   "[PO-Nr.]",  "Bestellnummer des Kunden", "ph", "po_hlb_nr"),
    ("PO-Wert Heat-Load-Bank",     None,        "Netto CHF laut Bestellung", "chf", "po_hlb_wert"),
    ("Personalposition in dieser PO", "[ja / nein]", "fehlt sie, werden die Personalrechnungen abgewiesen", "ph", "po_hlb_pers"),
    ("Bereits verrechnet auf diese PO", None,   "Netto CHF aus früheren Rechnungen", "chf", "po_hlb_alt"),
    ("PO-Nummer Grosslastbank",    "[PO-Nr.]",  "Bestellnummer des Kunden", "ph", "po_glb_nr"),
    ("PO-Wert Grosslastbank",      None,        "Netto CHF laut Bestellung", "chf", "po_glb_wert"),
    ("Personalposition in dieser PO", "[ja / nein]", "fehlt sie, werden die Personalrechnungen abgewiesen", "ph", "po_glb_pers"),
    ("Bereits verrechnet auf diese PO", None,   "Netto CHF aus früheren Rechnungen", "chf", "po_glb_alt"),
]
for label, vorgabe, bem, art, key in po_zeilen:
    ws.cell(row=r, column=2, value=label).font = Font(name=B.F_BODY, size=9, color=B.GREY)
    c = ws.cell(row=r, column=3, value=vorgabe)
    eingabefeld(ws, r, 3)
    if art == "chf":
        c.number_format = FMT["chf"]
        c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.GREY_DARK)
    else:
        c.font = Font(name=B.F_BODY, size=10, color=B.RED, italic=True)
    c.alignment = Alignment(horizontal="right" if art == "chf" else "left", vertical="center", indent=1)
    ws.cell(row=r, column=4, value=bem).font = Font(name=B.F_BODY, size=8.5, color=B.GREY)
    for col in (2, 4):
        ws.cell(row=r, column=col).border = Border(bottom=HAIR)
        ws.cell(row=r, column=col).alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 19
    PO[key] = f"{E}!$C${r}"
    r += 1

# Rahmen: belegt, deshalb fest und nicht als Platzhalter
ws.cell(row=r, column=2, value="Rahmen Personal Sep bis Nov").font = Font(name=B.F_BODY, size=9, color=B.GREY)
c = ws.cell(row=r, column=3, value=K.RAHMEN)
c.number_format = FMT["chf"]
c.font = Font(name=B.F_BODY, size=11, bold=True, color=B.RED)
c.alignment = Alignment(horizontal="right", vertical="center", indent=1)
c.fill = FILL(B.LIGHT); c.border = Border(left=Side(style="thick", color=B.RED), bottom=HAIR)
ws.cell(row=r, column=4, value=K.RAHMEN_QUELLE).font = Font(name=B.F_BODY, size=8.5, color=B.GREY)
ws.cell(row=r, column=4).alignment = Alignment(vertical="center", indent=1)
ws.cell(row=r, column=2).border = Border(bottom=HAIR)
ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[r].height = 21
RAHMEN = f"{E}!$C${r}"
r += 2

b.section(ws, r, "3  Rechnung und Steuer"); r += 1
RG = {}
for label, vorgabe, bem, art, key in [
    ("MWST-Satz",            K.MWST,       "Normalsatz Schweiz. Bei Leistung ins Ausland prüfen", "pct", "mwst"),
    ("Rechnungsdatum",       "[TT.12.2026]", "gleiches Datum auf allen vier Rechnungen", "ph", "datum"),
    ("Zahlungsfrist",        "[30 Tage netto]", "gegen den Rahmenvertrag prüfen", "ph", "frist"),
    ("QR-IBAN",              "[CHxx xxxx ...]", "aus dem ERP", "ph", "iban"),
    ("Rechnungsnummer 01 Personal September", "[Rg-Nr.]", "aus dem ERP", "ph", "rg01"),
    ("Rechnungsnummer 02 Personal Oktober",   "[Rg-Nr.]", "aus dem ERP", "ph", "rg02"),
    ("Rechnungsnummer 03 Personal November",  "[Rg-Nr.]", "aus dem ERP", "ph", "rg03"),
    ("Rechnungsnummer 04 Grosslastbank",      "[Rg-Nr.]", "aus dem ERP", "ph", "rg04"),
]:
    ws.cell(row=r, column=2, value=label).font = Font(name=B.F_BODY, size=9, color=B.GREY)
    c = ws.cell(row=r, column=3, value=vorgabe)
    eingabefeld(ws, r, 3)
    if art == "pct":
        c.number_format = "0.0%"
        c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.GREY_DARK)
        c.alignment = Alignment(horizontal="right", vertical="center", indent=1)
    else:
        c.font = Font(name=B.F_BODY, size=10, color=B.RED, italic=True)
        c.alignment = Alignment(vertical="center", indent=1)
    ws.cell(row=r, column=4, value=bem).font = Font(name=B.F_BODY, size=8.5, color=B.GREY)
    for col in (2, 4):
        ws.cell(row=r, column=col).border = Border(bottom=HAIR)
        ws.cell(row=r, column=col).alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 19
    RG[key] = f"{E}!$C${r}"
    r += 1
MWST = RG["mwst"]

r += 1
b.section(ws, r, "4  Namen im Freigabeweg"); r += 1
for vorname, nachname, aufgabe in K.ROLLEN:
    ws.cell(row=r, column=2, value=vorname).font = Font(name=B.F_BODY, size=9, color=B.GREY)
    c = ws.cell(row=r, column=3, value=nachname)
    c.font = Font(name=B.F_BODY, size=10, color=B.RED, italic=True)
    c.alignment = Alignment(vertical="center", indent=1)
    eingabefeld(ws, r, 3)
    ws.cell(row=r, column=4, value=aufgabe).font = Font(name=B.F_BODY, size=8.5, color=B.GREY)
    for col in (2, 4):
        ws.cell(row=r, column=col).border = Border(bottom=HAIR)
        ws.cell(row=r, column=col).alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[r].height = 19
    r += 1

r += 1
hinweis(b, ws, r,
        "Nur dieses Blatt wird von Hand gefüllt, dazu die weissen Felder auf den Monatsblättern "
        "und auf dem Blatt Grosslastbank. Alles andere rechnet und zieht sich selbst. "
        "Rot kursive Felder sind offen und müssen vor dem Versand ersetzt sein.",
        prefix="So wird gearbeitet:")
r += 2
hinweis(b, ws, r,
        "Der Rahmen von CHF 350'000 ist eine Obergrenze, kein Rechnungsbetrag. Die drei "
        "Personalrechnungen tragen den Aufwand aus den gegengezeichneten Rapporten. Liegt die "
        "Summe darüber, geht die PO-Erhöhung vor dem Versand raus, nicht danach.",
        prefix="Zum Rahmen:", dark=True)

print("ok Blatt Eingaben")

# >>> WEITERE BLAETTER <<<

# ===================================================================== Personal
W_P = [5, 26, 26, 13, 10, 10, 9, 12, 14, 20, 11]
NC = len(W_P)
HDR_P = ["Pos.", "Mitarbeiter und Funktion", "Leistung", "Rapport-Nr.", "von", "bis",
         "Std.", "Ansatz CHF/h", "Betrag CHF", "PO-Zuordnung", "Status"]
FMT_P = [None, None, None, None, None, None, "dec1", "chf", "chf", None, None]
AL_P = ["c", "l", "l", "l", "c", "c", "r", "r", "r", "l", "c"]

NZ_STD, NZ_SPE = 12, 6
monatsblatt = {}

for nr, monat, kurz, von, bis in K.MONATE:
    name = f"Personal {kurz}"
    ws = b.sheet(name, f"Personal {monat} 2026",
                 f"{K.PROJEKT} · Leistungszeitraum {von} bis {bis} · Rechnung {nr}",
                 widths=W_P)
    r = 8
    b.section(ws, r, "Stammdaten"); r += 1
    ende = b.kv(ws, r, [
        ("Projekt", K.PROJEKT_LANG),
        ("Leistungszeitraum", f"{von} bis {bis}"),
        ("Rechnungsempfänger", f"={EMP['Firma']}"),
        ("Rechnungsnummer", f"={RG['rg' + nr]}"),
        ("Rechnungsdatum", f"={RG['datum']}"),
        ("Verantwortlich", "Burak Ücöz, Sales Engineer Power"),
    ], label_col=2, value_col=3, value_to=6)
    r = ende + 2

    # ---- Stunden
    b.section(ws, r, "Personalaufwand nach gegengezeichnetem Stundenrapport"); r += 1
    top = r
    rows = []
    for i in range(1, NZ_STD + 1):
        d = top + i
        rows.append([i, "[Name, Funktion]", "[Leistung]", "[Rapport-Nr.]", None, None,
                     None, None,
                     f'=IF(COUNT(G{d}:H{d})=2,ROUND(G{d}*H{d},2),"")',
                     K.PO_HLB, "[offen]"])
    last_std = b.table(ws, HDR_P, rows, top=top, formats=FMT_P, align=AL_P,
                       total={"Betrag CHF": "sum"}, total_label="Total Personalaufwand",
                       freeze=False, autofilter=False)
    std_von, std_bis = top + 1, top + NZ_STD
    dropdown(ws, "J", std_von, std_bis, K.PO_LISTE)
    for rr in range(std_von, std_bis + 1):
        for cc in (5, 6, 7, 8):
            eingabefeld(ws, rr, cc)
    r = last_std + 2

    # ---- Spesen
    b.section(ws, r, "Spesen, Reise und Unterkunft"); r += 1
    top = r
    HDR_S = ["Pos.", "Art", "Beschreibung", "Beleg-Nr.", "von", "bis",
             "Anz.", "Ansatz CHF", "Betrag CHF", "PO-Zuordnung", "Status"]
    rows = []
    for i in range(1, NZ_SPE + 1):
        d = top + i
        rows.append([i, "[Reise / Unterkunft]", "[Beschreibung]", "[Beleg-Nr.]",
                     None, None, None, None,
                     f'=IF(COUNT(G{d}:H{d})=2,ROUND(G{d}*H{d},2),"")',
                     K.PO_HLB, "[offen]"])
    last_spe = b.table(ws, HDR_S, rows, top=top, formats=FMT_P, align=AL_P,
                       total={"Betrag CHF": "sum"}, total_label="Total Spesen",
                       freeze=False, autofilter=False)
    spe_von, spe_bis = top + 1, top + NZ_SPE
    dropdown(ws, "J", spe_von, spe_bis, K.PO_LISTE)
    for rr in range(spe_von, spe_bis + 1):
        for cc in (5, 6, 7, 8):
            eingabefeld(ws, rr, cc)
    r = last_spe + 2

    # ---- Zusammenzug
    b.section(ws, r, "Zusammenzug"); r += 1
    netto = f"I{last_std}+I{last_spe}"
    ende = zusammenzug(ws, r, [
        ("Personalaufwand",            f"=I{last_std}", False),
        ("Spesen, Reise und Unterkunft", f"=I{last_spe}", False),
        ("Nettobetrag",                f"={netto}", False),
        ("Mehrwertsteuer",             f"=ROUND(({netto})*{MWST},2)", False),
        ("Rechnungsbetrag brutto",     f"=ROUND(({netto}),2)+ROUND(({netto})*{MWST},2)", True),
    ], label_col=2, val_col=9)
    z_netto = r + 2
    r = ende + 2

    # ---- Aufteilung auf die beiden Bestellungen
    b.section(ws, r, "Davon je Bestellung"); r += 1
    sf = lambda po: (f'=SUMIF(J{std_von}:J{std_bis},"{po}",I{std_von}:I{std_bis})'
                     f'+SUMIF(J{spe_von}:J{spe_bis},"{po}",I{spe_von}:I{spe_bis})')
    ende = zusammenzug(ws, r, [
        (f"Netto {K.PO_HLB}", sf(K.PO_HLB), False),
        (f"Netto {K.PO_GLB}", sf(K.PO_GLB), False),
        ("Kontrolle, muss dem Nettobetrag entsprechen",
         f'=IF(ROUND(I{r}+I{r+1}-({netto}),2)=0,"stimmt","Differenz: Zeilen ohne PO-Zuordnung")', True),
    ], label_col=2, val_col=9)
    ws.cell(row=ende, column=9).number_format = "General"
    ws.cell(row=ende, column=9).alignment = Alignment(horizontal="right", vertical="center")
    hlb_row, glb_row = r, r + 1
    r = ende + 2

    hinweis(b, ws, r,
            "Weisse Felder füllen: von, bis, Stunden und Ansatz. Die Beträge rechnen sich selbst. "
            "Die Spalte PO-Zuordnung ist mit Heat-Load-Bank vorbelegt, das ist eine Annahme und "
            "gehört je Zeile geprüft. Bleibt eine Zeile ohne Zuordnung, fällt ihr Betrag aus der "
            "Aufteilung und die Kontrollzeile schlägt an.")

    monatsblatt[kurz] = dict(name=name, netto=f"'{name}'!$I${z_netto}",
                             hlb=f"'{name}'!$I${hlb_row}", glb=f"'{name}'!$I${glb_row}",
                             brutto=f"'{name}'!$I${z_netto + 2}",
                             std=(std_von, std_bis), spe=(spe_von, spe_bis),
                             netto_row=z_netto, brutto_row=z_netto + 2,
                             hlb_row=hlb_row, glb_row=glb_row, kontroll_row=ende)
    print("ok Blatt", name)




# ================================================================ Grosslastbank
W_G = [5, 30, 22, 13, 10, 10, 9, 12, 14, 20, 11]
HDR_G = ["Pos.", "Leistung oder Artikel", "Nachweis", "Referenz", "von", "bis",
         "Menge", "Ansatz CHF", "Betrag CHF", "PO-Zuordnung", "Status"]
FMT_G = [None, None, None, None, None, None, "dec1", "chf", "chf", None, None]
AL_G = ["c", "l", "l", "l", "c", "c", "r", "r", "r", "l", "c"]

GNAME = "Grosslastbank Nov-Dez"
ws = b.sheet(GNAME, "Grosslastbank LB01206", 
             f"{K.PROJEKT} · Nachverrechnung {K.GLB_VON} bis {K.GLB_BIS} · Rechnung 04",
             widths=W_G)
r = 8
b.section(ws, r, "Stammdaten"); r += 1
ende = b.kv(ws, r, [
    ("Projekt", K.PROJEKT_LANG),
    ("Einheit", K.EINHEIT),
    ("Leistungszeitraum", f"{K.GLB_VON} bis {K.GLB_BIS}"),
    ("Rechnungsempfänger", f"={EMP['Firma']}"),
    ("Rechnungsnummer", f"={RG['rg04']}"),
    ("Rechnungsdatum", f"={RG['datum']}"),
    ("Verantwortlich", "Burak Ücöz, Sales Engineer Power"),
], label_col=2, value_col=3, value_to=6)
r = ende + 2

bloecke = []

def block(ws, r, titel, posten, default_po, total_label):
    b.section(ws, r, titel); r += 1
    top = r
    rows = []
    for i, bez in enumerate(posten, 1):
        d = top + i
        rows.append([i, bez, "[Nachweis]", "[Referenz]", None, None, None, None,
                     f'=IF(COUNT(G{d}:H{d})=2,ROUND(G{d}*H{d},2),"")',
                     default_po, "[offen]"])
    last = b.table(ws, HDR_G, rows, top=top, formats=FMT_G, align=AL_G,
                   total={"Betrag CHF": "sum"}, total_label=total_label,
                   freeze=False, autofilter=False)
    v, bi = top + 1, top + len(posten)
    dropdown(ws, "J", v, bi, K.PO_LISTE)
    for rr in range(v, bi + 1):
        for cc in (5, 6, 7, 8):
            eingabefeld(ws, rr, cc)
    bloecke.append((v, bi))
    return last

last_miete = block(ws, r, "1  Miete Grosslastbank LB01206", [
    "Miete LB01206, November 2026",
    "Miete LB01206, Dezember 2026",
    "[weitere Mietposition]",
], K.PO_GLB, "Total Miete")
r = last_miete + 2

last_neben = block(ws, r, "2  Nebenleistungen", [
    "Antransport und Abladen",
    "Aufstellung, Anschluss und Inbetriebnahme",
    "Technische Begleitung und Service während der Miete",
    "Demontage und Rücktransport",
    "[weitere Nebenleistung]",
], K.PO_GLB, "Total Nebenleistungen")
r = last_neben + 2

last_mat = block(ws, r, "3  Material und Verbrauch", [
    "Anschlusskabel, Länge und Querschnitt nach Lieferschein",
    "Kabelschuhe und Anschlussmaterial",
    "Kabelschutz und Verlegematerial",
    "Erdungs- und Potentialausgleichsmaterial",
    "[weiteres Material]",
    "[weiteres Material]",
], K.PO_GLB, "Total Material")
r = last_mat + 2

b.section(ws, r, "Zusammenzug"); r += 1
netto = f"I{last_miete}+I{last_neben}+I{last_mat}"
ende = zusammenzug(ws, r, [
    ("Miete",                  f"=I{last_miete}", False),
    ("Nebenleistungen",        f"=I{last_neben}", False),
    ("Material und Verbrauch", f"=I{last_mat}", False),
    ("Nettobetrag",            f"={netto}", False),
    ("Mehrwertsteuer",         f"=ROUND(({netto})*{MWST},2)", False),
    ("Rechnungsbetrag brutto", f"=ROUND(({netto}),2)+ROUND(({netto})*{MWST},2)", True),
], label_col=2, val_col=9)
g_netto = r + 3
r = ende + 2

b.section(ws, r, "Davon je Bestellung"); r += 1
def sf_g(po):
    teile = [f'SUMIF(J{v}:J{bi},"{po}",I{v}:I{bi})' for v, bi in bloecke]
    return "=" + "+".join(teile)
ende = zusammenzug(ws, r, [
    (f"Netto {K.PO_HLB}", sf_g(K.PO_HLB), False),
    (f"Netto {K.PO_GLB}", sf_g(K.PO_GLB), False),
    ("Kontrolle, muss dem Nettobetrag entsprechen",
     f'=IF(ROUND(I{r}+I{r+1}-({netto}),2)=0,"stimmt","Differenz: Zeilen ohne PO-Zuordnung")', True),
], label_col=2, val_col=9)
ws.cell(row=ende, column=9).number_format = "General"
ws.cell(row=ende, column=9).alignment = Alignment(horizontal="right", vertical="center")
g_hlb, g_glb = r, r + 1
r = ende + 2

hinweis(b, ws, r,
        "Material wird nur bezahlt, wenn Lieferschein oder Rapport dazu vorliegt. Bei Kabel gehören "
        "Länge und Querschnitt in die Positionsbezeichnung, sonst kann die Kreditorenstelle die "
        "Position nicht gegen die Bestellung prüfen.", prefix="Zu Material:")

glbblatt = dict(name=GNAME, netto=f"'{GNAME}'!$I${g_netto}",
                hlb=f"'{GNAME}'!$I${g_hlb}", glb=f"'{GNAME}'!$I${g_glb}",
                brutto=f"'{GNAME}'!$I${g_netto + 2}",
                bloecke=list(bloecke), netto_row=g_netto, brutto_row=g_netto + 2,
                hlb_row=g_hlb, glb_row=g_glb, kontroll_row=ende)
print("ok Blatt", GNAME)




# =================================================================== Uebersicht
W_U = [5, 36, 25, 15, 14, 15, 26]
UNAME = "Übersicht"
ws = b.sheet(UNAME, "Übersicht", 
             f"{K.PROJEKT} · vier Rechnungen · Stand {K.STAND}", widths=W_U)
r = 8

b.section(ws, r, "1  Rechnungsspiegel"); r += 1
top = r
alle = [monatsblatt[k] for _, _, k, _, _ in K.MONATE] + [glbblatt]
rows = []
for i, (nr, bez, von, bis) in enumerate(K.RECHNUNGEN):
    d = top + i + 1
    q = alle[i]
    rows.append([nr, bez, f"{von} bis {bis}", f"={q['netto']}",
                 f"=ROUND(D{d}*{MWST},2)", f"=D{d}+E{d}", "[Entwurf]"])
last_rg = b.table(ws, ["Nr.", "Rechnung", "Leistungszeitraum", "Netto CHF", "MWST CHF",
                       "Brutto CHF", "Status"], rows, top=top,
                  formats=[None, None, None, "chf", "chf", "chf", None],
                  align=["c", "l", "l", "r", "r", "r", "c"],
                  total={"Netto CHF": "sum", "MWST CHF": "sum", "Brutto CHF": "sum"},
                  total_label="Total aller vier Rechnungen", freeze=False, autofilter=False)
rg_von, rg_bis = top + 1, top + 4
total_netto = f"D{last_rg}"
r = last_rg + 2

# ---- Rahmenabgleich
b.section(ws, r, "2  Abgleich gegen den Rahmen von Lee"); r += 1
pers = f"D{rg_von}+D{rg_von+1}+D{rg_von+2}"
ende = zusammenzug(ws, r, [
    ("Personalkosten September 2026",              f"=D{rg_von}", False),
    ("Personalkosten Oktober 2026",                f"=D{rg_von+1}", False),
    ("Personalkosten November 2026",               f"=D{rg_von+2}", False),
    ("Summe der drei Personalrechnungen, netto",   f"={pers}", False),
    ("Rahmen laut Verweis Lee",                    f"={RAHMEN}", False),
    ("Verbleibender Rahmen",                       f"={RAHMEN}-({pers})", True),
], label_col=2, val_col=6)
rest_row = ende
r = ende + 1
c = ws.cell(row=r, column=2, value="Beurteilung")
c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.BLACK)
c.alignment = Alignment(vertical="center", indent=1)
ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
a = ws.cell(row=r, column=3,
            value=f'=IF(({pers})=0,"Noch keine Stunden erfasst",'
                  f'IF(F{rest_row}<0,"Rahmen überschritten um CHF "&TEXT(-F{rest_row},"#\'##0.00")&". PO-Erhöhung vor dem Versand.",'
                  f'IF(F{rest_row}=0,"Rahmen exakt ausgeschöpft.",'
                  f'"Im Rahmen. Nicht beanspruchte Differenz CHF "&TEXT(F{rest_row},"#\'##0.00")&".")))')
a.font = Font(name=B.F_BODY, size=10, bold=True, color=B.RED)
a.alignment = Alignment(vertical="center", indent=1)
for col in range(2, 8):
    ws.cell(row=r, column=col).fill = FILL(B.LIGHT)
    ws.cell(row=r, column=col).border = Border(left=Side(style="thick", color=B.RED) if col == 2 else None,
                                               bottom=BOTTOM)
ws.row_dimensions[r].height = 24
r += 2

hinweis(b, ws, r,
        "Der Rahmen deckt ausschliesslich die Personalkosten September bis November. Die "
        "Nachverrechnung der Grosslastbank läuft nicht gegen diesen Rahmen, sondern gegen die "
        "Bestellung. Beides nicht vermischen.", prefix="Abgrenzung:")
r += 2

# ---- PO-Deckung kurz
b.section(ws, r, "3  Deckung durch die beiden Bestellungen"); r += 1
top = r; top_po = r
hlb_sum = "+".join([q["hlb"] for q in alle])
glb_sum = "+".join([q["glb"] for q in alle])
rows = [
    ["1", K.PO_HLB, f"={PO['po_hlb_nr']}", f"={PO['po_hlb_wert']}",
     f"={PO['po_hlb_alt']}", f"={hlb_sum}", ""],
    ["2", K.PO_GLB, f"={PO['po_glb_nr']}", f"={PO['po_glb_wert']}",
     f"={PO['po_glb_alt']}", f"={glb_sum}", ""],
]
last_po = b.table(ws, ["Nr.", "Bestellung", "PO-Nummer", "PO-Wert netto CHF",
                       "bisher verrechnet CHF", "diese Rechnungen CHF", "Rest CHF"],
                  rows, top=top, formats=[None, None, None, "chf", "chf", "chf", "chf"],
                  align=["c", "l", "l", "r", "r", "r", "r"], freeze=False, autofilter=False)
for i in range(2):
    d = top + 1 + i
    c = ws.cell(row=d, column=7, value=f"=IF(N(D{d})=0,\"\",D{d}-N(E{d})-F{d})")
    c.number_format = FMT["chf"]
    c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.GREY_DARK)
    c.alignment = Alignment(horizontal="right", vertical="center")
r = last_po + 2
hinweis(b, ws, r,
        "Rest kleiner null heisst: der übersteigende Teil wird nicht bezahlt. Dann vor dem Versand "
        "die PO erhöhen lassen. Die Detailzuordnung Zeile für Zeile steht auf dem Blatt PO-Spiegel.",
        prefix="Lesart:", dark=True)
r += 2

# ---- Freigabeweg
b.section(ws, r, "4  Weg bis zum Versand"); r += 1
top = r
schritte = [
    ["1", "Stunden, Rapporte und Belege erfassen", "Burak Ücöz", "vor allem anderen", "[offen]"],
    ["2", "Fachliche Prüfung der vier Rechnungen", "Burak Ücöz", "", "[offen]"],
    ["3", "Freigabe der Rechnungsbeträge", f"Roberto {K.ROLLEN[1][1]}", "[TT.12.2026]", "[offen]"],
    ["4", "Freigabe der Rechnungsbeträge", f"Stefan {K.ROLLEN[2][1]}", "[TT.12.2026]", "[offen]"],
    ["5", "PO-Zuordnung und Prüfung der Personalposition", f"Markus {K.ROLLEN[3][1]}", "[TT.12.2026]", "[offen]"],
    ["6", "Versand an die Kreditorenstelle des Kunden", f"Markus {K.ROLLEN[3][1]}", "[TT.12.2026]", "[offen]"],
]
last_fg = b.table(ws, ["Nr.", "Schritt", "Verantwortlich", "Termin", "Status"], schritte,
                  top=top, formats=[None]*5, align=["c", "l", "l", "c", "c"],
                  freeze=False, autofilter=False)
r = last_fg + 2
hinweis(b, ws, r,
        "Schritt 5 steht bewusst vor Schritt 6. Führt keine der beiden Bestellungen eine Position "
        "für Personalkosten, weist die Kreditorenprüfung die drei Personalrechnungen ab, "
        "unabhängig von der internen Freigabe durch Roberto und Stefan.", prefix="Reihenfolge:")
print("ok Blatt", UNAME)




# ==================================================================== PO-Spiegel
W_S = [5, 34, 24, 18, 18, 16, 24]
SNAME = "PO-Spiegel"
ws = b.sheet(SNAME, "PO-Spiegel", 
             f"{K.PROJEKT} · Aufteilung auf {K.PO_HLB} und {K.PO_GLB}", widths=W_S)
r = 8

b.section(ws, r, "1  Aufteilung der vier Rechnungen"); r += 1
top = r
rows = []
for i, (nr, bez, von, bis) in enumerate(K.RECHNUNGEN):
    d = top + i + 1
    q = alle[i]
    rows.append([nr, bez, f"'{q['name']}'", f"={q['hlb']}", f"={q['glb']}",
                 f"=D{d}+E{d}",
                 f'=IF(ROUND(F{d}-{q["netto"]},2)=0,"stimmt","Zeilen ohne PO-Zuordnung")'])
last_sp = b.table(ws, ["Nr.", "Rechnung", "Blatt", f"{K.PO_HLB} CHF", f"{K.PO_GLB} CHF",
                       "Total netto CHF", "Kontrolle"], rows, top=top,
                  formats=[None, None, None, "chf", "chf", "chf", None],
                  align=["c", "l", "l", "r", "r", "r", "c"],
                  total={f"{K.PO_HLB} CHF": "sum", f"{K.PO_GLB} CHF": "sum",
                         "Total netto CHF": "sum"},
                  total_label="Total", freeze=False, autofilter=False)
sp_hlb, sp_glb = f"D{last_sp}", f"E{last_sp}"
r = last_sp + 2

b.section(ws, r, f"2  Deckung {K.PO_HLB}"); r += 1
ende = zusammenzug(ws, r, [
    ("PO-Wert netto",                       f"={PO['po_hlb_wert']}", False),
    ("abzüglich bisher verrechnet",        f"=-N({PO['po_hlb_alt']})", False),
    ("abzüglich diese vier Rechnungen",    f"=-{sp_hlb}", False),
    ("Verbleibender PO-Rest",               f"={PO['po_hlb_wert']}-N({PO['po_hlb_alt']})-{sp_hlb}", True),
], label_col=2, val_col=6)
hlb_rest = f"F{ende}"
r = ende + 1
ws.cell(row=r, column=2, value="Personalposition in der Bestellung").font = Font(name=B.F_BODY, size=10, color=B.GREY_DARK)
ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1)
ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
c = ws.cell(row=r, column=3, value=f"={PO['po_hlb_pers']}")
c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.RED)
c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[r].height = 20
r += 2

b.section(ws, r, f"3  Deckung {K.PO_GLB}"); r += 1
ende = zusammenzug(ws, r, [
    ("PO-Wert netto",                       f"={PO['po_glb_wert']}", False),
    ("abzüglich bisher verrechnet",        f"=-N({PO['po_glb_alt']})", False),
    ("abzüglich diese vier Rechnungen",    f"=-{sp_glb}", False),
    ("Verbleibender PO-Rest",               f"={PO['po_glb_wert']}-N({PO['po_glb_alt']})-{sp_glb}", True),
], label_col=2, val_col=6)
glb_rest = f"F{ende}"
r = ende + 1
ws.cell(row=r, column=2, value="Personalposition in der Bestellung").font = Font(name=B.F_BODY, size=10, color=B.GREY_DARK)
ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1)
ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
c = ws.cell(row=r, column=3, value=f"={PO['po_glb_pers']}")
c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.RED)
c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[r].height = 20
r += 2

b.section(ws, r, "4  Beurteilung"); r += 1
for titel, rest, wert in [(K.PO_HLB, hlb_rest, PO['po_hlb_wert']),
                          (K.PO_GLB, glb_rest, PO['po_glb_wert'])]:
    ws.cell(row=r, column=2, value=titel).font = Font(name=B.F_BODY, size=10, bold=True, color=B.BLACK)
    ws.cell(row=r, column=2).alignment = Alignment(vertical="center", indent=1)
    ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=7)
    c = ws.cell(row=r, column=3,
                value=f'=IF(N({wert})=0,"PO-Wert auf dem Blatt Eingaben nachtragen",'
                      f'IF({rest}<0,"Bestellung reicht nicht. Fehlbetrag CHF "&TEXT(-{rest},"#\'##0.00")&". PO erhöhen lassen, bevor die Rechnung rausgeht.",'
                      f'"Gedeckt. Rest CHF "&TEXT({rest},"#\'##0.00")&"."))')
    c.font = Font(name=B.F_BODY, size=10, bold=True, color=B.RED)
    c.alignment = Alignment(vertical="center", indent=1)
    for col in range(2, 8):
        ws.cell(row=r, column=col).fill = FILL(B.LIGHT)
        ws.cell(row=r, column=col).border = Border(
            left=Side(style="thick", color=B.RED) if col == 2 else None, bottom=HAIR)
    ws.row_dimensions[r].height = 22
    r += 1
r += 1
hinweis(b, ws, r,
        "Die Spalte PO-Zuordnung auf den Monatsblättern und auf dem Blatt Grosslastbank steuert "
        "diesen Spiegel. Steht in einer Zeile nichts, fällt ihr Betrag hier heraus und die "
        "Kontrollspalte meldet es. Erst wenn in allen vier Zeilen stimmt steht, ist die "
        "Aufteilung vollständig.", prefix="Steuerung:")
print("ok Blatt", SNAME)

# --------------------------------------------------------- Blattreihenfolge
ordnung = [UNAME, E] + [f"Personal {k}" for _, _, k, _, _ in K.MONATE] + [GNAME, SNAME]
for i, n in enumerate(ordnung):
    b.wb.move_sheet(n, offset=i - b.wb.sheetnames.index(n))
b.wb.active = 0
print("Reihenfolge:", b.wb.sheetnames)

import json
struktur = dict(
    monat={k: v for k, v in monatsblatt.items()},
    glb=glbblatt,
    uebersicht=dict(name=UNAME, rg_von=rg_von, rg_bis=rg_bis, total_row=last_rg,
                    rest_row=rest_row, po_top=top_po),
    spiegel=dict(name=SNAME, total_row=last_sp),
    eingaben=dict(name=E, po=PO, rg=RG, rahmen=RAHMEN, mwst=MWST, emp=EMP),
)
open("/home/user/Burak/build/zrh12_struktur.json", "w").write(json.dumps(struktur, indent=1))
b.save()
print("ok", OUT)
