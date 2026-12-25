---
layout: default
title: Pantoprazole
parent: Nur Modellvorhersage (L5)
nav_order: 343
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
monitor_inn: "PANTOPRAZOLE"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: vorhergesagte neue Indikation Duodenal obstruction (Evidenzstufe L5). Ursprüngliche Indikation: Gastroesophageal Reflux"
---

# Pantoprazole
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **1** 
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## Zusammenfassung

Pantoprazol ist ein Protonenpumpenhemmer, der in Deutschland ursprünglich zur Behandlung der gastroösophagealen Refluxkrankheit zugelassen war.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **aktivem peptischem Ulkus** voraus, mit **1 klinischen Studie (Phase 3)** und **19 Publikationen** für diese Indikation. Für die Rangfolge der Vorhersagen insgesamt stützen sich die Daten auf bis zu **15 Studien** und zahlreiche Publikationen (beim Zwölffingerdarmgeschwür).
Wichtig: Diese Indikation liegt sehr nah an den bereits etablierten säurebezogenen Anwendungen und ist daher kein echtes Repurposing im engeren Sinn.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Gastroesophageal Reflux |
| Vorhergesagte neue Indikation | Duodenal obstruction |
| TxGNN-Vorhersagewert | 0.9921 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pantoprazole (inoffizielle Übersetzung): „Pantoprazol ist ein PPI, der den letzten Schritt der Magensäureproduktion unterdrückt, indem er kovalent an das (H +, K + )-ATPase-Enzymsystem an der sekretorischen Oberfläche der Parietalzelle des Magens bindet. Diese Wirkung führt zu einer Hemmung sowohl der basalen als auch der stimulierten Magensäuresekretion, unabhängig vom Stimulus.“ Englischer Originalwortlaut: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), Fassung vom 2026-11-06; abgerufen am 2026-11-19). Aus der Literatur ist jedoch bekannt: Pantoprazol hemmt irreversibel die H⁺/K⁺-ATPase (Protonenpumpe) in den Belegzellen des Magens und senkt so die Säuresekretion. Dies ermöglicht die Abheilung von Geschwüren.

Refluxkrankheit und Magen-/Zwölffingerdarmgeschwür sind beides säurebedingte Erkrankungen. Der gleiche Mechanismus der Säuresuppression gilt daher für beide. Die Vorhersage ist mechanistisch nachvollziehbar, stellt aber eher eine Bestätigung einer bekannten Anwendung dar als eine neuartige Erkenntnis.

Weitere vorhergesagte Indikationen im Überblick:

| Rang | Indikation | Score | Evidenzlevel | Einschätzung |
|---|---|---|---|---|
| 5 | Duodenale Obstruktion | 0,9921 | L5 | Hold (kein plausibler Mechanismus; mechanische Ursache) |

---

## Klinische Studien

Studie für die Hauptvorhersage (aktives peptisches Ulkus):

| Studiennummer | Phase | Status | Teilnehmer | Wichtigste Ergebnisse |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Phase 3 | Abgeschlossen | 323 | Multizentrische, randomisierte, doppelblinde Studie: Ilaprazol vs. Pantoprazol in der 7-Tage-Tripeltherapie zur H.-pylori-Eradikation bei Magen- und/oder Zwölffingerdarmgeschwür |

Ergänzend relevante Studien aus der Vorhersage zum Zwölffingerdarmgeschwür (Auswahl):

| Studiennummer | Phase | Status | Teilnehmer | Wichtigste Ergebnisse |
|---------|------|------|------|---------|
| [NCT00374101](https://clinicaltrials.gov/study/NCT00374101) | Phase 3 | Abgeschlossen | 450 | Hochdosierte vs. Standarddosis-PPI nach endoskopischer Therapie bei blutenden Ulzera |
| [NCT01182597](https://clinicaltrials.gov/study/NCT01182597) | Phase 3 | Unbekannt | 190 | Orale vs. intravenöse PPI-Therapie bei Hochrisiko-Ulkusblutung nach endoskopischer Blutstillung |
| [NCT00261300](https://clinicaltrials.gov/study/NCT00261300) | Phase 3 | Abgeschlossen | 100 | Langzeit-Pantoprazol bei chronischen säurebedingten Beschwerden |
| [NCT00161096](https://clinicaltrials.gov/study/NCT00161096) | Phase 3 | Unbekannt | 276 | Bedarfsweise vs. tägliche Gabe von Pantoprazol 20 mg nach Symptomkontrolle |
| [NCT02467621](https://clinicaltrials.gov/study/NCT02467621) | Phase 4 | Abgeschlossen | 3350 | Stressulkusprophylaxe mit PPI auf der Intensivstation (SUP-ICU) |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Phase 4 | Abgeschlossen | 161 | Famotidin vs. Pantoprazol zur Rezidivprophylaxe aspirinbedingter Ulzera |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | Nicht zutreffend | Abgeschlossen | 101 | Pantoprazol vs. Famotidin zur Rezidivprophylaxe bei Thienopyridin-Anwendern |
| [NCT01167101](https://clinicaltrials.gov/study/NCT01167101) | Nicht zutreffend | Abgeschlossen | 290 | Rebamipid zusätzlich zu PPI bei Ulkusheilung nach endoskopischer Mukosaresektion |

Hinweis: Bei NCT02084420 ist der Titel verkürzt; Vergleichssubstanz und Endpunkt sollten noch geprüft werden.

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Wichtigste Ergebnisse |
|------|-----|------|------|---------|
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systematische Übersicht/Netzwerk-Metaanalyse | Am J Gastroenterol | Vergleich von P-CAB und PPI bei schwerer Ösophagitis (Grad C/D) |
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | RCT | Gut Liver | Tegoprazan bei durch endoskopische Resektion induzierten Ulzera |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Übersichtsarbeit | Clin Drug Investig | Pantoprazol: irreversible Bindung an die Protonenpumpe, lange Wirkdauer, keine bekannten Wechselwirkungen in zahlreichen Studien |
| [21534455](https://pubmed.ncbi.nlm.nih.gov/21534455/) | 2011 | Übersichtsarbeit | Med Arh | PPI beim Management der Refluxkrankheit |
| [11060758](https://pubmed.ncbi.nlm.nih.gov/11060758/) | 2000 | Übersichtsarbeit | Expert Opin Investig Drugs | Neue Therapieansätze bei Magen- und Zwölffingerdarmgeschwüren |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Klinische Studie | Am J Gastroenterol | Pantoprazol vs. Ranitidin beim Zwölffingerdarmgeschwür (Brasilien) |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Klinische Studie | Hepatogastroenterology | Lansoprazol vs. Pantoprazol bei aktivem Duodenalulkus und H.-pylori-Eradikation |
| [7569755](https://pubmed.ncbi.nlm.nih.gov/7569755/) | 1995 | RCT | Scand J Gastroenterol | Pantoprazol vs. Ranitidin beim akuten Duodenalulkus |
| [7614102](https://pubmed.ncbi.nlm.nih.gov/7614102/) | 1995 | RCT | Eur J Gastroenterol Hepatol | Pantoprazol 40 mg vs. Omeprazol 20 mg beim akuten Duodenalulkus (Abheilungsraten) |
| [8882382](https://pubmed.ncbi.nlm.nih.gov/8882382/) | 1996 | Übersichtsarbeit | Drugs | Pantoprazol 40 mg ist Ranitidin überlegen und Omeprazol 20 mg gleichwertig bei akutem Ulkus und Refluxösophagitis |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/001013 | Pantozol Control | pantoprazole | Gastroesophageal Reflux | Gültig |
| EMEA/H/C/001097 | Controloc Control | pantoprazole | Gastroesophageal Reflux | Gültig |
| EMEA/H/C/001098 | Somac Control | pantoprazole | Gastroesophageal Reflux | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-pantoprazole-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Controloc Control übernommen (EMA-Produktnummer EMEA/H/C/001097), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> CONTROLOC Control wird zur kurzzeitigen Behandlung von Refluxsymptomen (z. B. Sodbrennen, saures Aufstoßen) bei Erwachsenen angewendet.

Quelle: [Controloc Control — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/controloc-control-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/001097; Fachinformation aktualisiert am 25/05/2023; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pantoprazole-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen** (Kontraindikationskanten des TxGNN-Wissensgraphen, kein Packungsbeilagentext): Osteoporose, postmenopausale Osteoporose, Knochenbruch, perniziöse Anämie. Diese Angaben sind als Hinweis auf zu prüfende Risiken (z. B. Knochengesundheit, Vitamin-B12-Mangel bei Langzeitanwendung) zu verstehen und müssen anhand der Fachinformation verifiziert werden.
- **Arzneimittelwechselwirkungen**: Insgesamt wurden 100 Wechselwirkungen erfasst. Beispiele:
  - **Schwerwiegend (Major):** Acalabrutinib, Atazanavir
  - **Moderat:** u. a. Hydrochlorothiazid, Alpelisib, Amphotericin B, Amikacin, Amphetamin, Fenofibrat, Apalutamid, Armodafinil, Atorvastatin, Bosutinib, Bumetanid
  - **Gering (Minor):** u. a. Acetylsalicylsäure, Axitinib, Bortezomib, Brivaracetam, Cyanocobalamin

Für Warnhinweise und Kontraindikationen laut Label bitte die Packungsbeilage bzw. Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Für das aktive peptische Ulkus und das Duodenalulkus liegen Phase-3-Studien sowie mehrere randomisierte Vergleichsstudien vor (Pantoprazol vs. Ranitidin und vs. Omeprazol), und der Mechanismus ist etabliert. Es handelt sich jedoch um eine säurebedingte Kernindikation und nicht um ein neuartiges Repurposing. Die duodenale Obstruktion sollte zurückgestellt werden (Hold).

**Für das weitere Vorgehen ist Folgendes erforderlich:**
- Packungsbeilagen und Fachinformationen des BfArM beschaffen und auswerten (Warnhinweise und Kontraindikationen fehlen derzeit; dies blockiert die Sicherheitsprüfung)
- Detaillierte Wirkmechanismus-Daten aus DrugBank ergänzen
- Klärung des Zulassungsstatus in Deutschland
- Verifizierung von Vergleichssubstanz und Endpunkten bei NCT02084420
- Prüfung der Kontraindikationssignale (Osteoporose, Knochenbruch, perniziöse Anämie) bei Langzeitanwendung
- Beachtung der Wechselwirkungen mit schwerwiegender Einstufung (Acalabrutinib, Atazanavir)

<!-- review:begin de-lic-20261106-pantoprazole-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des Zulassungsstatus in Deutschland, da alle erfassten Zulassungen aufgehoben sind“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pantoprazole-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „da alle erfassten Zulassungen aufgehoben sind“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Controloc Control als Zitat ergänzt | Belegten Abschnitt ergänzt | [Controloc Control — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/controloc-control-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

