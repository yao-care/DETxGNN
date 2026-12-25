---
layout: default
title: Insulin Aspart
parent: Nur Modellvorhersage (L5)
nav_order: 239
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Insulin Aspart: vorhergesagte neue Indikation autoimmune Oophoritis (Evidenzstufe L5). Ursprüngliche Indikation: Diabetes mellitus"
monitor_inn: "INSULIN ASPART"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy"]
---

# Insulin Aspart
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **8** 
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

## Insulin Aspart: Autoimmune Oophoritis
{: .text-alpha }

## Zusammenfassung

Insulin aspart ist ein schnell wirksames Insulinanalogon, das ursprünglich zur Behandlung des Diabetes mellitus eingesetzt wird. Das TxGNN-Modell sagt eine Wirksamkeit bei **Typ-1-Diabetes mellitus** voraus. Dabei handelt es sich jedoch um eine bereits etablierte, zugelassene Anwendung und nicht um eine echte Neuausrichtung (Repurposing). Die Vorhersage wird durch **34 klinische Studien** und **20 Publikationen** gestützt.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Diabetes mellitus |
| Vorhergesagte neue Indikation | Typ-1-Diabetes mellitus |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 7 von 10) |
| Anzahl der Zulassungen | 10 (gültig: 7) |
| Empfohlene Entscheidung | Proceed with Guardrails (mit Auflagen fortfahren) |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Insulin Aspart (inoffizielle Übersetzung): „Die primäre Wirkung von Insulin, einschließlich NOVOLOG MIX 70/30, ist die Regulation des Glucosestoffwechsels. Insulin und sein Analogon senken den Blutzucker, indem sie die periphere Glucoseaufnahme, insbesondere durch Skelettmuskulatur und Fettgewebe, stimulieren und die hepatische Glucoseproduktion hemmen.“ Englischer Originalwortlaut: "The primary activity of insulin, including NOVOLOG MIX 70/30 is the regulation of glucose metabolism. Insulin and its analog lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85), Fassung vom 2026-05-18; abgerufen am 2026-11-19). Bekanntermaßen ist Insulin aspart ein schnell wirksames Humaninsulin-Analogon, das bei subkutaner Gabe schneller resorbiert wird als normales Humaninsulin. Es ersetzt das fehlende körpereigene Insulin und senkt den Blutzucker.

Beim Typ-1-Diabetes besteht ein absoluter Insulinmangel. Die Insulinsubstitution ist daher die Standardtherapie, und die Vorhersage ist mit der bekannten, zugelassenen Indikation „Diabetes mellitus“ vollständig vereinbar. Der sehr hohe TxGNN-Wert spiegelt diese bekannte Anwendung wider. Es handelt sich nicht um eine neue therapeutische Entdeckung.

---

## Evidenz aus klinischen Studien

Die Daten enthalten 34 Studien. Aufgeführt sind die zehn relevantesten (bevorzugt Phase 3 mit direktem Bezug zu Insulin aspart).

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT02825251](https://clinicaltrials.gov/study/NCT02825251) | Phase 3 | Abgeschlossen | 472 | Wirksamkeit und Sicherheit von schneller wirksamem Insulin aspart in der kontinuierlichen subkutanen Insulininfusion (CSII) im Vergleich zu NovoRapid bei Erwachsenen mit Typ-1-Diabetes |
| [NCT00097071](https://clinicaltrials.gov/study/NCT00097071) | Phase 3 | Abgeschlossen | 299 | Insulin aspart vs. Insulin lispro in Insulinpumpen bei Kindern und Jugendlichen mit Typ-1-Diabetes |
| [NCT00595374](https://clinicaltrials.gov/study/NCT00595374) | Phase 3 | Abgeschlossen | 114 | Insulin detemir plus aspart vs. NPH-Insulin plus aspart bei Erwachsenen mit Typ-1-Diabetes |
| [NCT01520818](https://clinicaltrials.gov/study/NCT01520818) | Phase 3 | Abgeschlossen | 666 | Zweiphasiges Insulin aspart 50/70 (dreimal täglich) vs. zweiphasiges Humaninsulin 30 bei Typ-1- und Typ-2-Diabetes |
| [NCT01467323](https://clinicaltrials.gov/study/NCT01467323) | Phase 3 | Abgeschlossen | 303 | Zweiphasiges Insulin aspart 30 vs. zweiphasiges Humaninsulin 30/70, zweimal täglich, bei Typ-1- und Typ-2-Diabetes |
| [NCT00322257](https://clinicaltrials.gov/study/NCT00322257) | Phase 3 | Beendet (vorzeitig) | 596 | Inhaliertes Mahlzeiteninsulin vs. subkutanes Insulin aspart (jeweils mit Insulin detemir), Wirksamkeit und Lungensicherheit |
| [NCT00725036](https://clinicaltrials.gov/study/NCT00725036) | Phase 3 | Abgeschlossen | 305 | Langzeitsicherheit von inhaliertem Humaninsulin vs. subkutanem Insulin aspart (jeweils mit NPH) |
| [NCT00447382](https://clinicaltrials.gov/study/NCT00447382) | Phase 3 | Abgeschlossen | 330 | Sicherheitsvergleich zweier Herstellungsverfahren von Insulin detemir mit Insulin aspart als Bolusinsulin |
| [NCT01848990](https://clinicaltrials.gov/study/NCT01848990) | Phase 4 | Abgeschlossen | 456 | Hyaluronidase vor der Insulininfusion bei CSII: HbA1c nach 6 Monaten und lokale Verträglichkeit |
| [NCT01999322](https://clinicaltrials.gov/study/NCT01999322) | Phase 3 | Abgeschlossen | 37 | Kompatibilität und Sicherheit von FIAsp und Insulin aspart mit einem externen CSII-System |

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | Insulin degludec vs. detemir (jeweils mit aspart) bei schwangeren Frauen mit Typ-1-Diabetes (EXPECT), Nichtunterlegenheitsstudie |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | Einmal wöchentliches Insulin icodec vs. täglich Degludec im Basis-Bolus-Schema bei Typ-1-Diabetes (ONWARDS 6) |
| [40445776](https://pubmed.ncbi.nlm.nih.gov/40445776/) | 2025 | RCT | Diabetes Technol Ther | Vollständig geschlossener Regelkreis mit schnellem Insulin aspart (Fiasp) bei Jugendlichen mit Typ-1-Diabetes verbessert die Glukosekontrolle |
| [38379002](https://pubmed.ncbi.nlm.nih.gov/38379002/) | 2024 | RCT (PK/PD) | Diabetes Obes Metab | Pharmakokinetik und Pharmakodynamik von Insulin icodec bei Typ-1-Diabetes |
| [27362975](https://pubmed.ncbi.nlm.nih.gov/27362975/) | 2016 | Systematische Übersicht (Cochrane) | Cochrane Database Syst Rev | Kurzwirksame Insulinanaloga vs. normales Humaninsulin bei Erwachsenen mit Typ-1-Diabetes |
| [25644227](https://pubmed.ncbi.nlm.nih.gov/25644227/) | 2015 | Systematische Übersicht/Metaanalyse | Pol Arch Med Wewn | Wirksamkeit und Sicherheit von Insulin aspart vs. Humaninsulin bei Typ-1- und Typ-2-Diabetes |
| [21333580](https://pubmed.ncbi.nlm.nih.gov/21333580/) | 2011 | Systematische Übersicht | Diabetes Metab | Vergleich von Insulin aspart und normalem Humaninsulin sowie von zweiphasigen Präparaten |
| [12215068](https://pubmed.ncbi.nlm.nih.gov/12215068/) | 2002 | Übersichtsarbeit | Drugs | Insulin aspart führt vor den Mahlzeiten zu niedrigeren HbA1c-Werten als normales Humaninsulin |
| [29978361](https://pubmed.ncbi.nlm.nih.gov/29978361/) | 2019 | Übersichtsarbeit | Clin Pharmacokinet | Schnelleres Insulin aspart (Fiasp) als neue Bolusoption |
| [31902063](https://pubmed.ncbi.nlm.nih.gov/31902063/) | 2020 | Übersichtsarbeit | Diabetes Ther | Insulintherapie bei Erwachsenen mit Typ-1-Diabetes |

---

## Marktinformationen Deutschland

Es sind keine Darreichungsformen angegeben.

<!-- review:begin de-lic-20261106-insulin_aspart-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Alle in den Daten erfassten Zulassungen sind aufgehoben. Es sind keine Darreichungsformen angegeben.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-insulin_aspart-1 -->

<!-- review:begin de-lic-20261106-insulin_aspart-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Drei weitere aufgehobene Zulassungen (Truvelog Mix 30, Dazparda, Kirsty) sind in der Gesamtzahl von 8 enthalten.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-insulin_aspart-2 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000258 | NovoRapid | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/000308 | NovoMix | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/002499 | Ryzodeg | insulin aspart; insulin degludec | Diabetes Mellitus | Gültig |
| EMEA/H/C/004046 | Fiasp | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/004965 | Kirsty (previously Kixelle) | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/005033 | Insulin aspart Sanofi | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/006187 | Dazparda | insulin aspart | Diabetes Mellitus | Gültig |
| EMEA/H/C/005635 | Truvelog Mix 30 | insulin aspart | Diabetes Mellitus | Zurückgezogen |
| EMEA/H/C/006677 | Garzulys | insulin aspart | Diabetes Mellitus | Noch nicht zugelassen (positives CHMP-Gutachten) |
| EMEA/H/C/006864 | Donrafylix | insulin aspart | Diabetes Mellitus | Noch nicht zugelassen (positives CHMP-Gutachten) |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-insulin_aspart-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Dazparda übernommen (EMA-Produktnummer EMEA/H/C/006187), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Dazparda wird angewendet zur Behandlung von Diabetes mellitus bei Erwachsenen, Jugendlichen und Kindern ab dem Alter von 1 Jahr.

Quelle: [Dazparda — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dazparda-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006187; Fachinformation aktualisiert am 28/10/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-insulin_aspart-1 -->

## Sicherheitshinweise

Zur Sicherheit siehe bitte die Fachinformation (Packungsbeilage). Für Wechselwirkungen wurden in den zusammengestellten Daten keine Einträge gefunden.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails (mit Auflagen fortfahren)**

**Begründung:**
Die Evidenz für Typ-1-Diabetes ist stark (mehrere abgeschlossene Phase-3-Studien, Cochrane-Übersicht). Es handelt sich aber um eine bereits etablierte Indikation und nicht um echtes Repurposing.

<!-- review:begin de-lic-20261106-insulin_aspart-3 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Es handelt sich aber um eine bereits etablierte Indikation und nicht um echtes Repurposing. Zudem sind alle deutschen Zulassungen in den Daten als aufgehoben geführt, sodass der aktuelle Zulassungs- und Verfügbarkeitsstatus vor einer Empfehlung geprüft werden muss.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-insulin_aspart-3 -->

**Für das weitere Vorgehen sind erforderlich:**
- Überprüfung des aktuellen Zulassungs- und Marktstatus in Deutschland (BfArM/EMA)
- Beschaffung und Auswertung der Fachinformation zu Warnhinweisen und Gegenanzeigen
- Daten zum Wirkmechanismus aus DrugBank

**Hinweis zu weiteren vorhergesagten Indikationen:** Für permanenten neonatalen Diabetes mellitus und Pankreasagenesie ist Insulinersatz mechanistisch sinnvoll, die Evidenz ist aber nur indirekt (Forschungsfrage). Die übrigen Vorhersagen (z. B. autoimmune Oophoritis, Stiff-Person-Syndrom, lokalisierte Lipodystrophie) haben keine belastbare Evidenz bzw. keinen plausiblen Mechanismus. Bei der arzneimittelinduzierten Lipodystrophie ist Insulin sogar die Ursache und nicht die Therapie. Für diese gilt: Hold.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Alle in den Daten erfassten Zulassungen sind aufgehoben“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Drei weitere aufgehobene Zulassungen (Truvelog Mix 30, Dazparda, Kirsty) sind in der Gesamtzahl von 8 enthalten“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Zudem sind alle deutschen Zulassungen in den Daten als aufgehoben geführt, sodass der aktuelle Zulassungs- und Verfügbarkeitsstatus vor eine“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Novolog Mix 70/30 (insulin aspart) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=66da64f7-ca50-47d2-95fa-de37005eef85) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Dazparda als Zitat ergänzt | Belegten Abschnitt ergänzt | [Dazparda — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dazparda-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

