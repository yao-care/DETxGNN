---
layout: default
title: Ponatinib
parent: Nur Modellvorhersage (L5)
nav_order: 364
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Ponatinib: vorhergesagte neue Indikation Gingivale Fibromatose (Evidenzstufe L5). Ursprüngliche Indikation: Myeloische und lymphatische Leukämie"
monitor_inn: "PONATINIB"
predicted_indications: ["fibromatosis, gingival", "liposarcoma"]
---

# Ponatinib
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

## Ponatinib: Gingivale Fibromatose
{: .text-alpha }

## Zusammenfassung in einem Satz

Ponatinib ist ein Tyrosinkinase-Inhibitor, der ursprünglich zur Behandlung myeloischer und lymphatischer Leukämien zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **gingivaler Fibromatose** wirksam sein könnte (Score 0,9904).
Dafür liegen **keine klinischen Studien** und **keine Publikationen** vor, die Vorhersage beruht allein auf dem Modell.
Für die zweitplatzierte Vorhersage, **Liposarkom**, existiert immerhin **1 präklinische Publikation**.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Myeloische und lymphatische Leukämie |
| Vorhergesagte neue Indikation | Gingivale Fibromatose |
| TxGNN-Vorhersagewert | 0,9904 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold (zurückstellen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Ponatinib (inoffizielle Übersetzung): „Ponatinib ist ein Kinaseinhibitor. Ponatinib hemmte in vitro die Tyrosinkinaseaktivität von ABL und der T315I-mutierten ABL mit IC 50-Konzentrationen von 0,4 nM bzw. 2,0 nM. Ponatinib hemmte in vitro die Aktivität weiterer Kinasen mit IC 50-Konzentrationen zwischen 0,1 nM und 20 nM, darunter Mitglieder der Kinasefamilien VEGFR, PDGFR, FGFR, EPH-Rezeptoren und SRC sowie KIT, RET, TIE2 und FLT3.“ Englischer Originalwortlaut: "Ponatinib is a kinase inhibitor. Ponatinib inhibited the in vitro tyrosine kinase activity of ABL and T315I mutant ABL with IC 50 concentrations of 0.4 nM and 2.0 nM, respectively. Ponatinib inhibited the in vitro activity of additional kinases with IC 50 concentrations between 0.1 nM and 20 nM, including members of the VEGFR, PDGFR, FGFR, EPH receptors and SRC families of kinases, and KIT, RET, TIE2, and FLT3." ([DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac), Fassung vom 2026-08-14; abgerufen am 2026-11-19). Bekannt ist, dass Ponatinib ein Multi-Kinase-Inhibitor ist (u. a. BCR-ABL, FGFR, PDGFR, VEGFR, SRC). Seine Wirksamkeit bei Leukämien ist belegt, und mechanistisch könnte er theoretisch auch bei Erkrankungen wirken, in denen PDGFR- oder FGFR-Signalwege an fibrotischen oder proliferativen Prozessen beteiligt sind.

Für die gingivale Fibromatose ist diese Verbindung jedoch rein spekulativ und durch keine Evidenz gestützt. Es handelt sich um eine seltene, gutartige Erkrankung. Das Sicherheitsprofil von Ponatinib (arterielle Verschlussereignisse, Gefäßverschlüsse, Hepatotoxizität, Pankreatitis) spräche gegen einen Einsatz bei einer solchen Indikation.

<!-- review:begin de-lic-20261106-ponatinib-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Das Sicherheitsprofil von Ponatinib (arterielle Verschlussereignisse, Gefäßverschlüsse, Hepatotoxizität, Pankreatitis) spräche gegen einen Einsatz bei einer solchen Indikation. Die erloschene Zulassung in Deutschland erschwert zudem den praktischen Zugang.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-ponatinib-1 -->

Die zweite Vorhersage, **Liposarkom** (Score 0,9900), ist mechanistisch plausibler: Die Multi-Kinase-Aktivität (FGFR, PDGFR, SRC, KIT, RET) passt zu einem Tumor, bei dem Kinasen als therapeutische Zielstrukturen gelten. Die Evidenz ist aber indirekt und präklinisch (Evidenzlevel L4).

---

## Evidenz aus klinischen Studien

Für gingivale Fibromatose sind derzeit keine relevanten klinischen Studien registriert.
Auch für die zweitplatzierte Vorhersage Liposarkom wurden keine klinischen Studien gefunden.

---

## Evidenz aus der Literatur

Für gingivale Fibromatose liegt derzeit keine relevante Literatur vor.

Für die zweitplatzierte Vorhersage Liposarkom wurde eine Publikation identifiziert:

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [29132397](https://pubmed.ncbi.nlm.nih.gov/29132397/) | 2017 | Präklinisch (In-vitro-Kinaseprofilierung, RNAi- und Wirkstoff-Screening) | Journal of Hematology & Oncology | Kinaseprofilierung bei Liposarkomen zur Identifizierung therapeutisch angreifbarer Kinasen. Ob Ponatinib dabei konkret als wirksam identifiziert wurde, lässt sich aus den vorliegenden Daten nicht bestätigen. |

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002695 | Iclusig | ponatinib | Leukemia, Myeloid; Leukemia, Lymphoid | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-ponatinib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Iclusig übernommen (EMA-Produktnummer EMEA/H/C/002695), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Iclusig wird als Monotherapie angewendet bei erwachsenen Patienten mit
> • chronischer myeloischer Leukämie (CML) in der chronischen Phase, akzelerierten Phase oder Blastenkrise, die behandlungsresistent gegenüber Dasatinib bzw. Nilotinib sind, die Dasatinib oder Nilotinib nicht vertragen und bei denen eine anschließende Behandlung mit Imatinib klinisch nicht geeignet ist, oder bei denen eine T315I-Mutation vorliegt.

Quelle: [Iclusig — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/iclusig-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002695; Fachinformation aktualisiert am 31/07/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-ponatinib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Klassifikation | Zielgerichtete Therapie (Multi-Tyrosinkinase-Inhibitor) |
| Myelosuppressionsrisiko | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenität | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Monitoring | Bitte die Fachinformation beachten; üblich sind Blutbild sowie Leber- und Nierenfunktion |
| Schutzmaßnahmen beim Umgang | Bitte die Fachinformation und die Vorgaben zum Umgang mit Zytostatika beachten |

---

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen** (100 Einträge insgesamt, Auswahl der Schweregrade):

- **Schwerwiegend (Major):** Acetylsalicylsäure, Clarithromycin
- **Mäßig (Moderate):** Loperamid, Aprepitant, Dexamethason, Naldemedin, Naltrexon, Metronidazol, Miconazol
- **Gering (Minor):** u. a. Famotidin, Ranitidin, Cimetidin, Nizatidin sowie Protonenpumpenhemmer (Omeprazol, Lansoprazol, Pantoprazol, Rabeprazol, Dexlansoprazol), Magnesiumoxid, Naloxegol

Die Angaben zu Warnhinweisen und Gegenanzeigen aus der Fachinformation fehlen in den zusammengestellten Daten. Bitte die Fachinformation zu Sicherheitsinformationen heranziehen. Aus den allgemein bekannten Risiken von Ponatinib (arterielle Verschlussereignisse, Hepatotoxizität, Pankreatitis) ergibt sich bei einer gutartigen Erkrankung eine ungünstige Nutzen-Risiko-Abwägung.

---

## Fazit und nächste Schritte

**Entscheidung: Hold (zurückstellen)**

**Begründung:**
Die Vorhersage für gingivale Fibromatose stützt sich ausschließlich auf einen hohen Modellwert (Evidenzlevel L5), ohne klinische Studien oder Literatur. Bei einer gutartigen Erkrankung wiegt das Risikoprofil von Ponatinib schwer. Das Liposarkom wäre als eigene Forschungsfrage (L4) interessanter, ist aber ebenfalls nur präklinisch und indirekt belegt.

<!-- review:begin de-lic-20261106-ponatinib-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Bei einer gutartigen Erkrankung wiegt das Risikoprofil von Ponatinib schwer, und die Zulassung in Deutschland ist erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-ponatinib-2 -->

**Für ein Weiterverfolgen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) zur Sicherheitsbewertung
- Detaillierte Wirkmechanismusdaten (z. B. aus DrugBank)
- Prüfung der Originalpublikation PMID 29132397, ob Ponatinib im Liposarkom-Screening aktiv war
- Gezielte Literatur- und Studienrecherche zu PDGFR-/FGFR-Signalwegen bei gingivaler Fibromatose
- Klärung der Zugänglichkeit des Arzneimittels in Deutschland

<!-- review:begin de-lic-20261106-ponatinib-3 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der Zugänglichkeit des Arzneimittels in Deutschland angesichts der erloschenen Zulassung“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-ponatinib-3 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die erloschene Zulassung in Deutschland erschwert zudem den praktischen Zugang“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „und die Zulassung in Deutschland ist erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „angesichts der erloschenen Zulassung“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Iclusig (ponatinib hydrochloride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=16d804b6-4957-43ee-b18c-3b36ec37c5ac) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Iclusig als Zitat ergänzt | Belegten Abschnitt ergänzt | [Iclusig — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/iclusig-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

