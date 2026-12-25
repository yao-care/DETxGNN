---
layout: default
title: Midazolam
parent: Mittlere Evidenz (L3-L4)
nav_order: 301
evidence_level: L3
indication_count: 1
last_modified_at: 2026-12-25
description: "Midazolam: vorhergesagte neue Indikation Insomnie (Evidenzstufe L3). Ursprüngliche Indikation: Epilepsie"
monitor_inn: "MIDAZOLAM"
predicted_indications: ["insomnia (disease)"]
---

# Midazolam
{: .fs-9 }

Evidenzniveau: **L3** | Vorhergesagte Indikationen: **1** 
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

## Midazolam: Von Epilepsie zu Insomnie
{: .text-alpha }

## Zusammenfassung in einem Satz

Midazolam ist ein kurzwirksames Benzodiazepin, das in Deutschland (als Buccolam) zur Behandlung von Epilepsie zugelassen ist. Das TxGNN-Modell sagt voraus, dass es bei **Insomnie** wirksam sein könnte. Die Datenlage umfasst **2 klinische Studien** (beide nur indirekt relevant) und **10 Publikationen**, von denen einige ältere Studien zu Schlafstörungen direkt mit Midazolam durchgeführt wurden.

<!-- review:begin de-lic-20261124b-midazolam-1 -->

> **Prüfkorrektur (2026-11-24)**: Ursprünglich stand hier: „zur Behandlung von Epilepsie zugelassen war.“ Korrigiert: Laut EMA-Daten (Stand 2026-11-16) ist Buccolam (EMEA/H/C/002267) gültig („Authorised“); die Vergangenheitsform „war … zugelassen“ legte nahe, die Zulassung bestehe nicht mehr. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261124b-midazolam-1 -->

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Epilepsie |
| Vorhergesagte neue Indikation | Insomnie |
| TxGNN-Vorhersagewert | 0,9974 |
| Evidenzstufe | L3 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Midazolam (inoffizielle Übersetzung): „Midazolam ist ein kurz wirksames Benzodiazepin, das das Zentralnervensystem (ZNS) dämpft.“ Englischer Originalwortlaut: "Midazolam is a short-acting benzodiazepine central nervous system (CNS) depressant." ([DailyMed: Midazolam In Sodium Chloride (midazolam) prescribing information, WG Critical Care, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f051776f-94c5-4e34-80ed-f45b9c36881e), Fassung vom 2025-07-31; abgerufen am 2026-11-20). Nach bekanntem Klassenwissen moduliert Midazolam als Benzodiazepin den GABA-A-Rezeptor positiv und verstärkt so die inhibitorische Neurotransmission. Dieser Mechanismus erklärt sowohl die antikonvulsive Wirkung bei Epilepsie als auch sedativ-hypnotische Effekte.

Dieselbe Wirkung teilen zugelassene Benzodiazepin-Schlafmittel wie Flurazepam oder Triazolam. Eine schlaffördernde Wirkung ist daher biologisch plausibel. Orales Midazolam wurde zudem historisch in einigen Märkten als Hypnotikum untersucht und eingesetzt. Der hohe TxGNN-Wert ist eine rechnerische Vorhersage und kein klinischer Beleg.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT02142595](https://clinicaltrials.gov/study/NCT02142595) | Phase 4 | Abgeschlossen | 111 | Vergleich der postoperativen Schlafqualität nach Sedierung mit Dexmedetomidin vs. Midazolam bei transurethraler Prostataresektion; indirekte Evidenz (perioperative Sedierung, keine chronische Insomnie) |
| [NCT00886314](https://clinicaltrials.gov/study/NCT00886314) | Nicht zutreffend | Unbekannt | 80 | Clown-Doktoren vs. sedierende Prämedikation bei Kindern vor Operationen; betrifft präoperative Angst, kaum Bezug zu Insomnie |

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [2121802](https://pubmed.ncbi.nlm.nih.gov/2121802/) | 1990 | RCT | J Clin Psychopharmacol | Randomisierte Doppelblindstudie zu Schlaf, Leistung und Plasmaspiegeln bei chronischer Insomnie unter 14-tägiger Gabe von Flurazepam und Midazolam |
| [2229461](https://pubmed.ncbi.nlm.nih.gov/2229461/) | 1990 | Multizentrische Studie | J Clin Psychopharmacol | Zusammenfassung der multizentrischen Studie bei chronischer Insomnie (Flurazepam vs. Midazolam) |
| [6138072](https://pubmed.ncbi.nlm.nih.gov/6138072/) | 1983 | Klinische Studie (doppelblind) | Br J Clin Pharmacol | Midazolam 15 mg vs. Vesparax bei 30 Patientinnen mit Insomnie infolge neuromuskulärer Erkrankung; beide wirksam, Midazolam besser verträglich und ohne Überhang am Folgetag |
| [6120704](https://pubmed.ncbi.nlm.nih.gov/6120704/) | 1981 | Dosisfindungsstudie | Arzneimittel-Forschung | Orales Midazolam 10–30 mg bei 75 stationären Patienten mit leichter bis mittelschwerer Insomnie |
| [2883820](https://pubmed.ncbi.nlm.nih.gov/2883820/) | 1986 | Review | Acta Psychiatr Scand Suppl | Übersicht zum klinischen Einsatz von Hypnotika und zur Notwendigkeit verschiedener Präparate |
| [17988972](https://pubmed.ncbi.nlm.nih.gov/17988972/) | 2007 | Review | Orv Hetil | Übersicht zu Insomnie und zerebraler Minderperfusion; kein direkter Midazolam-Bezug |
| [36615100](https://pubmed.ncbi.nlm.nih.gov/36615100/) | 2022 | Klinische Pilotstudie | J Clin Med | Lemborexant bei Insomnie und Delir-Prävention nach Endoskopie unter Sedierung; Midazolam nicht im Fokus |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002267 | Buccolam | midazolam | Epilepsy | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-midazolam-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland im Handel; 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-midazolam-1 -->

---

<!-- review:begin de-lsmpc-20261225-midazolam-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Buccolam übernommen (EMA-Produktnummer EMEA/H/C/002267), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung länger anhaltender, akuter Krampfanfälle bei Kindern ab 3 Monaten und Erwachsenen.
> BUCCOLAM darf von Eltern/Betreuungspersonen nur dann verabreicht werden, wenn bei dem Patienten Epilepsie diagnostiziert wurde.

Quelle: [Buccolam — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/buccolam-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002267; Fachinformation aktualisiert am 13/11/2024; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-midazolam-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen (nicht aus dem Beipackzettel):** chronisch obstruktive Lungenerkrankung (COPD), Leberzirrhose, Engwinkelglaukom, chronische Nierenerkrankung bzw. Nierenversagen im Endstadium.
- **Arzneimittelwechselwirkungen:** 100 Wechselwirkungen wurden erfasst; die ersten 20 liegen vor.
  - Mäßig: u. a. Ranitidin, Bupropion, Aprepitant, Morphin, Omeprazol, Cimetidin, Clarithromycin, Dronabinol, Eluxadolin, Teduglutid, Nabilon, Metoclopramid, Miconazol, Clotrimazol, Glycerolphenylbutyrat
  - Gering: Dexamethason, Betamethason, Magnesiumoxid, Aluminiumhydroxid, Calciumcarbonat

Für Warnhinweise und Gegenanzeigen laut Fachinformation siehe bitte den Beipackzettel.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage ist biologisch plausibel, und ältere Studien (1980er–1990 Jahre) zeigen Wirksamkeit von Midazolam bei Schlafstörungen. Es fehlen jedoch aktuelle Phase-3-Studien, die klinischen Studien sind nur indirekt relevant, und die Sicherheitsdaten aus der Fachinformation sind unvollständig. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-midazolam-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel im Handel, 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-midazolam-2 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) von der BfArM-Website, da dies die Sicherheitsprüfung derzeit blockiert
- Ergänzung der Mechanismusdaten (MOA) aus DrugBank
- Prüfung, ob angesichts bereits zugelassener Alternativen (z. B. andere Benzodiazepine oder Z-Substanzen) ein Bedarf und eine regulatorische Perspektive bestehen
- Bewertung der Kontraindikationen (COPD, Leberzirrhose, Glaukom, Niereninsuffizienz) und des Abhängigkeitsrisikos für eine Dauerbehandlung der Insomnie
- Klärung der Darreichungsform und des Anwendungswegs (Datenlage zur Route-Kompatibilität steht aus)

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-20 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Midazolam In Sodium Chloride (midazolam) prescribing information, WG Critical Care, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f051776f-94c5-4e34-80ed-f45b9c36881e) |
| 2026-11-24 | „zur Behandlung von Epilepsie zugelassen war.“ → „zur Behandlung von Epilepsie zugelassen ist.“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Buccolam als Zitat ergänzt | Belegten Abschnitt ergänzt | [Buccolam — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/buccolam-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

