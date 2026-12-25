---
layout: default
title: Pertuzumab
parent: Nur Modellvorhersage (L5)
nav_order: 355
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "PERTUZUMAB"
predicted_indications: ["ectomesenchymoma", "malignant cutaneous granular cell skin tumor", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma"]
description: "Pertuzumab: vorhergesagte neue Indikation Ectomesenchymoma (Evidenzstufe L5). Ursprüngliche Indikation: Breast Neoplasms"
---

# Pertuzumab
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

## Pertuzumab: Ectomesenchymoma
{: .text-alpha }

## Zusammenfassung

Pertuzumab ist ein gegen HER2 gerichteter Antikörper, der ursprünglich zur Behandlung des Mammakarzinoms zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **progesteronrezeptor-positivem Mammakarzinom** wirksam sein könnte.
Dafür liegen derzeit **1 klinische Studie** und **20 Publikationen** vor, darunter mehrere randomisierte Studien.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Breast Neoplasms |
| Vorhergesagte neue Indikation | Ectomesenchymoma |
| TxGNN-Vorhersagewert | 0.9971 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 4 von 4) |
| Anzahl der Zulassungen | 4 (gültig: 4) |
| Empfohlene Entscheidung | Proceed with Guardrails |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pertuzumab (inoffizielle Übersetzung): „Pertuzumab richtet sich gegen die extrazelluläre Dimerisierungsdomäne (Subdomäne II) des humanen epidermalen Wachstumsfaktorrezeptor-2-Proteins (HER2) und blockiert dadurch die ligandenabhängige Heterodimerisierung von HER2 mit anderen Mitgliedern der HER-Familie, einschließlich EGFR, HER3 und HER4. Infolgedessen hemmt Pertuzumab die ligandeninitiierte intrazelluläre Signalübertragung über zwei wichtige Signalwege, die Mitogen-aktivierte Protein (MAP)-Kinase und die Phosphoinositid-3-Kinase (PI3K).“ Englischer Originalwortlaut: "Pertuzumab targets the extracellular dimerization domain (Subdomain II) of the human epidermal growth factor receptor 2 protein (HER2) and, thereby, blocks ligand-dependent heterodimerization of HER2 with other HER family members, including EGFR, HER3, and HER4. As a result, pertuzumab inhibits ligand-initiated intracellular signaling through two major signal pathways, mitogen-activated protein (MAP) kinase, and phosphoinositide 3-kinase (PI3K)." ([DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff), Fassung vom 2026-04-30; abgerufen am 2026-11-19). Pertuzumab bindet jedoch bekanntermaßen an die Dimerisierungsdomäne von HER2 und blockiert die HER2/HER3-Heterodimerisierung. Dadurch werden die Signalwege PI3K/AKT und MAPK gehemmt.

Die vorhergesagte Indikation ist keine neue Krankheitsklasse, sondern eine rezeptordefinierte Untergruppe des bereits behandelten Mammakarzinoms. Bei HR+/HER2+-Erkrankungen ist HER2 der dominierende Treiber, sodass das Arzneimittel auch in der PR-positiven Untergruppe wirksam sein dürfte. Die kombinierte Hemmung von HER2- und Hormonsignalwegen wird durch die Daten der Studien WSG-ADAPT und WSG TP-II gestützt.

Wichtig: Die Studienlage bezieht sich überwiegend auf HER2-positive Kohorten insgesamt. Die PR-positive Untergruppe wird darin nicht gesondert ausgewiesen.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmer | Kernaussagen |
|---------|------|------|------|---------|
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Abgeschlossen | 517 | Randomisierte, doppelblinde Äquivalenzstudie: Pertuzumab-Biosimilar QL1209 vs. Referenz-Pertuzumab, jeweils mit Trastuzumab und Docetaxel, neoadjuvant bei HER2-positivem, ER/PR-negativem Mammakarzinom. Die PR-positive Untergruppe wird nicht gesondert ausgewertet. |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere: 5-Jahres-Analyse (progressionsfreies Überleben, krankheitsfreies Überleben, Sicherheit) der neoadjuvanten Gabe von Pertuzumab plus Trastuzumab |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: Deeskalation mit dualer Blockade ± Paclitaxel über 12 Wochen |
| [38906970](https://pubmed.ncbi.nlm.nih.gov/38906970/) | 2024 | RCT | Br J Cancer | Phase-3-Äquivalenzstudie des Biosimilars QL1209 vs. Referenz-Pertuzumab (HER2+, ER/PR-negativ) |
| [42150145](https://pubmed.ncbi.nlm.nih.gov/42150145/) | 2026 | RCT | J Clin Oncol | WSG TP-II: Trastuzumab + Pertuzumab + Endokrintherapie vs. Chemotherapie bei HR+/HER2+ (Überlebensanalyse) |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Leitlinie | J Clin Oncol | ASCO-Leitlinien-Update zur systemischen Therapie des fortgeschrittenen HER2-positiven Mammakarzinoms |
| [39753653](https://pubmed.ncbi.nlm.nih.gov/39753653/) | 2025 | Metaanalyse | Sci Rep | Netzwerk-Metaanalyse zur optimalen neoadjuvanten Strategie bei HR+/HER2+ |
| [41387082](https://pubmed.ncbi.nlm.nih.gov/41387082/) | 2026 | Kohortenstudie | Breast | Adjuvante Ovarialsuppression und Aromatasehemmer bei prämenopausalen HR+/HER2+-Patientinnen |
| [27057657](https://pubmed.ncbi.nlm.nih.gov/27057657/) | 2016 | Review | Cancer Treat Rev | Überblick zu HR+/HER2+-Mammakarzinom, Wechselwirkung der Signalwege |
| [40983817](https://pubmed.ncbi.nlm.nih.gov/40983817/) | 2025 | Review | Breast Cancer | Fortschritte bei Signalwegen und klinischer Umsetzung bei HR+/HER2+ |
| [37609714](https://pubmed.ncbi.nlm.nih.gov/37609714/) | 2023 | Studienprotokoll | Future Oncol | DECRESCENDO: Chemotherapie-Deeskalation bei HER2+, ER-negativem, nodal-negativem Frühstadium |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002547 | Perjeta | pertuzumab | Breast Neoplasms | Gültig |
| EMEA/H/C/005386 | Phesgo | pertuzumab; trastuzumab | Breast Neoplasms | Gültig |
| EMEA/H/C/006583 | Poherdy | pertuzumab | Breast Neoplasms | Gültig |
| EMEA/H/C/006844 | Pebrilzo | pertuzumab | Breast Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zu den erfassten Zulassungen gehören Perjeta, Poherdy, Phesgo und Pebrilzo (EMEA/H/C/006844, zugelassen am 13.11.2026). Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261112-pertuzumab-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zwei von drei Zulassungen sind gültig.“ Laut den EMA-Daten (Stand 2026-11-30) sind Perjeta, Poherdy, Phesgo und Pebrilzo (EMEA/H/C/006844, Zulassung am 13.11.2026) gültig („Authorised“). Aktualisiert am 2026-12-01: feste Angaben zu Zahl oder Status der Zulassungen entfernt; den aktuellen Stand zeigen die Kurzübersicht und die Tabelle. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261112-pertuzumab-1 -->

---

<!-- review:begin de-lsmpc-20261225-pertuzumab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Pebrilzo übernommen (EMA-Produktnummer EMEA/H/C/006844), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Brustkrebs im Frühstadium (early breast cancer – EBC)
> Pebrilzo ist zur Anwendung in Kombination mit Trastuzumab und Chemotherapie indiziert zur:
> • neoadjuvanten Behandlung von erwachsenen Patienten mit HER2-positivem lokal fortgeschrittenem, entzündlichem oder frühem Brustkrebs mit hohem Rezidivrisiko (siehe Abschnitt 5.1).
> • adjuvanten Behandlung von erwachsenen Patienten mit HER2-positivem frühem Brustkrebs mit hohem Rezidivrisiko (siehe Abschnitt 5.1).

Quelle: [Pebrilzo — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/pebrilzo-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006844; Fachinformation aktualisiert am 26/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pertuzumab-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Klassifikation | Zielgerichtete Therapie (monoklonaler Antikörper gegen HER2), kein konventionelles Zytostatikum |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |
| Emetogenität | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |
| Überwachungsparameter | Bitte Fachinformation beachten; in den Studien (TRYPHAENA, BERENICE) stand die kardiale Sicherheit im Fokus |
| Handhabungsschutz | Bitte Fachinformation beachten |

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:**
  - Idelalisib: Wechselwirkung mit Schweregrad „mäßig“ (Quelle: DDInter)
  - Als pharmakologisches Ziel ist HER2 (ERBB2) verzeichnet; dies stellt keine Wechselwirkung im klinischen Sinn dar.

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Für Pertuzumab liegen eine abgeschlossene Phase-3-Studie sowie mehrere randomisierte Studien (u. a. NeoSphere, WSG-ADAPT, WSG TP-II) vor, die die HER2-gerichtete Therapie in HR+/HER2+-Populationen stützen. Die PR-positive Untergruppe ist jedoch nicht gesondert ausgewertet.

<!-- review:begin de-lic-20261106-pertuzumab-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die PR-positive Untergruppe ist jedoch nicht gesondert ausgewertet, und die deutschen Zulassungen sind sämtlich erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pertuzumab-1 -->

**Für das weitere Vorgehen erforderlich:**
- Auswertung PR-spezifischer Untergruppendaten
- Detaillierte Angaben zum Wirkmechanismus
- Warnhinweise und Gegenanzeigen aus der aktuellen Fachinformation (insbesondere zur Kardiotoxizität)
- Klärung des aktuellen Zulassungs- und Erstattungsstatus in Deutschland
- Überwachungsplan für Herzfunktion und Wechselwirkungen (z. B. mit Idelalisib)

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „und die deutschen Zulassungen sind sämtlich erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Zahl der gültigen Zulassungen → gültig: Perjeta, Poherdy, Phesgo, Pebrilzo | Korrigiert (überarbeitet am 2026-12-01; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Perjeta (pertuzumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=17f85d17-ab71-4f5b-9fe3-0b8c822f69ff) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Pebrilzo als Zitat ergänzt | Belegten Abschnitt ergänzt | [Pebrilzo — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/pebrilzo-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

