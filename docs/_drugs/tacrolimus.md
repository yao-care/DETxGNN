---
layout: default
title: Tacrolimus
parent: Hohe Evidenz (L1-L2)
nav_order: 440
drugbank_id: DB00864
evidence_level: L1
indication_count: 2
last_modified_at: 2026-12-25
monitor_inn: "TACROLIMUS"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
description: "Tacrolimus: vorhergesagte neue Indikation Seborrheic dermatitis (Evidenzstufe L1). Ursprüngliche Indikation: Graft Rejection"
---

# Tacrolimus
{: .fs-9 }

Evidenzniveau: **L1** | Vorhergesagte Indikationen: **2** 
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

## Tacrolimus: Seborrheic dermatitis
{: .text-alpha }

## Zusammenfassung

Tacrolimus ist ein Calcineurin-Inhibitor, der ursprünglich zur Verhinderung von Transplantatabstoßungen (Leber- und Nierentransplantation) sowie als Salbe zur Behandlung der atopischen Dermatitis eingesetzt wurde.
Das TxGNN-Modell sagt voraus, dass er bei **seborrhoischer Dermatitis** wirksam sein könnte.
Derzeit stützen diese Richtung **2 klinische Studien** (1 abgeschlossene Phase-3-Studie, 1 abgeschlossene Phase-4-Studie) sowie **20 Publikationen**.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Graft Rejection; Dermatitis, Atopic; Liver Transplantation;Kidney Transplantation |
| Vorhergesagte neue Indikation | Seborrheic dermatitis |
| TxGNN-Vorhersagewert | 0.9926 |
| Evidenzgrad | L1 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 5 von 5) |
| Anzahl der Zulassungen | 5 (gültig: 5) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Tacrolimus (inoffizielle Übersetzung): „Tacrolimus bindet an ein intrazelluläres Protein, FKBP-12. Anschließend bildet sich ein Komplex aus Tacrolimus-FKBP-12, Calcium, Calmodulin und Calcineurin (einem ubiquitären intrazellulären Enzym von Säugetieren), und die Phosphataseaktivität von Calcineurin wird gehemmt.“ Englischer Originalwortlaut: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), Fassung vom 2025-02-26; abgerufen am 2026-11-19). Nach bekanntem Wissen hemmt Tacrolimus Calcineurin und damit die Aktivierung von T-Zellen sowie die Freisetzung entzündungsfördernder Zytokine (IL-2, IFN-gamma, TNF-alpha).

Die seborrhoische Dermatitis ist eine entzündliche Hauterkrankung, die durch eine Immunreaktion auf Malassezia-Hefen und eine gestörte Hautbarriere geprägt ist. Eine Calcineurin-Hemmung kann daher plausibel Rötung, Schuppung und Juckreiz verringern. Tacrolimus ist zudem bereits für die atopische Dermatitis zugelassen, eine eng verwandte entzündliche Hauterkrankung.

Ein weiterer Vorteil: Tacrolimus wird auch off-label bei seborrhoischer Dermatitis eingesetzt und könnte im Gesichtsbereich eine steroidsparende Option darstellen, wo Hautatrophie durch Kortikosteroide ein Problem ist.

---

## Klinische Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | Abgeschlossen | 120 | Tacrolimus-Salbe (Protopic) als Erhaltungstherapie bei schwerer seborrhoischer Dermatitis im Gesicht Erwachsener; Ziel: weniger Rückfälle und längere Remissionen. Ergebnisse liegen nicht vor. |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | Abgeschlossen | 104 | Proaktive Anwendung von 0,1 % Tacrolimus-Salbe ein- bis zweimal wöchentlich zur Remissionserhaltung bei Gesichts-SD Erwachsener. Ergebnisse liegen nicht vor. |

---

## Literatur

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Systematische Übersichtsarbeit | Am J Clin Dermatol | Topische Behandlung der seborrhoischen Dermatitis im Gesicht (Antimykotika, Keratolytika, Kortikosteroide) |
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | Klinische Studie | Ann Dermatol | Erhaltungstherapie der Gesichts-SD mit 0,1 % Tacrolimus-Salbe |
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | Systematische Übersicht/Netzwerk-Metaanalyse | Clin Exp Allergy | Topische entzündungshemmende Therapien bei Ekzemen (indirekte Relevanz) |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Übersichtsarbeit | Am J Clin Dermatol | Rolle topischer Calcineurin-Inhibitoren bei SD: Pathophysiologie, Sicherheit, Wirksamkeit |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Übersichtsarbeit | Expert Opin Pharmacother | Tacrolimus-Salbe bei atopischer Dermatitis und anderen entzündlichen Hauterkrankungen |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Übersichtsarbeit | J Drugs Dermatol | Aktueller Stand und Therapieperspektiven der Gesichts-SD |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Übersichtsarbeit | J Cutan Med Surg | Off-Label-Einsatz topischer Calcineurin-Inhibitoren bei Hauterkrankungen |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Klinische Studie | Ann Parasitol | Vergleich von Sertaconazol 2 % Creme und Tacrolimus 0,03 % Creme bei SD |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Übersichtsarbeit | Expert Opin Investig Drugs | Neue Einsatzgebiete für topisches Tacrolimus |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Übersichtsarbeit | Semin Cutan Med Surg | Topische Immunmodulatoren bei Psoriasis, SD, Lichen planus u. a. |

---

## Marktinformationen Deutschland

Die in den Daten verzeichneten Zulassungen sind EU-Zentralzulassungen; Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-tacrolimus-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle fünf in den Daten verzeichneten Zulassungen sind gültig (EU-Zentralzulassungen); Tacrolimus ist derzeit im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-tacrolimus-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000374 | Protopic | tacrolimus | Dermatitis, Atopic | Gültig |
| EMEA/H/C/000712 | Advagraf | tacrolimus | Graft Rejection | Gültig |
| EMEA/H/C/000954 | Modigraf | tacrolimus | Graft Rejection | Gültig |
| EMEA/H/C/002655 | Envarsus | tacrolimus | Graft Rejection | Gültig |
| EMEA/H/C/004435 | Tacforius | tacrolimus monohydrate | Liver Transplantation; Kidney Transplantation | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-tacrolimus-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Advagraf übernommen (EMA-Produktnummer EMEA/H/C/000712), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Prophylaxe der Transplantatabstoßung bei erwachsenen Nieren- oder Lebertransplantatempfängern.
> Behandlung der Transplantatabstoßung, die sich gegenüber anderen Immunsuppressiva als therapieresistent erweist, bei erwachsenen Patienten.

Quelle: [Advagraf — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/advagraf-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000712; Fachinformation aktualisiert am 10/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-tacrolimus-1 -->

## Sicherheitsaspekte

- **Wechselwirkungen:** In den Daten sind 100 Wechselwirkungen verzeichnet. Als **schwerwiegend (Major)** eingestuft sind u. a. Amphotericin B (auch als Lipidkomplex), Loperamid, Mesalazin, Omeprazol und Balsalazid. Als **mäßig (Moderate)** eingestuft sind u. a. Acarbose, Famotidin, Rabeprazol, Hydrocortison, Dexamethason, Betamethason, Budesonid, Triamcinolon, Metformin, Pioglitazon, Aprepitant und Metronidazol.
- **Kontraindikationen/Risikokonstellationen aus dem Wissensgraphen** (keine Packungsbeilagen-Angaben): u. a. Bluthochdruck, Long-QT-Syndrom, Leberversagen, Epilepsie, Nierenerkrankungen, Diabetes mellitus, Infektionskrankheiten (z. B. Herpes), Krebs und Lymphome, progressive multifokale Leukoenzephalopathie.
- **Sicherheit der topischen Anwendung:** Eine systematische Übersichtsarbeit mit Metaanalyse (PMID 36370744, Lancet Child Adolesc Health 2023) untersucht das Krebsrisiko topischer Calcineurin-Inhibitoren bei atopischer Dermatitis. Eine große Phase-3-Langzeitsicherheitsstudie (NCT00560378, n = 789) liegt für die Salbe bei Dermatitis vor.

Weitere Warnhinweise und Kontraindikationen bitte der Packungsbeilage entnehmen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Es gibt eine abgeschlossene Phase-3-Studie und eine abgeschlossene Phase-4-Studie, die Tacrolimus-Salbe direkt bei seborrhoischer Dermatitis prüfen, dazu eine plausible Calcineurin-Hemmung als Mechanismus. Die Wirksamkeitsergebnisse dieser Studien liegen in den vorliegenden Daten jedoch nicht vor. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-tacrolimus-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Tacrolimus ist in Deutschland derzeit im Handel (5 von 5 Zulassungen gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-tacrolimus-2 -->

**Für das weitere Vorgehen erforderlich:**
- Ergebnisse der Studien NCT02004860 und NCT01591070 beschaffen und prüfen
- Warnhinweise und Kontraindikationen aus der Packungsbeilage (BfArM) ergänzen
- Detaillierte Mechanismusdaten (MOA) aus DrugBank ergänzen
- Klären, ob eine topische Darreichungsform in Deutschland verfügbar ist (zulassungsrechtlicher Status)
- Sicherheitsplan für die Langzeitanwendung topischer Calcineurin-Inhibitoren erstellen (u. a. Krebsrisiko, Infektionen)

---

*Hinweis: Für die weiteren vorhergesagten Indikationen **Parapsoriasis** (Evidenzgrad L4, nur Fallberichte, Einstufung „Research Question") und **Dermatitis** (L1, überwiegend atopische Dermatitis und damit nahezu eine bestehende Indikation) wurde kein eigener Bericht erstellt.*

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-01 | „Alle fünf gültig; im Handel“ → EU-Zentralzulassungen; Status in der Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Advagraf als Zitat ergänzt | Belegten Abschnitt ergänzt | [Advagraf — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/advagraf-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

