---
layout: default
title: Sacituzumab Govitecan
parent: Nur Modellvorhersage (L5)
nav_order: 417
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Sacituzumab Govitecan: vorhergesagte neue Indikation Medikamenteninduzierte Osteoporose (Evidenzstufe L5). Ursprüngliche Indikation: Brustneubildungen"
monitor_inn: "SACITUZUMAB GOVITECAN"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "diabetic cataract"]
---

# Sacituzumab Govitecan
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **4** 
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

## Sacituzumab Govitecan: Von Brustkrebs zu Medikamenteninduzierte Osteoporose
{: .text-alpha }

## Zusammenfassung

Sacituzumab Govitecan ist ein Antikörper-Wirkstoff-Konjugat, das ursprünglich zur Behandlung von Brustneubildungen, einschließlich des triple-negativen Mammakarzinoms, eingesetzt wird. Das TxGNN-Modell sagt voraus, dass es bei **medikamenteninduzierter Osteoporose** wirksam sein könnte. Diese Vorhersage wird jedoch durch **keine klinische Studie** und **keine Publikation** gestützt; sie beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Brustneubildungen; triple-negatives Mammakarzinom |
| Vorhergesagte neue Indikation | Medikamenteninduzierte Osteoporose |
| TxGNN-Vorhersagewert | 0,9978 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Sacituzumab Govitecan (inoffizielle Übersetzung): „Sacituzumab govitecan-hziy ist ein gegen Trop-2 gerichtetes Antikörper-Wirkstoff-Konjugat. Sacituzumab ist ein humanisierter Antikörper, der Trop-2 erkennt. Das kleine Molekül SN-38 ist ein Topoisomerase-I-Inhibitor, der über einen Linker kovalent an den Antikörper gebunden ist.“ Englischer Originalwortlaut: "Sacituzumab govitecan-hziy is a Trop-2-directed antibody-drug conjugate. Sacituzumab is a humanized antibody that recognizes Trop-2. The small molecule, SN-38, is a topoisomerase I inhibitor, which is covalently attached to the antibody by a linker." ([DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d), Fassung vom 2026-06-24; abgerufen am 2026-11-19). Bekannt ist, dass Sacituzumab Govitecan ein gegen Trop-2 gerichtetes Antikörper-Wirkstoff-Konjugat ist, dessen Nutzlast SN-38 ein Topoisomerase-I-Inhibitor ist. Es wirkt gegen proliferierende Epithelzellen von Tumoren.

Ein mechanistischer Zusammenhang zwischen dieser Wirkung und der Behandlung der medikamenteninduzierten Osteoporose ist anhand der vorliegenden Daten nicht erkennbar. Zytotoxische Nutzlasten gelten eher als knochenschädigend denn als knochenschützend, und eine knochenprotektive Wirkung ist nicht bekannt. Der hohe TxGNN-Wert (0,9978) stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz.

Weitere vorhergesagte Indikationen (jeweils ebenfalls nur Modellvorhersage, Evidenzgrad L5, Empfehlung Hold):

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|---|---|---|---|
| 2 | Schwere nichtproliferative diabetische Retinopathie | 0,9969 | Kein direkter mechanistischer Zusammenhang; ein myelosuppressives Zytostatikum wäre bei einer nicht-onkologischen Augenerkrankung ein ungünstiges Nutzen-Risiko-Verhältnis. |
| 3 | Diabetische Retinopathie | 0,9960 | Stark mit Rang 2 korreliert, daher kein unabhängiges Signal; etablierte Therapien (Anti-VEGF, Laser, Kortikosteroide) sind deutlich besser belegt. |
| 4 | Diabetische Katarakt | 0,9912 | Entsteht vor allem durch Polyolweg-Aktivität und oxidativen Stress in der Linse, ohne Bezug zu Trop-2 oder Topoisomerase I; Standard ist die Operation. |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005182 | Trodelvy | sacituzumab govitecan | Breast Neoplasms; Triple Negative Breast Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-sacituzumab_govitecan-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Der Status dieser Zulassung lautet „gültig“; es besteht derzeit 1 gültige Zulassung von 1.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-sacituzumab_govitecan-1 -->

---

<!-- review:begin de-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Trodelvy übernommen (EMA-Produktnummer EMEA/H/C/005182), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Triple-negatives Mammakarzinom
> Trodelvy ist indiziert:
> • in Kombination mit Pembrolizumab zur Behandlung von erwachsenen Patienten mit nicht resezierbarem, lokal fortgeschrittenem oder metastasiertem triple-negativem Mammakarzinom (metastatic Triple-Negative Breast Cancer, TNBC), die zuvor keine systemische Therapie zur Behandlung der metastasierten Erkrankung erhalten haben und deren Tumoren PD-L1 mit einem Combined Positive Score (CPS) ≥ 10 exprimieren (siehe Abschnitte 4.2 und 5.1).
> • als Monotherapie zur Behandlung von erwachsenen Patienten mit nicht resezierbarem, lokal fortgeschrittenem oder metastasiertem triple-negativem Mammakarzinom (TNBC), die zuvor keine systemische Therapie zur Behandlung der metastasierten Erkrankung erhalten haben und für eine PD-1- oder PD-L1-Inhibitor-Therapie nicht geeignet sind (siehe Abschnitt 5.1).

Quelle: [Trodelvy — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/trodelvy-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005182; Fachinformation aktualisiert am 15/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-sacituzumab_govitecan-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Antikörper-Wirkstoff-Konjugat mit zytotoxischer Nutzlast (Topoisomerase-I-Inhibitor SN-38) |
| Myelosuppressionsrisiko | Hoch (Neutropenie wird für diese Wirkstoffklasse erwartet) |
| Emetogenität | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Differenzialblutbild, Leber- und Nierenfunktion |
| Handhabungsschutz | Vorschriften für den Umgang mit zytotoxischen Arzneimitteln beachten |

---

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Für diesen Bericht wurden 40 Wechselwirkungen erfasst. Die ausgewerteten Beispiele umfassen:

- **Schwerwiegend (Major):** Deferipron, Fostamatinib, Adalimumab, Apalutamid, Certolizumab pegol, Cladribin, Dacomitinib, Irinotecan, Leflunomid, Natalizumab, Nilotinib, Ozanimod
- **Moderat (Moderate):** Alefacept, Alemtuzumab, Anakinra, Canakinumab, Dimethylfumarat, Lorlatinib, Ocrelizumab, Omacetaxin-Mepesuccinat

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersagen beruhen ausschließlich auf dem Modell (Evidenzgrad L5), ohne Studien oder Literatur und ohne plausiblen Mechanismus. Zudem ist das Sicherheitsprofil eines myelosuppressiven Zytostatikums für nicht-onkologische Indikationen ungünstig. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-sacituzumab_govitecan-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel mit 1 gültigen Zulassung von 1 im Verkehr.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-sacituzumab_govitecan-2 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Fachinformation (Warnhinweise, Gegenanzeigen) von BfArM beschaffen und auswerten (blockierende Datenlücke)
- Daten zum Wirkmechanismus ergänzen (z. B. über DrugBank)
- Präklinische Belege für einen Zusammenhang mit Knochenstoffwechsel oder den anderen vorhergesagten Indikationen prüfen
- Klärung des Zulassungsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Trodelvy (sacituzumab govitecan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=57a597d2-03f0-472e-b148-016d7169169d) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Trodelvy als Zitat ergänzt | Belegten Abschnitt ergänzt | [Trodelvy — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/trodelvy-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

