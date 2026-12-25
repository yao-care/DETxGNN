---
layout: default
title: Pemetrexed
parent: Nur Modellvorhersage (L5)
nav_order: 351
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "PEMETREXED"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: vorhergesagte neue Indikation Pleural adenomatoid tumor (Evidenzstufe L5). Ursprüngliche Indikation: Carcinoma, Non-Small-Cell Lung"
---

# Pemetrexed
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## Zusammenfassung

Pemetrexed ist ein Antifolat-Zytostatikum, das ursprünglich zur Behandlung des nicht-kleinzelligen Lungenkarzinoms und des Mesothelioms zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es beim **malignen peritonealen Mesotheliom** wirksam sein könnte.
Dafür liegen **7 klinische Studien** (überwiegend Phase 2) und **20 Publikationen** vor, die in den für diesen Bericht zusammengestellten Daten erfasst sind.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Carcinoma, Non-Small-Cell Lung;Mesothelioma; Mesothelioma;Carcinoma, Non-Small-Cell Lung |
| Vorhergesagte neue Indikation | Pleural adenomatoid tumor |
| TxGNN-Vorhersagewert | 0.9999 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 4) |
| Anzahl der Zulassungen | 4 (gültig: 3) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pemetrexed (inoffizielle Übersetzung): „Pemetrexed ist ein Folat-analoger Stoffwechselinhibitor, der folatabhängige Stoffwechselprozesse stört, die für die Zellreplikation essenziell sind. In-vitro-Studien zeigen, dass Pemetrexed die Thymidylat-Synthase (TS), die Dihydrofolat-Reduktase (DHFR) und die Glycinamid-Ribonukleotid-Formyltransferase (GARFT) hemmt; dabei handelt es sich um folatabhängige Enzyme, die an der De-novo-Biosynthese von Thymidin- und Purinnukleotiden beteiligt sind.“ Englischer Originalwortlaut: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), Fassung vom 2026-06-18; abgerufen am 2026-11-19). Bekannt ist: Pemetrexed hemmt mehrere folatabhängige Enzyme (Thymidylatsynthase, DHFR und GARFT) und blockiert dadurch die Purin- und Pyrimidinsynthese in sich schnell teilenden Tumorzellen.

Die Wirksamkeit beim Pleuramesotheliom ist durch eine Phase-3-Studie belegt (Vogelzang 2003, PMID 12860938: Pemetrexed plus Cisplatin vs. Cisplatin allein). Das peritoneale Mesotheliom teilt Histologie und Biologie mit der pleuralen Form, sodass sich der Mechanismus plausibel übertragen lässt. Pemetrexed-Platin wird beim peritonealen Mesotheliom bereits in der Praxis eingesetzt, obwohl es nicht eigens dafür zugelassen ist.

Wichtig: Die Datenlage speziell für das Peritoneum stammt überwiegend aus Phase-2-Studien, retrospektiven Serien und Übersichtsarbeiten. Die Empfehlungen werden weitgehend aus Studien zum Pleuramesotheliom abgeleitet.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmer | Kernaussagen |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Phase 2 | Abgeschlossen | 48 | Pemetrexed plus Gemcitabin als Erstlinientherapie bei pleuralem oder peritonealem Mesotheliom; einarmig, gemischte Lokalisation |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Phase 2 | Rekrutierend | 66 | Randomisiert: Carboplatin, Pemetrexed, Bevacizumab mit oder ohne Atezolizumab; noch keine Ergebnisse |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Phase 2 | Ausgesetzt | 66 | MESOTIP: PIPAC plus systemische Chemotherapie (Cisplatin + Pemetrexed) vs. systemische Chemotherapie allein |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Phase 2 | Rekrutierend | 28 | Einarmig: Sintilimab und Bevacizumab plus Pemetrexed und Cisplatin bei inoperablem Peritonealmesotheliom |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Phase 2 | Rekrutierend | 64 | ICARuS II: intraperitoneale vs. intravenöse Chemotherapie nach Zytoreduktion und HIPEC; Rolle von Pemetrexed nur indirekt |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Phase 1/2 | Aktiv, nicht rekrutierend | 30 | TRC102 mit Cisplatin und Pemetrexed bei fortgeschrittenen soliden Tumoren; nicht spezifisch für das Peritonealmesotheliom |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Phase 1 | Abgeschlossen | 19 | Cisplatin, Pemetrexed und Imatinib bei Mesotheliom; kleine Verträglichkeitsstudie |

---

## Literaturevidenz

| PMID | Jahr | Typ | Fachzeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Retrospektive Studie | Jpn J Clin Oncol | Wirksamkeit und Sicherheit von Pemetrexed plus Cisplatin in der Erstlinie beim fortgeschrittenen Peritonealmesotheliom |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospektive Studie | Expert Rev Anticancer Ther | Erstlinientherapie mit Pemetrexed und Cisplatin beim Peritonealmesotheliom |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Retrospektive Studie | Tumori | Erfahrung eines einzelnen Zentrums mit Pemetrexed-Cisplatin |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Retrospektive Studie | Clin Med Insights Oncol | Vergleich Pemetrexed-Platin vs. Gemcitabin-Platin in der Erstlinie |
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Übersichtsarbeit | JNCCN | Systemische Optionen; Empfehlungen überwiegend aus Pleuramesotheliom-Studien abgeleitet |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Kohortenstudie | Ann Surg Oncol | Multizentrische Analyse von Behandlungsstrategien und Ergebnissen |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Übersichtsarbeit | Cancers | Diagnostik und Therapie; CRS + HIPEC mit medianem Gesamtüberleben von 34–92 Monaten |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Übersichtsarbeit | J Clin Med | Behandlung des malignen Peritonealmesothelioms |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Übersichtsarbeit | Transl Lung Cancer Res | Übersicht zum malignen Peritonealmesotheliom |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | Übersichtsarbeit | J Gastrointest Oncol | Diagnose und Management |

---

## Informationen zum deutschen Markt

Die erfassten Zulassungen sind zentrale EU-Zulassungen (EMA); Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-pemetrexed-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle vier Zulassungen sind zentrale EU-Zulassungen (EMA) und derzeit gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-pemetrexed-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000564 | Alimta | pemetrexed | Mesothelioma; Carcinoma, Non-Small-Cell Lung | Gültig |
| EMEA/H/C/003895 | Pemetrexed Fresenius Kabi | pemetrexed | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Gültig |
| EMEA/H/C/003970 | Pemetrexed Pfizer (previously Pemetrexed Hospira) | pemetrexed disodium; pemetrexed disodium hemipentahydrate | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Gültig |
| EMEA/H/C/003905 | Pemetrexed medac | pemetrexed | Carcinoma, Non-Small-Cell Lung; Mesothelioma | Zurückgezogen |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-pemetrexed-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Alimta übernommen (EMA-Produktnummer EMEA/H/C/000564), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Malignes Pleuramesotheliom
> ALIMTA in Kombination mit Cisplatin ist angezeigt zur Behandlung von chemonaiven Patienten mit inoperablem malignen Pleuramesotheliom.

Quelle: [Alimta — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/alimta-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000564; Fachinformation aktualisiert am 18/08/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pemetrexed-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Konventionelles Zytostatikum (Antifolat) |
| Myelosuppressionsrisiko | Hoch bis mittel; aus den Daten ergeben sich Neutropenie, Thrombozytopenie, Agranulozytose und Anämie als relevante Risiken |
| Emetogenität | Bitte Fachinformation beachten |
| Überwachungsparameter | Großes Blutbild mit Differenzialblutbild, Nieren- und Leberfunktion |
| Handhabungsschutz | Handhabung gemäß den Vorschriften für Zytostatika erforderlich |

---

## Sicherheitsaspekte

**Kontraindikationen aus der Wissensgraph-Analyse** (Arzneimittel-Krankheits-Beziehungen aus dem TxGNN-Wissensgraphen, kein Text der Fachinformation): Nierenerkrankung, eingeschränkte Nierenfunktion, Pyourether, Thrombozytopenie, Neutropenie, Agranulozytose, Anämie und makrozytäre Anämie.

**Arzneimittelwechselwirkungen:** Insgesamt wurden 100 Wechselwirkungen erfasst. Die ausgewerteten Beispiele sind durchweg von mittlerem Schweregrad („Moderate"). Genannt werden unter anderem:
- Säureblocker: Famotidin, Ranitidin, Cimetidin
- Antidiabetikum: Metformin
- Nephrotoxische oder renal eliminierte Substanzen: Amphotericin B (mehrere Formulierungen), Vancomycin, Kanamycin, Neomycin, Polymyxin B
- Antibiotika: Amoxicillin, Levofloxacin
- Salicylate und Aminosalicylate: Acetylsalicylsäure, Mesalazin, Balsalazid, Olsalazin
- Sonstige: Sapropterin

Für Warnhinweise und Gegenanzeigen der Fachinformation liegen keine Daten vor; bitte die Fachinformation beachten.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Pemetrexed-Platin ist beim Pleuramesotheliom durch Phase-3-Evidenz etabliert und wird beim Peritonealmesotheliom bereits eingesetzt. Für das Peritoneum liegen eine abgeschlossene Phase-2-Studie (gemischte Lokalisation), mehrere laufende Phase-2-Studien sowie retrospektive Serien vor; randomisierte Daten mit Ergebnissen fehlen jedoch noch.

**Für das weitere Vorgehen ist erforderlich:**
- Auswertung der laufenden randomisierten Phase-2-Studien (NCT05001880, NCT03875144, NCT06057935)
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da diese Sicherheitsdaten derzeit fehlen und die Sicherheitsprüfung blockieren
- Daten zum Wirkmechanismus aus der Arzneimitteldatenbank
- Klärung des Zulassungsstatus in Deutschland
- Überwachungsplan für Blutbild, Nierenfunktion und Folat-/Vitamin-B12-Supplementierung

<!-- review:begin de-lic-20261106-pemetrexed-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des Zulassungsstatus in Deutschland; alle vier Zulassungen sind derzeit gültig“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pemetrexed-1 -->

**Hinweis zu weiteren Vorhersagen:** Die Vorhersagen für Pleuramesotheliom und dessen Subtypen (epitheloid, sarkomatoid, biphasisch) entsprechen bereits der bestehenden Zulassung und stellen keine echte Neuindikation dar. Für pleurales Adenomatoid-Tumor, lymphohistiozytoides Mesotheliom, gut differenziertes papilläres Mesotheliom und Iminoglyzinurie besteht keine tragfähige Rationale (Empfehlung: Hold). Das Perikardkarzinom ist lediglich durch Einzelfallberichte gestützt.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „alle vier Zulassungen sind derzeit gültig“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-01 | „Alle vier … derzeit gültig“ (falsch: 1 von 4 nicht gültig) → zentrale EU-Zulassungen; Status in der Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Alimta als Zitat ergänzt | Belegten Abschnitt ergänzt | [Alimta — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/alimta-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

