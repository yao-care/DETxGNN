---
layout: default
title: Insulin Degludec
parent: Nur Modellvorhersage (L5)
nav_order: 240
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Insulin Degludec: vorhergesagte neue Indikation autoimmune Oophoritis (Evidenzstufe L5). Ursprüngliche Indikation: Diabetes mellitus"
monitor_inn: "INSULIN DEGLUDEC"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
---

# Insulin Degludec
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **5** 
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

## Insulin degludec: Autoimmune Oophoritis
{: .text-alpha }

## Zusammenfassung in einem Satz

Insulin degludec ist ein ultralang wirksames Basalinsulin-Analogon, das ursprünglich zur Behandlung von Diabetes mellitus (einschließlich Typ 2) zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **Typ-1-Diabetes mellitus** wirksam sein könnte,
wobei derzeit **40 klinische Studien** und **19 Publikationen** diese Richtung stützen, darunter mehrere abgeschlossene Phase-3-Studien.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Diabetes mellitus |
| Vorhergesagte neue Indikation | Typ-1-Diabetes mellitus |
| TxGNN-Vorhersagewert | 0,9923 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Insulin Degludec (inoffizielle Übersetzung): „Die primäre Wirkung von Insulin, einschließlich TRESIBA, ist die Regulation des Glucosestoffwechsels. Insulin und seine Analoga senken den Blutzucker, indem sie die periphere Glucoseaufnahme, insbesondere durch Skelettmuskulatur und Fettgewebe, stimulieren und die hepatische Glucoseproduktion hemmen.“ Englischer Originalwortlaut: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), Fassung vom 2024-02-22; abgerufen am 2026-11-19). Nach bekanntem Wissen ist Insulin degludec ein ultralang wirksames Basalinsulin-Analogon, das an den Insulinrezeptor bindet und den Blutzucker senkt. Seine Wirksamkeit bei Diabetes mellitus ist belegt.

Beim Typ-1-Diabetes besteht ein absoluter Insulinmangel, daher ist ein basaler Insulinersatz mechanistisch unmittelbar sinnvoll. Es handelt sich dabei weniger um ein echtes Repurposing als um eine Erweiterung innerhalb derselben Krankheitsklasse, da die ursprünglichen Indikationen bereits Diabetes mellitus umfassen.

Die Evidenz stammt aus direkten Vergleichsstudien und systematischen Übersichtsarbeiten, die Degludec mit anderen Basalinsulinen (Glargin, Detemir, Icodec, Efsitora) vergleichen.

<!-- review:begin de-lic-20261031-insulin_degludec-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Die Evidenz stammt aus direkten Vergleichsstudien und systematischen Übersichtsarbeiten, die Degludec mit anderen Basalinsulinen (Glargin, Detemir, Icodec, Efsitora) vergleichen. Zu beachten ist, dass in Deutschland nur erloschene Zulassungen vorliegen; vor einer Empfehlung sind daher regulatorische und Verfügbarkeitsprüfungen nötig.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-insulin_degludec-1 -->

---

## Evidenz aus klinischen Studien

Es sind 40 Studien erfasst; nachfolgend die 10 relevantesten (direkter Degludec-Bezug, höhere Phase, größere Fallzahl).

| Studiennummer | Phase | Status | Teilnehmer | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Phase 3 | Abgeschlossen | 501 | SWITCH 1: Degludec vs. Glargin (jeweils mit Insulin aspart) bei Typ-1-Diabetes, Sicherheit und Wirksamkeit im Cross-over |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Phase 3 | Abgeschlossen | 692 | Wöchentliches Basalinsulin Efsitora vs. Degludec bei Typ 1 mit Mehrfachinjektionstherapie |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Phase 3 | Abgeschlossen | 1108 | Schnell wirksames Insulin aspart vs. NovoRapid, jeweils mit Degludec, bei Erwachsenen mit Typ 1 |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Phase 3 | Abgeschlossen | 834 | Schnell wirksames Insulin aspart vs. NovoRapid, jeweils mit Degludec, bei Kindern und Jugendlichen |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Phase 3 | Abgeschlossen | 548 | Degludec/Aspart (IDegAsp) einmal täglich vs. Detemir plus Aspart bei Typ 1 (BOOST T1) |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Phase 3 | Abgeschlossen | 362 | IDegAsp einmal täglich vs. Detemir bei Kindern und Jugendlichen mit Typ 1 |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Phase 3 | Abgeschlossen | 24 | Degludec vs. Glargin, glykämische Kontrolle mittels kontinuierlicher Glukosemessung |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Phase 4 | Abgeschlossen | 343 | Glargin 300 E/ml (Toujeo) vs. Degludec (Tresiba): Zeit im Zielbereich und Variabilität |
| [NCT02392117](https://clinicaltrials.gov/study/NCT02392117) | Nicht zutreffend (nicht-interventionell) | Abgeschlossen | 1262 | Anwendungsbeobachtung zu Sicherheit und Wirksamkeit von Degludec bei Typ 1 und Typ 2 im Praxisalltag |
| [NCT05434559](https://clinicaltrials.gov/study/NCT05434559) | Nicht zutreffend (retrospektiv) | Abgeschlossen | 475 | Glykämische Kontrolle nach Umstellung auf Degludec bei Erwachsenen mit Typ 1 |

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | ONWARDS 6: wöchentliches Icodec vs. tägliches Degludec im Basis-Bolus-Regime bei Typ 1 |
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | EXPECT: Degludec vs. Detemir bei schwangeren Frauen mit Typ 1 (Nichtunterlegenheit) |
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | RCT | Lancet | QWINT-5: wöchentliches Efsitora vs. tägliches Degludec bei Erwachsenen mit Typ 1 |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | RCT (als Kohorte klassifiziert) | Diabetes Obes Metab | Frühe Gabe von Degludec zusätzlich zur intravenösen Insulininfusion bei diabetischer Ketoazidose |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Systematische Übersicht/Metaanalyse | Clin Ther | Wirksamkeit und Verträglichkeit von Degludec vs. anderen langwirksamen Basalinsulinen bei Typ 1 und Typ 2 |
| [40627908](https://pubmed.ncbi.nlm.nih.gov/40627908/) | 2025 | Systematische Übersicht/Metaanalyse | J Diabetes Complications | Degludec vs. Efsitora bei Typ 1 und Typ 2 |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Systematische Übersicht (Cochrane) | Cochrane Database Syst Rev | (Ultra-)langwirksame Insulinanaloga bei Typ-1-Diabetes |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Systematische Übersicht/Netzwerk-Metaanalyse | Value Health | Vergleich von Basalinsulin-Regimen bei Erwachsenen mit Typ 1 |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Übersichtsarbeit | Drugs | Einsatz von Degludec und Degludec/Aspart: flaches, stabiles Wirkprofil, Wirkdauer über 42 Stunden |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Real-World-Studie | Acta Diabetol | Schwangerschaftsausgänge bei Frauen mit Typ 1 unter Degludec |

---

## Marktinformationen Deutschland

Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-insulin_degludec-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle drei Zulassungen sind gültig (3 von 3); das Arzneimittel ist im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-insulin_degludec-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002498 | Tresiba | insulin degludec | Diabetes Mellitus | Gültig |
| EMEA/H/C/002499 | Ryzodeg | insulin aspart; insulin degludec | Diabetes Mellitus | Gültig |
| EMEA/H/C/002647 | Xultophy | insulin degludec; liraglutide | Diabetes Mellitus, Type 2 | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-insulin_degludec-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Tresiba übernommen (EMA-Produktnummer EMEA/H/C/002498), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung des Diabetes mellitus bei Erwachsenen, Jugendlichen und Kindern ab dem Alter von 1 Jahr.

Quelle: [Tresiba — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/tresiba-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002498; Fachinformation aktualisiert am 27/06/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-insulin_degludec-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: Insgesamt wurden 100 Wechselwirkungen erfasst, überwiegend mit mäßiger Einstufung (Beispiele):
  - Sympathomimetika und Beta-Agonisten: Phenylephrin, Pseudoephedrin, Epinephrin, Salbutamol, Formoterol
  - Betablocker: Acebutolol
  - Andere Antidiabetika: Metformin, Pioglitazon, Alogliptin, Albiglutid
  - Hormone und Kortikoide: Hydrocortison, Estradiol, Levonorgestrel, Norethisteron
  - Weitere: Doxycyclin, Hydrochlorothiazid, Alpelisib, Ethanol
  - Gering eingestuft: topisches Hydrocortison, topisches Alclometason

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen)**

**Begründung:**
Mehrere abgeschlossene Phase-3-Studien (u. a. SWITCH 1) und hochrangige RCTs sowie systematische Übersichten stützen den Einsatz von Degludec bei Typ-1-Diabetes, sodass der Evidenzgrad L1 erreicht wird.

<!-- review:begin de-lic-20261031-insulin_degludec-2 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „SWITCH 1) und hochrangige RCTs sowie systematische Übersichten stützen den Einsatz von Degludec bei Typ-1-Diabetes, sodass der Evidenzgrad L1 erreicht wird. Allerdings handelt es sich um eine Erweiterung innerhalb der Diabetes-Klasse, und in Deutschland bestehen nur erloschene Zulassungen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-insulin_degludec-2 -->

**Für das weitere Vorgehen ist erforderlich:**
- Klärung des regulatorischen Status und der Verfügbarkeit in Deutschland
- Auswertung der Fachinformation (Warnhinweise und Gegenanzeigen) vom BfArM, da diese Daten derzeit fehlen
- Detaillierte Wirkmechanismusdaten (z. B. aus DrugBank)
- Prüfung der Wechselwirkungen, v. a. mit Sympathomimetika, Betablockern und anderen Antidiabetika

<!-- review:begin de-lic-20261106-insulin_degludec-3 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des regulatorischen Status und der Verfügbarkeit in Deutschland (erloschene Zulassungen)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-insulin_degludec-3 -->

**Hinweis zu weiteren Vorhersagen:** Die übrigen vier vorhergesagten Indikationen (Opsismodysplasie, Thiamin-responsives Dysfunktionssyndrom, klassisches Stiff-Person-Syndrom, fokales Stiff-Limb-Syndrom) haben trotz hoher TxGNN-Werte (0,9912; 0,9910; 0,9908; 0,9908) weder klinische Studien noch Literatur, keinen plausiblen therapeutischen Mechanismus und Evidenzgrad L5. Empfehlung für diese: **Hold**.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Zu beachten ist, dass in Deutschland nur erloschene Zulassungen vorliegen; vor einer Empfehlung sind daher regulatorische und Verfügbarkeits“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-10-31 | Entfernt: „Allerdings handelt es sich um eine Erweiterung innerhalb der Diabetes-Klasse, und in Deutschland bestehen nur erloschene Zulassungen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „(erloschene Zulassungen)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-01 | „Alle drei gültig (3 von 3); im Handel“ → Verweis auf Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Tresiba als Zitat ergänzt | Belegten Abschnitt ergänzt | [Tresiba — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/tresiba-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

