---
layout: default
title: Erdafitinib
parent: Nur Modellvorhersage (L5)
nav_order: 176
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Erdafitinib: vorhergesagte neue Indikation Pulmonale Hypertonie (Evidenzstufe L5). Ursprüngliche Indikation: Urologische Neoplasien"
monitor_inn: "ERDAFITINIB"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
---

# Erdafitinib
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **6** 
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

## Erdafitinib: Von urothelialen Neoplasien zu Pulmonale Hypertonie
{: .text-alpha }

## Zusammenfassung in einem Satz

Erdafitinib ist ein FGFR-Kinase-Inhibitor (Pan-FGFR), der ursprünglich zur Behandlung urologischer Neoplasien (Urothelkarzinom) zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **pulmonaler Hypertonie** wirksam sein könnte.
Dafür liegen jedoch derzeit **keine klinischen Studien** und **keine Publikationen** vor – die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Urologische Neoplasien |
| Vorhergesagte neue Indikation | Pulmonale Hypertonie |
| TxGNN-Vorhersagewert | 0,9938 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Erdafitinib (inoffizielle Übersetzung): „Erdafitinib ist ein Kinase-Inhibitor, der auf Grundlage von In-vitro-Daten an FGFR1, FGFR2, FGFR3 und FGFR4 bindet und deren enzymatische Aktivität hemmt. Erdafitinib hemmte die FGFR-Phosphorylierung und -Signalübertragung und verringerte die Zellviabilität in Zelllinien, die genetische FGFR-Veränderungen aufweisen, einschließlich Punktmutationen, Amplifikationen und Fusionen.“ Englischer Originalwortlaut: "Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions." ([DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee), Fassung vom 2025-10-24; abgerufen am 2026-11-19). Bekannt ist, dass Erdafitinib ein Pan-FGFR-Kinase-Inhibitor ist, dessen Wirksamkeit bei urothelialen Tumoren mit FGFR-Veränderungen belegt ist.

Die FGF/FGFR-Signalwege werden mit dem Umbau der Lungengefäße und der Proliferation glatter Muskelzellen der Pulmonalarterien in Verbindung gebracht. Daraus ergibt sich ein plausibler, aber bislang unbewiesener mechanistischer Ansatz. Zwischen einer Krebserkrankung und einer Gefäßerkrankung besteht ansonsten kaum eine direkte Verwandtschaft; die Verbindung läuft ausschließlich über den gemeinsamen Signalweg.

Zur Vorsicht mahnt, dass Kinase-Inhibitoren Flüssigkeitsretention sowie kardiovaskuläre, okuläre und metabolische Toxizitäten verursachen können. Die FGFR-Hemmung könnte in diesem Anwendungsgebiet zusätzliche Sicherheitsbedenken mit sich bringen.

**Weitere Vorhersagen des Modells (alle Evidenzniveau L5, Entscheidung Hold):**

| Rang | Vorhergesagte Erkrankung | Score | Einschätzung |
|---|---|---|---|
| 2 | Kyphoskoliotische Herzkrankheit | 0,9927 | Kein erkennbarer mechanistischer Zusammenhang; hoher Score vermutlich durch Netzwerknähe zur pulmonalen Hypertonie |
| 3 | Amenorrhö | 0,9926 | Kein plausibler Ansatz; FGFR-Hemmung würde FGFR1-abhängige Störungen der Reproduktionsachse eher verschlechtern |
| 4 | Rheumatoide Arthritis | 0,9925 | Plausibel über Aktivierung synovialer Fibroblasten und Angiogenese, aber unbewiesen |
| 5 | Amyotrophe Lateralsklerose | 0,9906 | Kein etablierter Ansatz; mögliche Beeinträchtigung der trophischen Unterstützung |
| 6 | Brachydaktylie-Syndaktylie-Syndrom | 0,9903 | Angeborene Fehlbildung; postnatale Therapie kaum sinnvoll, embryofetales Toxizitätsrisiko |

---

## Evidenz aus klinischen Studien

Derzeit sind keine einschlägigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Für die Hauptvorhersage (pulmonale Hypertonie) liegt derzeit keine einschlägige Literatur vor.

Für die vierte Vorhersage (rheumatoide Arthritis) wurde lediglich eine indirekte Veröffentlichung gefunden:

| PMID | Jahr | Typ | Zeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [31862477](https://pubmed.ncbi.nlm.nih.gov/31862477/) | 2020 | Übersichtsarbeit | Pharmacological Research | Aktualisierung zu den von der FDA zugelassenen niedermolekularen Proteinkinase-Inhibitoren (u. a. Erdafitinib); keine erdafitinibspezifischen Daten zur rheumatoiden Arthritis |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/006050 | Balversa | Erdafitinib | Urologic Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-erdafitinib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Balversa übernommen (EMA-Produktnummer EMEA/H/C/006050), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Balversa als Monotherapie ist indiziert zur Behandlung erwachsener Patienten mit nicht resezierbarem oder metastasiertem Urothelkarzinom (urothelial carcinoma, UC) und bestimmten genetischen Veränderungen des Fibroblasten-Wachstumsfaktor-Rezeptor-3 (fibroblast growth factor receptor 3, FGFR3), die zuvor mindestens eine Therapielinie mit einem PD-1- oder PD-L1-Inhibitor im nicht resezierbarem oder metastasierten Stadium erhalten haben (siehe Abschnitt 5.1).

Quelle: [Balversa — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/balversa-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006050; Fachinformation aktualisiert am 23/06/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-erdafitinib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (Kinase-Inhibitor, FGFR) |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenitätsklassifikation | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Schutzmaßnahmen beim Umgang | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: Es wurden 100 Wechselwirkungen erfasst (Auszug der zusammengestellten Daten). Als **schwerwiegend (Major)** eingestuft sind u. a.:
  - Colecalciferol, Calcifediol, Calcitriol
  - Dexamethason
  - Clarithromycin
  - Calciumphosphat, Calciumacetat
  - Magnesiumoxid, -sulfat und -chlorid

  Als **moderat** eingestuft sind u. a. Metformin, Loperamid, Saxagliptin, Linagliptin, Empagliflozin, Eliglustat, Naldemedin, Naloxegol, Prucaloprid und Rifaximin.
- **Allgemeine Hinweise zur Substanzklasse**: Kinase-Inhibitoren können Flüssigkeitsretention sowie kardiovaskuläre und okuläre Toxizität verursachen. FGFR-Inhibitoren tragen ein embryofetales Toxizitätsrisiko.

Angaben zu Warnhinweisen und Gegenanzeigen aus der Fachinformation lagen nicht vor; bitte die Fachinformation konsultieren.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage zur pulmonalen Hypertonie beruht ausschließlich auf dem TxGNN-Modell (Evidenzniveau L5) ohne klinische Studien oder Literatur. Die Sicherheitsdaten sind unvollständig.

<!-- review:begin de-lic-20261106-erdafitinib-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Zudem ist die deutsche Zulassung erloschen, und die Sicherheitsdaten sind unvollständig.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-erdafitinib-1 -->

**Für ein Fortschreiten sind folgende Schritte erforderlich:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) für die Sicherheitsprüfung
- Ergänzung der detaillierten Wirkmechanismusdaten (MOA)
- Präklinische Evidenz zur FGFR-Hemmung im Modell der pulmonalen Hypertonie
- Bewertung des Sicherheitsprofils (Flüssigkeitsretention, kardiovaskuläre und okuläre Toxizität) im Kontext der pulmonalen Hypertonie
- Klärung des Zulassungs- und Verfügbarkeitsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem ist die deutsche Zulassung erloschen, und d“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Balversa als Zitat ergänzt | Belegten Abschnitt ergänzt | [Balversa — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/balversa-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

