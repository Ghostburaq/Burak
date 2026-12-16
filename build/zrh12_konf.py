# -*- coding: utf-8 -*-
"""ZRH12 Winterthur: gemeinsame Konfiguration für Mappe, Rechnungen und Dossier.

Keine erfundenen Werte. Alles, was aus einem Beleg, dem ERP oder einer Bestellung
kommen muss, steht hier als Platzhalter in eckigen Klammern und wird in den
Dokumenten rot kursiv gesetzt.
"""

PROJEKT = "ZRH12 Winterthur"
PROJEKT_LANG = "ZRH12 Winterthur, Lastbankbetrieb und Generatorentests"
EINHEIT = "Grosslastbank LB01206, 5'000 kVA / 400 V"

# Einzige belegte Zahl in diesem Vorgang: der Rahmen aus dem Verweis von Lee.
RAHMEN = 350000.0
RAHMEN_QUELLE = "Verweis Lee, Rahmen für Personalkosten September bis November 2026"

# Steuersatz Schweiz, Normalsatz seit 01.01.2024.
MWST = 0.081

STAND = "16.12.2026"

MONATE = [
    ("01", "September", "Sep", "01.09.2026", "30.09.2026"),
    ("02", "Oktober",   "Okt", "01.10.2026", "31.10.2026"),
    ("03", "November",  "Nov", "01.11.2026", "30.11.2026"),
]

GLB_VON, GLB_BIS = "01.11.2026", "31.12.2026"

# Die beiden Bestellungen, auf die alles aufgeteilt wird.
PO_HLB = "Heat-Load-Bank"
PO_GLB = "Grosslastbank"
PO_LISTE = f'"{PO_HLB},{PO_GLB}"'

ROLLEN = [
    ("Lee",     "[Nachname]", "Rahmenzusage CHF 350'000 für Personal Sep bis Nov"),
    ("Roberto", "[Nachname]", "Freigabe der Rechnungsbeträge"),
    ("Stefan",  "[Nachname]", "Freigabe der Rechnungsbeträge"),
    ("Markus",  "[Nachname]", "PO-Zuordnung und Versand an die Kreditorenstelle"),
]

RECHNUNGEN = [
    ("01", "Personalkosten September 2026",            "01.09.2026", "30.09.2026"),
    ("02", "Personalkosten Oktober 2026",              "01.10.2026", "31.10.2026"),
    ("03", "Personalkosten November 2026",             "01.11.2026", "30.11.2026"),
    ("04", "Grosslastbank LB01206 inkl. Material",     GLB_VON,      GLB_BIS),
]
