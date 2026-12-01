---
layout: default
title: Tolfenamic Acid
parent: Nur Modellvorhersage (L5)
nav_order: 472
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Tolfenamic Acid: vorhergesagte neue Indikation Kopfschmerzerkrankung (headache disorder) (Evidenzstufe L5). Ursprüngliche Indikation: Im deutschen Zulassungsdatensatz nicht angegeben (Zulassung ohne …"
monitor_inn: "TOLFENAMIC ACID"
predicted_indications: ["headache disorder", "tendinitis", "rheumatoid arthritis", "trigeminal autonomic cephalalgia", "idiopathic granulomatous myositis", "myositis fibrosa", "fibromyalgia", "exostosis", "inclusion body myositis"]
---

# Tolfenamic Acid
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **9** 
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

## Tolfenaminsäure: Von der Migräne-/Rheuma-Anwendung zur Kopfschmerzerkrankung
{: .text-alpha }

## Zusammenfassung in einem Satz

Tolfenaminsäure ist ein nichtsteroidales Antirheumatikum (NSAR) aus der Gruppe der Fenamate. Das TxGNN-Modell sagt voraus, dass sie bei **Kopfschmerzerkrankungen (headache disorder)** wirksam sein könnte. Dafür liegen **keine registrierten klinischen Studien**, aber **20 Publikationen** vor, darunter mehrere randomisierte, doppelblinde Studien zur akuten und prophylaktischen Migränebehandlung. Die Evidenz stammt überwiegend aus den 1980er- und 1990er-Jahren.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Im deutschen Zulassungsdatensatz nicht angegeben (Zulassung ohne Indikationstext) |
| Vorhergesagte neue Indikation | Kopfschmerzerkrankung (headache disorder) |
| TxGNN-Vorhersagewert | 0,9974 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Keine zentrale EU-Zulassung (EMA) erfasst – nationale Zulassungen (BfArM) sind in den hier ausgewerteten Daten nicht enthalten |
| Anzahl der Zulassungen | 0 (gültig: 0) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Zum Wirkmechanismus liegen in den für diesen Bericht zusammengestellten Daten keine detaillierten Angaben vor. Nach bekanntem Stand ist Tolfenaminsäure ein Fenamat-NSAR, das die Cyclooxygenase hemmt und damit die Prostaglandinsynthese senkt; zudem werden Effekte auf Leukotriene beschrieben. Prostaglandine tragen zu Migränschmerz und neurogener Entzündung bei, sodass der Mechanismus nachvollziehbar ist.

Die Literatur deckt sowohl die Akutbehandlung als auch die Prophylaxe der Migräne ab: randomisierte Doppelblindvergleiche gegen Paracetamol, gegen Propranolol und Placebo (Prophylaxe), gegen Sumatriptan und Ergotamin sowie Kombinationen mit Koffein und Metoclopramid. Zu beachten ist, dass die Evidenz alt ist. Die Literatur wird hier als kontrollierte Evidenz auf Phase-2-Niveau eingestuft, nicht als bestätigte Phase-3-Evidenz.

<!-- review:begin de-lic-20261124b-tolfenamic_acid-1 -->

> **Prüfkorrektur (2026-11-24)**: Ursprünglich stand hier: „die Evidenz alt ist und das Arzneimittel in Deutschland nicht mehr zugelassen ist.“ Korrigiert: Die in den EMA-Daten erfasste Zulassung (Tolfenamic acid VMD, EMEA/V/C/006234, Tierarzneimittel) ist laut EMA-Daten (Stand 2026-11-16) gültig („Authorised“); eine zentrale EU-Zulassung eines Humanarzneimittels ist nicht erfasst, über nationale Zulassungen sagen diese Daten nichts aus. Die Aussage „in Deutschland nicht mehr zugelassen“ lässt sich daraus nicht belegen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261124b-tolfenamic_acid-1 -->

Die weiteren vorhergesagten Indikationen (u. a. rheumatoide Arthritis mit ebenfalls L2-Evidenz, Sehnenentzündung, trigeminoautonome Kopfschmerzen, Fibromyalgie) werden hier nicht vertieft. Die rheumatoide Arthritis entspricht eher einer klassischen NSAR-Anwendung als einem echten Repurposing.

---

## Klinische Studienevidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [3727918](https://pubmed.ncbi.nlm.nih.gov/3727918/) | 1986 | RCT | Acta Neurol Scand | Prophylaxe bei 31 Patienten: Tolfenaminsäure (300 mg/Tag) und Propranolol senkten Anfallszahl und -dauer signifikant gegenüber Placebo |
| [2375249](https://pubmed.ncbi.nlm.nih.gov/2375249/) | 1990 | RCT | Acta Neurol Scand | Doppelblinder Crossover-Vergleich mit Paracetamol bei Migräne ohne Aura (200/400 mg vs. 500/1000 mg) |
| [6394143](https://pubmed.ncbi.nlm.nih.gov/6394143/) | 1984 | RCT | Cephalalgia | Tolfenaminsäure, Metoclopramid, Koffein und Kombinationen bei Migräneanfällen |
| [9563211](https://pubmed.ncbi.nlm.nih.gov/9563211/) | 1998 | Randomisierte Doppelblindstudie | Headache | Schnell freisetzende Tolfenaminsäure vs. Sumatriptan: vergleichbare Wirkung (141 Patienten) |
| [12474702](https://pubmed.ncbi.nlm.nih.gov/12474702/) | 2002 | Randomisierte Doppelblindstudie | Medicina (Kaunas) | Migräneprophylaxe: 300 mg Tolfenaminsäure vs. Pizotifen über 12 Wochen (192 Patienten) |
| [7976233](https://pubmed.ncbi.nlm.nih.gov/7976233/) | 1994 | Randomisierte Doppelblind-Crossover-Studie | Acta Neurol Scand | Prophylaxe: Tolfenaminsäure vs. Propranolol bei 76 Patienten |
| [89390](https://pubmed.ncbi.nlm.nih.gov/89390/) | 1979 | Doppelblind-Crossover-Studie | Lancet | Ebenso wirksam wie Ergotamin, mit weniger Übelkeit |
| [7051739](https://pubmed.ncbi.nlm.nih.gov/7051739/) | 1982 | Doppelblind-Crossover-Studie | Acta Neurol Scand | Prophylaxe gegenüber Placebo: signifikant besser bei Anfallszahl, Dauer und Schweregrad |
| [7816790](https://pubmed.ncbi.nlm.nih.gov/7816790/) | 1994 | Review | Pharmacol Toxicol | Übersicht zur akuten und prophylaktischen Migränebehandlung mit Tolfenaminsäure |
| [10234467](https://pubmed.ncbi.nlm.nih.gov/10234467/) | 1999 | Retrospektive Studie | Cephalalgia | Weniger Migränerezidive bei Kombination mit Sumatriptan (50 Patienten) |

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

In den ausgewerteten EMA-Daten ist für diesen Wirkstoff keine zentrale EU-Zulassung eines Humanarzneimittels erfasst; nationale Zulassungen (BfArM) sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: In den Daten ist eine pharmakologische Zielstruktur-Wechselwirkung vermerkt (AKR1C3, Mensch). Es handelt sich um einen Zielstruktur-Befund, nicht um eine klinisch eingestufte Wechselwirkung mit einem anderen Arzneimittel.

Für weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Mehrere randomisierte, kontrollierte Studien belegen die Wirksamkeit bei akuter und prophylaktischer Migränebehandlung, und der Mechanismus (Prostaglandinhemmung) ist plausibel. Die Evidenz ist jedoch alt, es gibt keine registrierten Studien, und in den EMA-Daten ist keine zentrale Zulassung als Humanarzneimittel erfasst.

<!-- review:begin de-lic-20261201s-tolfenamic_acid-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die Evidenz ist jedoch alt, es gibt keine registrierten Studien, und die deutsche Zulassung ist erloschen.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-tolfenamic_acid-1 -->

**Für das weitere Vorgehen wird Folgendes benötigt:**
- Fachinformation mit Warnhinweisen und Gegenanzeigen (derzeit fehlend und für die Sicherheitsprüfung blockierend)
- Detaillierte Wirkmechanismus-Daten (MOA)
- Vergleich mit aktuellen Migränestandards (Triptane, CGRP-Antagonisten) und Prüfung des Mehrwerts
- Klärung von Zulassungs- und Vermarktungsweg
- Validierung der Studienqualität, da die Literaturbewertung noch aussteht

<!-- review:begin de-lic-20261124b-tolfenamic_acid-2 -->

> **Prüfkorrektur (2026-11-24)**: Ursprünglich stand hier: „, da das Präparat in Deutschland nicht mehr zugelassen ist“ Entfernt (nur die Begründung, der Schritt bleibt): siehe Korrektur oben – die erfasste EMA-Zulassung (Tierarzneimittel) ist gültig; eine Aussage „nicht mehr zugelassen“ ist durch die Daten nicht belegt. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261124b-tolfenamic_acid-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-24 | „die Evidenz alt ist und das Arzneimittel in Deutschland nicht mehr zugelassen is“ → „die Evidenz alt ist.“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-24 | Entfernt: „, da das Präparat in Deutschland nicht mehr zugelassen ist“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „die deutsche Zulassung ist erloschen“ → keine zentrale Humanarzneimittel-Zulassung in den EMA-Daten | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

