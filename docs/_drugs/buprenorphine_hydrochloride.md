---
layout: default
title: Buprenorphine Hydrochloride
parent: Nur Modellvorhersage (L5)
nav_order: 93
evidence_level: L5
indication_count: 6
drugbank_id: DB00921
monitor_inn: "Buprenorphine"
predicted_indications: ["acute intermittent porphyria", "lingual-facial-buccal dyskinesia", "chronic tic disorder", "continuous spikes and waves during sleep", "benign shuddering attacks", "extrapyramidal and movement disease"]
last_modified_at: 2026-12-22
description: "Buprenorphine Hydrochloride: vorhergesagte neue Indikation Acute intermittent porphyria (Evidenzstufe L5). Ursprüngliche Indikation: Opioid-Related Disorders"
---

# Buprenorphine Hydrochloride
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **6** 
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

## Buprenorphine Hydrochloride: Acute intermittent porphyria
{: .text-alpha }

---

## Zusammenfassung in einem Satz

Buprenorphin-Hydrochlorid ist ein bekannter partieller Opioid-Agonist, der klinisch zur Behandlung von Opioidabhängigkeit und Schmerzmanagement eingesetzt wird.
Das aktuelle Evidence Pack enthält jedoch **keine von TxGNN vorhergesagten Indikationen**, und kritische Arzneistoff-Daten – einschließlich ursprünglich genehmigter Indikationen und Wirkmechanismus – fehlen in den strukturierten Datenfeldern.
Eine vollständige Evaluierung der Arzneistoffneupositionierung **kann in diesem Stadium nicht durchgeführt werden**; dieser Bericht fasst zusammen, was verfügbar ist, und skizziert, was notwendig ist, um fortzufahren.

---

## Schnelküberblick

| Element | Inhalt |
|---------|--------|
| Ursprüngliche Indikation | Opioid-Related Disorders |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 4) |
| Anzahl der Zulassungen | 4 (gültig: 3) |
| Vorhergesagte neue Indikation | Acute intermittent porphyria |
| TxGNN-Vorhersage-Score | 0.9941 |
| Evidenzstufe | Nicht bewertbar |
| Taiwan-Markt-Status | ✗ Nicht vermarktet |
| Anzahl der Genehmigungen | 4 (gültig: 3) |
| Empfohlene Entscheidung | **Abwarten** |

---

## Warum die Datenlücke wichtig ist

Ohne eine von TxGNN vorhergesagte Indikation kann dieser Bericht seinen Kernzweck nicht erfüllen: zu erklären, warum sich der Wirkmechanismus eines Arzneistoffs auf ein neues Krankheitsgebiet erstrecken könnte.

Das Abfragelog zeigt zwar, dass sowohl eine DrugBank-Abfrage als auch eine TFDA-Gebrauchsinformation-Abfrage jeweils **1 Ergebnis zurückgegeben haben**, was bedeutet, dass Rohdaten wahrscheinlich vorgelagert vorhanden sind. Allerdings wurden weder der Wirkmechanismus noch der genehmigte Indikationstext in die Evidence-Pack-Felder übertragen. Bis diese Felder gefüllt sind, ist mechanistische Überlegung nicht möglich.

> Derzeit sind detaillierte Wirkmechanismus-Daten nicht im strukturierten Evidence Pack verfügbar.
> Basierend auf allgemeinem pharmazeutischem Wissen ist Buprenorphin-Hydrochlorid ein **partieller Agonist an μ-Opioidrezeptoren** und ein **Antagonist an κ-Opioidrezeptoren**, genehmigt in vielen Rechtsordnungen für Opioidabhängigkeit (OUD) und chronische Schmerzen.
> Sein Potential zur Arzneistoffneupositionierung – beispielsweise bei therapieresistenter Depression oder Management des neonatalen Abstinenzsyndroms – ist ein aktives Gebiet der klinischen Forschung, aber **keine formale TxGNN-Vorhersage ist hier aufgezeichnet**, um diese Bewertung zu verankern.

---

## Taiwan-Marktinformationen

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004407 | Zubsolv | buprenorphine hydrochloride; naloxone hydrochloride dihydrate | Opioid-Related Disorders | Gültig |
| EMEA/H/C/004651 | Buvidal | buprenorphine | Opioid-Related Disorders | Gültig |
| EMEA/H/C/006188 | Buprenorphine Neuraxpharm | buprenorphine hydrochloride | Opioid-Related Disorders | Gültig |
| EMEA/H/C/000697 | Suboxone | buprenorphine; naloxone | Opioid-Related Disorders | Zurückgezogen |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

In der Taiwan-TFDA-Datenbank wurden keine Genehmigungen gefunden. Buprenorphin-Hydrochlorid wird **derzeit nicht in Taiwan vermarktet**.

---

## Sicherheitsüberlegungen

Bitte beachten Sie die Gebrauchsinformation für Sicherheitsinformationen.

> Hinweis: Die TFDA-Gebrauchsinformation-Abfrage gab 1 Ergebnis zurück, aber die Felder für Warnhinweise und Kontraindikationen wurden in diesem Evidence Pack nicht gefüllt. Dies ist ein Problem bei der Datenextraktion in der Pipeline und nicht eine echte Abwesenheit von Sicherheitsinformationen für diese Arzneistoffklasse.

---

## Schlussfolgerung und nächste Schritte

**Entscheidung: Abwarten**

**Begründung:**
Das Evidence Pack ist kritisch unvollständig in allen bewertbaren Dimensionen – keine TxGNN-Vorhersagen, keine ursprüngliche Indikation, kein Wirkmechanismus und keine Sicherheitsdaten. Die Ausstellung einer Go- oder Proceed-with-Guardrails-Empfehlung ohne diese Eingaben wäre nicht klinisch verantwortungsvoll.

**Um fortzufahren, wird Folgendes benötigt:**

- **TxGNN-Vorhersagen**: Das Modell für Buprenorphin-Hydrochlorid erneut ausführen und mindestens eine vorhergesagte Indikation mit Score und Evidenzverknüpfungen bestätigen
- **Ursprüngliche Indikation**: Aus dem bereits abgerufenen TFDA-Gebrauchsinformation-Ergebnis extrahieren (Abfrage-ID 4, Status: Erfolg) – der Text muss in `drug.original_indications` analysiert werden
- **Wirkmechanismus**: Aus dem bereits abgerufenen DrugBank-Ergebnis extrahieren (Abfrage-ID 3, Status: Erfolg) – `drug.original_moa` ausfüllen
- **Sicherheitsdaten**: Wichtige Warnhinweise und Kontraindikationen aus derselben Gebrauchsinformation-Quelle analysieren – `safety.key_warnings` und `safety.contraindications` ausfüllen
- **DDI-Daten**: Die DDI-Abfrage hat „not_found" zurückgegeben; erwägen Sie eine Abfrage einer sekundären Quelle (z. B. DrugBank-Interaktions-API oder FDA-Kennzeichnung) angesichts der klinisch signifikanten Wechselwirkungen von Buprenorphin mit ZNS-Depressiva und CYP3A4-Inhibitoren

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

