---
layout: default
title: Siltuximab
parent: Nur Modellvorhersage (L5)
nav_order: 428
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Siltuximab: vorhergesagte neue Indikation Extrakutanes Mastozytom (Evidenzstufe L5). Ursprüngliche Indikation: Riesenlymphknotenhyperplasie (Giant Lymph Node Hyperplasia)"
monitor_inn: "SILTUXIMAB"
predicted_indications: ["extracutaneous mastocytoma", "hepatic infarction", "hepatic veno-occlusive disease", "peliosis hepatis", "Kaposi's sarcoma (disease)", "autosomal recessive familial Mediterranean fever", "aggressive systemic mastocytosis", "autosomal dominant familial periodic fever"]
---

# Siltuximab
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

## Siltuximab: Extrakutanes Mastozytom
{: .text-alpha }

## Zusammenfassung

Siltuximab ist ein chimärer monoklonaler Antikörper gegen Interleukin-6 (IL-6) und wurde ursprünglich zur Behandlung der Riesenlymphknotenhyperplasie (Castleman-Krankheit) zugelassen.
Das TxGNN-Modell sagt voraus, dass der Wirkstoff bei **extrakutanem Mastozytom** wirksam sein könnte.
Dafür liegen jedoch **keine klinischen Studien und keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Riesenlymphknotenhyperplasie (Giant Lymph Node Hyperplasia) |
| Vorhergesagte neue Indikation | Extrakutanes Mastozytom |
| TxGNN-Vorhersagewert | 0,9964 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Siltuximab (inoffizielle Übersetzung): „Siltuximab bindet humanes IL-6 und verhindert die Bindung von IL-6 sowohl an lösliche als auch an membrangebundene IL-6-Rezeptoren. Es wurde gezeigt, dass IL-6 an verschiedenen normalen physiologischen Prozessen beteiligt ist, wie z. B. an der Induktion der Immunglobulinsekretion.“ Englischer Originalwortlaut: "Siltuximab binds human IL-6 and prevents the binding of IL-6 to both soluble and membrane-bound IL-6 receptors. IL-6 has been shown to be involved in diverse normal physiologic processes such as induction of immunoglobulin secretion." ([DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b), Fassung vom 2024-08-27; abgerufen am 2026-11-19). Bekannt ist: Siltuximab ist ein gegen IL-6 gerichteter chimärer monoklonaler Antikörper. Seine Wirksamkeit bei der Castleman-Krankheit, einer IL-6-getriebenen lymphoproliferativen Erkrankung, ist belegt.

Die Verbindung zum Mastozytom stützt sich ausschließlich auf die Vorhersage des TxGNN-Modells (Deep Learning, Score 0,9964). Dieser Score kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, und stellt keinen biologischen Beleg dar. Weder klinische Studien noch Literatur belegen eine IL-6-Blockade bei dieser Erkrankung, und die mechanistische Begründung ist nicht etabliert. Der Zusammenhang zur ursprünglichen Indikation wurde bisher nicht bewertet.

### Weitere vorhergesagte Indikationen

| Rang | Erkrankung | Score | Evidenzgrad | Einschätzung |
|------|------|------|------|------|
| 2 | Leberinfarkt | 0,9944 | L5 | IL-6 hat hepatoprotektive Funktionen; eine Blockade könnte schädlich sein. |
| 3 | Hepatische venookklusive Erkrankung | 0,9940 | L5 | Plausible, aber nicht validierte Hypothese (Endothelschaden, Zytokine nach Stammzelltransplantation). |
| 4 | Peliosis hepatis | 0,9929 | L5 | Kein direkter mechanistischer oder klinischer Beleg. |
| 5 | Kaposi-Sarkom | 0,9928 | L5 | Biologisch plausibler indirekter Link über KSHV/HHV-8 und virales sowie humanes IL-6. |
| 6 | Familiäres Mittelmeerfieber (autosomal-rezessiv) | 0,9922 | L5 | Haupttreiber ist IL-1; IL-1-Blockade und Colchicin sind Standard. |
| 7 | Aggressive systemische Mastozytose | 0,9916 | L5 | KIT-getrieben; IL-6 ist eher Biomarker als Therapieziel. |
| 8 | Autosomal-dominantes familiäres periodisches Fieber | 0,9905 | L5 | IL-1-Blockade ist Standard; kein direkter Beleg für Siltuximab. |

---

## Literaturevidenz

Für die Hauptindikation (extrakutanes Mastozytom) liegt derzeit keine relevante Literatur vor.

Für die Alternativindikation Kaposi-Sarkom wurde eine Publikation gefunden:

<!-- review:begin de-lic-20261106-siltuximab-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die Zulassung ist aufgehoben (Status: cancelled).“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-siltuximab-1 -->

| PMID | Jahr | Typ | Journal | Zentrale Aussage |
|------|-----|------|------|---------|
| [39970477](https://pubmed.ncbi.nlm.nih.gov/39970477/) | 2024 | Review | AIDS Reviews | Übersicht zu den Ursachen der Castleman-Krankheit (u. a. virale Infektionen) und ihren Subtypen; keine Wirksamkeitsstudie zum Kaposi-Sarkom. |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/003708 | Sylvant | siltuximab | Giant Lymph Node Hyperplasia | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-siltuximab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Sylvant übernommen (EMA-Produktnummer EMEA/H/C/003708), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> SYLVANT ist indiziert zur Behandlung von erwachsenen Patienten mit multizentrischer Castleman-Krankheit (Multicentric Castleman’s Disease, MCD), die HIV (humanes Immundefizienz-Virus)-negativ und HHV-8 (humanes Herpesvirus-8)-negativ sind.

Quelle: [Sylvant — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/sylvant-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/003708; Fachinformation aktualisiert am 30/07/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-siltuximab-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Insgesamt wurden 100 Wechselwirkungen erfasst. Beispiele aus der Auswertung:

- **Schwerwiegend (Major):** Deferipron
- **Mäßig (Moderate):** Simvastatin, Apixaban, Warfarin, Rivaroxaban, Dicoumarol, Lidocain, Hydrocodon, Theophyllin, Roflumilast, Aminophyllin, Oxtriphyllin, Tacrolimus, Fentanyl, Nifedipin, Tetanus-Toxoid-Impfstoff
- **Gering (Minor):** Zinksalze (Sulfat, Acetat, Gluconat, Chlorid)

Viele dieser Wechselwirkungen betreffen Substrate von Cytochrom-P450-Enzymen. IL-6-Blockade kann die Enzymaktivität normalisieren, daher ist bei Wirkstoffen mit enger therapeutischer Breite (z. B. Warfarin, Theophyllin, Tacrolimus) eine Überwachung sinnvoll.

Angaben zu Warnhinweisen und Gegenanzeigen aus der Fachinformation liegen nicht vor. Bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage für extrakutanes Mastozytom beruht ausschließlich auf dem Modell (L5), ohne klinische Studien oder Literatur. Mastzellerkrankungen sind primär KIT-getrieben, und IL-6 gilt dort eher als Biomarker.

<!-- review:begin de-lic-20261106-siltuximab-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Mastzellerkrankungen sind primär KIT-getrieben, und IL-6 gilt dort eher als Biomarker. Zudem ist die deutsche Zulassung aufgehoben.“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-siltuximab-2 -->

**Für ein Weiterkommen erforderlich:**
- Mechanismusdaten (MOA) aus DrugBank ergänzen
- Warnhinweise und Gegenanzeigen aus der Fachinformation einholen (derzeit blockierende Datenlücke für die Sicherheitsprüfung)
- Präklinische Daten zu IL-6 bei Mastzellerkrankungen prüfen
- Das Kaposi-Sarkom (L4, plausibler KSHV/IL-6-Link) als aussichtsreichere Forschungsfrage vertiefen
- Klärung des Zulassungs- und Versorgungsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die Zulassung ist aufgehoben (Status: cancelled)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Zudem ist die deutsche Zulassung aufgehoben“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Sylvant (siltuximab) prescribing information, Recordati Rare Diseases, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d663642-f52e-49c0-a023-2da083fdfc0b) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Sylvant als Zitat ergänzt | Belegten Abschnitt ergänzt | [Sylvant — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/sylvant-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

