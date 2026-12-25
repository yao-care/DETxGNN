---
layout: default
title: Pretomanid
parent: Nur Modellvorhersage (L5)
nav_order: 371
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Pretomanid: vorhergesagte neue Indikation Candidiasis (Evidenzstufe L5). Ursprüngliche Indikation: Multiresistente Tuberkulose"
monitor_inn: "PRETOMANID"
predicted_indications: ["candidiasis", "leprosy", "coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery"]
---

# Pretomanid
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

## Pretomanid: Von multiresistenter Tuberkulose zu Candidiasis
{: .text-alpha }

## Zusammenfassung in einem Satz

Pretomanid ist ein Nitroimidazooxazin-Antibiotikum, das ursprünglich zur Behandlung der multiresistenten Tuberkulose eingesetzt wird.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Candidiasis** voraus (höchster Score), jedoch liegen dafür **keine klinischen Studien** und **keine Publikationen** vor. Die Vorhersage beruht ausschließlich auf einem Graphenmodell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Multiresistente Tuberkulose |
| Vorhergesagte neue Indikation | Candidiasis |
| TxGNN-Vorhersagewert | 0,9969 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut den Abschnitten „Mechanism of Action“ und „Microbiology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pretomanid (inoffizielle Übersetzung): „Pretomanid ist ein antimykobakterieller Wirkstoff aus der Klasse der Nitroimidazooxazine. […] Pretomanid Tablette ist ein antimykobakterieller Wirkstoff aus der Klasse der Nitroimidazooxazine. Pretomanid tötet sich aktiv replizierende M. tuberculosis ab, indem es die Mykolsäure-Biosynthese hemmt und dadurch die Zellwandbildung blockiert. Unter anaeroben Bedingungen wirkt Pretomanid gegen sich nicht replizierende Bakterien nach Freisetzung von Stickstoffmonoxid als Atemgift.“ Englischer Originalwortlaut: "Pretomanid is a nitroimidazooxazine antimycobacterial drug. […] Pretomanid Tablet is a nitroimidazooxazine antimycobacterial drug. Pretomanid kills actively replicating M. tuberculosis by inhibiting mycolic acid biosynthesis, thereby blocking cell wall production. Under anaerobic conditions, against non-replicating bacteria, pretomanid acts as a respiratory poison following nitric oxide release." ([DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3), Fassung vom 2024-11-15; abgerufen am 2026-11-20). Aus der Fachliteratur ist bekannt: Pretomanid ist ein Prodrug, das von der Deazaflavin-abhängigen Nitroreduktase (Ddn) von *Mycobacterium tuberculosis* aktiviert wird. Unter anaeroben Bedingungen setzt es Stickstoffmonoxid und reaktive Stickstoffspezies frei und hemmt in replizierenden Bakterien die Mykolsäuresynthese.

**Ehrliche Bewertung:** Für Candidiasis besteht kein etablierter mechanistischer Zusammenhang. Pilze wie *Candida* besitzen den Ddn/F420-abhängigen Aktivierungsweg nicht, daher ist eine antimykotische Wirkung nicht zu erwarten. Der hohe TxGNN-Wert (0,9969) ist eine rein graphbasierte Vorhersage ohne gestützte Studien oder Literatur.

Weitere vorhergesagte Indikationen (zur Einordnung):
- **Lepra** (Score 0,9927): mechanistisch plausibel, aber unbewiesen, da *M. leprae* nah mit *M. tuberculosis* verwandt ist. Unklar ist jedoch, ob *M. leprae* wegen starken Genomzerfalls ein funktionsfähiges Ddn/F420-System besitzt. Dies ist die biologisch am ehesten nachvollziehbare Vorhersage (Evidenzstufe L4, Einstufung „Forschungsfrage“).
- **Koronare Herzkrankheit, Myokardischämie, anomaler Abgang der linken Koronararterie aus der Pulmonalarterie** (Scores 0,9925, 0,9917 bzw. 0,9908): kein glaubwürdiger mechanistischer Zusammenhang; vermutlich Artefakte der Graphnähe.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für Candidiasis ist derzeit keine zugehörige Literatur verfügbar.

Zur Einordnung: Für die zweitplatzierte Vorhersage Lepra wurden 8 Publikationen abgerufen, die jedoch alle die medikamentenresistente Tuberkulose betreffen und Lepra nicht behandeln. Eine Auswahl:

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [41263908](https://pubmed.ncbi.nlm.nih.gov/41263908/) | 2025 | Review | Archives of Microbiology | Umfassender Überblick zu Pretomanid bei medikamentenresistenter Lungentuberkulose (BPaL-Regime) |
| [41876996](https://pubmed.ncbi.nlm.nih.gov/41876996/) | 2026 | Kohorte | BMC Infectious Diseases | Wirksamkeit und Sicherheit von BPaLM bei resistenter TB in Äthiopien (retrospektive Multicenter-Studie) |
| [41080099](https://pubmed.ncbi.nlm.nih.gov/41080099/) | 2025 | Kohorte | Pan African Medical Journal | Behandlungsergebnisse unter BPaL/BPaLM in Südostnigeria |
| [41354901](https://pubmed.ncbi.nlm.nih.gov/41354901/) | 2025 | Kohorte | Communications Medicine | Genomsequenzierung zum Nachweis extensiv resistenter TB in Äthiopien |
| [37291443](https://pubmed.ncbi.nlm.nih.gov/37291443/) | 2023 | Präklinisch | AAPS PharmSciTech | Inhalative Zusatztherapie mit Pretomanid-Analoga bei MDR-TB |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005167 | Dovprela (previously Pretomanid FGK) | pretomanid | Tuberculosis, Multidrug-Resistant | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-pretomanid-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Dovprela (previously Pretomanid FGK) übernommen (EMA-Produktnummer EMEA/H/C/005167), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Dovprela wird angewendet in Kombination mit Bedaquilin, Linezolid und Moxifloxacin zur Behandlung von
> - Erwachsenen mit pulmonaler Tuberkulose (TB) durch Mycobacterium tuberculosis mit Resistenz gegen Rifampicin, mit oder ohne Resistenz gegen Isoniazid.

Quelle: [Dovprela (previously Pretomanid FGK) — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dovprela-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005167; Fachinformation aktualisiert am 14/10/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pretomanid-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen** (14 Einträge gefunden, davon 7 als „Major“ eingestuft):

- **Schwerwiegend (Major):** Dexamethason, Lumacaftor, Apalutamid, Dabrafenib, Mitotan, Lorlatinib, Enzalutamid
- **Moderat:** Empagliflozin, Sitagliptin, Somatropin, Somatrem, Baricitinib, Clofarabin, Methotrexat

Für Warnhinweise und Gegenanzeigen siehe die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage für Candidiasis beruht allein auf dem Modell (Evidenzstufe L5). Es gibt weder Studien noch Literatur, und der bekannte Wirkmechanismus von Pretomanid spricht gegen eine Wirkung auf Pilze.

<!-- review:begin de-lic-20261106-pretomanid-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Es gibt weder Studien noch Literatur, und der bekannte Wirkmechanismus von Pretomanid spricht gegen eine Wirkung auf Pilze. Zudem ist die einzige deutsche Zulassung erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pretomanid-1 -->

**Für eine Weiterverfolgung sind folgende Schritte nötig:**
- Prüfung, ob die Fachinformation (Warnhinweise, Gegenanzeigen) vorliegt; diese Sicherheitsdaten fehlen derzeit und blockieren die Sicherheitsprüfung
- Vollständige Mechanismusdaten (MOA) aus DrugBank
- Falls Interesse besteht, eher die Hypothese **Lepra** präklinisch prüfen (z. B. Analyse des F420-Wegs in *M. leprae*, Maus-Fußballen-Modell)
- Für Candidiasis: In-vitro-Empfindlichkeitstests an *Candida*-Stämmen, um die Hypothese überhaupt zu stützen

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem ist die einzige deutsche Zulassung erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: pretomanid prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1906fc9-cb3c-4e13-8a4a-da76100c1bf3) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Dovprela (previously Pretomanid FGK) als Zitat ergänzt | Belegten Abschnitt ergänzt | [Dovprela (previously Pretomanid FGK) — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dovprela-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

