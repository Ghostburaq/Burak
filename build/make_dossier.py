# -*- coding: utf-8 -*-
"""ZRH12: internes Freigabedossier für Roberto und Stefan."""
import os, sys
sys.path.insert(0, "/root/.claude/skills/synced/986ad732-c06e-46ed-b36f-6e48fa5d096e_107254f6-d9db-4589-81cb-fc5752ed387b/mit-corporate-design/assets")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mit_docx import Doc
from mit_fix import nosplit, mark_placeholders, band, keep_together
import mit_brand as B
import zrh12_konf as K

path = "/home/user/Burak/ZRH12_Verrechnung/ZRH12_Freigabedossier_Roberto_Stefan.docx"
d = Doc(path, doc_title=f"Freigabedossier {K.PROJEKT}", confidential=True)

d.cover("Mobil in Time AG · Strom Schweiz · INTERN", "Freigabe von vier Rechnungen",
        f"{K.PROJEKT} · Personal September bis November und Grosslastbank November bis Dezember 2026",
        meta=[("Stand", K.STAND),
              ("Vorgelegt von", "Burak Ücöz, Sales Engineer Power"),
              ("Freigabe durch", "Roberto [Nachname] und Stefan [Nachname]"),
              ("PO-Zuordnung durch", "Markus [Nachname]"),
              ("Entscheidung bis", "[TT.12.2026]"),
              ("Vertraulichkeit", "intern, nicht an den Kunden")])

d.h1("Worum es geht", "1")
d.p("Für ZRH12 Winterthur stehen vier Rechnungen zum Versand bereit. Drei davon betreffen "
    "die Personalkosten der Monate September, Oktober und November 2026, die vierte die "
    "Nachverrechnung der Grosslastbank LB01206 für November und Dezember 2026 einschliesslich "
    "des zusätzlich eingesetzten Materials.")
d.p("Ich brauche von euch die Freigabe der Rechnungsbeträge. Die PO-Zuordnung und den Versand "
    "macht Markus im Anschluss. Die Zahlen stehen in der beiliegenden Mappe und rechnen sich "
    "dort aus den erfassten Stunden, Mengen und Ansätzen.")

d.h1("Die vier Rechnungen", "2")
t = d.table([
    ["Nr.", "Rechnung", "Leistungszeitraum", "Netto CHF", "Brutto CHF"],
    ["01", "Personalkosten September 2026", "01.09. bis 30.09.2026", "[CHF]", "[CHF]"],
    ["02", "Personalkosten Oktober 2026", "01.10. bis 31.10.2026", "[CHF]", "[CHF]"],
    ["03", "Personalkosten November 2026", "01.11. bis 30.11.2026", "[CHF]", "[CHF]"],
    ["04", "Grosslastbank LB01206 inkl. Material", "01.11. bis 31.12.2026", "[CHF]", "[CHF]"],
    ["", "Total", "", "[CHF]", "[CHF]"],
], widths_cm=[1.2, 6.4, 4.2, 2.4, 2.4], align=["c", "l", "l", "r", "r"], bold_last_row=True)
keep_together(mark_placeholders(t))
d.p("Alle Beträge kommen aus dem Blatt Übersicht der Mappe. Dort sind sie Formeln, keine "
    "getippten Werte, und sie ändern sich mit, sobald eine Position nachgetragen wird.",
    bold_prefix="Quelle:")

d.h1("Der Rahmen von Lee", "3")
d.p("Für die Personalkosten September bis November liegt eine Zusage über CHF 350'000 vor. "
    "Dieser Rahmen ist eine Obergrenze, kein Rechnungsbetrag. Die drei Personalrechnungen "
    "tragen den Aufwand, der tatsächlich angefallen und auf den Rapporten gegengezeichnet ist.")
t = d.table([
    ["Position", "Betrag CHF"],
    ["Summe der drei Personalrechnungen, netto", "[CHF]"],
    ["Rahmen laut Verweis Lee", "350'000.00"],
    ["Verbleibender Rahmen", "[CHF]"],
], widths_cm=[11.6, 5.0], align=["l", "r"], bold_last_row=True)
keep_together(mark_placeholders(t))
d.bullets([
    ("Liegt die Summe darunter:", "die Differenz wird nicht beansprucht und verfällt. Es gibt "
     "keinen Anspruch darauf, den Rahmen auszuschöpfen."),
    ("Liegt die Summe darüber:", "der übersteigende Teil wird nicht bezahlt. Dann geht die "
     "PO-Erhöhung raus, bevor die Rechnungen versendet werden, nicht danach."),
])
band(d, "Drei Pauschalrechnungen über je ein Drittel des Rahmens wären der schnellere Weg und "
        "der falsche. Rückwirkende Personalrechnungen ohne Stundennachweis werden in der "
        "Kreditorenprüfung zurückgestellt, und die Begründung fehlt uns dann für alle drei "
        "Monate gleichzeitig.", prefix="Warum nicht pauschal:")

d.h1("Die Nachverrechnung der Grosslastbank", "4")
d.p(f"Rechnung 04 deckt die Grosslastbank LB01206, {K.EINHEIT.split(', ')[1]}, für den Zeitraum "
    f"{K.GLB_VON} bis {K.GLB_BIS}. Sie enthält drei Blöcke.")
t = d.table([
    ["Block", "Inhalt", "Nachweis"],
    ["Miete", "Mietzeit November und Dezember 2026", "Mietnachweis"],
    ["Nebenleistungen", "Antransport, Aufstellung, Inbetriebnahme, Service, Rücktransport",
     "Lieferscheine und Rapporte"],
    ["Material", "Anschlusskabel, Kabelschuhe, Verlegematerial, Erdung", "Lieferscheine"],
], widths_cm=[3.4, 9.0, 4.2], align=["l", "l", "l"])
keep_together(mark_placeholders(t))
d.p("Diese Rechnung läuft nicht gegen den Rahmen von Lee, sondern gegen die Bestellung "
    "Grosslastbank. Beides ist in der Mappe getrennt geführt und darf nicht vermischt werden.",
    bold_prefix="Abgrenzung:")



d.h1("Aufteilung auf die beiden Bestellungen", "5")
d.p("Die Kosten verteilen sich auf zwei Bestellungen des Kunden. Jede Zeile in der Mappe trägt "
    "eine Zuordnung, der Spiegel fasst sie zusammen und rechnet die Deckung.")
t = d.table([
    ["Bestellung", "PO-Nummer", "PO-Wert netto CHF", "bisher verrechnet CHF",
     "diese Rechnungen CHF", "Rest CHF"],
    [K.PO_HLB, "[PO-Nr.]", "[CHF]", "[CHF]", "[CHF]", "[CHF]"],
    [K.PO_GLB, "[PO-Nr.]", "[CHF]", "[CHF]", "[CHF]", "[CHF]"],
], widths_cm=[3.4, 2.4, 2.8, 2.8, 2.8, 2.4], align=["l", "l", "r", "r", "r", "r"])
keep_together(mark_placeholders(t))
d.p("Ein negativer Rest heisst: die Bestellung trägt diese Rechnung nicht mehr. Der "
    "übersteigende Teil wird nicht bezahlt, auch nicht nachträglich. Die Erhöhung muss vorher "
    "vorliegen.", bold_prefix="Lesart:")

d.h1("Drei Punkte, die vor dem Versand stehen müssen", "6")
d.h2("6.1  Personalposition in der Bestellung")
d.p("Die beiden Bestellungen lauten auf Heat-Load-Bank und Grosslastbank. Führt keine der "
    "beiden eine eigene Position für Personalkosten oder Labour, weist die Kreditorenprüfung "
    "des Kunden die drei Personalrechnungen ab, unabhängig von unserer internen Freigabe. "
    "Markus klärt das, bevor die Rechnungen rausgehen.")
d.h2("6.2  Gegengezeichnete Stundenrapporte")
d.p("Die Rechnungen reichen bis in den September zurück. Für jeden Monat müssen die Rapporte "
    "gegengezeichnet vorliegen und der Rechnung beigelegt sein. Ohne Gegenzeichnung wird eine "
    "rückwirkende Personalrechnung regelmässig zurückgestellt.")
d.h2("6.3  Deckung durch die Bestellungen")
d.p("Die Summe aller vier Rechnungen muss innerhalb der beiden PO-Werte liegen. Der Spiegel in "
    "der Mappe rechnet das aus und meldet eine Unterdeckung im Klartext. Reicht eine Bestellung "
    "nicht, geht die Erhöhung vor dem Versand raus.")

d.h1("Was ich von euch brauche", "7")
t = d.table([
    ["Nr.", "Entscheidung", "Von", "Bis", "Visum"],
    ["1", "Freigabe der Rechnungsbeträge 01 bis 04", "Roberto [Nachname]", "[TT.12.2026]", ""],
    ["2", "Freigabe der Rechnungsbeträge 01 bis 04", "Stefan [Nachname]", "[TT.12.2026]", ""],
    ["3", "Bestätigung der PO-Zuordnung und der Personalposition", "Markus [Nachname]", "[TT.12.2026]", ""],
], widths_cm=[1.2, 7.2, 3.6, 2.4, 2.2], align=["c", "l", "l", "c", "c"])
keep_together(mark_placeholders(t))
d.p("Mit der Freigabe bis zum genannten Datum gehen die Rechnungen noch im Dezember raus. "
    "Jede Woche später verschiebt den Zahlungseingang um dieselbe Zeit, bei einer Frist von "
    "30 Tagen netto sind das rund 30 Tage ab Rechnungsdatum.", bold_prefix="Wirkung:")

d.h1("Beilagen", "8")
d.numbered([
    "ZRH12_Verrechnung_Sep-Dez_2026.xlsx, Kostenaufstellung mit sieben Blättern",
    "ZRH12_Rechnung_01_Personal_September_2026.docx",
    "ZRH12_Rechnung_02_Personal_Oktober_2026.docx",
    "ZRH12_Rechnung_03_Personal_November_2026.docx",
    "ZRH12_Rechnung_04_Grosslastbank_Nov-Dez_2026.docx",
])

d.signature()
d.save()
print("ok", os.path.basename(path))
