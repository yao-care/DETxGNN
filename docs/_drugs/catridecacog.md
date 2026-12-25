---
layout: default
title: Catridecacog
parent: Nur Modellvorhersage (L5)
nav_order: 103
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Catridecacog: vorhergesagte neue Indikation Primäre Thrombozyten-Freisetzungsstörung (Evidenzstufe L5). Ursprüngliche Indikation: Angeborene Blutgerinnungsstörungen"
monitor_inn: "CATRIDECACOG"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia"]
---

# Catridecacog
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

## Catridecacog: Von angeborenen Gerinnungsstörungen zu Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung in einem Satz

Catridecacog ist ein rekombinanter Gerinnungsfaktor XIII (A-Untereinheit), der ursprünglich zur Behandlung angeborener Blutgerinnungsstörungen zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei der **primären Thrombozyten-Freisetzungsstörung** wirksam sein könnte.
Dafür liegen bislang **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Angeborene Blutgerinnungsstörungen |
| Vorhergesagte neue Indikation | Primäre Thrombozyten-Freisetzungsstörung |
| TxGNN-Vorhersagewert | 0,9929 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Catridecacog folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Exogenes Gerinnungsfaktor-XIII-Protein“. Englischer Originalwortlaut: "Coagulation factor XIII exogenous protein" ([ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist: Catridecacog ist die rekombinante A-Untereinheit des Gerinnungsfaktors XIII. Sie stabilisiert Fibringerinnsel durch Quervernetzung (Cross-Linking). Seine Wirksamkeit bei angeborenen Gerinnungsstörungen bildet die Grundlage der ursprünglichen Zulassung.

Bei der Thrombozyten-Freisetzungsstörung ist die Abgabe von Granulainhalten aus den Blutplättchen gestört, nicht primär ein Faktor-XIII-Mangel. Ein möglicher Nutzen wäre daher allenfalls indirekt, etwa durch eine zusätzliche Stabilisierung des Fibringerinnsels nach der gestörten Thrombozytenfunktion. Dieser Zusammenhang ist durch keine Daten belegt und rein spekulativ. Der hohe TxGNN-Wert (0,9929) ist eine rechnerische Vorhersage und kein Wirksamkeitsnachweis.

Weitere vom Modell vorhergesagte Indikationen sind ebenfalls mechanistisch nur schwach begründet:
- **Pseudo-von-Willebrand-Krankheit** (Score 0,9929): Ursache ist ein Gain-of-Function-Defekt des Thrombozytenrezeptors GPIbα. Eine Faktor-XIII-Gabe adressiert diesen Defekt nicht.
- **Glanzmann-Thrombasthenie** (Score 0,9915): Es fehlt oder ist dysfunktional das Integrin αIIbβ3, wodurch die Thrombozytenaggregation gestört ist. Die Standardtherapie umfasst Thrombozytentransfusionen, rekombinanten Faktor VIIa und Antifibrinolytika. Catridecacog korrigiert den Aggregationsdefekt nicht.

---

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002284 | NovoThirteen | catridecacog | Blood Coagulation Disorders, Inherited | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber laut EMA-Daten: Novo Nordisk A/S.

<!-- review:begin de-lic-20261201s-catridecacog-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung (Novo Nordisk A/S) ist gültig; das Arzneimittel ist in Deutschland im Handel (1 gültige Zulassung von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-catridecacog-1 -->

---

<!-- review:begin de-lsmpc-20261225-catridecacog-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von NovoThirteen übernommen (EMA-Produktnummer EMEA/H/C/002284), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Langzeitprophylaxe von Blutungen bei Patienten mit einem angeborenen Mangel an Faktor XIII A- Untereinheiten.
> Behandlung von Episoden von Durchbruchsblutungen während der regulären Prophylaxe.

Quelle: [NovoThirteen — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/novothirteen-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002284; Fachinformation aktualisiert am 21/03/2022; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-catridecacog-1 -->

## Sicherheitsaspekte

Für Wechselwirkungen liegen keine Treffer vor. Bitte Sicherheitsinformationen der Fachinformation entnehmen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich ausschließlich auf das Modell (Evidenzgrad L5), ohne klinische Studien oder Publikationen. Der mechanistische Zusammenhang ist schwach.

<!-- review:begin de-lic-20261201s-catridecacog-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Der mechanistische Zusammenhang ist schwach, und das Produkt ist in Deutschland mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-catridecacog-2 -->

**Für ein Weiterkommen sind folgende Schritte erforderlich:**
- Fachinformation (Warnhinweise und Gegenanzeigen) von der BfArM-Website beschaffen und auswerten, da dies derzeit die Sicherheitsprüfung blockiert
- Daten zum Wirkmechanismus aus DrugBank ergänzen
- Systematische Literatur- und Studienrecherche zu den drei vorhergesagten Indikationen
- Klärung der Verfügbarkeit des Produkts
- Präklinische Untersuchungen, die einen möglichen indirekten Nutzen der Fibrinstabilisierung bei Thrombozytenfunktionsstörungen prüfen

<!-- review:begin de-lic-20261106-catridecacog-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der Verfügbarkeit des Produkts angesichts der erloschenen Zulassung“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-catridecacog-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „angesichts der erloschenen Zulassung“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL2108282 (catridecacog): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108282) |
| 2026-12-01 | „Diese Zulassung (Novo Nordisk) gültig; im Handel (1 von 1)“ → Inhaber Novo Nordisk A/S | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zusammenhang schwach, mit gültiger Zulassung im Handel“ → nur „Zusammenhang schwach“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von NovoThirteen als Zitat ergänzt | Belegten Abschnitt ergänzt | [NovoThirteen — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/novothirteen-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

