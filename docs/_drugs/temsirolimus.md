---
layout: default
title: Temsirolimus
parent: Nur Modellvorhersage (L5)
nav_order: 452
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
monitor_inn: "TEMSIROLIMUS"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
description: "Temsirolimus: vorhergesagte neue Indikation Liposarkom (liposarcoma) (Evidenzstufe L5). Ursprüngliche Indikation: Carcinoma, Renal Cell"
---

# Temsirolimus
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

## Temsirolimus: Liposarkom (liposarcoma)
{: .text-alpha }

## Zusammenfassung

Temsirolimus ist ein mTOR-Inhibitor, der ursprünglich zur Behandlung des Nierenzellkarzinoms und des Mantelzell-Lymphoms zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei **Liposarkom** wirksam sein könnte.
Dafür liegen derzeit **2 klinische Studien** (beide nicht liposarkomspezifisch) und **1 Publikation** (Übersichtsarbeit) vor.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Carcinoma, Renal Cell;Lymphoma, Mantle-Cell |
| Vorhergesagte neue Indikation | Liposarkom (liposarcoma) |
| TxGNN-Vorhersagewert | 0.9954 |
| Evidenzstufe | L5 (laut Datenbasis; siehe Hinweis unten) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

*Hinweis zur Evidenzstufe:* In den für diesen Bericht zusammengestellten Daten ist L2 vergeben. Die beiden Studien sind jedoch nicht liposarkomspezifisch (Phase I/II bzw. Phase II, Kombinationstherapien, kleine Fallzahlen). Es gibt keine abgeschlossene, auf Liposarkom bezogene Phase-2/3-RCT. Streng nach den Regeln wäre die Evidenz für diese Indikation eher als schwach einzustufen (nahe L4/L5). Deshalb lautet die Empfehlung Hold.

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Temsirolimus (inoffizielle Übersetzung): „Temsirolimus ist ein Inhibitor von mTOR (mammalian target of rapamycin). Temsirolimus bindet an ein intrazelluläres Protein (FKBP-12), und der Protein-Arzneimittel-Komplex hemmt die Aktivität von mTOR, das die Zellteilung steuert. Die Hemmung der mTOR-Aktivität führte in behandelten Tumorzellen zu einem Wachstumsstillstand in der G1-Phase.“ Englischer Originalwortlaut: "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), Fassung vom 2020-03-30; abgerufen am 2026-11-19). Temsirolimus gehört jedoch zur Klasse der mTOR-Inhibitoren: Es bindet an FKBP12 und hemmt dadurch mTORC1. Dies ist eine Einordnung aus allgemeinem Wissen über die Wirkstoffklasse, nicht aus den kompilierten Daten.

Der PI3K/AKT/mTOR-Signalweg ist in Weichteilsarkomen häufig aktiviert, einschließlich des Liposarkoms. Besonders gut differenzierte und entdifferenzierte Subtypen mit MDM2/CDK4-Amplifikation zeigen eine Abhängigkeit von diesem Signalweg. Eine mTOR-Hemmung ist daher biologisch nachvollziehbar, und der hohe TxGNN-Wert passt dazu.

Der Wert ist allerdings eine rechnerische Vorhersage und kein klinischer Beleg. Die ursprünglichen Indikationen (Nierenzellkarzinom, Mantelzell-Lymphom) betreffen andere Tumorentitäten. Die Übertragbarkeit beruht allein auf dem gemeinsamen Signalweg.

Weitere vorhergesagte Indikationen sind das ovarielle myxoide Liposarkom (0.9947) und das Vulvasarkom (0.9909). Für beide gibt es keine Studien oder Publikationen. Beim myxoiden Liposarkom ist zudem die mTOR-Abhängigkeit weniger gut belegt, da es typischerweise durch die FUS-DDIT3-Fusion getrieben wird.

---

## Klinische Studienevidenz

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/2 | Abgeschlossen | 24 | Temsirolimus plus liposomales Doxorubicin bei fortgeschrittenen Weichteil- und Knochensarkomen. Ziel war ein sicheres Dosierschema, sekundär die Wirksamkeit. Nicht liposarkomspezifisch, kleine Fallzahl. |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | Abgeschlossen | 46 | Cixutumumab (IGF-1R-Antikörper) plus Temsirolimus bei pädiatrischen Patienten mit rezidivierten/refraktären Sarkomen bzw. soliden Tumoren. Übertragbarkeit auf erwachsene Liposarkom-Patienten indirekt, Beitrag von Temsirolimus nicht isolierbar. |

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Übersichtsarbeit | Bulletin du cancer | Zielgerichtete Therapien bei seltenen Bindegewebstumoren und Sarkomen, gegliedert nach sechs molekularen Subgruppen. Keine spezifischen Daten zu Temsirolimus bei Liposarkom im vorliegenden Auszug. |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000799 | Torisel | temsirolimus | Carcinoma, Renal Cell; Lymphoma, Mantle-Cell | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-temsirolimus-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung ist gültig. Es gibt derzeit 1 gültige Zulassung (von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-temsirolimus-2 -->

---

<!-- review:begin de-lsmpc-20261225-temsirolimus-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Torisel übernommen (EMA-Produktnummer EMEA/H/C/000799), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Nierenzellkarzinom
> Torisel ist angezeigt zur first-line-Behandlung des fortgeschrittenen Nierenzellkarzinoms (renal cell carcinoma, RCC) bei erwachsenen Patienten, die mindestens 3 von 6 prognostischen Risikofaktoren aufweisen (siehe Abschnitt 5.1).

Quelle: [Torisel — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/torisel-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000799; Fachinformation aktualisiert am 08/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-temsirolimus-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (mTOR-Inhibitor), kein klassisches Zytostatikum |
| Myelosuppressionsrisiko | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenität | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Schutzmaßnahmen beim Umgang | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

## Sicherheitsaspekte

Die Fachinformation (Warnhinweise, Gegenanzeigen) konnte nicht ausgewertet werden. Bitte die Fachinformation zur Sicherheit konsultieren.

**Hinweise aus dem Wissensgraphen (keine Etikettenangaben):** Im TxGNN-Wissensgraphen (PrimeKG) sind Kontraindikationsverbindungen zu folgenden Krankheitsgruppen hinterlegt:
- Nieren- und Lebererkrankungen sowie Gallenblasenerkrankungen
- Hyperglykämie, Diabetes mellitus, diabetische Ketoazidose
- Hyperlipidämie (einschließlich familiärer Form)
- Schlaganfall, zerebrovaskuläre Erkrankungen, Hirninfarkt
- Hyperbilirubinämie (einschließlich Gilbert-Syndrom)
- Interstitielle Lungenerkrankung
- Hirntumoren (z. B. Astrozytome, Glioblastom, Oligodendrogliom)

**Arzneimittelwechselwirkungen:** Die Abfrage ergab 100 Wechselwirkungen. Beispiele:
- **Schwerwiegend (Major):** Amphotericin B (auch Lipidkomplex), Dexamethason, Clarithromycin
- **Moderat:** u. a. Antidiabetika (Acarbose, Metformin, Pioglitazon, Alogliptin, Canagliflozin, Dapagliflozin, Chlorpropamid, Albiglutid), Kortikosteroide (Hydrocortison, Triamcinolon, Betamethason, Budesonid), Aprepitant, Cimetidin, Mesalazin, Balsalazid

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Der mTOR-Signalweg ist in Liposarkomen biologisch plausibel, und der TxGNN-Wert ist hoch. Die klinische Evidenz ist jedoch indirekt (nicht liposarkomspezifische Kombinationsstudien mit kleinen Fallzahlen), und die Sicherheitsdaten der Fachinformation fehlen (blockierende Datenlücke).

<!-- review:begin de-lic-20261201s-temsirolimus-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die klinische Evidenz ist jedoch indirekt (nicht liposarkomspezifische Kombinationsstudien mit kleinen Fallzahlen), die Sicherheitsdaten der Fachinformation fehlen (blockierende Datenlücke), und in Deutschland ist das Arzneimittel im Handel (1 gültige Zulassung von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-temsirolimus-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Fachinformation (Warnhinweise, Gegenanzeigen) vom BfArM beschaffen und auswerten, um das Sicherheits-Screening abzuschließen
- Wirkmechanismusdaten (MOA) aus DrugBank ergänzen
- Liposarkomspezifische Daten identifizieren (Subgruppenanalysen der Sarkomstudien, ggf. Phase-2-Studien nach Subtyp)
- Prüfen der Kontraindikationen aus dem Wissensgraphen und der schwerwiegenden Wechselwirkungen (insbesondere CYP3A4-relevante Substanzen wie Clarithromycin) für die Zielpopulation
- Die Vorhersagen zum ovariellen myxoiden Liposarkom und zum Vulvasarkom nur als Hypothesen betrachten, solange keine Studien oder Publikationen vorliegen

<!-- review:begin de-lic-20261106-temsirolimus-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klären, wie mit der erloschenen Zulassung und der Verfügbarkeit des Präparats in Deutschland umzugehen ist / Die Vorhersagen zum ovariellen myxoiden Liposarkom und zum Vulvasarkom nur als Hypothesen betrachten, solange keine Studien oder Publikationen vorliegen“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-temsirolimus-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Klären, wie mit der erloschenen Zulassung und der Verfügbarkeit des Präparats in Deutschland umzugehen ist“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-01 | „Evidenz indirekt, Sicherheitsdaten fehlen, und im Handel (1 von 1)“ → ohne Status | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Torisel als Zitat ergänzt | Belegten Abschnitt ergänzt | [Torisel — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/torisel-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

