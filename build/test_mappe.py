# -*- coding: utf-8 -*-
"""Prueft das Rechenwerk der Mappe gegen eine Handrechnung."""
import json, os, shutil, subprocess, sys
import openpyxl

FAKTOR = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
SRC = "/home/user/Burak/ZRH12_Verrechnung/ZRH12_Verrechnung_Sep-Dez_2026.xlsx"
TMP = "/tmp/claude-0/-home-user-Burak/4884a130-1809-50b5-a3c8-dff0a6f0182b/scratchpad/test"
ST = json.load(open("/home/user/Burak/build/zrh12_struktur.json"))
HLB, GLB = "Heat-Load-Bank", "Grosslastbank"

# Testwerte: (Blatt, Zeile, Menge, Ansatz, PO)
PERS = {
    "Sep": dict(std=[(120, 145.00, HLB), (86.5, 118.00, GLB)], spe=[(12, 185.00, HLB)]),
    "Okt": dict(std=[(164, 145.00, HLB), (92, 118.00, GLB)],   spe=[(18, 185.00, HLB)]),
    "Nov": dict(std=[(150, 145.00, HLB), (110, 118.00, GLB)],  spe=[(20, 185.00, HLB)]),
}
GLBW = [  # (Blockindex, Zeilenversatz, Menge, Ansatz, PO)
    (0, 0, 30, 950.00, GLB), (0, 1, 31, 950.00, GLB),
    (1, 0, 1, 2400.00, GLB), (1, 1, 1, 1850.00, GLB),
    (2, 0, 240, 38.50, GLB), (2, 1, 48, 29.00, GLB),
]
PO_HLB_WERT, PO_HLB_ALT = 200000.0, 0.0
PO_GLB_WERT, PO_GLB_ALT = 180000.0, 20000.0
if FAKTOR != 1.0:
    PERS = {k: dict(std=[(m, round(a*FAKTOR,2), p) for m,a,p in v["std"]],
                    spe=[(m, round(a*FAKTOR,2), p) for m,a,p in v["spe"]]) for k,v in PERS.items()}
    GLBW = [(b,o,m,round(a*FAKTOR,2),p) for b,o,m,a,p in GLBW]

src = os.path.join(TMP, "probe.xlsx")
shutil.copy(SRC, src)
wb = openpyxl.load_workbook(src)

def zelle(ref):
    blatt, adr = ref.replace("$", "").split("!")
    return wb[blatt.strip("'")][adr]

# Eingaben
zelle(ST["eingaben"]["po"]["po_hlb_wert"]).value = PO_HLB_WERT
zelle(ST["eingaben"]["po"]["po_hlb_alt"]).value = PO_HLB_ALT
zelle(ST["eingaben"]["po"]["po_glb_wert"]).value = PO_GLB_WERT
zelle(ST["eingaben"]["po"]["po_glb_alt"]).value = PO_GLB_ALT

erwartet = {}
pers_netto = {}
hlb_je, glb_je = {}, {}
for kurz, daten in PERS.items():
    m = ST["monat"][kurz]; ws = wb[m["name"]]
    h = g = 0.0
    for i, (menge, ansatz, po) in enumerate(daten["std"]):
        rr = m["std"][0] + i
        ws[f"G{rr}"] = menge; ws[f"H{rr}"] = ansatz; ws[f"J{rr}"] = po
        betrag = round(menge * ansatz, 2)
        h += betrag if po == HLB else 0; g += betrag if po == GLB else 0
    for i, (menge, ansatz, po) in enumerate(daten["spe"]):
        rr = m["spe"][0] + i
        ws[f"G{rr}"] = menge; ws[f"H{rr}"] = ansatz; ws[f"J{rr}"] = po
        betrag = round(menge * ansatz, 2)
        h += betrag if po == HLB else 0; g += betrag if po == GLB else 0
    # leere Zeilen ohne PO, damit sie die Kontrolle nicht stoeren
    for rr in list(range(m["std"][0] + len(daten["std"]), m["std"][1] + 1)) + \
              list(range(m["spe"][0] + len(daten["spe"]), m["spe"][1] + 1)):
        ws[f"J{rr}"] = None
    pers_netto[kurz] = round(h + g, 2); hlb_je[kurz] = round(h, 2); glb_je[kurz] = round(g, 2)

gm = ST["glb"]; ws = wb[gm["name"]]
gh = gg = 0.0
for bi, off, menge, ansatz, po in GLBW:
    rr = gm["bloecke"][bi][0] + off
    ws[f"G{rr}"] = menge; ws[f"H{rr}"] = ansatz; ws[f"J{rr}"] = po
    betrag = round(menge * ansatz, 2)
    gh += betrag if po == HLB else 0; gg += betrag if po == GLB else 0
benutzt = {gm["bloecke"][bi][0] + off for bi, off, *_ in GLBW}
for v, bis in gm["bloecke"]:
    for rr in range(v, bis + 1):
        if rr not in benutzt:
            ws[f"J{rr}"] = None
glb_netto = round(gh + gg, 2)

wb.save(src)

# LibreOffice rechnen lassen
ZIEL = os.path.join(TMP, "gerechnet")
shutil.rmtree(ZIEL, ignore_errors=True); os.makedirs(ZIEL)
rc = subprocess.run(["soffice", "--headless", "--norestore", "--convert-to",
                     "xlsx:Calc MS Excel 2007 XML", "--outdir", ZIEL, src],
                    check=True, capture_output=True, timeout=300)
print(rc.stdout.decode().strip())
ziel = os.path.join(ZIEL, "probe.xlsx")
assert os.path.exists(ziel), "LibreOffice hat nichts geschrieben"
out = openpyxl.load_workbook(ziel, data_only=True)

# ------------------------------------------------------------------ Vergleich
MWST = 0.081
fehler = []
def pruefe(was, ist, soll, tol=0.005):
    ok = (abs(ist - soll) <= tol) if isinstance(soll, (int, float)) and isinstance(ist, (int, float)) else (ist == soll)
    print(f"{'OK ' if ok else 'FEHLER'}  {was:<52} ist={ist!r:>16}  soll={soll!r}")
    if not ok: fehler.append(was)

print("--- Monatsblaetter ---")
for kurz in PERS:
    m = ST["monat"][kurz]; o = out[m["name"]]
    n = pers_netto[kurz]
    pruefe(f"{m['name']}: Nettobetrag",  o[f"I{m['netto_row']}"].value, n)
    pruefe(f"{m['name']}: Brutto",       o[f"I{m['brutto_row']}"].value, round(n + round(n * MWST, 2), 2))
    pruefe(f"{m['name']}: netto {HLB}",  o[f"I{m['hlb_row']}"].value, hlb_je[kurz])
    pruefe(f"{m['name']}: netto {GLB}",  o[f"I{m['glb_row']}"].value, glb_je[kurz])
    pruefe(f"{m['name']}: Kontrolle",    o[f"I{m['kontroll_row']}"].value, "stimmt")

print("--- Grosslastbank ---")
o = out[gm["name"]]
pruefe("Grosslastbank: Nettobetrag", o[f"I{gm['netto_row']}"].value, glb_netto)
pruefe("Grosslastbank: Brutto",      o[f"I{gm['brutto_row']}"].value,
       round(glb_netto + round(glb_netto * MWST, 2), 2))
pruefe("Grosslastbank: netto " + GLB, o[f"I{gm['glb_row']}"].value, round(gg, 2))
pruefe("Grosslastbank: Kontrolle",   o[f"I{gm['kontroll_row']}"].value, "stimmt")

print("--- Uebersicht ---")
u = ST["uebersicht"]; o = out[u["name"]]
reihen = [pers_netto["Sep"], pers_netto["Okt"], pers_netto["Nov"], glb_netto]
for i, soll in enumerate(reihen):
    rr = u["rg_von"] + i
    pruefe(f"Uebersicht Zeile {i+1}: netto", o[f"D{rr}"].value, soll)
    pruefe(f"Uebersicht Zeile {i+1}: MWST",  o[f"E{rr}"].value, round(soll * MWST, 2))
    pruefe(f"Uebersicht Zeile {i+1}: brutto", o[f"F{rr}"].value, round(soll + round(soll * MWST, 2), 2))
total_netto = round(sum(reihen), 2)
pruefe("Uebersicht: Total netto", o[f"D{u['total_row']}"].value, total_netto)
pers_summe = round(sum(pers_netto.values()), 2)
pruefe("Uebersicht: verbleibender Rahmen", o[f"F{u['rest_row']}"].value, round(350000 - pers_summe, 2))

hlb_total = round(sum(hlb_je.values()) + gh, 2)
glb_total = round(sum(glb_je.values()) + gg, 2)
pruefe("Uebersicht PO: diese Rechnungen HLB", o[f"F{u['po_top']+1}"].value, hlb_total)
pruefe("Uebersicht PO: diese Rechnungen GLB", o[f"F{u['po_top']+2}"].value, glb_total)
pruefe("Uebersicht PO: Rest HLB", o[f"G{u['po_top']+1}"].value, round(PO_HLB_WERT - PO_HLB_ALT - hlb_total, 2))
pruefe("Uebersicht PO: Rest GLB", o[f"G{u['po_top']+2}"].value, round(PO_GLB_WERT - PO_GLB_ALT - glb_total, 2))

print("--- PO-Spiegel ---")
sp = ST["spiegel"]; o = out[sp["name"]]
pruefe("PO-Spiegel: Total HLB", o[f"D{sp['total_row']}"].value, hlb_total)
pruefe("PO-Spiegel: Total GLB", o[f"E{sp['total_row']}"].value, glb_total)
pruefe("PO-Spiegel: Total netto", o[f"F{sp['total_row']}"].value, total_netto)

print()
print("Handrechnung:  Personal Sep+Okt+Nov =", pers_summe, " Grosslastbank =", glb_netto,
      " Total netto =", total_netto)
print("Aufteilung:    HLB =", hlb_total, " GLB =", glb_total, " Summe =", round(hlb_total + glb_total, 2))
print("--- Beurteilungstexte ---")
def finde(blatt, muster):
    for row in out[blatt].iter_rows():
        for c in row:
            if isinstance(c.value, str) and any(m in c.value for m in muster):
                return c.value
    return None
t_rahmen = finde(u["name"], ["Im Rahmen", "Rahmen überschritten", "exakt ausgeschöpft"])
print("  Rahmen:", t_rahmen)
soll_ueber = pers_summe > 350000
pruefe("Rahmen-Beurteilung passt zur Lage",
       ("überschritten" in (t_rahmen or "")), soll_ueber)
for name, rest in [(HLB, round(PO_HLB_WERT - PO_HLB_ALT - hlb_total, 2)),
                   (GLB, round(PO_GLB_WERT - PO_GLB_ALT - glb_total, 2))]:
    pass
texte = [c.value for row in out[sp["name"]].iter_rows() for c in row
         if isinstance(c.value, str) and ("Gedeckt" in c.value or "reicht nicht" in c.value)]
for t in texte: print("  PO:", t)
pruefe("Zwei PO-Beurteilungen vorhanden", len(texte), 2)
rest_hlb = round(PO_HLB_WERT - PO_HLB_ALT - hlb_total, 2)
rest_glb = round(PO_GLB_WERT - PO_GLB_ALT - glb_total, 2)
pruefe("PO HLB Beurteilung passt", ("reicht nicht" in texte[0]), rest_hlb < 0)
pruefe("PO GLB Beurteilung passt", ("reicht nicht" in texte[1]), rest_glb < 0)

print()
print("FEHLER:", len(fehler))
for f in fehler: print("  -", f)
sys.exit(1 if fehler else 0)
