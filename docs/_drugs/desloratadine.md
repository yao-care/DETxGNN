---
layout: default
title: Desloratadine
parent: Nur Modellvorhersage (L5)
nav_order: 142
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Desloratadine: vorhergesagte neue Indikation Erkrankung der Nasenhöhle (Evidenzstufe L5). Ursprüngliche Indikation: Allergische Rhinitis (ganzjährig und saisonal), Urtikaria"
monitor_inn: "DESLORATADINE"
predicted_indications: ["nasal cavity disease", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "rosacea conjunctivitis"]
---

# Desloratadine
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

## Desloratadin: Von allergischer Rhinitis und Urtikaria zu Erkrankung der Nasenhöhle
{: .text-alpha }

## Zusammenfassung

Desloratadin ist ein Antihistaminikum der zweiten Generation und wurde ursprünglich zur Behandlung von allergischer Rhinitis (saisonal und ganzjährig) sowie Urtikaria zugelassen.
Das TxGNN-Modell sagt voraus, dass es bei **Kälteurtikaria** wirksam sein könnte.
Dafür liegen derzeit **2 klinische Studien** und **6 Publikationen** vor, darunter mehrere randomisierte kontrollierte Studien.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Allergische Rhinitis (ganzjährig und saisonal), Urtikaria |
| Vorhergesagte neue Indikation | Kälteurtikaria |
| TxGNN-Vorhersagewert | 0,9987 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 8 von 8) |
| Anzahl der Zulassungen | 8 (gültig: 8) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortsetzung mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Die Kälteurtikaria ist eine durch Mastzellen getriebene, histaminvermittelte Erkrankung. Desloratadin ist ein potenter, selektiver Inverse-Agonist am peripheren H1-Rezeptor und blockiert dadurch direkt die histaminvermittelte Quaddel- und Rötungsreaktion. Dies ist derselbe Mechanismus wie bei der bereits zugelassenen Anwendung bei Urtikaria.

Die ursprüngliche Indikation (Urtikaria und allergische Rhinitis) und die neue Indikation (Kälteurtikaria) beruhen auf demselben pathophysiologischen Prinzip, nämlich der Histaminfreisetzung. Zudem sehen Leitlinien für Patienten, die auf die Standarddosis unzureichend ansprechen, eine Dosiserhöhung von Antihistaminika der zweiten Generation vor. Diese wurde für Desloratadin bis zu 20 mg untersucht.

Die obige Mechanismusbeschreibung stützt sich auf die mechanistische Begründung der Vorhersage. Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Desloratadine (inoffizielle Übersetzung): „Desloratadin ist ein lang wirksamer trizyklischer Histamin-Antagonist mit selektiver antagonistischer Aktivität am Histamin-H1-Rezeptor. Rezeptorbindungsdaten zeigen, dass Desloratadin bei einer Konzentration von 2-3 ng/mL (7 nanomolar) eine signifikante Interaktion mit dem humanen Histamin-H1-Rezeptor aufweist.“ Englischer Originalwortlaut: "Desloratadine is a long-acting tricyclic histamine antagonist with selective H1-receptor histamine antagonist activity. Receptor binding data indicates that at a concentration of 2-3 ng/mL (7 nanomolar), desloratadine shows significant interaction with the human histamine H1-receptor." ([DailyMed: Desloratadine Oral Solution (desloratadine) prescribing information, INA Pharmaceutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41d5e0d4-6188-847b-e063-6294a90a2e2f), Fassung vom 2025-10-23; abgerufen am 2026-11-19).

---

## Klinische Studienevidenz

| Studiennummer | Phase | Status | Teilnehmer | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT01444196](https://clinicaltrials.gov/study/NCT01444196) | Phase 4 | Abgeschlossen | 30 | Multizentrische, doppelblinde Dosiseskalationsstudie (5 mg, 10 mg, 20 mg) zur Ermittlung der Dosis, die Symptome der erworbenen Kälteurtikaria ausreichend hemmt |
| [NCT00600847](https://clinicaltrials.gov/study/NCT00600847) | Phase 4 | Abgeschlossen | 33 | Randomisierte, doppelblinde, placebokontrollierte Crossover-Studie: 5 mg vs. 20 mg Desloratadin bei experimentell ausgelösten Kälteurtikaria-Läsionen |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [19201016](https://pubmed.ncbi.nlm.nih.gov/19201016/) | 2009 | RCT | J Allergy Clin Immunol | Hochdosiertes Desloratadin verringert das Quaddelvolumen und verbessert die Kälteprovokationsschwellen im Vergleich zur Standarddosis (randomisiert, placebokontrolliert, Crossover) |
| [22242678](https://pubmed.ncbi.nlm.nih.gov/22242678/) | 2012 | RCT | Br J Dermatol | Messung der kritischen Temperaturschwelle bei Kälteurtikaria unter H1-Antihistaminika-Dosiseskalation |
| [14754651](https://pubmed.ncbi.nlm.nih.gov/14754651/) | 2004 | RCT | J Dermatolog Treat | 5 mg Desloratadin über 4 Tage hemmte die Reaktion auf Eiswürfeltests bei 12 Patienten mit Kälteurtikaria |
| [15516152](https://pubmed.ncbi.nlm.nih.gov/15516152/) | 2004 | Review | Drugs | Übersicht zu Ätiologie, Management und Therapieoptionen der chronischen Urtikaria |
| [38025339](https://pubmed.ncbi.nlm.nih.gov/38025339/) | 2023 | Fallbericht | Qatar Med J | Kälteinduzierte Urtikaria nach Anaphylaxie durch einen Ameisenbiss |

---

## Marktinformationen Deutschland

Es handelt sich um zentrale EU-Zulassungen (EMEA); Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-desloratadine-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle acht Zulassungen sind gültig. Es handelt sich um zentrale EU-Zulassungen (EMEA).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-desloratadine-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000310 | Azomyr | desloratadine | Rhinitis, Allergic, Perennial; Urticaria; Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/000313 | Aerius | desloratadine | Rhinitis, Allergic, Perennial; Urticaria; Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/000314 | Neoclarityn | desloratadine | Rhinitis, Allergic, Perennial; Urticaria; Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/000772 | Aerinaze | desloratadine; pseudophedrine sulfate | Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/002310 | Dasselta | desloratadine | Rhinitis, Allergic, Perennial; Rhinitis, Allergic, Seasonal; Urticaria | Gültig |
| EMEA/H/C/002404 | Desloratadine ratiopharm | desloratadine | Rhinitis, Allergic, Perennial; Urticaria; Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/002419 | Desloratadine Teva | desloratadine | Rhinitis, Allergic, Perennial; Rhinitis, Allergic, Seasonal | Gültig |
| EMEA/H/C/002435 | Desloratadine Actavis | desloratadine | Rhinitis, Allergic, Perennial; Urticaria; Rhinitis, Allergic, Seasonal | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-desloratadine-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Aerius übernommen (EMA-Produktnummer EMEA/H/C/000313), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Aerius ist indiziert bei Erwachsenen und Jugendlichen ab 12 Jahren zur Besserung der Symptomatik bei:
> - allergischer Rhinitis (siehe Abschnitt 5.1)
> - Urtikaria (siehe Abschnitt 5.1)

Quelle: [Aerius — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/aerius-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000313; Fachinformation aktualisiert am 19/03/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-desloratadine-1 -->

## Sicherheitsaspekte

**Kontraindikationen aus dem Wissensgraphen (nicht aus dem Beipackzettel):** Im TxGNN-Wissensgraphen (PrimeKG) sind für Desloratadin Kontraindikationskanten zu folgenden Erkrankungen hinterlegt:
- Herz-Kreislauf: Bluthochdruck, koronare Herzkrankheit, Koronar-/Arteriosklerose, Atherosklerose
- Stoffwechsel/Endokrinologie: Diabetes mellitus, diabetische Ketoazidose, Hyperthyreose, Morbus Basedow, Thyreotoxikose
- Organe: Nierenerkrankung, Lebererkrankung, Gallenblasenerkrankung, Pyoureter
- Sonstige: benigne Prostatahyperplasie, Engwinkelglaukom

Diese Angaben stammen aus Graphdaten und nicht aus dem Produkttext. Sie sind daher nur als Hinweis zu verstehen und müssen anhand der Fachinformation überprüft werden.

**Arzneimittelwechselwirkungen:** Die Abfrage ergab 100 Wechselwirkungen, die Einstufung des Schweregrads ist jedoch jeweils „unbekannt“. Beispiele: Cimetidin, Omeprazol, Pantoprazol, Metformin, Simvastatin, Morphin, Prednison, Epinephrin, Doxycyclin.

Für Warnhinweise und Kontraindikationen laut Produktinformation siehe bitte die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Für Kälteurtikaria liegen mehrere randomisierte, kontrollierte Untersuchungen und zwei abgeschlossene Phase-4-Studien vor, die Desloratadin einschließlich Dosiserhöhung direkt untersuchen. Die Studien sind jedoch klein (n = 30–33). Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Da die Anwendung bei Urtikaria bereits zugelassen war, ist der Schritt mechanistisch klein.

<!-- review:begin de-lic-20261201s-desloratadine-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist vermarktet, und alle 8 Zulassungen sind gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-desloratadine-2 -->

**Für das weitere Vorgehen ist erforderlich:**
- Fachinformation (Warnhinweise, Kontraindikationen) beschaffen und auswerten, da dies für die Sicherheitsprüfung derzeit eine blockierende Datenlücke ist
- Detaillierte Mechanismusdaten aus der Arzneimitteldatenbank ergänzen
- Klärung des Zulassungs- und Vertriebsstatus sowie ggf. Prüfung der Off-Label-Anwendung bei Dosiserhöhung
- Sicherheitsbewertung höherer Dosen (bis 20 mg) und Abgleich der Wissensgraph-Kontraindikationen mit der Fachinformation
- Größere Studien zur Bestätigung von Wirksamkeit und Dosis

<!-- review:begin de-lic-20261201s-desloratadine-3 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Klärung des Zulassungs- und Vertriebsstatus (8 von 8 Zulassungen gültig) sowie ggf. Prüfung der Off-Label-Anwendung bei Dosiserhöhung“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-desloratadine-3 -->

**Weitere vorhergesagte Indikationen (nur Modellvorhersage, jeweils Hold):** Nasenhöhlenerkrankung (die Evidenz beschränkt sich auf Tiermodelle; die Vorhersage spiegelt weitgehend die bestehende Indikation allergische Rhinitis wider), akute Laryngopharyngitis, therapieresistente atopische Dermatitis, atopische IgE-Reaktivität und Rosazea-Konjunktivitis. Für diese liegen keine klinischen Studien vor, und die mechanistische Begründung ist schwach bis spekulativ.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-20 | "Hinweis: Für diesen Bericht liegen keine detaillierten Daten zum Wirkmechanismus aus der Arzneimitteldatenbank vor. Die obige Mechanismusbeschreibung stützt sich auf die mechanistische Begründung der Vorhersage" replaced with a sourced mechanism-of-action statement | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [DailyMed: Desloratadine Oral Solution (desloratadine) prescribing information, INA Pharmaceutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41d5e0d4-6188-847b-e063-6294a90a2e2f) |
| 2026-12-01 | „Alle acht Zulassungen gültig“ → entfernt; zentrale EU-Zulassungen bleibt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „vermarktet, alle 8 Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „(8 von 8 gültig)“ entfernt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Aerius als Zitat ergänzt | Belegten Abschnitt ergänzt | [Aerius — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/aerius-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

