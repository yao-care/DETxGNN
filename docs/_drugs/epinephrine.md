---
layout: default
title: Epinephrine
parent: Nur Modellvorhersage (L5)
nav_order: 173
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Epinephrine: vorhergesagte neue Indikation Obstruktive Lungenerkrankung (Evidenzstufe L5). Ursprüngliche Indikation: Anaphylaxie"
monitor_inn: "EPINEPHRINE"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
---

# Epinephrine
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **3** 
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

## Epinephrin: Von Anaphylaxie zu Obstruktive Lungenerkrankung
{: .text-alpha }

## Zusammenfassung

Epinephrin (Adrenalin) wird ursprünglich zur Notfallbehandlung der Anaphylaxie eingesetzt. Das TxGNN-Modell sagt voraus, dass es bei einer **obstruktiven Lungenerkrankung** (z. B. Asthma, Bronchiolitis) wirksam sein könnte. Diese Richtung wird derzeit durch **16 klinische Studien** und **20 Publikationen** gestützt, darunter mehrere abgeschlossene Phase-3-Studien zu inhalativem Epinephrin bei Asthma.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Anaphylaxie |
| Vorhergesagte neue Indikation | Obstruktive Lungenerkrankung |
| TxGNN-Vorhersagewert | 0,9971 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortführung mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Epinephrine (inoffizielle Übersetzung): „Epinephrin wirkt sowohl auf alpha- als auch auf beta-adrenerge Rezeptoren. Durch seine Wirkung auf alpha-adrenerge Rezeptoren vermindert Epinephrin die während einer Anaphylaxie auftretende Vasodilatation und erhöhte Gefäßpermeabilität, die zu einem Verlust an intravasalem Flüssigkeitsvolumen und zu Hypotonie führen können.“ Englischer Originalwortlaut: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), Fassung vom 2026-09-18; abgerufen am 2026-11-19). Nach bekanntem Wissen ist Epinephrin ein nicht-selektiver adrenerger Agonist. Die Stimulation von Beta-2-Rezeptoren entspannt die glatte Bronchialmuskulatur und führt zur Bronchodilatation. Die Alpha-1-Stimulation verringert durch Vasokonstriktion das Schleimhautödem.

Die ursprüngliche Indikation (Anaphylaxie) und die vorhergesagte Indikation haben einen gemeinsamen pathophysiologischen Anteil: In beiden Fällen kommt es zu Bronchospasmus und Schwellung der Atemwege. Dieselben Rezeptorwirkungen, die bei der Anaphylaxie lebensrettend sind, wirken mechanistisch auch bei Asthma und Bronchiolitis.

Die Anwendung wird durch systemische Beta-1-Effekte (Tachykardie, Arrhythmien) begrenzt.

<!-- review:begin de-lic-20261031-epinephrine-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Die Anwendung wird durch systemische Beta-1-Effekte (Tachykardie, Arrhythmien) begrenzt. Zudem ist der Marktstatus „nur erloschen“ für inhalative Formulierungen regulatorisch zu klären.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-epinephrine-1 -->

---

## Klinische Studienevidenz

Die Tabelle zeigt die 10 relevantesten Studien (insgesamt 16 erfasst).

| Studiennummer | Phase | Status | Teilnehmer | Kernaussagen |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Phase 3 | Abgeschlossen | 373 | Wirksamkeit und Sicherheit von Epinephrin-Inhalationsaerosol (HFA-MDI, E004) über 12 Wochen bei Asthma vs. Placebo und Primatene Mist |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Phase 3 | Abgeschlossen | 208 | 3-monatige Sicherheitsverlängerung der E004-C-Studie bei Asthma |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Phase 3 | Abgeschlossen | 70 | E004 vs. Placebo über 4 Wochen bei Kindern (4–11 Jahre) mit Asthma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | Abgeschlossen | 28 | Einzeldosis E004 bei Kindern mit Asthma (Crossover) |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | Abgeschlossen | 49 | Intramuskuläres Epinephrin als Zusatztherapie bei schwerer kindlicher Asthmaexazerbation |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | Abgeschlossen | 120 | Epinephrin, Dexamethason und hypertone Kochsalzlösung bei Bronchiolitis (Kombinationsdesign) |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | Unbekannt | 500 | Vergleich inhalativer Therapien bei Säuglingen mit akuter Bronchiolitis |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | k. A. | Unbekannt | 600 | Epinephrin vs. Albuterol bei Bronchiolitis |
| [NCT00622817](https://clinicaltrials.gov/study/NCT00622817) | k. A. | Abgeschlossen | 65 | Adrenalin-Inhalation vs. abschwellende Nasentropfen bei Bronchiolitis |
| [NCT02585531](https://clinicaltrials.gov/study/NCT02585531) | Phase 2 | Unbekannt | 100 | Epinephrin, Dexamethason und hypertone Kochsalzlösung bei Bronchiolitis |

Weitere erfasste Studien sind überwiegend pharmakokinetische Studien an gesunden Freiwilligen (z. B. NCT01255709, NCT04207840, NCT01737892, NCT01188577).

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | J Pediatr | Kortikosteroide plus inhaliertes Epinephrin bei Bronchiolitis auf der Intensivstation |
| [11015240](https://pubmed.ncbi.nlm.nih.gov/11015240/) | 2000 | RCT | Acad Emerg Med | Vernebeltes racemisches Epinephrin bei akutem Asthma im Kindesalter vs. Salbutamol |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Netzwerk-Metaanalyse | Pediatrics | Vergleichende Wirksamkeit von Bronchiolitis-Interventionen in der Akutversorgung |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Systematischer Review (Cochrane) | Cochrane Database Syst Rev | Epinephrin bei Bronchiolitis |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Systematischer Review (Cochrane) | Cochrane Database Syst Rev | Epinephrin bei Bronchiolitis (frühere Fassung) |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Review | Emerg Med Clin North Am | Management von Asthma- und COPD-Exazerbationen in der Notaufnahme |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Review | Expert Rev Respir Med | Therapiestrategien bei kindlicher Bronchiolitis, inkl. racemischem Epinephrin |
| [33446622](https://pubmed.ncbi.nlm.nih.gov/33446622/) | 2020 | Review | Med Lett Drugs Ther | Arzneimittel bei Asthma |
| [20876171](https://pubmed.ncbi.nlm.nih.gov/20876171/) | 2010 | Kosteneffektivitätsanalyse | Pediatrics | Kosteneffektivität von Epinephrin und Dexamethason bei Bronchiolitis |
| [30856157](https://pubmed.ncbi.nlm.nih.gov/30856157/) | 2019 | Kurzmitteilung | Med Lett Drugs Ther | Rückkehr des rezeptfreien Primatene Mist |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/006139 | Eurneffy | epinephrine | Anaphylaxis | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-epinephrine-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Eurneffy übernommen (EMA-Produktnummer EMEA/H/C/006139), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> EURneffy wird angewendet zur Notfallbehandlung bei allergischen Reaktionen (Anaphylaxie) aufgrund von Insektenstichen oder -bissen, Lebensmitteln, Arzneimitteln und anderen Allergenen sowie bei idiopathischer oder belastungsbedingter Anaphylaxie. Die Behandlung ist für Erwachsene und Kinder ab 4 Jahren mit einem Körpergewicht ab 15 kg angezeigt.

Quelle: [Eurneffy — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/eurneffy-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006139; Fachinformation aktualisiert am 10/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-epinephrine-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph (PrimeKG, keine Angaben aus Fachinformation):** Bluthochdruck, Herz-Kreislauf-Erkrankungen (u. a. koronare Herzkrankheit, Myokardinfarkt, Vorhofflimmern, Erregungsleitungsstörungen, plötzlicher Herzstillstand), Hyperthyreose, Diabetes mellitus und diabetische Ketoazidose, Engwinkelglaukom, Epilepsie, Leber- und Nierenerkrankungen, Myasthenia gravis, benigne Prostatahyperplasie, Atemversagen sowie weitere Erkrankungen. Diese Angaben sind als Hinweise zu verstehen und ersetzen keine Fachinformation.
- **Arzneimittelwechselwirkungen:** 100 Wechselwirkungen erfasst. Als **schwerwiegend (Major)** eingestuft sind u. a. Amitriptylin und Amoxapin. Als **moderat** eingestuft sind u. a. Beta-Blocker (Acebutolol, Atenolol, Betaxolol), Beta-2-Agonisten (Formoterol, Salbutamol, Arformoterol), Stimulanzien (Methylphenidat, Amphetamin, Atomoxetin), Antidiabetika (Acarbose, Acetohexamid, Albiglutid, Alogliptin) sowie Antipsychotika (Amisulprid, Aripiprazol, Asenapin).
- Systemische Beta-1-Effekte (Tachykardie, Arrhythmien) begrenzen die Sicherheit.

Für Warnhinweise und Gegenanzeigen aus der Fachinformation siehe die Packungsbeilage bzw. Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Mehrere abgeschlossene Phase-3-Studien zu inhalativem Epinephrin bei Asthma stützen die Vorhersage; der Mechanismus ist plausibel.

<!-- review:begin de-lic-20261031-epinephrine-2 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Mehrere abgeschlossene Phase-3-Studien zu inhalativem Epinephrin bei Asthma stützen die Vorhersage; der Mechanismus ist plausibel. Die Einschränkungen betreffen die kardiovaskuläre Sicherheit, die hohe Zahl an Wechselwirkungen und den Marktstatus „nur erloschen“.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-epinephrine-2 -->

**Für das weitere Vorgehen sind erforderlich:**
- Auswertung der Fachinformation (Warnhinweise und Gegenanzeigen) des BfArM, da diese Sicherheitsdaten fehlen
- Detaillierte Daten zum Wirkmechanismus aus DrugBank
- Regulatorische Klärung der inhalativen Formulierungen in Deutschland
- Sicherheitsüberwachungsplan für Patienten mit Herz-Kreislauf-Erkrankungen und Begleitmedikation mit hohem Wechselwirkungsrisiko

<!-- review:begin de-lic-20261106-epinephrine-3 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Regulatorische Klärung der inhalativen Formulierungen in Deutschland (Zulassung erloschen)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-epinephrine-3 -->

**Weitere vorhergesagte Indikationen (Kurzbewertung):**
- *Nahrungsabhängige belastungsinduzierte Anaphylaxie* (Score 0,9957): Evidenzgrad L4; Erweiterung der bestehenden Indikation, keine registrierten Studien, nur Übersichtsarbeiten. Einstufung: Forschungsfrage.
- *Respiratorische Fehlbildung* (Score 0,9956): Evidenzgrad L3; nur eine Phase-1-Studie zur transitorischen Tachypnoe des Neugeborenen, schwache Übereinstimmung mit der Zielbezeichnung. Einstufung: Forschungsfrage.
- *Rienhoff-Syndrom* (Score 0,9957): Evidenzgrad L5; weder Studien noch Literatur, vermutlich ein Artefakt des Graphmodells. Einstufung: Hold.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Zudem ist der Marktstatus „nur erloschen“ für inhalative Formulierungen regulatorisch zu klären“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-10-31 | Entfernt: „Die Einschränkungen betreffen die kardiovaskuläre Sicherheit, die hohe Zahl an Wechselwirkungen und den Marktstatus „nur erloschen““ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „(Zulassung erloschen)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Eurneffy als Zitat ergänzt | Belegten Abschnitt ergänzt | [Eurneffy — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/eurneffy-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

