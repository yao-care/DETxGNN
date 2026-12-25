---
layout: default
title: Cabazitaxel
parent: Nur Modellvorhersage (L5)
nav_order: 88
evidence_level: L5
indication_count: 10
monitor_inn: "CABAZITAXEL"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin d disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "HIV infectious disease", "hyperthyroidism", "neuroblastoma", "rheumatoid arthritis"]
last_modified_at: 2026-12-25
description: "Cabazitaxel: vorhergesagte neue Indikation Weibliches Mammakarzinom (female breast carcinoma) (Evidenzstufe L5). Ursprüngliche Indikation: Prostatakarzinom (Prostatic Neoplasms)"
---

# Cabazitaxel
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

## Cabazitaxel: Mikrotubuli-stabilisierendes Taxan → weibliches Mammakarzinom (female breast carcinoma)
{: .text-alpha }

## Zusammenfassung

Cabazitaxel ist ein halbsynthetisches Taxan, das nach den lokalen Zulassungsdaten beim Prostatakarzinom, einschließlich des kastrationsresistenten Prostatakarzinoms, angewendet wird.
Das TxGNN-Modell sagt voraus, dass es auch beim **weiblichen Mammakarzinom (female breast carcinoma)** wirksam sein könnte.
Dazu liegen in den zusammengestellten Daten **keine registrierten klinischen Studien** und **20 Publikationen** vor, darunter zwei randomisierte Phase-II-Publikationen (GENEVIEVE).

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Prostatakarzinom (Prostatic Neoplasms); kastrationsresistentes Prostatakarzinom |
| Vorhergesagte neue Indikation | Weibliches Mammakarzinom (female breast carcinoma) |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Proceed with Guardrails |

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Cabazitaxel (inoffizielle Übersetzung): „Cabazitaxel ist ein Mikrotubuli-Inhibitor. Cabazitaxel bindet an Tubulin und fördert dessen Zusammenlagerung zu Mikrotubuli, während es gleichzeitig deren Zerfall hemmt. Dies führt zur Stabilisierung der Mikrotubuli, was eine Hemmung der mitotischen und interphasischen Zellfunktionen zur Folge hat.“ Englischer Originalwortlaut: "Cabazitaxel is a microtubule inhibitor. Cabazitaxel binds to tubulin and promotes its assembly into microtubules while simultaneously inhibiting disassembly. This leads to the stabilization of microtubules, which results in the inhibition of mitotic and interphase cellular functions." ([DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa), Fassung vom 2025-10-07; abgerufen am 2026-11-20). Bekannt ist: Cabazitaxel ist ein halbsynthetisches Taxan, das Mikrotubuli stabilisiert und die Dynamik der mitotischen Spindel hemmt. Das Mammakarzinom gilt als taxansensitive Erkrankung, weshalb der Mechanismus plausibel ist.

Cabazitaxel ist zudem ein schwaches Substrat von P-Glykoprotein. Dadurch könnte es auch in Tumoren wirken, die gegen Paclitaxel oder Docetaxel resistent sind. Eine randomisierte Phase-II-Studie (GENEVIEVE) verglich Cabazitaxel mit Paclitaxel in der neoadjuvanten Therapie des HER2-negativen Mammakarzinoms und stützt die klinische Machbarkeit. Ein klarer Wirksamkeitsvorteil lässt sich aus den vorliegenden Titeln und Auszügen jedoch nicht ableiten.

## Evidenzlevel

Die GENEVIEVE-Studie (PMID 28768217, Langzeitdaten PMID 38663168) untersucht das Mammakarzinom direkt. Es handelt sich um eine Phase-II-Studie; die Evidenz wird daher als L2 eingestuft.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [28768217](https://pubmed.ncbi.nlm.nih.gov/28768217/) | 2017 | RCT | Eur J Cancer | GENEVIEVE: randomisierte Phase-II-Studie, Cabazitaxel vs. wöchentliches Paclitaxel (neoadjuvant) bei triple-negativem oder Luminal-B/HER2-negativem Mammakarzinom; Endpunkt pathologische Komplettremission |
| [38663168](https://pubmed.ncbi.nlm.nih.gov/38663168/) | 2024 | RCT | ESMO Open | Langzeitergebnisse von GENEVIEVE; frühere Unterschiede bei der pCR-Rate, Auswirkungen auf das Langzeitergebnis wurden untersucht |
| [21339064](https://pubmed.ncbi.nlm.nih.gov/21339064/) | 2011 | Phase I/II | Eur J Cancer | Cabazitaxel plus Capecitabin bei metastasiertem Mammakarzinom nach Anthrazyklin und Taxan; MTD, Sicherheit, Pharmakokinetik und Aktivität |
| [21076710](https://pubmed.ncbi.nlm.nih.gov/21076710/) | 2010 | Review | Drugs Today | Cabazitaxel als neues Taxan mit günstigem pharmakokinetischem und Sicherheitsprofil und geringerer P-gp-vermittelter Resistenz; Neutropenie und Neuropathie als häufigste Nebenwirkungen |
| [25416788](https://pubmed.ncbi.nlm.nih.gov/25416788/) | 2015 | Review | Mol Cancer Ther | Resistenzmechanismen, u. a. in MCF-7-Brustkrebszellen; geringere Kreuzresistenz als bei Paclitaxel und Docetaxel |
| [33753567](https://pubmed.ncbi.nlm.nih.gov/33753567/) | 2021 | Präklinisch | J Immunother Cancer | Cabazitaxel wirkt auf Makrophagen und verbessert die CD47-gerichtete Immuntherapie beim triple-negativen Mammakarzinom |
| [30529259](https://pubmed.ncbi.nlm.nih.gov/30529259/) | 2019 | Präklinisch | J Control Release | Cabazitaxel-beladene Nanopartikel in einem Patienten-Xenograft-Modell des Mammakarzinoms; bessere Wirksamkeit als freies Arzneimittel |
| [30521787](https://pubmed.ncbi.nlm.nih.gov/30521787/) | 2019 | Präklinisch | Chem Phys Lipids | Cabazitaxel und Thymochinon in Lipospheren als synergistische Kombination bei Brustkrebs |
| [28504249](https://pubmed.ncbi.nlm.nih.gov/28504249/) | 2017 | Präklinisch | Acta Pharmacol Sin | Cabazitaxel-beladene polymere Mizellen gegen Metastasierung bei Brustkrebs |
| [33360926](https://pubmed.ncbi.nlm.nih.gov/33360926/) | 2021 | Präklinisch | Colloids Surf B | Cabazitaxel-beladene NLCs an Brustkrebs-Zelllinien |

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002018 | Jevtana | cabazitaxel | Prostatic Neoplasms | Gültig |
| EMEA/H/C/005178 | Cabazitaxel Accord | cabazitaxel | Prostatic Neoplasms, Castration-Resistant | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lsmpc-20261225-cabazitaxel-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Cabazitaxel Accord übernommen (EMA-Produktnummer EMEA/H/C/005178), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Cabazitaxel Accord ist in Kombination mit Prednison oder Prednisolon zur Behandlung von erwachsenen Patienten mit metastasiertem kastrationsresistentem Prostatakarzinom angezeigt, die mit einem Docetaxel-basierten Therapieschema vorbehandelt sind (siehe Abschnitt 5.1).

Quelle: [Cabazitaxel Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cabazitaxel-accord-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005178; Fachinformation aktualisiert am 20/10/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-cabazitaxel-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Konventionelles Zytostatikum (Taxan, Mikrotubuli-Stabilisator) |
| Myelosuppressionsrisiko | Hoch (Neutropenie ist laut Literatur eine der häufigsten Nebenwirkungen) |
| Emetogenität | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Großes Blutbild mit Differenzialblutbild, Leber- und Nierenfunktion |
| Schutzmaßnahmen bei der Handhabung | Vorschriften für den Umgang mit zytotoxischen Arzneimitteln sind einzuhalten |

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: Die Abfrage ergab 100 Einträge. Als bedeutsam (Major) eingestuft sind Deferipron und Samarium (153Sm) Lexidronam. Mäßige Wechselwirkungen (Moderate) bestehen u. a. mit Aprepitant, Clarithromycin, Clotrimazol, Metronidazol, Miconazol, Rosuvastatin, Simvastatin, Ticagrelor, Cobicistat, Deferasirox und Chloroquin.
- Weitere Sicherheitsinformationen bitte der Fachinformation entnehmen.

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Mit einer randomisierten Phase-II-Studie samt Langzeitdaten zum Mammakarzinom ist die Evidenz auf Phase-2-Niveau plausibel, aber ein klarer Wirksamkeitsvorteil gegenüber Paclitaxel ist nicht belegt. Registrierte klinische Studien fehlen.

**Für das weitere Vorgehen werden benötigt:**
- Auswertung der Ergebnisse von GENEVIEVE (pCR, Langzeitüberleben) im Vergleich zur Standardtherapie
- Detaillierte Mechanismusdaten (MOA)
- Warnhinweise und Gegenanzeigen aus der Fachinformation des BfArM
- Sicherheitsüberwachungsplan, insbesondere zur Myelosuppression

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-20 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Cabazitaxel Accord als Zitat ergänzt | Belegten Abschnitt ergänzt | [Cabazitaxel Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cabazitaxel-accord-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

