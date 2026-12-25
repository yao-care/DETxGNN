---
layout: default
title: Trastuzumab
parent: Nur Modellvorhersage (L5)
nav_order: 478
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "TRASTUZUMAB"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: vorhergesagte neue Indikation Malignant cutaneous granular cell skin tumor (Evidenzstufe L5). Ursprüngliche Indikation: Stomach Neoplasms"
---

# Trastuzumab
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## Zusammenfassung

Trastuzumab ist ein gegen HER2 gerichteter monoklonaler Antikörper, der ursprünglich zur Behandlung von Brust- und Magenkrebs zugelassen wurde.
Das TxGNN-Modell sagt eine Wirksamkeit bei **progesteronrezeptor-positivem Brustkrebs** voraus. Dabei handelt es sich jedoch eher um eine bereits etablierte Untergruppe (HER2-positiv/hormonrezeptor-positiv) als um eine echte Neuindikation. Gestützt wird die Vorhersage durch **13 klinische Studien** und **20 Publikationen**, darunter eine abgeschlossene Phase-3-Studie mit 3.270 Teilnehmenden.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Stomach Neoplasms;Breast Neoplasms; Breast Neoplasms;Stomach Neoplasms; Breast Neoplasms |
| Vorhergesagte neue Indikation | Malignant cutaneous granular cell skin tumor |
| TxGNN-Vorhersagewert | 0.9948 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 11 von 11) |
| Anzahl der Zulassungen | 11 (gültig: 11) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortführung mit Schutzvorkehrungen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Trastuzumab (inoffizielle Übersetzung): „Das HER2- (oder c-erbB2-) Protoonkogen kodiert ein Transmembran-Rezeptorprotein von 185 kDa, das strukturell mit dem epidermalen Wachstumsfaktorrezeptor verwandt ist. Für Trastuzumab-Produkte wurde sowohl in In-vitro-Assays als auch an Tieren gezeigt, dass sie die Proliferation menschlicher Tumorzellen, die HER2 überexprimieren, hemmen.“ Englischer Originalwortlaut: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), Fassung vom 2026-06-26; abgerufen am 2026-11-19). Bekannt ist: Trastuzumab richtet sich gegen den HER2-Rezeptor und ist bei HER2-positivem Brustkrebs etabliert. Mechanistisch kann es daher überall dort wirken, wo HER2 amplifiziert oder überexprimiert ist.

Der Progesteronrezeptor-Status ist dabei kein Auswahlkriterium. Entscheidend ist die bestätigte HER2-Amplifikation oder -Überexpression. Bei Tumoren, die sowohl hormonrezeptor- als auch HER2-positiv sind, wird Trastuzumab in der Regel mit Chemotherapie und endokriner Therapie kombiniert. Die duale Blockade von HER2 und Hormonrezeptor-Signalweg wird durch die Wechselwirkung (Crosstalk) beider Rezeptoren begründet.

Die vorhergesagte Indikation liegt somit im Rahmen des bekannten Wirkprinzips. Der Nutzen ist auf die HER2-positive Untergruppe beschränkt.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmende | Kernaussagen |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Abgeschlossen | 3270 | Adjuvante Chemotherapie mit oder ohne Trastuzumab bei Brustkrebs im Frühstadium; direkte, hochwertige Evidenz |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Abgeschlossen | 92 | Neoadjuvante Chemotherapie mit und ohne Trastuzumab |
| [NCT00053339](https://clinicaltrials.gov/study/NCT00053339) | Phase 3 | Zurückgezogen | 0 | Trastuzumab mit oder ohne Tamoxifen bei PR-/HER2-positivem Brustkrebs; keine Wirksamkeitsdaten, da keine Teilnehmenden eingeschlossen wurden |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Abgeschlossen | 50 | Neoadjuvante Chemotherapie, gefolgt von einem trastuzumabhaltigen Regime bei HER2-positivem Brustkrebs |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Abgeschlossen | 33 | Letrozol plus Trastuzumab bei ErbB2-positivem, hormonrezeptor-positivem metastasiertem Brustkrebs |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Abgeschlossen | 36 | Cabozantinib allein oder mit Trastuzumab bei Hirnmetastasen |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Unbekannt | 34 | Palbociclib, Trastuzumab, Pyrotinib und Fulvestrant bei Hirnmetastasen (ER/PR-positiv, HER2-positiv) |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Rekrutierend | 30 | Präoperatives Neratinib und endokrine Therapie mit Trastuzumab bei ER-positivem, HER2-positivem Krebs |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Abgeschlossen | 37 | Everolimus, Letrozol und Trastuzumab bei hormonrezeptor- und HER2-positivem Brustkrebs |
| [NCT02774681](https://clinicaltrials.gov/study/NCT02774681) | Phase 2 | Abgebrochen | 12 | Palbociclib bei HER2-positivem Brustkrebs mit Hirnmetastasen; zu klein und auf Palbociclib fokussiert |

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Fachzeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere: 5-Jahres-Analyse der neoadjuvanten Gabe von Pertuzumab plus Trastuzumab bei HER2-positivem Brustkrebs |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: Abemaciclib plus Trastuzumab (± Fulvestrant) gegenüber Trastuzumab plus Chemotherapie bei HR-positivem, HER2-positivem fortgeschrittenem Brustkrebs |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT: Deeskalation mit dualer Blockade (Trastuzumab/Pertuzumab ± Paclitaxel) bei HER2+/HR- |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-Analyse | Lancet | Effekte von Chemo- und Hormontherapie bei frühem Brustkrebs auf Rezidiv und 15-Jahres-Überleben |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-Analyse | N Engl J Med | 20-Jahres-Rezidivrisiko nach Ende der endokrinen Therapie nach 5 Jahren |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Kohortenstudie | Theranostics | Molekulare Profile und Trastuzumab-Ansprechen bei ER+/PR+/HER2+ (triple-positivem) Brustkrebs |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | HER2- und hormonrezeptor-positiver Brustkrebs: Blockade der richtigen Zielstruktur |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Leitlinie | J Clin Oncol | ASCO-Leitlinienupdate zur systemischen Therapie des fortgeschrittenen HER2-positiven Brustkrebses |
| [26253814](https://pubmed.ncbi.nlm.nih.gov/26253814/) | 2015 | Review | Breast | Klinische Bedeutung der intrinsischen molekularen Subtypen des Brustkrebses |
| [39631485](https://pubmed.ncbi.nlm.nih.gov/39631485/) | 2024 | Review | Pharmacol Res | Zielgerichtete und zytotoxische Hemmstoffe in der Brustkrebstherapie |

---

## Marktinformationen Deutschland

Die Angaben zu Darreichungsformen fehlen in den Daten.

<!-- review:begin de-lic-20261112-trastuzumab-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Es besteht derzeit eine gültige Zulassung.“ Entfernt: Laut den EMA-Daten (Stand 2026-11-09) waren alle erfassten Zulassungen gültig, nicht nur eine. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261112-trastuzumab-1 -->

<!-- review:begin de-lic-20261201s-trastuzumab-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle 11 erfassten Zulassungen sind gültig. Die Angaben zu Darreichungsformen fehlen in den Daten.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-trastuzumab-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000278 | Herceptin | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/002575 | Herzuma | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/004323 | Ontruzant | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/004361 | Kanjinti | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/004463 | Trazimera | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/004916 | Ogivri | trastuzumab | Stomach Neoplasms; Breast Neoplasms | Gültig |
| EMEA/H/C/005209 | Zercepac | trastuzumab | Breast Neoplasms; Stomach Neoplasms | Gültig |
| EMEA/H/C/005386 | Phesgo | pertuzumab; trastuzumab | Breast Neoplasms | Gültig |
| EMEA/H/C/005769 | Herwenda | trastuzumab | Breast Neoplasms; Stomach Neoplasms | Gültig |
| EMEA/H/C/006219 | Dazublys | trastuzumab | Breast Neoplasms; Stomach Neoplasms | Gültig |
| EMEA/H/C/006252 | Tuznue | trastuzumab | Breast Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-trastuzumab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Dazublys übernommen (EMA-Produktnummer EMEA/H/C/006219), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Brustkrebs
> Metastasierter Brustkrebs
> Dazublys ist zur Behandlung von erwachsenen Patienten mit HER2-positivem metastasiertem Brustkrebs (Metastatic Breast Cancer – MBC) indiziert:
> - als Monotherapie zur Behandlung von Patienten, die mindestens zwei Chemotherapieregime gegen ihre metastasierte Erkrankung erhalten haben. Die vorangegangene Chemotherapie muss mindestens ein Anthrazyklin und ein Taxan enthalten haben, es sei denn, diese Behandlung ist für die Patienten nicht geeignet. Bei Patienten mit positivem Hormonrezeptor-Status muss eine Hormonbehandlung erfolglos gewesen sein, es sei denn, diese Behandlung ist für die Patienten

Quelle: [Dazublys — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dazublys-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006219; Fachinformation aktualisiert am 29/06/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-trastuzumab-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (monoklonaler Anti-HER2-Antikörper), kein klassisches Zytostatikum |
| Myelosuppressionsrisiko | Niedrig als Monotherapie; in Kombination mit Chemotherapie bestimmt der Kombinationspartner das Risiko |
| Emetogenitätsklasse | Niedrig |
| Überwachungsparameter | Herzfunktion (LVEF); die Literatur beschreibt Kardiotoxizität unter Trastuzumab. Zusätzlich Blutbild sowie Leber- und Nierenfunktion bei Kombinationstherapie |
| Handhabungsschutz | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Insgesamt wurden 94 Wechselwirkungen erfasst. Auswahl der als schwerwiegend (Major) eingestuften:
- Deferipron
- Samarium-(153Sm)-Lexidronam
- Adalimumab
- Baricitinib

Beispiele für Wechselwirkungen mittleren Schweregrades (Moderate): Warfarin, Dicoumarol, Paclitaxel, Zidovudin, Azathioprin, Alemtuzumab, Anakinra, Roflumilast, Chloramphenicol.

Zu Warnhinweisen und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Die Evidenz (Stufe L1) für Trastuzumab bei HER2-positivem Brustkrebs einschließlich der hormonrezeptor-positiven Untergruppe ist stark, u. a. durch eine abgeschlossene Phase-3-Studie mit 3.270 Teilnehmenden. Es handelt sich jedoch um eine bereits etablierte Indikation. Der Nutzen hängt allein vom HER2-Status ab, nicht vom PR-Status.

**Weitere Hinweise zu den übrigen Vorhersagen:**
- Triple-negativer bzw. PR-negativer Brustkrebs (Rang 3): ebenfalls L1, wiederum nur bei HER2-Positivität.
- Luminal A/B (Rang 4): Nutzen nur in der HER2-positiven Luminal-B-Untergruppe.
- Normal-like-Subtyp (Rang 2) sowie Rang 5–10 (seltene Tumoren, Urothelkarzinome): nur Modellvorhersage bzw. kaum Evidenz, Entscheidung Hold.

**Zur Umsetzung sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) zur Schließung der Sicherheitslücke. Diese ist als blockierend für das Sicherheitsscreening eingestuft.
- Daten zum Wirkmechanismus (z. B. aus DrugBank) ergänzen.
- Klärung der Marktsituation in Deutschland.
- Verpflichtende HER2-Testung vor Therapiebeginn sowie Überwachungsplan der Herzfunktion.

<!-- review:begin de-lic-20261106-trastuzumab-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der Marktsituation in Deutschland, da alle Zulassungen aufgehoben sind.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-trastuzumab-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „da alle Zulassungen aufgehoben sind“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Entfernt: „Es besteht derzeit eine gültige Zulassung“ (es sind 11 gültige) | Korrigiert (überarbeitet am 2026-12-01; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-01 | „Alle 11 erfassten gültig“ → entfernt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Dazublys als Zitat ergänzt | Belegten Abschnitt ergänzt | [Dazublys — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dazublys-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

