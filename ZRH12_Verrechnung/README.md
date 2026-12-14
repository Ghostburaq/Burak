# ZRH12 Winterthur: Verrechnungspaket

Stand 14.12.2026. Personalkosten September bis November 2026 und Nachverrechnung
Grosslastbank LB01206 November bis Dezember 2026.

## Reihenfolge

1. **ZRH12_Kostenaufstellung_Sep-Dez_2026.xlsx** zuerst ausfüllen.
   Nur Stunden, Ansätze, Mengen und Belegnummern eintragen. Die Beträge, die MWST
   und alle Summen rechnen sich selbst. Rot kursive Felder sind offen.
2. Zahlen aus der Mappe in die vier Rechnungen übertragen.
3. **ZRH12_Freigabedossier_Roberto_Stefan.docx** an Roberto und Stefan, Mailtext siehe unten.
4. Nach der Freigabe die PO-Zuordnung durch Markus, dann Versand.

## Dateien

| Datei | Zweck |
|---|---|
| ZRH12_Kostenaufstellung_Sep-Dez_2026.xlsx | Rechenwerk, sechs Blätter, alle Summen als Formel |
| ZRH12_Rechnung_01_Personal_September_2026.docx | Rechnung Personalkosten September |
| ZRH12_Rechnung_02_Personal_Oktober_2026.docx | Rechnung Personalkosten Oktober |
| ZRH12_Rechnung_03_Personal_November_2026.docx | Rechnung Personalkosten November |
| ZRH12_Rechnung_04_Grosslastbank_Nachverrechnung_Nov-Dez_2026.docx | Grosslastbank inkl. Material |
| ZRH12_Freigabedossier_Roberto_Stefan.docx | intern, VERTRAULICH, Entscheidungsgrundlage |
| ZRH12_Mails_Freigabe_und_PO.md | fertige Mailtexte an Roberto, Stefan und Markus |
| *.pdf | Vorschauen, nicht die Versandfassung |

## Blätter der Mappe

| Blatt | Inhalt |
|---|---|
| Übersicht | Rechnungsspiegel, Abgleich gegen den Rahmen von Lee, Freigabeweg |
| Personal September / Oktober / November | Aufwand nach Rapport, Spesen, Zusammenzug mit MWST |
| Grosslastbank Nov-Dez | Miete, Nebenleistungen, Material, Zusammenzug |
| PO-Spiegel | Bestellungen und Aufteilung Heat-Load-Bank gegen Grosslastbank |

## Drei Punkte, die vor dem Versand stehen müssen

1. **PO-Position für Personal.** Lauten die beiden Bestellungen nur auf Mietequipment,
   weist die Kreditorenprüfung die drei Personalrechnungen ab. Markus klärt das vorher.
2. **Gegengezeichnete Stundenrapporte.** Die Rechnungen reichen bis in den September
   zurück. Ohne Gegenzeichnung werden rückwirkende Personalrechnungen zurückgestellt.
3. **Der Rahmen von CHF 350'000 ist eine Obergrenze**, kein Rechnungsbetrag. Die drei
   Rechnungen tragen die tatsächlichen Stunden. Reicht der Rahmen nicht, geht die
   PO-Erhöhung vor dem Versand raus.

## Offene Angaben

Alle rot kursiven Felder. Vor allem: Rechnungsempfänger mit UID, beide PO-Nummern und
PO-Werte, Nachnamen von Lee, Roberto, Stefan und Markus, Rechnungsnummern aus dem ERP,
QR-IBAN und QR-Referenz.

MWST mit 8,1 Prozent angenommen, gilt für Leistungen in der Schweiz. Bei einem Empfänger
im Ausland vor dem Versand anpassen.

## Neu bauen

```
cd build
python3 make_verrechnung_xlsx.py
python3 make_rechnungen.py
python3 make_rechnung_glb.py
python3 make_freigabe.py
```
