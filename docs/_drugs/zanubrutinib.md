---
layout: default
title: Zanubrutinib
parent: Nur Modellvorhersage (L5)
nav_order: 505
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Zanubrutinib: vorhergesagte neue Indikation Myeloische Leukämie (Evidenzstufe L5). Ursprüngliche Indikation: Waldenström-Makroglobulinämie"
monitor_inn: "ZANUBRUTINIB"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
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

## Zanubrutinib: Von Morbus Waldenström zu Myeloische Leukämie
{: .text-alpha }

## Zusammenfassung in einem Satz

Zanubrutinib ist ein BTK-Inhibitor der zweiten Generation und wurde ursprünglich zur Behandlung der Waldenström-Makroglobulinämie zugelassen.
Das TxGNN-Modell sagt voraus, dass er bei **myeloischer Leukämie** wirksam sein könnte.
Dafür liegt bislang jedoch nur **1 klinische Studie mit geringer Relevanz** (Phase 1, kein direkter Beleg) sowie **keine direkte Literatur zur myeloischen Leukämie** vor, sodass die Vorhersage derzeit praktisch rein rechnerisch begründet ist.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Waldenström-Makroglobulinämie |
| Vorhergesagte neue Indikation | Myeloische Leukämie |
| TxGNN-Vorhersagewert | 0,9965 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Zanubrutinib (inoffizielle Übersetzung): „Zanubrutinib ist ein niedermolekularer Inhibitor der Bruton-Tyrosinkinase (BTK). Zanubrutinib bildet eine kovalente Bindung mit einem Cysteinrest im aktiven Zentrum der BTK, was zu einer Hemmung der BTK-Aktivität führt. BTK ist ein Signalmolekül der Signalwege des B-Zell-Antigenrezeptors (BCR) und der Zytokinrezeptoren.“ Englischer Originalwortlaut: "Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways." ([DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902), Fassung vom 2026-09-04; abgerufen am 2026-11-19). Bekannt ist: Zanubrutinib ist ein selektiver BTK-Inhibitor der zweiten Generation. Seine Wirksamkeit bei B-Zell-Malignomen wie Morbus Waldenström, CLL/SLL und Mantelzelllymphom ist belegt, und mechanistisch könnte eine Anwendung bei weiteren Leukämieformen denkbar sein.

Die myeloische Leukämie ist jedoch keine Erkrankung der B-Zell-Linie, sodass sich der BTK-abhängige Mechanismus nicht direkt übertragen lässt. BTK wird zwar in myeloischen Zellen exprimiert und wurde bei der AML als Vermittler von Überlebenssignalen untersucht, diese Hinweise sind jedoch präklinisch und indirekt. Der hohe TxGNN-Wert ist wahrscheinlich eher auf die Nähe im Netzwerk zu verwandten Leukämie- und BTK-Inhibitor-Indikationen zurückzuführen als auf myeloische Spezifika. Eine mechanistische Validierung ist ohne Wirkmechanismus-Daten zusätzlich eingeschränkt.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | Abgeschlossen | 86 | Dosiseskalationsstudie mit PRT2527 (CDK9-Inhibitor) als Monotherapie und in Kombination mit Zanubrutinib oder Venetoclax bei rezidivierten/refraktären hämatologischen Malignomen. Zanubrutinib ist nur Kombinationspartner, kein direkter Beleg für myeloische Leukämie. |

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT | J Clin Oncol | SEQUOIA (Phase 3): Zanubrutinib vs. Bendamustin/Rituximab bei unbehandelter CLL/SLL, 5-Jahres-Follow-up |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Review | Leukemia | Einsatz von BTK-Inhibitoren bei Morbus Waldenström |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Review | Pharmaceutics | Tyrosinkinase-Inhibitoren bei chronischen Leukämien (CML, CLL) |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Review | Cancers | BTK-Inhibitoren bei CLL: Selektivität, Hypogammaglobulinämie und Infektionsrisiko |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Review | Clin Lymphoma Myeloma Leuk | Hepatitis-B-Reaktivierung unter BTK-Inhibitoren |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Kohortenstudie (Phase 2, einarmig) | Lancet Haematol | Zanubrutinib bei Patienten mit B-Zell-Malignomen und Unverträglichkeit früherer BTK-Inhibitoren |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Kohortenstudie | Blood Adv | Zanubrutinib bei CLL/SLL mit Unverträglichkeit von Ibrutinib/Acalabrutinib: aktualisierte Ergebnisse |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Kohortenstudie | Blood Adv | Zanubrutinib bei CLL/SLL mit del(17p)/TP53: studienübergreifende Analyse |

Hinweis: Die genannten Publikationen betreffen B-Zell-Malignome (CLL/SLL, Morbus Waldenström), nicht die myeloische Leukämie.

<!-- review:begin de-lic-20261106-zanubrutinib-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die einzige erfasste Zulassung hat den Status „erloschen/zurückgezogen“.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-zanubrutinib-1 -->

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004978 | Brukinsa | zanubrutinib | Waldenstrom Macroglobulinemia | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-zanubrutinib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Brukinsa übernommen (EMA-Produktnummer EMEA/H/C/004978), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Eine BRUKINSA-Monotherapie wird angewendet zur Behandlung erwachsener Patienten mit Morbus Waldenström (MW), die mindestens eine vorherige Therapie erhalten haben, oder zur Erstlinientherapie bei Patienten, die für eine Chemo-Immuntherapie nicht geeignet sind.
> Eine BRUKINSA-Monotherapie wird zur Behandlung erwachsener Patienten mit

Quelle: [Brukinsa — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/brukinsa-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004978; Fachinformation aktualisiert am 09/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-zanubrutinib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (BTK-Inhibitor) |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenitätsklassifikation | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Handhabungsschutz | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: In der Datenabfrage wurden insgesamt 100 Wechselwirkungen erfasst. Als **schwerwiegend (Major)** eingestuft sind u. a.:
  - Aprepitant
  - Acetylsalicylsäure
  - Dexamethason
  - Clarithromycin
  - Cobicistat
  - Deferasirox
  - Deferipron
  - Samarium (153Sm) lexidronam
  - Ibritumomab tiuxetan
  - Tositumomab (I-131)
- Als **mäßig (Moderate)** eingestuft sind u. a. Cimetidin, Miconazol, Clotrimazol, Metreleptin, Fenfluramin und Sibutramin.
- Aus der Literatur: Unter BTK-Inhibitoren wurden Hepatitis-B-Reaktivierungen sowie ein erhöhtes Infektionsrisiko (Hypogammaglobulinämie) beschrieben.

Weitere Sicherheitsinformationen entnehmen Sie bitte der Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die myeloische Leukämie gibt es keine direkte klinische Evidenz: Die einzige Studie ist eine Phase-1-Studie, in der Zanubrutinib nur Kombinationspartner ist, und die Literatur betrifft B-Zell-Erkrankungen. Der hohe Wert stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat; er ist kein biologischer Beleg, und die BTK-abhängige Biologie ist bei myeloischen Zellen nicht etabliert. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-zanubrutinib-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem ist das Arzneimittel in Deutschland im Handel, und 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-zanubrutinib-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da diese Sicherheitsprüfung derzeit blockiert ist
- Ergänzung der Wirkmechanismus-Daten (z. B. über DrugBank)
- Präklinische Daten zur BTK-Abhängigkeit in myeloischen Leukämiezellen (insbesondere AML)
- Klärung des aktuellen Zulassungs- und Marktstatus in Deutschland
- Gezielte Recherche nach Studien, die Zanubrutinib direkt bei myeloischer Leukämie untersuchen

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die einzige erfasste Zulassung hat den Status „erloschen/zurückgezogen““ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Brukinsa als Zitat ergänzt | Belegten Abschnitt ergänzt | [Brukinsa — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/brukinsa-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

