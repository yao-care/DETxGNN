---
layout: default
title: Trabectedin
parent: Nur Modellvorhersage (L5)
nav_order: 476
evidence_level: L5
indication_count: 1
last_modified_at: 2026-12-25
description: "Trabectedin: vorhergesagte neue Indikation Weibliches Mammakarzinom (Evidenzstufe L5). Ursprüngliche Indikation: Sarkom"
monitor_inn: "TRABECTEDIN"
predicted_indications: ["female breast carcinoma"]
---

# Trabectedin
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **1** 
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

## Trabectedin: Mammakarzinom der Frau
{: .text-alpha }

## Zusammenfassung

Trabectedin ist ein aus einer Meeresseescheide gewonnenes Zytostatikum, das ursprünglich zur Behandlung von Weichteilsarkomen und Ovarialkarzinomen zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **weiblichem Mammakarzinom** wirksam sein könnte, wobei **1 klinische Studie** und **20 Publikationen** diese Richtung stützen (darunter mehrere Phase-2-Studien zum Mammakarzinom).

---

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Sarkom; Ovarialkarzinom |
| Vorhergesagte neue Indikation | Weibliches Mammakarzinom |
| TxGNN-Vorhersagewert | 0,9973 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Trabectedin (inoffizielle Übersetzung): „Trabectedin ist ein alkylierender Wirkstoff, der in der kleinen Furche der DNA an Guaninreste bindet, Addukte bildet und zu einer Biegung der DNA-Helix in Richtung der großen Furche führt. Die Adduktbildung löst eine Kaskade von Ereignissen aus, die die nachfolgende Aktivität DNA-bindender Proteine, einschließlich einiger Transkriptionsfaktoren, sowie DNA-Reparaturwege beeinträchtigen kann, was zu einer Störung des Zellzyklus und letztlich zum Zelltod führt.“ Englischer Originalwortlaut: "Trabectedin is an alkylating drug that binds guanine residues in the minor groove of DNA, forming adducts and resulting in a bending of the DNA helix towards the major groove. Adduct formation triggers a cascade of events that can affect the subsequent activity of DNA binding proteins, including some transcription factors, and DNA repair pathways, resulting in perturbation of the cell cycle and eventual cell death." ([DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea), Fassung vom 2026-06-29; abgerufen am 2026-11-19). Der folgende Mechanismus stammt aus der Fachliteratur: Trabectedin bindet an die kleine Furche der DNA und bildet Addukte. Dadurch entstehen über die transkriptionsgekoppelte Nukleotidexzisionsreparatur DNA-Doppelstrangbrüche. Zusätzlich beeinflusst es das Tumormikromilieu, etwa durch die Verringerung tumorassoziierter Makrophagen.

Tumoren mit Defekten der homologen Rekombination, zum Beispiel BRCA1/2-mutiertes Mammakarzinom, dürften besonders empfindlich reagieren. Die Wirksamkeit bei Sarkom und Ovarialkarzinom ist belegt, und beide Tumorarten sowie das Mammakarzinom teilen Reparaturdefekt-Biologie, die für Trabectedin relevant ist.

Präklinisch gibt es Hinweise auf Synergie mit IL-12 beim triple-negativen Mammakarzinom. Klinisch wurden in Phase-2-Studien Aktivitäten bei Patientinnen mit Anthrazyklin- und Taxan-vorbehandeltem metastasiertem Mammakarzinom berichtet. Der hohe TxGNN-Wert passt zu dieser Biologie.

---

## Klinische Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT00786838](https://clinicaltrials.gov/study/NCT00786838) | Phase 2 | Abgeschlossen | 76 | Untersuchung der Wirkung einer Einzeldosis Trabectedin auf das QT-Intervall im EKG bei fortgeschrittenen soliden Tumoren; liefert Sicherheitsdaten, keine direkten Wirksamkeitsdaten beim Mammakarzinom |

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [25239225](https://pubmed.ncbi.nlm.nih.gov/25239225/) | 2014 | Phase-2-Studie (randomisiert) | Clin Breast Cancer | Trabectedin als Monotherapie bei fortgeschrittenem Mammakarzinom nach Anthrazyklin und Taxan; Vergleich zweier Applikationsschemata |
| [24692579](https://pubmed.ncbi.nlm.nih.gov/24692579/) | 2014 | Phase-2-Studie | Ann Oncol | Aktivität bei Keimbahn-BRCA1/2-mutiertem metastasiertem Mammakarzinom |
| [27266804](https://pubmed.ncbi.nlm.nih.gov/27266804/) | 2016 | Phase-2-Studie | Clin Breast Cancer | Trabectedin bei HR-positivem, HER2-negativem Mammakarzinom in Abhängigkeit von der XPG-Expression |
| [26592307](https://pubmed.ncbi.nlm.nih.gov/26592307/) | 2016 | Übersichtsarbeit | Expert Opin Investig Drugs | Trabectedin beim Mammakarzinom; Wirkung auf Transkription und tumorassoziierte Makrophagen |
| [27710871](https://pubmed.ncbi.nlm.nih.gov/27710871/) | 2016 | Übersichtsarbeit | Cancer Treat Rev | Trabectedin als Chemotherapieoption bei BRCA-Defizienz |
| [19114300](https://pubmed.ncbi.nlm.nih.gov/19114300/) | 2009 | Phase-1-Studie | Eur J Cancer | Trabectedin plus Doxorubicin bei Weichteilsarkom und fortgeschrittenem Mammakarzinom (Verträglichkeit und Pharmakokinetik) |
| [18410797](https://pubmed.ncbi.nlm.nih.gov/18410797/) | 2008 | Übersichtsarbeit | Semin Oncol | Neue Substanzen beim anthrazyklin- und taxanrefraktären metastasierten Mammakarzinom |
| [39777457](https://pubmed.ncbi.nlm.nih.gov/39777457/) | 2025 | Präklinisch | Cancer Immunol Res | Trabectedin verstärkt die Antitumorwirkung von IL-12 beim triple-negativen Mammakarzinom |
| [24941346](https://pubmed.ncbi.nlm.nih.gov/24941346/) | 2014 | Präklinisch | Eur Cytokine Netw | Antiangiogene Effekte auf Mammakarzinomzellen |
| [23792433](https://pubmed.ncbi.nlm.nih.gov/23792433/) | 2013 | Präklinisch | Toxicol Lett | Unterschiedliche Apoptoseinduktion in MCF-7- und MDA-MB-453-Zellen |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000773 | Yondelis | trabectedin | Ovarian Neoplasms; Sarcoma | Gültig |
| EMEA/H/C/006433 | Trabectedin Accord | trabectedin | Sarcoma; Ovarian Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-trabectedin-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Trabectedin Accord übernommen (EMA-Produktnummer EMEA/H/C/006433), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Trabectedin Accord wird angewendet bei Erwachsenen zur Behandlung des fortgeschrittenen Weichteilsarkoms nach Versagen von Anthrazyklinen und Ifosfamid bzw. bei Patienten, bei denen sich die Anwendung dieser Mittel nicht eignet. Die Wirksamkeitsdaten basieren vorwiegend auf Patienten mit Liposarkom und Leiomyosarkom.

Quelle: [Trabectedin Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/trabectedin-accord-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006433; Fachinformation aktualisiert am 25/03/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-trabectedin-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Klassisches Zytostatikum (DNA-bindende Substanz marinen Ursprungs) |
| Myelosuppressionsrisiko | Hoch (laut Literatur Neutropenie Grad 3–4 bei etwa 50 % und Thrombozytopenie bei etwa 20 % der Patienten) |
| Emetogenitätsklassifikation | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Blutbild mit Differenzialblutbild, Leberwerte (hepatische Toxizität laut Literatur), Nierenfunktion; QT-Intervall im Rahmen der Sicherheitsbewertung |
| Schutzmaßnahmen bei der Handhabung | Vorschriften für den Umgang mit zytotoxischen Arzneimitteln einhalten |

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** In den zusammengestellten Daten sind 100 Wechselwirkungen erfasst. Als schwerwiegend (Major) eingestuft ist **Clarithromycin**. Als moderat eingestuft sind u. a. Aprepitant, Dexamethasone, Cimetidin, Metronidazol, Levofloxacin, Miconazol, Simvastatin, Rosuvastatin, Pioglitazon, Rosiglitazon, Bupropion, Naltrexon und Minocyclin.
- **QT-Intervall:** Eine abgeschlossene Studie (NCT00786838; PMID 21739119) hat die Wirkung auf das QT-Intervall untersucht.

Zu Warnhinweisen und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Es gibt Phase-2-Daten beim Mammakarzinom (u. a. BRCA-mutierte und vorbehandelte Patientinnen) und ein plausibles Wirkprinzip. Es fehlen jedoch Phase-3-Belege, und die Sicherheitsprüfung anhand der Fachinformation ist noch nicht möglich.

<!-- review:begin de-lic-20261106-trabectedin-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Es fehlen jedoch Phase-3-Belege, die in Deutschland eingetragenen Zulassungen sind erloschen, und die Sicherheitsprüfung anhand der Fachinformation ist noch nicht möglich.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-trabectedin-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Fachinformation (Warnhinweise und Gegenanzeigen) beim BfArM beschaffen und auswerten
- Detaillierte Wirkmechanismus-Daten (z. B. aus DrugBank) ergänzen
- Ergebnisse der Phase-2-Studien beim Mammakarzinom (insbesondere BRCA-mutierte Subgruppe) im Detail prüfen
- Kontrollierte Studien in definierten Subgruppen (z. B. BRCA1/2-Mutation, HR-Defizienz) planen
- Management der Myelosuppression und Lebertoxizität sowie Wechselwirkungsmanagement (insbesondere CYP3A4-Hemmer wie Clarithromycin) planen

<!-- review:begin de-lic-20261106-trabectedin-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klären, warum die Zulassungen in Deutschland erloschen sind und ob eine Wiederzulassung oder ein anderer Zugangsweg möglich ist / Kontrollierte Studien in definierten Subgruppen (z.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-trabectedin-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „die in Deutschland eingetragenen Zulassungen sind erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Klären, warum die Zulassungen in Deutschland erloschen sind und ob eine Wiederzulassung oder ein anderer Zugangsweg möglich ist“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Evdi (trabectedin) prescribing information, Apotex Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c1d50f5c-4202-27f3-4798-a9708114ddea) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Trabectedin Accord als Zitat ergänzt | Belegten Abschnitt ergänzt | [Trabectedin Accord — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/trabectedin-accord-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

