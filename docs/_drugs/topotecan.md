---
layout: default
title: Topotecan
parent: Nur Modellvorhersage (L5)
nav_order: 474
evidence_level: L5
indication_count: 2
last_modified_at: 2026-12-25
description: "Topotecan: vorhergesagte neue Indikation Weibliches Mammakarzinom (Evidenzstufe L5). Ursprüngliche Indikation: Ovarialkarzinom, Zervixkarzinom, kleinzelliges Lungenkarzinom"
monitor_inn: "TOPOTECAN"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
---

# Topotecan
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

## Topotecan: Mammakarzinom der Frau
{: .text-alpha }

## Zusammenfassung

Topotecan ist ein Zytostatikum, das ursprünglich zur Behandlung von Eierstockkrebs, Gebärmutterhalskrebs und kleinzelligem Lungenkrebs zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **weiblichem Mammakarzinom** wirksam sein könnte.
Die Evidenz ist begrenzt: **3 klinische Studien** (alle ohne Wirksamkeitsdaten, Phase 1 bis 2) und **20 Publikationen**, darunter eine Phase-2-Studie, die keine erhöhte Wirksamkeit zeigte.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Ovarialkarzinom, Zervixkarzinom, kleinzelliges Lungenkarzinom |
| Vorhergesagte neue Indikation | Weibliches Mammakarzinom |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Topotecan (inoffizielle Übersetzung): „Die Topoisomerase I baut die Torsionsspannung in der DNA ab, indem sie reversible Einzelstrangbrüche induziert. Topotecan bindet an den Topoisomerase-I-DNA-Komplex und verhindert die Religation dieser Einzelstrangbrüche. Es wird angenommen, dass die Zytotoxizität von Topotecan auf DNA-Doppelstrangschäden zurückzuführen ist, die während der DNA-Synthese entstehen, wenn Replikationsenzyme mit dem aus Topotecan, Topoisomerase I und DNA gebildeten ternären Komplex interagieren.“ Englischer Originalwortlaut: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), Fassung vom 2023-09-18; abgerufen am 2026-11-19). Nach bekanntem Wissen ist Topotecan ein Topoisomerase-I-Inhibitor, der in sich schnell teilenden Zellen DNA-Schäden verursacht. Seine Wirksamkeit bei Eierstock-, Gebärmutterhals- und kleinzelligem Lungenkrebs ist belegt, und mechanistisch könnte es auch bei Brustkrebs anwendbar sein.

Präklinische Daten (PMID 37987734) deuten darauf hin, dass die Hemmung von TOP1 in MYC-getriebenen Tumoren eine synthetische Letalität auslösen kann. Das ist für eine Untergruppe aggressiver Mammakarzinome relevant.

Dagegen steht, dass Topotecan ein Substrat des Efflux-Transporters BCRP/ABCG2 ist (PMID 25236865), der in Brustkrebszellen exprimiert wird und Resistenz vermitteln kann. Die klinische Aktivität scheint begrenzt: Eine Studie mit kontinuierlicher Topotecan-Infusion bei fortgeschrittenem Brustkrebs und nichtkleinzelligem Lungenkarzinom ergab keinen Hinweis auf eine erhöhte Wirksamkeit (PMID 9413954).

---

## Klinische Studienevidenz

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | Abgebrochen | k. A. | Hochdosiertes Topotecan, Ifosfamid/Mesna und Etoposid (TIME) mit autologer Stammzelltransplantation bei metastasiertem Brustkrebs; keine Ergebnisse verfügbar |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | Abgebrochen | 221 | Sicherheitsstudie zu Selinexor mit verschiedenen Standardchemotherapien bei fortgeschrittenen Malignomen; nicht spezifisch für Topotecan bei Brustkrebs |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | Rekrutierend | 426 | Dosiseskalationsstudie zu PHST001 bei fortgeschrittenen Solid-Tumoren; keine Wirksamkeitsdaten |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Klinische Studie (Phase 2) | Br J Cancer | Kontinuierlich infundiertes Topotecan bei fortgeschrittenem Brustkrebs und NSCLC: kein Hinweis auf erhöhte Wirksamkeit |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Pilotstudie | Onkologie | Topotecan als primäre Chemotherapie bei Hirnmetastasen von Brustkrebs |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Übersichtsarbeit | Semin Oncol | Mögliche Rolle von Topotecan beim fortgeschrittenen Brustkrebs |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Review | World J Surg | Management des metastasierten Brustkrebses |
| [9445630](https://pubmed.ncbi.nlm.nih.gov/9445630/) | 1997 | Review | Gynakol Geburtshilfliche Rundsch | Neue Substanzen in der Therapie des Mammakarzinoms |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Review | Aging | Metronomische Chemotherapie bei dreifach-negativem Brustkrebs |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Review | AAPS J | Rolle von BCRP/ABCG2 beim Arzneimitteltransport; Topotecan als Substrat |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Präklinisch/mechanistisch | Cancer Res | TOP1-Hemmung in MYC-getriebenen Tumoren führt zu synthetischer Letalität |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Präklinisch (Xenograft) | Anticancer Res | Wirksamkeit von Doxorubicin, Cisplatin, Irinotecan und Topotecan bei Xenotransplantaten von Kolon-, Lungen- und Brustkarzinomen |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Präklinisch | Biochem Pharmacol | BCRP-Expression in Topotecan-resistenten Brustkrebszellen |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000123 | Hycamtin | topotecan | Ovarian Neoplasms; Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Gültig |
| EMEA/H/C/001192 | Topotecan Hospira | topotecan | Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Gültig |
| EMEA/H/C/002282 | Potactasol | topotecan | Uterine Cervical Neoplasms; Small Cell Lung Carcinoma | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-topotecan-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Hycamtin übernommen (EMA-Produktnummer EMEA/H/C/000123), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Als Monotherapie ist Topotecan angezeigt zur Behandlung von:
> • Patientinnen mit metastasierendem Ovarialkarzinom nach Versagen einer Primär- oder Folgetherapie.
> • Patientinnen und Patienten mit rezidiviertem kleinzelligen Lungenkarzinom (SCLC), die für eine Wiederbehandlung mit dem in der Primärtherapie verwendeten Behandlungsschema nicht geeignet sind (siehe Abschnitt 5.1).

Quelle: [Hycamtin — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/hycamtin-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000123; Fachinformation aktualisiert am 20/01/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-topotecan-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Konventionelles Zytostatikum (Topoisomerase-I-Inhibitor, Camptothecin-Derivat) |
| Myelosuppressionsrisiko | Hoch (laut Wissensgraph: Neutropenie, Thrombozytopenie, Agranulozytose, Anämie als Kontraindikationsbezug) |
| Emetogenität | Niedrig bis mittel |
| Überwachungsparameter | Großes Blutbild mit Differenzialblutbild, Leber- und Nierenfunktion |
| Handhabungsschutz | Handhabung gemäß den Vorschriften für Zytostatika erforderlich |

---

## Sicherheitsaspekte

- **Kontraindikationsbezüge aus dem Wissensgraphen** (keine Packungsbeilagentexte): Thrombozytopenie, Neutropenie, Agranulozytose, Anämie (einschließlich makrozytärer Anämie), interstitielle Lungenerkrankung, Diarrhö, eingeschränkte Nierenfunktion, Lungenfibrose (einschließlich postinflammatorischer Lungenfibrose).
- **Arzneimittelwechselwirkungen** (100 Einträge erfasst, Auswahl):
  - **Schwerwiegend:** Deferipron, Samarium (153Sm) lexidronam
  - **Mäßig:** Eliglustat, Rolapitant, Iobenguan (I-131), Palifermin, Strontiumchlorid Sr-89, Ibritumomab-Tiuxetan
  - **Gering:** Levofloxacin, Koffein

Weitere Sicherheitsinformationen entnehmen Sie bitte der Packungsbeilage.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage ist mechanistisch plausibel, doch die klinische Evidenz ist schwach: Die einzige Phase-2-Studie bei Brustkrebs zeigte keine erhöhte Wirksamkeit, die registrierten Studien sind abgebrochen, unspezifisch oder ohne Ergebnisse. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-topotecan-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem ist das Arzneimittel in Deutschland im Handel, mit 3 gültigen Zulassungen von 3.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-topotecan-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Packungsbeilage (BfArM) zu Warnhinweisen und Kontraindikationen, da diese Sicherheitsdaten fehlen
- Detaillierte Daten zum Wirkmechanismus aus DrugBank
- Gezielte klinische Daten zu Topotecan bei Brustkrebs (z. B. Subgruppen mit MYC-Treiberveränderung, BCRP-Expression)
- Klärung des Zulassungsstatus und der Verfügbarkeit in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Hycamtin als Zitat ergänzt | Belegten Abschnitt ergänzt | [Hycamtin — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/hycamtin-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

