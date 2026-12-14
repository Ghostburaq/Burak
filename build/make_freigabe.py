# -*- coding: utf-8 -*-
"""ZRH12: internes Freigabedossier fuer Roberto und Stefan."""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mit_docx import Doc
from mit_fix import nosplit, mark_placeholders, band
import mit_brand as B
from docx.shared import RGBColor
C = lambda h: RGBColor.from_string(h)

OUT = "/home/user/Burak/ZRH12_Verrechnung"
path = os.path.join(OUT, "ZRH12_Freigabedossier_Roberto_Stefan.docx")



d = Doc(path, doc_title="Freigabedossier Verrechnung ZRH12", confidential=True)
d.cover("Mobil in Time AG · Strom Schweiz", "Freigabedossier",
        "Verrechnung ZRH12 Winterthur · Personalkosten September bis November 2026 und "
        "Nachverrechnung Grosslastbank November bis Dezember 2026",
        meta=[("An", "Roberto [Nachname], Stefan [Nachname]"),
              ("Kopie", "Markus [Nachname], für die PO-Zuordnung"),
              ("Von", "Burak Ücöz, Sales Engineer Power"),
              ("Datum", "[TT.12.2026]"),
              ("Projekt", "ZRH12 Winterthur"),
              ("Entscheid bis", "[TT.12.2026]")])

d.h1("Worum es geht", "1")
d.p("Für das Projekt ZRH12 Winterthur stehen vier Rechnungen zum Versand bereit. Drei davon "
    "betreffen die Personalkosten der Monate September, Oktober und November 2026, die vierte "
    "die Nachverrechnung der Grosslastbank LB01206 für November und Dezember 2026 "
    "einschliesslich des eingesetzten Materials. Vor dem Versand brauche ich eure Freigabe "
    "der Beträge und von Markus die Bestätigung, dass die beiden Bestellungen die Positionen "
    "tragen.")

d.h1("Die vier Rechnungen", "2")
t = d.table([
    ["Nr.", "Rechnung", "Leistungszeitraum", "Netto CHF", "PO"],
    ["01", "Personalkosten September 2026", "01.09. bis 30.09.2026", "[CHF]", "[PO-Nr.]"],
    ["02", "Personalkosten Oktober 2026", "01.10. bis 31.10.2026", "[CHF]", "[PO-Nr.]"],
    ["03", "Personalkosten November 2026", "01.11. bis 30.11.2026", "[CHF]", "[PO-Nr.]"],
    ["04", "Grosslastbank LB01206 inkl. Material", "01.11. bis 31.12.2026", "[CHF]", "[PO-Nr.]"],
    ["", "Total netto", "", "[CHF]", ""],
], widths_cm=[1.2, 6.4, 4.2, 2.4, 2.4], align=["c", "l", "l", "r", "l"], bold_last_row=True)
nosplit(mark_placeholders(t))
d.p("Die Beträge stammen aus der Mappe ZRH12_Kostenaufstellung_Sep-Dez_2026. Dort rechnen "
    "sich alle Summen aus Stunden, Ansätzen und Belegen. Die Mappe liegt diesem Dossier bei.",
    bold_prefix="Grundlage:")

d.h1("Der Rahmen von 350'000", "3")
d.p("Lee hat für die Personalkosten September bis November einen Rahmen von CHF 350'000 in "
    "Aussicht gestellt. Dieser Rahmen ist die Obergrenze, nicht der Rechnungsbetrag. Die drei "
    "Personalrechnungen bilden die tatsächlich geleisteten und gegengezeichneten Stunden ab.")
d.kpis([("350'000", "Rahmen Lee, CHF"), ("[CHF]", "Ist aus Rapport"), ("[CHF]", "Differenz")])
band(d, "Den Rahmen durch drei zu teilen und je rund 116'667 zu fakturieren, wäre keine "
       "Nachverrechnung, sondern eine Rechnung ohne Leistungsgrundlage. Das halten wir nicht "
       "so. Jede der drei Rechnungen trägt die Stunden, die im jeweiligen Monat angefallen sind.",
       prefix="Kernaussage:")
d.p("Liegt der Ist-Betrag unter dem Rahmen, verfällt die Differenz. Liegt er darüber, braucht "
    "es vor dem Versand eine PO-Erhöhung. Beides ist in der Mappe auf dem Blatt Übersicht "
    "sichtbar.")

d.h1("Die beiden Bestellungen", "4")
d.p("Die Kosten verteilen sich auf zwei Bestellungen. Die Aufteilung steht in den Monats"
    "blättern zeilenweise in der Spalte PO-Zuordnung, zusammengefasst auf dem Blatt PO-Spiegel.")
t = d.table([
    ["Bestellung", "Gegenstand", "PO-Wert CHF", "Führt die PO eine Personalposition"],
    ["[PO-Nr.]", "Heat-Load-Bank", "[CHF]", "[ja / nein, durch Markus zu prüfen]"],
    ["[PO-Nr.]", "Grosslastbank LB01206", "[CHF]", "[ja / nein, durch Markus zu prüfen]"],
], widths_cm=[3.4, 4.8, 2.8, 5.6], align=["l", "l", "r", "l"])
nosplit(mark_placeholders(t))

d.h1("Das grösste Risiko in diesem Paket", "5")
d.p("Wenn die beiden Bestellungen auf Mietequipment lauten und keine eigene Position für "
    "Personal oder Labour führen, weist die Kreditorenprüfung des Kunden die drei "
    "Personalrechnungen ab. Die Freigabe durch euch ändert daran nichts, weil die Prüfung "
    "gegen die Bestellung läuft und nicht gegen unsere interne Freigabe.")
d.bullets([
    ("Prüfen:", "Führt jede der beiden POs eine Position für Personalkosten"),
    ("Falls nein:", "PO-Erweiterung über Markus anstossen, bevor die Rechnungen rausgehen"),
    ("Erst danach:", "Versand an die Kreditorenstelle"),
])
d.p("Der zweite Punkt sind die Stundenrapporte. Die drei Personalrechnungen reichen bis in "
    "den September zurück. Rückwirkende Personalrechnungen über mehrere Monate werden "
    "regelmässig zurückgestellt, wenn kein gegengezeichneter Rapport beiliegt. Fehlen "
    "Gegenzeichnungen, holen wir sie vor dem Versand nach.", bold_prefix="Zweiter Punkt:")
d.open_item("Gegenzeichnung der Stundenrapporte September bis November prüfen. Owner: Burak Ücöz. Bis: [TT.12.2026].")

d.h1("Was ich von euch brauche", "6")
d.numbered([
    "Freigabe der vier Rechnungsbeträge, sobald die Zahlen in der Mappe eingetragen sind.",
    "Entscheid, ob die Differenz zum Rahmen von Lee als verfallen gilt oder nachgefordert wird.",
    "Freigabe, dass Markus die PO-Positionen prüft und die Rechnungen an die Kreditorenstelle gibt.",
])

d.h1("Freigabe", "7")
t = d.table([
    ["Rolle", "Name", "Freigabe erteilt", "Datum", "Visum"],
    ["Fachliche Prüfung", "Burak Ücöz", "", "", ""],
    ["Freigabe Beträge", "Roberto [Nachname]", "", "", ""],
    ["Freigabe Beträge", "Stefan [Nachname]", "", "", ""],
    ["PO-Zuordnung und Versand", "Markus [Nachname]", "", "", ""],
], widths_cm=[4.4, 4.4, 3.0, 2.4, 2.4], align=["l", "l", "c", "c", "c"])
nosplit(mark_placeholders(t))

d.h1("Nächster Schritt", "8")
d.numbered([
    "Ich trage die Stunden, Ansätze und Materialbelege in die Mappe ein, bis [TT.12.2026].",
    "Roberto und Stefan geben die Beträge frei, bis [TT.12.2026].",
    "Markus prüft die PO-Positionen und meldet zurück, bis [TT.12.2026].",
    "Versand der vier Rechnungen an die Kreditorenstelle, ab [TT.12.2026].",
])
d.signature()
d.save()
print("ok", path)
