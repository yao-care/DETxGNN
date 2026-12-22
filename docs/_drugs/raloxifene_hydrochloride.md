---
layout: default
title: Raloxifene Hydrochloride
parent: Nur Modellvorhersage (L5)
nav_order: 444
evidence_level: L5
indication_count: 4
drugbank_id: DB00481
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
last_modified_at: 2026-12-22
description: "Raloxifene Hydrochloride: vorhergesagte neue Indikation Duodenal ulcer (disease) (Evidenzstufe L5). Ursprüngliche Indikation: Osteoporosis, Postmenopausal"
---

# Raloxifene Hydrochloride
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

## Raloxifene Hydrochloride: Duodenal ulcer (disease)
{: .text-alpha }

## Zusammenfassung in einem Satz

Raloxifenhydrochlorid ist ein Arzneistoff mit bestätigtem DrugBank-Eintrag, aber das aktuelle Evidence Pack enthält keine Originalindikationsaufzeichnungen und keine TxGNN-vorhergesagten Indikationen. Aufgrund kritischer Datenlücken in allen Bewertungsdimensionen kann eine aussagekräftige Umwidmungsbewertung zu diesem Zeitpunkt nicht abgeschlossen werden.

---

## Schnellübersicht

| Element | Inhalt |
|---------|--------|
| Ursprüngliche Indikation | Osteoporosis, Postmenopausal |
| Vorhergesagte neue Indikation | Duodenal ulcer (disease) |
| TxGNN-Vorhersage-Score | 0.9972 |
| Evidenzstufe | L5 (Modellvorhersage noch nicht verfügbar; keine unterstützenden Studien) |
| Marktstatus | Im Handel (gültige Zulassungen: 2 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 2) |
| Empfohlene Entscheidung | **Zurückstellen** |

---

## Warum ist diese Vorhersage sinnvoll?

Derzeit wurden für Raloxifenhydrochlorid in diesem Evidence Pack keine TxGNN-Vorhersagen generiert. Das Array `predicted_indications` ist leer, und das Feld `inputs_received` bestätigt, dass erforderliche Eingabedaten nicht an die Pipeline übermittelt wurden.

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Raloxifene Hydrochloride (inoffizielle Übersetzung): „Raloxifen ist ein Estrogen-Agonist/-Antagonist, der üblicherweise als selektiver Estrogenrezeptormodulator (SERM) bezeichnet wird. Die biologischen Wirkungen von Raloxifen werden größtenteils über die Bindung an Estrogenrezeptoren vermittelt. Diese Bindung führt in einigen Geweben zur Aktivierung estrogener Signalwege (Agonismus) und in anderen zur Blockade estrogener Signalwege (Antagonismus).“ Englischer Originalwortlaut: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), Fassung vom 2026-02-11; abgerufen am 2026-12-21). Ohne eine ursprüngliche Indikation, eine vorhergesagte Indikation oder MOA-Daten ist es zu diesem Zeitpunkt nicht möglich, mechanistische Plausibilität oder Krankheitsbeziehung zu bewerten.

Um diese Analyse freizuschalten, muss die Pipeline zunächst mit vollständigen Eingaben erneut ausgeführt werden, einschließlich Originalindikationstext, DrugBank-ID und Packungsbeilage-Daten.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000184 | Evista | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Gültig |
| EMEA/H/C/001075 | Raloxifene Teva | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Gültig |
| EMEA/H/C/000185 | Optruma | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Zurückgezogen |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

## Fazit und nächste Schritte

**Entscheidung: Zurückstellen**

**Begründung:**
Das Evidence Pack für Raloxifenhydrochlorid ist unvollständig – es gibt keine ursprünglichen Indikationen, keine TxGNN-Vorhersagen und keine Sicherheitsdaten, was jede Umwidmungsbewertung zu diesem Zeitpunkt verfrüht macht.

**Um fortzufahren, werden folgende Schritte benötigt:**

- **TxGNN-Pipeline erneut ausführen** mit Raloxifenhydrochlorid als Eingabe, um vorhergesagte Indikationen und Konfidenzscores zu generieren
- **DrugBank-ID abrufen**, um den Wirkungsmechanismus (MOA), Arzneistoff-Kategorien und Toxizitätsdaten zu erfassen
- **PDF der Packungsbeilage analysieren**, um zugelassene Indikationen, Warnungen und Kontraindikationen zu extrahieren
- **Marktstatus in der Zielregulierungsbehörde überprüfen** (BfArM/Deutschland), um die Anzahl der Zulassungen und den Text der genehmigten Indikationen zu bestätigen
- **DDI-Datenbank erneut abfragen**, sobald die DrugBank-ID bestätigt ist, um Arzneimittelwechselwirkungsdaten zu erfassen

<!-- review:begin de-lic-20261106-raloxifene_hydrochloride-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „**PDF der Packungsbeilage analysieren** (Quelle: Offizielle TFDA-Website), um zugelassene Indikationen, Warnungen und Kontraindikationen zu extrahieren“ Entfernt: Textbaustein aus der taiwanischen Vorlage (TFDA), der für diese Seite nicht gilt. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-raloxifene_hydrochloride-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „(Quelle: Offizielle TFDA-Website)“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-21 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-21 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

