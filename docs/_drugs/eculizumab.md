---
layout: default
title: Eculizumab
parent: Nur Modellvorhersage (L5)
nav_order: 156
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Eculizumab: vorhergesagte neue Indikation Zyklische Hämatopoese (Evidenzstufe L5). Ursprüngliche Indikation: Paroxysmale nächtliche Hämoglobinurie"
monitor_inn: "ECULIZUMAB"
predicted_indications: ["cyclic hematopoiesis", "autosomal recessive severe congenital neutropenia due to JAGN1 deficiency", "X-linked severe congenital neutropenia", "congenital neutropenia-myelofibrosis-nephromegaly syndrome", "adult idiopathic neutropenia", "autosomal recessive severe congenital neutropenia due to CXCR2 deficiency", "primary immunodeficiency syndrome due to p14 deficiency", "autosomal recessive severe congenital neutropenia due to CSF3R deficiency", "severe congenital neutropenia", "primary release disorder of platelets"]
---

# Eculizumab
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

## Eculizumab: Zyklische Hämatopoese
{: .text-alpha }

## Zusammenfassung

Eculizumab ist ein Komplement-C5-Inhibitor, der ursprünglich zur Behandlung der paroxysmalen nächtlichen Hämoglobinurie (PNH) zugelassen wurde.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **zyklischer Hämatopoese** (zyklische Neutropenie) voraus.
Dafür liegen jedoch **keine klinischen Studien** und **keine spezifischen Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Paroxysmale nächtliche Hämoglobinurie |
| Vorhergesagte neue Indikation | Zyklische Hämatopoese |
| TxGNN-Vorhersagewert | 0,9997 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Eculizumab (inoffizielle Übersetzung): „Eculizumab, der Wirkstoff von SOLIRIS, ist ein monoklonaler Antikörper, der spezifisch und mit hoher Affinität an das Komplementprotein C5 bindet, wodurch dessen Spaltung in C5a und C5b gehemmt und die Bildung des terminalen Komplementkomplexes C5b-9 verhindert wird. SOLIRIS hemmt die durch das terminale Komplement vermittelte intravasale Hämolyse bei PNH-Patienten sowie die komplementvermittelte thrombotische Mikroangiopathie (TMA) bei Patienten mit aHUS.“ Englischer Originalwortlaut: "Eculizumab, the active ingredient in SOLIRIS, is a monoclonal antibody that specifically binds to the complement protein C5 with high affinity, thereby inhibiting its cleavage to C5a and C5b and preventing the generation of the terminal complement complex C5b-9. SOLIRIS inhibits terminal complement-mediated intravascular hemolysis in PNH patients and complement-mediated thrombotic microangiopathy (TMA) in patients with aHUS." ([DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722), Fassung vom 2026-07-08; abgerufen am 2026-11-19). Bekannt ist, dass Eculizumab ein monoklonaler Antikörper gegen das Komplementprotein C5 ist und die terminale Komplementaktivierung hemmt. Bei PNH ist die Wirksamkeit belegt, da dort eine unkontrollierte Komplementaktivierung die Hämolyse verursacht.

Ein plausibler mechanistischer Zusammenhang zur vorhergesagten Indikation besteht **nicht**. Die zyklische Hämatopoese (zyklische Neutropenie) wird durch ELANE-Mutationen verursacht und ist keine komplementvermittelte Erkrankung. Der hohe Vorhersagewert stammt vom TxGNN-Modell (Deep Learning) und spiegelt wahrscheinlich Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, und keinen biologischen Beleg oder echten Wirkmechanismus.

Auch die übrigen vorhergesagten Indikationen (v. a. verschiedene angeborene Neutropenien, idiopathische Neutropenie, p14-Defizienz, primäre Thrombozyten-Freisetzungsstörung) betreffen Störungen der Granulopoese, der Zellsignalwege oder der Thrombozytenfunktion ohne bekannte Komplementbeteiligung.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Für die Hauptvorhersage (zyklische Hämatopoese) wurde keine zugehörige Literatur gefunden.

Bei den weiteren Vorhersagen sind die gefundenen Publikationen nicht krankheitsspezifisch. Sie betreffen vor allem die bereits bekannten Eculizumab-Indikationen (PNH, atypisches hämolytisch-urämisches Syndrom, Myasthenia gravis, thrombotische Mikroangiopathien) und liefern keinen Wirksamkeitsbeleg für die vorhergesagten Erkrankungen. Beispiele:

| PMID | Jahr | Typ | Zeitschrift | Kernaussage |
|------|-----|------|------|---------|
| [25237200](https://pubmed.ncbi.nlm.nih.gov/25237200/) | 2014 | Review | Blood | Übersicht zur PNH: CD55/CD59-Mangel führt zu unkontrollierter Komplementaktivierung und Hämolyse |
| [28622911](https://pubmed.ncbi.nlm.nih.gov/28622911/) | 2017 | Review | Molecular Immunology | Neurologische Symptome bei angeborenen CD59-Mutationen; Rolle von Eculizumab |
| [23271156](https://pubmed.ncbi.nlm.nih.gov/23271156/) | 2012 | Review | Clin Adv Hematol Oncol | Fallbasierte Diskussion zur PNH; kein Bezug zu Thrombozyten-Freisetzungsstörungen |
| [37216524](https://pubmed.ncbi.nlm.nih.gov/37216524/) | 2023 | Fallbericht/genetische Studie | PNAS | C1GALT1C1-Mutation verursacht eine multisystemische Chaperonopathie; kein Nachweis der Eculizumab-Wirksamkeit |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000791 | Soliris | Eculizumab | Hemoglobinuria, Paroxysmal | Gültig |
| EMEA/H/C/005652 | Bekemv | Eculizumab | Hemoglobinuria, Paroxysmal | Gültig |
| EMEA/H/C/006036 | Epysqli | Eculizumab | Hemoglobinuria, Paroxysmal | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-eculizumab-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle drei Zulassungen haben den Status „gültig“.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-eculizumab-1 -->

---

<!-- review:begin de-lsmpc-20261225-eculizumab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Bekemv übernommen (EMA-Produktnummer EMEA/H/C/005652), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> BEKEMV wird angewendet zur Behandlung von Erwachsenen, Kindern und Jugendlichen mit
> - Paroxysmaler Nächtlicher Hämoglobinurie (PNH). Der klinische Nutzen ist bei Patienten mit Hämolyse, zusammen mit einem oder mehreren klinischen Symptomen als Hinweis auf eine hohe Krankheitsaktivität, nachgewiesen, unabhängig von der Transfusionshistorie (siehe Abschnitt 5.1).

Quelle: [Bekemv — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/bekemv-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005652; Fachinformation aktualisiert am 26/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-eculizumab-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Es wurden 4 Wechselwirkungen verzeichnet, alle mit dem Schweregrad „gering“ (Minor). Es handelt sich um humanes Immunglobulin G in unterschiedlichen Applikationsformen (intravenös, subkutan, intramuskulär sowie intravenös und subkutan).

Für weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) siehe bitte die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf dem Modell (Evidenzlevel L5). Es gibt weder klinische Studien noch spezifische Literatur, und ein plausibler Zusammenhang mit der C5-Hemmung fehlt, da die zyklische Hämatopoese keine komplementvermittelte Erkrankung ist.

**Für ein Weiterverfolgen ist Folgendes erforderlich:**
- Daten zum Wirkmechanismus (MOA) ergänzen und einen biologisch begründeten Zusammenhang zwischen C5-Hemmung und Neutropenie prüfen
- Fachinformation des BfArM auswerten (Warnhinweise und Gegenanzeigen fehlen bislang; dies blockiert die Sicherheitsprüfung)
- Präklinische Belege oder systematische Literaturrecherche zur vorhergesagten Indikation

<!-- review:begin de-lic-20261031-eculizumab-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Präklinische Belege oder systematische Literaturrecherche zur vorhergesagten Indikation / Klärung des Zulassungsstatus in Deutschland (derzeit nur erloschene Zulassungen)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-eculizumab-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Klärung des Zulassungsstatus in Deutschland (derzeit nur erloschene Zulassungen)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Soliris (eculizumab) prescribing information, Alexion Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ebcd67fa-b4d1-4a22-b33d-ee8bf6b9c722) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Bekemv als Zitat ergänzt | Belegten Abschnitt ergänzt | [Bekemv — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/bekemv-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

