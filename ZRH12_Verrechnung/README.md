# ZRH12 Winterthur: Verrechnungspaket

Stand 16.12.2026. Personalkosten September bis November 2026 und Nachverrechnung
Grosslastbank LB01206 November bis Dezember 2026 einschliesslich Material.

## Reihenfolge

1. **ZRH12_Verrechnung_Sep-Dez_2026.xlsx** öffnen und das **Blatt Eingaben** füllen.
   Jede offene Angabe steht dort genau einmal: Empfänger mit UID, beide PO-Nummern
   und PO-Werte, Rechnungsnummern, Datum, QR-IBAN, Nachnamen. Alle anderen Blätter
   ziehen sich diese Werte selbst.
2. Auf den drei Monatsblättern und auf dem Blatt Grosslastbank die weissen Felder
   füllen: von, bis, Stunden oder Menge, Ansatz. Jede Zeile bekommt in der Spalte
   PO-Zuordnung eine der beiden Bestellungen. Die Beträge rechnen sich selbst.
3. **Blatt Übersicht** prüfen: steht in den Kontrollzeilen überall "stimmt", ist die
   Aufteilung vollständig. Die Beurteilungszeile sagt im Klartext, ob der Rahmen und
   die beiden Bestellungen tragen.
4. Zahlen in die vier Rechnungen übertragen, nicht gebrauchte Zeilen löschen.
5. **ZRH12_Freigabedossier_Roberto_Stefan.docx** an Roberto und Stefan, Mailtext in
   ZRH12_Mails.md.
6. Nach der Freigabe die PO-Zuordnung durch Markus, dann Versand.

## Dateien

| Datei | Zweck |
|---|---|
| ZRH12_Verrechnung_Sep-Dez_2026.xlsx | Rechenwerk, sieben Blätter, alle Summen als Formel |
| ZRH12_Rechnung_01_Personal_September_2026.docx | Rechnung Personalkosten September |
| ZRH12_Rechnung_02_Personal_Oktober_2026.docx | Rechnung Personalkosten Oktober |
| ZRH12_Rechnung_03_Personal_November_2026.docx | Rechnung Personalkosten November |
| ZRH12_Rechnung_04_Grosslastbank_Nov-Dez_2026.docx | Miete, Nebenleistungen, Material |
| ZRH12_Freigabedossier_Roberto_Stefan.docx | intern, VERTRAULICH, Entscheidungsgrundlage |
| ZRH12_Mails.md | fertige Mailtexte an Roberto, Stefan und Markus |
| *.pdf | Vorschauen, nicht die Versandfassung |

## Blätter der Mappe

| Blatt | Inhalt |
|---|---|
| Übersicht | Rechnungsspiegel, Abgleich gegen den Rahmen, PO-Deckung, Weg bis zum Versand |
| Eingaben | jede offene Angabe genau einmal |
| Personal Sep / Okt / Nov | Stunden und Spesen nach Rapport, Zusammenzug, Aufteilung je PO |
| Grosslastbank Nov-Dez | Miete, Nebenleistungen, Material und Verbrauch |
| PO-Spiegel | Deckungsrechnung je Bestellung, Beurteilung im Klartext |

## Drei Punkte, die vor dem Versand stehen müssen

1. **Personalposition in der Bestellung.** Lauten beide Bestellungen nur auf
   Mietequipment, weist die Kreditorenprüfung die drei Personalrechnungen ab.
   Markus klärt das vorher.
2. **Gegengezeichnete Stundenrapporte.** Die Rechnungen reichen bis in den September
   zurück. Ohne Gegenzeichnung werden rückwirkende Personalrechnungen zurückgestellt.
3. **Der Rahmen von CHF 350'000 ist eine Obergrenze**, kein Rechnungsbetrag. Reicht
   er nicht, geht die PO-Erhöhung vor dem Versand raus.

## Offene Angaben

Alles, was rot kursiv steht. Vor allem: Rechnungsempfänger mit UID, beide PO-Nummern
und PO-Werte, Rechnungsnummern aus dem ERP, QR-IBAN und QR-Referenz, Rechnungsdatum,
die Nachnamen von Lee, Roberto, Stefan und Markus.

MWST mit 8,1 Prozent angesetzt, Normalsatz Schweiz. Bei einem Empfänger im Ausland vor
dem Versand anpassen; der Satz steht auf dem Blatt Eingaben an einer Stelle.

## Rechenwerk geprüft

`python3 build/test_mappe.py` füllt eine Kopie der Mappe mit Testwerten, lässt sie
durchrechnen und vergleicht 40 Ergebniszellen gegen eine Handrechnung. Mit dem Argument
`4` werden Rahmen und beide Bestellungen bewusst überschritten, um die Warnungen zu
prüfen. Beide Läufe: 0 Fehler.

## Neu bauen

```
cd build
python3 make_mappe.py
python3 make_rechnungen.py
python3 make_dossier.py
```
