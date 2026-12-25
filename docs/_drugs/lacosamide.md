---
layout: default
title: Lacosamide
parent: Nur Modellvorhersage (L5)
nav_order: 255
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Lacosamide: vorhergesagte neue Indikation Manische bipolare affektive Störung (Evidenzstufe L5). Ursprüngliche Indikation: Epilepsie"
monitor_inn: "LACOSAMIDE"
predicted_indications: ["manic bipolar affective disorder", "Tourette syndrome", "trichotillomania", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "insomnia (disease)", "migraine with brainstem aura", "myofascial pain syndrome", "obsessive-compulsive disorder", "papillary conjunctivitis"]
---

# Lacosamide
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **10** 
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

## Lacosamid: Von Epilepsie zu Manische bipolare affektive Störung
{: .text-alpha }

## Zusammenfassung in einem Satz

Lacosamid ist ein Antiepileptikum, das ursprünglich zur Behandlung von Epilepsie (insbesondere fokaler Anfälle) zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **Migräne** wirksam sein könnte (höchstplatzierte Vorhersage mit klinischer Evidenz). Dafür liegen **4 klinische Studien** (3 davon abgeschlossen) und **1 publizierte randomisierte kontrollierte Studie** vor.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Epilepsie |
| Vorhergesagte neue Indikation | Migräne (Migräneerkrankung); die TxGNN-Rangliste führt auf Platz 1 „manische bipolare affektive Störung“, für Migräne (Platz 5) ist die Evidenz jedoch deutlich stärker |
| TxGNN-Vorhersagewert | 0,9987 (Migräne) |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 4 von 4) |
| Anzahl der Zulassungen | 4 (gültig: 4) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Lacosamide (inoffizielle Übersetzung): „Der genaue Mechanismus, über den Lacosamid Lösung zum Einnehmen seine antiepileptische Wirkung beim Menschen entfaltet, ist noch nicht vollständig aufgeklärt. Elektrophysiologische In-vitro-Studien haben gezeigt, dass Lacosamid selektiv die langsame Inaktivierung spannungsabhängiger Natriumkanäle verstärkt, was zu einer Stabilisierung übererregbarer neuronaler Membranen und einer Hemmung repetitiver neuronaler Entladungen führt.“ Englischer Originalwortlaut: "The precise mechanism by which Lacosamide oral solution exerts its antiepileptic effects in humans remains to be fully elucidated. In vitro electrophysiological studies have shown that lacosamide selectively enhances slow inactivation of voltage-gated sodium channels, resulting in stabilization of hyperexcitable neuronal membranes and inhibition of repetitive neuronal firing." ([DailyMed: Lacosamide Oral Solution (lacosamide) prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b10986e-0809-b6d1-e063-6394a90a5738), Fassung vom 2026-09-09; abgerufen am 2026-11-19). Nach bekanntem Stand verstärkt Lacosamid die langsame Inaktivierung spannungsabhängiger Natriumkanäle und moduliert das Protein CRMP2. Beides kann die neuronale Übererregbarkeit dämpfen.

Migräne und Epilepsie teilen Mechanismen der neuronalen Übererregbarkeit. Mehrere Antiepileptika (z. B. Topiramat) werden bereits zur Migräneprophylaxe eingesetzt. Hinzu kommt eine spezifische Hypothese: Über CRMP2 könnte Lacosamid die Freisetzung des Calcitonin-Gene-Related Peptide (CGRP) im trigeminalen System hemmen. Präklinische Daten an Mäusen zeigen zudem einen Effekt auf die kortikale Streudepolarisation, ein etabliertes Migränemodell.

Wichtig: Die Phase-3-Studien sind Vergleiche mit Wirkstoffen (Propranolol, Topiramat). Die Ergebnisse müssen daher auf Überlegenheit gegenüber Placebo bzw. Nichtunterlegenheitsmargen geprüft werden.

---

## Klinische Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT05851781](https://clinicaltrials.gov/study/NCT05851781) | Phase 3 | Abgeschlossen | 600 | Lacosamid vs. Propranolol bei Migräne; Endpunkte: Reduktion der monatlichen Kopfschmerztage, Anteil mit ≥ 50 % Reduktion |
| [NCT06243692](https://clinicaltrials.gov/study/NCT06243692) | Phase 3 | Unbekannt | 600 | Lacosamid vs. Topiramat bei Migräne; gleiche Endpunkte; keine Ergebnisse verfügbar |
| [NCT05632133](https://clinicaltrials.gov/study/NCT05632133) | Phase 3 (als Pilotstudie beschrieben) | Abgeschlossen | 200 | Wirkung von Lacosamid (50 mg 2×/Tag, 3 Monate) auf den CGRP-Serumspiegel bei episodischer Migräne, zusätzlich zu Ibuprofen |
| [NCT00440518](https://clinicaltrials.gov/study/NCT00440518) | Phase 2 | Abgeschlossen | 218 | Multizentrische, randomisierte, doppelblinde, placebokontrollierte Studie mit 100 bzw. 300 mg/Tag zur Migräneprophylaxe (Dauer bis 18 Wochen) |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [41863672](https://pubmed.ncbi.nlm.nih.gov/41863672/) | 2026 | RCT | Molecular Neurobiology | Lacosamid vs. Propranolol bei episodischer Migräne (randomisiert, doppelblind); Prüfung von Wirksamkeit und Sicherheit als Alternative bei Propranolol-Unverträglichkeit |
| [38502425](https://pubmed.ncbi.nlm.nih.gov/38502425/) | 2024 | RCT | Acta Neurologica Belgica | Wirkung von Lacosamid auf den CGRP-Serumspiegel bei episodischer Migräne |
| [22779776](https://pubmed.ncbi.nlm.nih.gov/22779776/) | 2013 | Systematische Übersicht/Metaanalyse | Epilepsia | Nebenwirkungsprofil von Lacosamid in randomisierten Studien (Epilepsiepopulationen) |
| [40670944](https://pubmed.ncbi.nlm.nih.gov/40670944/) | 2025 | Präklinisch (Maus) | J Headache Pain | Wirkung von Lacosamid auf die kortikale Streudepolarisation |
| [27917413](https://pubmed.ncbi.nlm.nih.gov/27917413/) | 2016 | Präklinisch | Pain Reports | Wirksamkeit von (S)-Lacosamid in Modellen des Kopfschmerzes; CRMP2 als Ziel zur Hemmung der CGRP-Freisetzung |
| [22862686](https://pubmed.ncbi.nlm.nih.gov/22862686/) | 2012 | Übersichtsarbeit | Expert Opin Emerg Drugs | Neue Behandlungen bei chronischer und refraktärer chronischer Migräne |
| [35696452](https://pubmed.ncbi.nlm.nih.gov/35696452/) | 2022 | Übersichtsarbeit | Brain | SCN1A-Funktionsgewinn-Störungen (u. a. familiäre hemiplegische Migräne Typ 3) und therapeutische Implikationen |

---

## Marktinformationen Deutschland

Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-lacosamide-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Nach den zusammengestellten Daten ist Lacosamid in Deutschland im Handel; alle 4 erfassten Zulassungen sind gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-lacosamide-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000863 | Vimpat | lacosamide | Epilepsy | Gültig |
| EMEA/H/C/004443 | Lacosamide Accord | lacosamide | Epilepsy | Gültig |
| EMEA/H/C/005243 | Lacosamide UCB | lacosamide | Epilepsies, Partial | Gültig |
| EMEA/H/C/006047 | Lacosamide Adroiq | lacosamide | Epilepsy | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-lacosamide-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Lacosamide Accord übernommen (EMA-Produktnummer EMEA/H/C/004443), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Lacosamid Accord ist indiziert zur Monotherapie fokaler Anfälle mit oder ohne sekundäre Generalisierung bei Erwachsenen, Jugendlichen und Kindern ab 2 Jahren mit Epilepsie.
> Lacosamid Accord ist indiziert zur Zusatztherapie

Quelle: [Lacosamide Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/lacosamide-accord-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004443; Fachinformation aktualisiert am 06/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-lacosamide-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph (keine Fachinformationstexte):** Im TxGNN-Wissensgraphen sind Kontraindikationen mit u. a. folgenden Erkrankungen verzeichnet: Lebererkrankung, Gallenblasenerkrankung, Vorhofflimmern, Vorhofflattern, koronare Herzkrankheit, Myokardischämie, AV-Block, Sick-Sinus-Syndrom, orthostatische Hypotonie, posturales orthostatisches Tachykardiesyndrom und Multisystematrophie. Diese Hinweise sind nicht mit Fachinformationstexten abgeglichen.
- **Arzneimittelwechselwirkungen:** 25 Wechselwirkungen erfasst (Auswahl). Als **schwerwiegend (Major)** eingestuft: Dolasetron, Ceritinib, Siponimod. Als **moderat** u. a.: Clarithromycin, Ethanol, Cobicistat, Chloroquin, Hydroxychloroquin, Mefloquin, Lidocain, Ketoconazol, Pasireotid, Alectinib, Brigatinib, Crizotinib, Fingolimod, Idelalisib, Imatinib, Ozanimod, Sunitinib. Viele dieser Wechselwirkungen betreffen Substanzen mit Einfluss auf die kardiale Überleitung (z. B. PR-Intervall), was zu den kardialen Hinweisen oben passt.
- **Fallbericht:** Ein Fallbericht beschreibt eine durch Lacosamid ausgelöste Neutropenie bei einem Patienten mit bipolarer Störung (PMID 30275630).

Für weitere Sicherheitsinformationen siehe die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails (Fortfahren mit Schutzmaßnahmen)**

**Begründung:**
Für Migräne liegen mehrere abgeschlossene Phase-3-Studien und eine publizierte doppelblinde RCT vor, was formal Evidenzstufe L1 entspricht. Die Studien sind jedoch Vergleichsstudien mit Wirkstoffen, stammen offenbar aus einer Forschungsgruppe, und die Ergebnisse sind in den Daten nicht im Detail verfügbar. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-lacosamide-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem ist Lacosamid in Deutschland aktuell im Handel, mit 4 gültigen Zulassungen von 4 erfassten.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-lacosamide-2 -->

**Für das Fortfahren sind folgende Schritte nötig:**
- Prüfung der Volltexte und Ergebnisse von NCT05851781 und PMID 41863672 (Effektgrößen, Nichtunterlegenheitsmargen, Studienpopulation, Verblindung)
- Unabhängige Replikation bzw. placebokontrollierte Bestätigung der Wirksamkeit
- Klärung des Zielkrankheitsbildes von NCT00440518 (Titel in den Daten abgeschnitten) und des Status von NCT06243692
- Beschaffung der aktuellen Fachinformation (Warnhinweise, Kontraindikationen) – diese Daten fehlen derzeit und blockieren die Sicherheitsprüfung
- Detaillierte Wirkmechanismus-Daten aus der Arzneimitteldatenbank
- Klärung des regulatorischen Weges
- Sicherheitsüberwachungsplan, insbesondere kardiale Überleitung (EKG), Blutbild und Wechselwirkungen

<!-- review:begin de-lic-20261201s-lacosamide-3 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Klärung des regulatorischen Weges (aktuell 4 gültige Zulassungen in Deutschland)“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-lacosamide-3 -->

---

### Hinweis zu weiteren Vorhersagen

Die übrigen Vorhersagen haben deutlich schwächere Evidenz. Manische bipolare Störung (Platz 1, TxGNN-Wert 0,9996, Evidenzstufe L3) stützt sich nur auf eine kleine retrospektive Studie, eine offene Pilotstudie und Fallberichte, einschließlich eines Neutropenie-Signals (Empfehlung: Forschungsfrage). Myofasziales Schmerzsyndrom (L2, Phase-2-Studie zu Fibromyalgie, Ergebnis unbekannt) ist ebenfalls eine Forschungsfrage. Tourette-Syndrom, Trichotillomanie, nephrogenes Syndrom der inadäquaten Antidiurese, Schlaflosigkeit, Migräne mit Hirnstammaura, Zwangsstörung und Conjunctivitis papillaris sind reine Modellvorhersagen ohne belastbare Evidenz (Empfehlung: Hold).

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Lacosamide Oral Solution (lacosamide) prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b10986e-0809-b6d1-e063-6394a90a5738) |
| 2026-12-01 | „Lacosamid im Handel; alle 4 erfassten gültig“ → Verweis auf Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „(aktuell 4 gültige Zulassungen)“ entfernt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Lacosamide Accord als Zitat ergänzt | Belegten Abschnitt ergänzt | [Lacosamide Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/lacosamide-accord-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

