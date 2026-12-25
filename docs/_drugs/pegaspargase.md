---
layout: default
title: Pegaspargase
parent: Nur Modellvorhersage (L5)
nav_order: 346
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "PEGASPARGASE"
predicted_indications: ["pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma", "chronic lymphocytic leukemia/small lymphocytic lymphoma with immunoglobulin heavy chain variable-region gene somatic hypermutation", "follicular lymphoma", "methylcobalamin deficiency type cblE", "lymphoid neoplasm", "Hodgkins lymphoma", "blast phase chronic myelogenous leukemia, BCR-ABL1 positive"]
description: "Pegaspargase: vorhergesagte neue Indikation Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma (Evidenzstufe L5). Ursprüngliche Indikation: Precursor Cell Lymphoblastic Leukem…"
---

# Pegaspargase
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **7** 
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

## Pegaspargase: Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma
{: .text-alpha }

## Zusammenfassung

Pegaspargase ist eine PEGylierte L-Asparaginase und wurde ursprünglich zur Behandlung der lymphoblastischen Vorläuferzell-Leukämie/-Lymphome zugelassen.
Das TxGNN-Modell sagt eine Wirksamkeit bei **Vorläuferzell-lymphoblastischem Lymphom/Leukämie** voraus, mit **10 passenden klinischen Studien** (darunter mehrere abgeschlossene Phase-3-Studien) und **20 Publikationen** in den für diese Indikation zusammengestellten Daten.
Wichtig: Die vorhergesagte Indikation entspricht im Wesentlichen der bereits zugelassenen Indikation. Es handelt sich also um eine Bestätigung des etablierten Einsatzes und nicht um ein echtes Repurposing.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Precursor Cell Lymphoblastic Leukemia-Lymphoma |
| Vorhergesagte neue Indikation | Pregerminal center chronic lymphocytic leukemia/small lymphocytic lymphoma |
| TxGNN-Vorhersagewert | 0.9995 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Proceed with Guardrails |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pegaspargase (inoffizielle Übersetzung): „L-Asparaginase ist ein Enzym, das die Umwandlung der Aminosäure L-Asparagin in Asparaginsäure und Ammoniak katalysiert. Es wird angenommen, dass die pharmakologische Wirkung von ONCASPAR auf der Abtötung leukämischer Zellen infolge der Depletion von Plasma-Asparagin beruht.“ Englischer Originalwortlaut: "L-asparaginase is an enzyme that catalyzes the conversion of the amino acid L-asparagine into aspartic acid and ammonia. The pharmacological effect of ONCASPAR is thought to be based on the killing of leukemic cells due to depletion of plasma asparagine." ([DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce), Fassung vom 2024-10-07; abgerufen am 2026-11-19). Nach bekanntem Wissen ist Pegaspargase eine PEGylierte L-Asparaginase, die zirkulierendes Asparagin abbaut. Lymphoblasten exprimieren kaum Asparagin-Synthetase und sind auf extrazelluläres Asparagin angewiesen. Der Entzug führt zum Stopp der Proteinsynthese und zur Apoptose.

Ursprüngliche und vorhergesagte Indikation sind praktisch identisch. Pegaspargase ist ein Kernbestandteil moderner Mehrstoff-Chemotherapien bei ALL und lymphoblastischem Lymphom. Die Vorhersage bestätigt daher die etablierte Anwendung.

Andere Vorhersagen im Ranking (z. B. chronische lymphatische Leukämie, follikuläres Lymphom, Methylcobalamin-Mangel cblE, Hodgkin-Lymphom) haben nur Modellcharakter oder indirekte Evidenz. Sie werden hier nicht weiterverfolgt. Beim Hodgkin-Lymphom stammt das Aktivitätssignal tatsächlich aus NK/T-Zell-Lymphomen, einer anderen Erkrankung.

---

## Klinische Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT00967057](https://clinicaltrials.gov/study/NCT00967057) | Phase 3 | Abgeschlossen | 470 | Internationale Studie ALLR3 bei rezidivierter/refraktärer ALL mit asparaginasehaltiger Re-Induktion |
| [NCT00103285](https://clinicaltrials.gov/study/NCT00103285) | Phase 3 | Abgeschlossen | 5377 | Randomisierte Chemotherapieregime bei Standardrisiko-B-Vorläufer-ALL |
| [NCT05602194](https://clinicaltrials.gov/study/NCT05602194) | Phase 3 | Aktiv, nicht rekrutierend | 440 | Levocarnitin zur Vorbeugung asparaginaseassoziierter Hepatotoxizität bei Jugendlichen/jungen Erwachsenen |
| [NCT02003222](https://clinicaltrials.gov/study/NCT02003222) | Phase 3 | Aktiv, nicht rekrutierend | 488 | Blinatumomab bei neu diagnostizierter BCR-ABL-negativer B-ALL auf Chemotherapie-Basis mit Pegaspargase |
| [NCT00905034](https://clinicaltrials.gov/study/NCT00905034) | Phase 2 | Abgeschlossen | 37 | MOAD-Regime (Methotrexat, Vincristin, pegyliertes Asparaginase, Dexamethason) bei rezidivierter ALL |
| [NCT00890656](https://clinicaltrials.gov/study/NCT00890656) | Phase 2 | Abgeschlossen | 90 | Augmentiertes Hyper-CVAD bei ALL-Salvage |
| [NCT01403415](https://clinicaltrials.gov/study/NCT01403415) | Phase 1 | Abgeschlossen | 13 | Temsirolimus plus Re-Induktion inkl. Pegaspargase bei Kindern mit rezidivierter ALL/NHL |
| [NCT06554626](https://clinicaltrials.gov/study/NCT06554626) | Phase 2 | Rekrutierend | 20 | Blinatumomab, Venetoclax und Inotuzumab bei B-ALL; Rolle von Pegaspargase unklar |
| [NCT02419469](https://clinicaltrials.gov/study/NCT02419469) | Phase 2 | Beendet | 1 | Augmentierte BFM-Therapie plus Ofatumumab; wegen n=1 nicht auswertbar |
| [NCT01483690](https://clinicaltrials.gov/study/NCT01483690) | Phase 1/2 | Beendet | 23 | Decitabin und Vorinostat mit Chemotherapie inkl. Peg-Asparaginase bei rezidivierter pädiatrischer ALL |

Bei den meisten Studien ist Pegaspargase Teil des Therapiegerüsts. Der spezifische Beitrag lässt sich aus den Studientiteln allein nicht isolieren.

---

## Literatur

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [35271306](https://pubmed.ncbi.nlm.nih.gov/35271306/) | 2022 | RCT | J Clin Oncol | COG-Studie AALL1231: Bortezomib bei neu diagnostizierter T-ALL/T-LL |
| [32813610](https://pubmed.ncbi.nlm.nih.gov/32813610/) | 2020 | RCT | J Clin Oncol | COG AALL0434: Nelarabin bei neu diagnostizierter T-ALL |
| [27114587](https://pubmed.ncbi.nlm.nih.gov/27114587/) | 2016 | RCT | J Clin Oncol | AALL0232: Dexamethason und hochdosiertes Methotrexat verbessern das Outcome bei Hochrisiko-B-ALL |
| [32628582](https://pubmed.ncbi.nlm.nih.gov/32628582/) | 2020 | RCT | JCO Glob Oncol | Bioäquivalenzstudie eines i.m. Pegaspargase-Generikums gegenüber Oncaspar |
| [31030380](https://pubmed.ncbi.nlm.nih.gov/31030380/) | 2019 | Review | Drugs | Übersicht zu Pegaspargase bei ALL |
| [40109190](https://pubmed.ncbi.nlm.nih.gov/40109190/) | 2025 | Review | Haematologica | Expertenkonsens zu Erkennung, Prävention und Management von Nebenwirkungen bei Erwachsenen |
| [37276451](https://pubmed.ncbi.nlm.nih.gov/37276451/) | 2023 | Kohorte | Blood Adv | GIMEMA LAL1913: pegaspargase-modifiziertes Programm bei erwachsener ALL |
| [40858769](https://pubmed.ncbi.nlm.nih.gov/40858769/) | 2025 | Kohorte | Ann Hematol | Verträglichkeit bei Patienten ≥55 Jahre im LAL1913-Programm |
| [34228505](https://pubmed.ncbi.nlm.nih.gov/34228505/) | 2021 | Studie | J Clin Oncol | DFCI 11-001: Pegaspargase vs. Calaspargase pegol bei kindlicher ALL |
| [27643446](https://pubmed.ncbi.nlm.nih.gov/27643446/) | 2017 | Review | Leuk Lymphoma | Überempfindlichkeitsreaktionen: intravenöse vs. intramuskuläre Gabe |

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/003789 | Oncaspar | pegaspargase | Precursor Cell Lymphoblastic Leukemia-Lymphoma | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Die tatsächliche Produktverfügbarkeit sollte vor einer Weiterverfolgung geprüft werden.

<!-- review:begin de-lic-20261106-pegaspargase-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die einzige erfasste Zulassung ist erloschen. Die tatsächliche Produktverfügbarkeit sollte vor einer Weiterverfolgung geprüft werden.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pegaspargase-1 -->

---

<!-- review:begin de-lsmpc-20261225-pegaspargase-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Oncaspar übernommen (EMA-Produktnummer EMEA/H/C/003789), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Oncaspar ist als Teil einer antineoplastischen Kombinationstherapie bei akuter lymphatischer Leukämie (ALL) bei Kindern und Jugendlichen ab der Geburt bis zum Alter von 18 Jahren und bei Erwachsenen angezeigt.

Quelle: [Oncaspar — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/oncaspar-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/003789; Fachinformation aktualisiert am 16/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pegaspargase-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklasse | Enzymatische Antineoplastika (Asparaginase), im Rahmen einer zytotoxischen Mehrstoff-Chemotherapie |
| Myelosuppressionsrisiko | Gering als Einzelsubstanz (Asparaginase ist wenig hämatotoxisch); Gesamtrisiko durch Kombinationspartner |
| Emetogenität | Gering |
| Überwachungsparameter | Leber- und Pankreaswerte, Triglyceride, Gerinnung, Blutbild; auf Überempfindlichkeit achten |
| Handhabungsschutz | Bitte Packungsbeilage und Vorgaben zum Umgang mit Zytostatika beachten |

---

## Sicherheitsüberlegungen

Für Warnhinweise und Gegenanzeigen liegen in den zusammengestellten Daten keine Angaben aus der Packungsbeilage vor. Bitte die Packungsbeilage konsultieren.

- **Aus der Literatur bekannte Toxizitäten:** Hepatotoxizität, Pankreatitis, Hypertriglyzeridämie, Thrombosen und Überempfindlichkeitsreaktionen. Bei älteren Erwachsenen ist besondere Vorsicht geboten.
- **Arzneimittelwechselwirkungen:** Es wurden 100 Wechselwirkungen erfasst, in der Übersicht alle mit moderater Einstufung. Beispiele: Acarbose, Metformin, Dexamethason, Hydrocortison, Triamcinolon, Betamethason, Budesonid, Acetylsalicylsäure, Doxycyclin, Tetracyclin, Clarithromycin, Bupropion sowie weitere Antidiabetika (Alogliptin, Canagliflozin, Dapagliflozin, Saxagliptin, Dulaglutid, Albiglutid).

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Mehrere abgeschlossene Phase-3-Studien und eine breite Literaturbasis stützen den Einsatz von Pegaspargase bei lymphoblastischer Leukämie/Lymphom (Evidenzstufe L1). Da dies die bereits zugelassene Kernindikation ist, handelt es sich um eine Bestätigung. Es fehlen Sicherheitsdaten aus der Packungsbeilage.

<!-- review:begin de-lic-20261106-pegaspargase-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die Zulassung ist jedoch als erloschen verzeichnet, und es fehlen Sicherheitsdaten aus der Packungsbeilage.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pegaspargase-2 -->

**Zur Weiterverfolgung ist Folgendes erforderlich:**
- Prüfung der aktuellen Produktverfügbarkeit und des Zulassungsstatus in Deutschland
- Packungsbeilage (Warnhinweise, Gegenanzeigen) beschaffen und auswerten
- Detaillierte Mechanismusdaten (MOA) ergänzen
- Überwachungsplan für Hepatotoxizität, Pankreatitis, Lipide, Gerinnung und Überempfindlichkeit, mit Dosisanpassung bei älteren Patienten
- Empfehlung nur auf asparaginabhängige Subtypen beschränken; die übrigen vorhergesagten Indikationen (CLL/SLL, follikuläres Lymphom, cblE, Hodgkin-Lymphom, CML-Blastenphase) bleiben auf Hold

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die einzige erfasste Zulassung ist erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Die Zulassung ist jedoch als erloschen verzeichnet, und e“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Oncaspar (pegaspargase) prescribing information, Servier Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac7b6a6f-6ddb-48c6-8088-d8a8e3fea6ce) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Oncaspar als Zitat ergänzt | Belegten Abschnitt ergänzt | [Oncaspar — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/oncaspar-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

