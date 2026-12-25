---
layout: default
title: Fentanyl
parent: Nur Modellvorhersage (L5)
nav_order: 194
evidence_level: L5
indication_count: 2
drugbank_id: DB00813
last_modified_at: 2026-12-25
description: "Fentanyl: vorhergesagte neue Indikation Nephrogenes Syndrom der inadäquaten Antidiurese (Evidenzstufe L5). Ursprüngliche Indikation: Schmerz"
monitor_inn: "FENTANYL"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Fentanyl
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **2** 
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

## Fentanyl: Nephrogenes Syndrom der inadäquaten Antidiurese
{: .text-alpha }

## Zusammenfassung in einem Satz

Fentanyl ist ein Opioid, das laut den zusammengestellten Daten ursprünglich zur Behandlung von Schmerzen bei Krebserkrankungen zugelassen war. Das TxGNN-Modell sagt voraus, dass es bei dem **nephrogenen Syndrom der inadäquaten Antidiurese** wirksam sein könnte. Für diese Vorhersage liegen jedoch **keine klinischen Studien und keine Publikationen** vor; sie beruht ausschließlich auf einer graphbasierten Modellrechnung.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Schmerz; Krebs |
| Vorhergesagte neue Indikation | Nephrogenes Syndrom der inadäquaten Antidiurese |
| TxGNN-Vorhersagewert | 0,9946 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Fentanyl (inoffizielle Übersetzung): „Fentanylcitrat Injektionslösung ist ein Opioidagonist, dessen therapeutisch bedeutsame Hauptwirkungen Analgesie und Sedierung sind.“ Englischer Originalwortlaut: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), Fassung vom 2026-10-23; abgerufen am 2026-11-19). Bekannt ist, dass Fentanyl ein Agonist am μ-Opioid-Rezeptor ist und bei Schmerzen (u. a. Durchbruchschmerzen bei Krebs) eingesetzt wird.

Das nephrogene Syndrom der inadäquaten Antidiurese wird durch Gain-of-function-Mutationen im Vasopressin-V2-Rezeptor (AVPR2) oder in einzelnen Fällen in GNAS verursacht. Opioide können die Freisetzung des antidiuretischen Hormons über zentrale Mechanismen beeinflussen und SIADH-ähnliche Effekte auslösen. Das ist jedoch ein anderer Signalweg als der renale Defekt auf Rezeptorebene, der diese Erkrankung definiert.

Ein plausibler therapeutischer Zusammenhang ist daher nicht belegt. Ein möglicher Effekt wäre eher unerwünscht als nützlich. Der TxGNN-Wert ist als reiner Modellhinweis zu verstehen.

**Zweite vorhergesagte Indikation (Rang 2): Tourette-Syndrom** (Score 0,9905, ebenfalls L5, Empfehlung Hold). Das Opioidsystem moduliert dopaminerge und striatale Aktivität, und es gibt begrenzte Forschung zur Beteiligung des Opioidsystems bei Tic-Störungen. Das ist ein spekulativer, indirekter Ansatz. Wegen des hohen Missbrauchs- und Abhängigkeitspotenzials, des Risikos einer Atemdepression und des Marktstatus wäre Fentanyl ohne erhebliche zusätzliche Evidenz ungeeignet. Sinnvoller wären opioidmodulierende Substanzen mit günstigerem Sicherheitsprofil.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

<!-- review:begin de-lic-20261106-fentanyl-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Alle drei Zulassungen sind aufgehoben (Status: cancelled).“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-fentanyl-1 -->

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000833 | Effentora | fentanyl | Pain; Cancer | Gültig |
| EMEA/H/C/000959 | Instanyl | Fentanyl citrate | Pain; Cancer | Gültig |
| EMEA/H/C/001164 | PecFent | fentanyl | Pain; Cancer | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-fentanyl-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Effentora übernommen (EMA-Produktnummer EMEA/H/C/000833), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Effentora wird angewendet für die Behandlung von Durchbruchschmerzen bei erwachsenen Krebspatienten, die bereits eine Opioid-Basistherapie gegen ihre chronischen Tumorschmerzen erhalten.
> Bei Durchbruchschmerzen handelt es sich um eine vorübergehende Verschlimmerung der Schmerzen, die trotz anderweitig kontrollierter Dauerschmerzen auftritt.

Quelle: [Effentora — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/effentora-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000833; Fachinformation aktualisiert am 19/01/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-fentanyl-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** Insgesamt wurden 100 Wechselwirkungen erfasst. Als **schwerwiegend (Major)** eingestuft sind u. a.: Alvimopan, Aprepitant, Bupropion, Clarithromycin, Clotrimazol, Dexamethason, Dexfenfluramin, Dolasetron, Fenfluramin, Granisetron und Lorcaserin. Als **mittelschwer (Moderate)** eingestuft sind u. a.: Atropin, Cimetidin, Clidinium, Dicyclomin, Dronabinol, Eluxadolin, Glyceroltriphenylbutyrat, Glycopyrronium und Hyoscyamin.
- **Kontraindikationen laut Wissensgraph (nicht aus Packungsbeilage):** Der TxGNN-Wissensgraph (PrimeKG) verzeichnet Kontraindikationen u. a. für Bluthochdruck, orthostatische Hypotonie, Long-QT-Syndrom, Torsades de pointes, Leberversagen und Lebererkrankungen, Nierenerkrankungen, chronisch obstruktive Lungenerkrankung (COPD), Asthma, Pankreatitis, Gallenblasenerkrankungen, chronisch-entzündliche Darmerkrankungen, benigne Prostatahyperplasie, Angststörungen sowie Substanzmissbrauch/-abhängigkeit.

Angaben zu Warnhinweisen und Kontraindikationen aus der Packungsbeilage liegen nicht vor; bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für beide vorhergesagten Indikationen gibt es ausschließlich eine Modellvorhersage (Evidenzlevel L5) ohne klinische Studien oder Publikationen. Beim nephrogenen SIAD fehlt zudem ein plausibler Wirkzusammenhang.

<!-- review:begin de-lic-20261106-fentanyl-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Beim nephrogenen SIAD fehlt zudem ein plausibler Wirkzusammenhang, und alle deutschen Zulassungen sind aufgehoben.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-fentanyl-2 -->

**Für ein Weiterkommen wird Folgendes benötigt:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank
- Warnhinweise und Kontraindikationen aus der BfArM-Packungsbeilage (derzeit blockierend für die Sicherheitsprüfung)
- Präklinische oder klinische Evidenz, die einen Zusammenhang mit den vorhergesagten Indikationen stützt
- Prüfung der Darreichungswege und Alternativen mit günstigerem Sicherheitsprofil

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Alle drei Zulassungen sind aufgehoben (Status: cancelled)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „und alle deutschen Zulassungen sind aufgehoben“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Effentora als Zitat ergänzt | Belegten Abschnitt ergänzt | [Effentora — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/effentora-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

