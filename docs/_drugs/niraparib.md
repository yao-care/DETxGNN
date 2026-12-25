---
layout: default
title: Niraparib
parent: Nur Modellvorhersage (L5)
nav_order: 316
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
monitor_inn: "NIRAPARIB"
predicted_indications: ["epiglottis neoplasm", "cystic neoplasm", "benign neoplasm of hypopharynx", "benign neoplasm of tongue", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "tumor of testis and paratestis", "inner ear neoplasm", "pre-malignant neoplasm", "schwannoma of jugular foramen"]
description: "Niraparib: vorhergesagte neue Indikation Epiglottis neoplasm (Evidenzstufe L5). Ursprüngliche Indikation: Fallopian Tube Neoplasms"
---

# Niraparib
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

## Niraparib: Epiglottis neoplasm
{: .text-alpha }

## Zusammenfassung

Niraparib ist ein PARP-Inhibitor, der ursprünglich zur Behandlung von Tuben-, Peritoneal- und Ovarialkarzinomen sowie (in Kombination, als Akeega) des kastrationsresistenten Prostatakarzinoms zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **zystischer Neoplasie (Cystic Neoplasm)** wirksam sein könnte. Die Evidenz dafür stützt sich auf **3 klinische Studien** (davon nur eine laufende Phase-2-Studie mit relevanten Daten) und **10 Publikationen**, die überwiegend das Ovarial- und Endometriumkarzinom betreffen.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Fallopian Tube Neoplasms;Peritoneal Neoplasms;Ovarian Neoplasms; Prostatic Neoplasms, Castration-Resistant |
| Vorhergesagte neue Indikation | Epiglottis neoplasm |
| TxGNN-Vorhersagewert | 0.9999 |
| Evidenzgrad | L5 (vorläufig) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Niraparib (inoffizielle Übersetzung): „Niraparib ist ein Inhibitor der PARP-Enzyme, einschließlich PARP-1 und PARP-2, die eine Rolle bei der DNA-Reparatur spielen. In-vitro-Studien haben gezeigt, dass die durch Niraparib induzierte Zytotoxizität eine Hemmung der enzymatischen PARP-Aktivität und eine vermehrte Bildung von PARP-DNA-Komplexen umfassen kann, was zu DNA-Schäden, Apoptose und Zelltod führt.“ Englischer Originalwortlaut: "Niraparib is an inhibitor of PARP enzymes, including PARP-1 and PARP-2, that play a role in DNA repair. In vitro studies have shown that niraparib-induced cytotoxicity may involve inhibition of PARP enzymatic activity and increased formation of PARP-DNA complexes resulting in DNA damage, apoptosis, and cell death." ([DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d), Fassung vom 2026-07-28; abgerufen am 2026-11-19). Bekannt ist, dass Niraparib PARP1/2 hemmt und in Tumoren mit Defekten der homologen Rekombination (HRD) eine synthetische Letalität auslöst. Die Wirksamkeit bei Ovarialkarzinomen ist belegt.

Die Bezeichnung „zystische Neoplasie“ ist ein breiter Ontologiebegriff. Die zugeordnete Evidenz bezieht sich hauptsächlich auf seröse Ovarial- und Endometriumkarzinome, die den ursprünglichen Indikationen stark ähneln. Der Treffer ist daher teilweise ein Ontologie-Artefakt und kein klar abgegrenztes Repurposing-Signal. Die plausibelste Evidenz für eine neue Indikation ist die Phase-2-Studie zum serösen Endometriumkarzinom, das molekular dem hochgradig serösen Ovarialkarzinom ähnelt (Chromosomeninstabilität, Kopienzahlveränderungen, somatische Mutationen).

Die übrigen Top-10-Vorhersagen (z. B. Epiglottis-Neoplasie, gutartige Neoplasien von Zunge und Mundboden, Schwannom des Foramen jugulare) haben nur Modellgrundlage (L5), ohne Studien oder Literatur, und teils ohne mechanistische Begründung.

---

## Klinische Studienevidenz

| Studiennummer | Phase | Status | Teilnehmerzahl | Wichtigste Erkenntnisse |
|---------|------|------|------|---------|
| [NCT04716686](https://clinicaltrials.gov/study/NCT04716686) | Phase 2 | Rekrutierend | 83 | Niraparib-Monotherapie als Erhaltungs- und Rezidivtherapie beim serösen Endometriumkarzinom; Ergebnisse liegen noch nicht vor |
| [NCT04159155](https://clinicaltrials.gov/study/NCT04159155) | Phase 2/3 | Abgebrochen | 11 | Multi-Arm-Studie zur Erstlinien- und Erhaltungstherapie bei serösem/p53-mutiertem Endometriumkarzinom; wegen sehr geringer Teilnehmerzahl nicht aussagekräftig |
| [NCT05289648](https://clinicaltrials.gov/study/NCT05289648) | Frühe Phase 1 | Zurückgezogen | 0 | Präoperatives Niraparib bei hochgradigem Endometriumkarzinom; keine Teilnehmer, keine Evidenz |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Wichtigste Erkenntnisse |
|------|-----|------|------|---------|
| [40473279](https://pubmed.ncbi.nlm.nih.gov/40473279/) | 2025 | Studienprotokoll (Phase 2) | BMJ Open | Niraparib-Erhaltungstherapie beim fortgeschrittenen oder rezidivierenden uterinen serösen Karzinom |
| [41323499](https://pubmed.ncbi.nlm.nih.gov/41323499/) | 2025 | Genomprofilierung | Pathology Oncology Research | HRD-Profilierung (FoundationOne CDx) zur Steuerung der PARP-Inhibitor-Therapie beim hochgradig serösen Ovarialkarzinom |
| [42442041](https://pubmed.ncbi.nlm.nih.gov/42442041/) | 2026 | Real-World-Kohorte | Gynecologic Oncology | HRD-Testung bei BRCA1/2-Wildtyp-HGSC; MYC-Amplifikation als möglicher Surrogatmarker |
| [42157333](https://pubmed.ncbi.nlm.nih.gov/42157333/) | 2026 | Retrospektive Kohorte | Clinical Epigenetics | Nomogramm auf Basis der HRR-Genpromotor-Methylierung zur Vorhersage des PARPi-Ansprechens |
| [31466953](https://pubmed.ncbi.nlm.nih.gov/31466953/) | 2019 | Fallbericht | BMJ Case Reports | Niraparib-Erhaltungstherapie bei Ovarialkarzinom mit Hirnmetastasen |
| [34321239](https://pubmed.ncbi.nlm.nih.gov/34321239/) | 2021 | Präklinisch | Cancer Research | Verlust der RAD51C-Promotormethylierung verursacht PARPi-Resistenz beim HGSC |
| [41520277](https://pubmed.ncbi.nlm.nih.gov/41520277/) | 2026 | Präklinisch | Cancer Biology & Therapy | Carboplatin plus PARPi in HGSC-Sphäroiden und -Organoiden |
| [41465250](https://pubmed.ncbi.nlm.nih.gov/41465250/) | 2025 | Präklinisch | Int J Mol Sci | Proteomanalyse der polypharmakologischen Effekte von PARP-Inhibitoren |
| [41214101](https://pubmed.ncbi.nlm.nih.gov/41214101/) | 2025 | Präklinisch | Scientific Reports | Claudin-4 als Regulator von Genomstabilität und Immunevasion beim HGSC |
| [40702505](https://pubmed.ncbi.nlm.nih.gov/40702505/) | 2025 | Bioinformatik | J Ovarian Research | Stammzellbasierte Subtypen und Prognosemodell beim HGSOC |

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004249 | Zejula | niraparib (tosilate monohydrate) | Fallopian Tube Neoplasms; Peritoneal Neoplasms; Ovarian Neoplasms | Gültig |
| EMEA/H/C/005932 | Akeega | abiraterone acetate; niraparib (tosilate monohydrate) | Prostatic Neoplasms, Castration-Resistant | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-niraparib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Zejula übernommen (EMA-Produktnummer EMEA/H/C/004249), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Zejula wird angewendet:
> • als Monotherapie zur Erhaltungstherapie bei erwachsenen Patientinnen mit fortgeschrittenem epithelialem (FIGO-Stadien III und IV) high-grade Karzinom der Ovarien, der Tuben oder mit primärem Peritonealkarzinom, die nach einer Platin-basierten Erstlinien-Chemotherapie ein Ansprechen (komplett oder partiell) haben.
> • als Monotherapie zur Erhaltungstherapie bei erwachsenen Patientinnen mit Rezidiv eines Platin-sensiblen, high-grade serösen epithelialen Karzinoms der Ovarien, der Tuben oder mit primärem Peritonealkarzinom, die sich nach einer Platin-basierten Chemotherapie in Remission (komplett oder partiell) befinden.

Quelle: [Zejula — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/zejula-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004249; Fachinformation aktualisiert am 10/06/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-niraparib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (PARP-Inhibitor) |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten (in der Literatur: Risiko für Myelosuppression und myelodysplastisches Syndrom bei Langzeitanwendung) |
| Emetogenitätsklassifikation | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Blutbild, Leber- und Nierenfunktion |
| Handhabungsschutz | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** Insgesamt wurden 100 Wechselwirkungen erfasst. Als **schwerwiegend (Major)** eingestuft sind u. a. **Deferipron** und **Samarium-(153Sm)-Lexidronam**. Zahlreiche **moderate** Wechselwirkungen betreffen u. a. Acetylsalicylsäure, Apixaban, Abciximab, Alteplase, Cilostazol, Dipyridamol, Bivalirudin sowie radioaktive Arzneimittel (Iobenguan I-131, Ibritumomab tiuxetan, Tositumomab, Strontium-89-chlorid). Insbesondere die Kombination mit Antikoagulanzien und Thrombozytenaggregationshemmern sowie mit knochenmarksuppressiven Substanzen erfordert Vorsicht.

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation beachten.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Der TxGNN-Wert ist sehr hoch, die Evidenz stützt jedoch keine eindeutig neue Indikation: Die einzige relevante Studie (Phase 2, seröses Endometriumkarzinom) rekrutiert noch ohne Ergebnisse, und der Treffer „zystische Neoplasie“ ist teilweise ein Ontologie-Artefakt, das stark mit den bereits zugelassenen Ovarialindikationen überlappt. Die Sicherheitsdaten aus der Fachinformation fehlen, sodass keine Sicherheitsprüfung möglich ist.

<!-- review:begin de-lic-20261106-niraparib-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Zudem sind beide deutschen Zulassungen aufgehoben, und die Sicherheitsdaten aus der Fachinformation fehlen, sodass keine Sicherheitsprüfung möglich ist.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-niraparib-1 -->

**Für das weitere Vorgehen sind erforderlich:**
- Fachinformation des BfArM (Warnhinweise, Gegenanzeigen) beschaffen und auswerten
- Daten zum Wirkmechanismus (z. B. über DrugBank) ergänzen
- Ergebnisse der Studie NCT04716686 abwarten und bewerten
- Klärung, welche konkrete Erkrankung hinter dem Begriff „zystische Neoplasie“ steht, und Abgrenzung von den bestehenden Ovarialindikationen
- Klärung des regulatorischen Status (Gründe für die Aufhebung der Zulassungen)

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem sind beide deutschen Zulassungen aufgehoben, und d“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Zejula (niraparib) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7f675e2-159c-490c-b6f4-3f16d9492b7d) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Zejula als Zitat ergänzt | Belegten Abschnitt ergänzt | [Zejula — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/zejula-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

