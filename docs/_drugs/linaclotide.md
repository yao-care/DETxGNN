---
layout: default
title: Linaclotide
parent: Nur Modellvorhersage (L5)
nav_order: 272
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Linaclotide: vorhergesagte neue Indikation Cauda-equina-Syndrom (Evidenzstufe L5). Ursprüngliche Indikation: Reizdarmsyndrom"
monitor_inn: "LINACLOTIDE"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "insomnia (disease)"]
---

# Linaclotide
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **3** 
{: .fs-6 .fw-300 }

---

## Inhaltsverzeichnis
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmazeutischer Bewertungsbericht

</div>

## Linaclotid: Vom Reizdarmsyndrom zum Cauda-equina-Syndrom
{: .text-alpha }

## Zusammenfassung in einem Satz

Linaclotid ist ein lokal im Darm wirkender Guanylatcyclase-C-Agonist (GC-C), der ursprünglich zur Behandlung des Reizdarmsyndroms zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **Cauda-equina-Syndrom** wirksam sein könnte.
Dafür liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor. Die Vorhersage beruht allein auf dem Modell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Reizdarmsyndrom |
| Vorhergesagte neue Indikation | Cauda-equina-Syndrom |
| TxGNN-Vorhersagewert | 0,9996 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel (oder nicht)?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Linaclotide (inoffizielle Übersetzung): „Linaclotid ist strukturell mit humanem Guanylin und Uroguanylin verwandt und wirkt als Guanylatcyclase-C(GC-C)-Agonist. Sowohl Linaclotid als auch sein aktiver Metabolit binden an GC-C und wirken lokal an der luminalen Oberfläche des Darmepithels.“ Englischer Originalwortlaut: "Linaclotide is structurally related to human guanylin and uroguanylin and functions as a guanylate cyclase-C (GC-C) agonist. Both linaclotide and its active metabolite bind to GC-C and act locally on the luminal surface of the intestinal epithelium." ([DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f), Fassung vom 2026-10-10; abgerufen am 2026-11-19). Nach allgemeinem Wissen ist Linaclotid ein GC-C-Agonist, der im Darmepithel den intrazellulären cGMP-Spiegel erhöht. Die systemische Resorption ist minimal, die Wirkung bleibt daher weitgehend auf den Darm beschränkt.

Das Cauda-equina-Syndrom ist eine neurologische Kompressionsschädigung der lumbosakralen Nervenwurzeln. Ein plausibler Mechanismus, wie eine lokale GC-C-Agonisierung diese Erkrankung behandeln könnte, ist nicht erkennbar. Der sehr hohe TxGNN-Wert (0,9996) spiegelt vermutlich die Nähe im Netzwerk zu Darm- und Blasenfunktionsstörungen wider (Obstipation, neurogener Darm) und keinen krankheitsmodifizierenden Effekt.

Allenfalls ließe sich eine sekundäre Obstipation lindern. Das wäre Symptomkontrolle und keine Behandlung des Syndroms selbst.

**Weitere vorhergesagte Indikationen** (ebenfalls ohne Studien oder Literatur, jeweils L5 und Hold):

| Rang | Erkrankung | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Neurogene Blase (in der Ontologie als veraltet markiert) | 0,9989 | Kein belegter Mechanismus. Mögliche Verbindung über das gemeinsame Auftreten von neurogener Blase und neurogenem Darm. Der veraltete Begriff deutet zudem auf ein überholtes oder doppeltes Konzept hin. |
| 3 | Insomnie | 0,9951 | Kein glaubwürdiger Mechanismus. Wegen der vernachlässigbaren systemischen Exposition sind keine zentralen Effekte zu erwarten. Ein indirekter Nutzen durch weniger Bauchbeschwerden wäre spekulativ. |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002490 | Constella | linaclotide | Irritable Bowel Syndrome | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Hersteller: AbbVie Deutschland GmbH & Co.

<!-- review:begin de-lic-20261201s-linaclotide-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Hersteller: AbbVie Deutschland GmbH & Co. Es besteht eine gültige Zulassung in Deutschland (1 von 1 Zulassung gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-linaclotide-1 -->

---

<!-- review:begin de-lsmpc-20261225-linaclotide-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Constella übernommen (EMA-Produktnummer EMEA/H/C/002490), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Constella wird zur symptomatischen Behandlung des mittelschweren bis schweren Reizdarmsyndroms mit Obstipation (RDS-O) bei Erwachsenen angewendet.

Quelle: [Constella — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/constella-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002490; Fachinformation aktualisiert am 18/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-linaclotide-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** In der Abfrage wurden insgesamt 56 Wechselwirkungen gefunden. Die Liste der übermittelten Daten enthält 20 davon.

- **Moderat:** Levonorgestrel, Ethinylestradiol, Norethisteron, Levothyroxin, Schilddrüsenextrakt (Schwein)
- **Gering:** u. a. Rabeprazol, Esomeprazol, Dexlansoprazol, Ketorolac, Ibuprofen, Diclofenac, Oxaprozin, Bromfenac, Bisacodyl, Picosulfat, Docusat, Macrogol (3350 mit Elektrolyten), Rizinusöl, Cascararinde, mikrokristalline Cellulose

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für alle drei vorhergesagten Indikationen gibt es ausschließlich Modellvorhersagen (L5) ohne Studien oder Literatur, und ein plausibler Wirkmechanismus fehlt. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-linaclotide-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland mit einer gültigen Zulassung (1 von 1) im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-linaclotide-2 -->

**Für ein Weiterkommen erforderlich:**
- Fachinformation (Warnhinweise, Gegenanzeigen) beim BfArM beschaffen, da dies derzeit die Sicherheitsprüfung blockiert
- Wirkmechanismus-Daten (MOA) aus DrugBank ergänzen
- Prüfen, ob für die Vorhersagen präklinische oder klinische Hinweise existieren, etwa zu neurogener Obstipation als Symptomkontrolle
- Den veralteten Ontologiebegriff „neurogene Blase" auf ein aktuelles Konzept abbilden und die Vorhersage neu bewerten

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-12 | Tabelle: Constella (EMEA/H/C/002490) ist gültig, nicht erloschen | Durch die programmatisch erzeugte Zulassungstabelle ersetzt (vorher: Korrigiert) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Linzess (linaclotide) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d09771d-69da-4c9d-92b6-74374ffa130f) |
| 2026-12-01 | „Es besteht eine gültige Zulassung (1 von 1)“ → entfernt; Hersteller bleibt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Constella als Zitat ergänzt | Belegten Abschnitt ergänzt | [Constella — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/constella-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

