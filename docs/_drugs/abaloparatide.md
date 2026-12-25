---
layout: default
title: Abaloparatide
parent: Nur Modellvorhersage (L5)
nav_order: 12
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Abaloparatide: vorhergesagte neue Indikation Nicht-syndromische Ösophagusfehlbildung (Evidenzstufe L5). Ursprüngliche Indikation: Postmenopausale Osteoporose"
monitor_inn: "ABALOPARATIDE"
drugbank_id: DB05084
predicted_indications: ["non-syndromic esophageal malformation", "esophageal disease", "amenorrhea (disease)", "esophageal ulcer"]
---

# Abaloparatide
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **4** 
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

## Abaloparatid: Nicht-syndromische Ösophagusfehlbildung
{: .text-alpha }

## Zusammenfassung

Abaloparatid ist ein PTHrP-Analogon (Parathormon-verwandtes Peptid), das ursprünglich zur Behandlung der postmenopausalen Osteoporose eingesetzt wird.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **nicht-syndromischer Ösophagusfehlbildung** voraus.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Postmenopausale Osteoporose; Osteoporose |
| Vorhergesagte neue Indikation | Nicht-syndromische Ösophagusfehlbildung |
| TxGNN-Vorhersagewert | 0,9984 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Abaloparatid ist ein Analogon des Parathormon-verwandten Peptids (PTHrP) und wirkt als Agonist am PTH1-Rezeptor (PTH1R). Es wirkt knochenaufbauend (anabol). In der Phase-3-Studie NCT01343004 senkte es bei postmenopausalen Frauen das Risiko neuer Knochenbrüche gegenüber Placebo; Hyperkalzämien traten seltener auf als unter Teriparatid. Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Abaloparatide (inoffizielle Übersetzung): „Abaloparatid ist ein PTHrP(1-34)-Analogon, das als Agonist am PTH1-Rezeptor (PTH1R) wirkt. Dies führt zur Aktivierung des cAMP-Signalwegs in den Zielzellen. Die einmal tägliche Anwendung von Abaloparatid stimuliert durch Anregung der osteoblastischen Aktivität die Knochenneubildung auf trabekulären und kortikalen Knochenoberflächen.“ Englischer Originalwortlaut: "Abaloparatide is a PTHrP(1-34) analog which acts as an agonist at the PTH1 receptor (PTH1R). This results in activation of the cAMP signaling pathway in target cells. Once-daily administration of abaloparatide stimulates new bone formation on trabecular and cortical bone surfaces by stimulation of osteoblastic activity." ([DailyMed: Tymlos (abaloparatide) prescribing information, Radius Health, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=712143d9-e21e-4013-bb3b-3426a21060a8), Fassung vom 2026-08-11; abgerufen am 2026-11-20).

Ein plausibler biologischer Zusammenhang zwischen der Osteoporose und einer angeborenen Ösophagusfehlbildung ist nicht erkennbar. Eine solche Fehlbildung ist ein entwicklungsbedingter Strukturdefekt, und für eine PTH1R-Signalwirkung bei Ösophaguserkrankungen gibt es keine etablierte therapeutische Rolle. Der hohe Vorhersagewert stammt aus dem TxGNN-Modell (Deep Learning) und spiegelt vermutlich eher Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, als eine biologische Begründung.

Weitere vom Modell vorhergesagte Indikationen sind gleichfalls rein spekulativ:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Ösophaguserkrankung | 0,9975 | Zu unspezifisch; die Bezeichnung müsste vor einer Hypothesenprüfung auf eine konkrete Erkrankung eingegrenzt werden. |
| 3 | Amenorrhoe | 0,9972 | Abaloparatid wirkt nicht auf die Hypothalamus-Hypophysen-Ovar-Achse. Möglich ist eine indirekte Assoziation über den gemeinsamen Östrogenmangel-Kontext. |
| 4 | Ösophagusulkus | 0,9902 | Kein bekannter Mechanismus zwischen PTH1R-Agonismus und Schleimhautheilung; nur spekulativ. |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005928 | Eladynos | abaloparatide | Osteoporosis, Postmenopausal; Osteoporosis | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Das schränkt die praktische Entwicklung ein.

<!-- review:begin de-lic-20261106-abaloparatide-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die einzige Zulassung ist erloschen (Status: cancelled). Das schränkt die praktische Entwicklung ein.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-abaloparatide-1 -->

---

<!-- review:begin de-lsmpc-20261225-abaloparatide-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Eladynos übernommen (EMA-Produktnummer EMEA/H/C/005928), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung der Osteoporose bei postmenopausalen Frauen mit erhöhtem Frakturrisiko (siehe Abschnitt 5.1).

Quelle: [Eladynos — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/eladynos-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005928; Fachinformation aktualisiert am 15/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-abaloparatide-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen** (3 Einträge):
- **Calcitriol (topisch)**: mittleres Interaktionsniveau (Moderate)
- **Calcipotriol (topisch)**: mittleres Interaktionsniveau (Moderate)
- **PTH1-Rezeptor**: pharmakologische Zielstruktur von Abaloparatid, keine klassische Wechselwirkung und ohne Schweregrad

Für Warnhinweise und Gegenanzeigen bitte die Packungsbeilage beachten; die Daten der BfArM-Fachinformation konnten nicht ausgewertet werden.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Es gibt weder klinische Studien noch Publikationen; die Vorhersage (Evidenzgrad L5) beruht allein auf dem Score des TxGNN-Modells (Deep Learning), der Ähnlichkeiten widerspiegeln kann, die das Modell zwischen verwandten Erkrankungen gelernt hat, und nicht auf biologischer Evidenz. Ein biologisch plausibler Zusammenhang mit Ösophagusfehlbildungen fehlt. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-abaloparatide-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Es besteht 1 gültige Zulassung von 1, das Arzneimittel ist in diesem Land im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-abaloparatide-1 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Detaillierte Mechanismusdaten (MOA), z. B. über DrugBank
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) der BfArM
- Präklinische Daten oder mechanistische Hinweise, die eine Rolle des PTH1R-Signalwegs in der Ösophagusentwicklung oder -heilung belegen
- Eingrenzung der unspezifischen Vorhersagen (z. B. „Ösophaguserkrankung") auf konkrete Krankheitsbilder
- Klärung der Zulassungs- und Verfügbarkeitslage, einschließlich der Gründe für das Erlöschen der Zulassung
- Prüfung der Anwendungswege (Applikationsrouten), die derzeit offen ist

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die einzige Zulassung ist erloschen (Status: cancelled)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-20 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Tymlos (abaloparatide) prescribing information, Radius Health, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=712143d9-e21e-4013-bb3b-3426a21060a8) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Eladynos als Zitat ergänzt | Belegten Abschnitt ergänzt | [Eladynos — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/eladynos-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

