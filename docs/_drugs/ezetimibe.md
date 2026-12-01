---
layout: default
title: Ezetimibe
parent: Nur Modellvorhersage (L5)
nav_order: 189
evidence_level: L5
indication_count: 1
monitor_inn: "EZETIMIBE"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-25
description: "Ezetimibe: vorhergesagte neue Indikation Cholesterinester-Transferprotein-Mangel (Evidenzstufe L5). Ursprüngliche Indikation: Hypercholesterinämie"
---

# Ezetimibe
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

## Ezetimib: Von Hypercholesterinämie zu Cholesterinester-Transferprotein-Mangel
{: .text-alpha }

## Zusammenfassung

Ezetimib wird zur Behandlung von Hypercholesterinämie und Dyslipidämien eingesetzt. Das TxGNN-Modell sagt voraus, dass es bei **Cholesterinester-Transferprotein-Mangel (CETP-Mangel)** wirksam sein könnte. Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen vor, die diese Erkrankung direkt untersuchen**; die Vorhersage beruht allein auf dem Modell.

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hypercholesterinämie; Dyslipidämien |
| Vorhergesagte neue Indikation | Cholesterinester-Transferprotein-Mangel |
| TxGNN-Vorhersagewert | 0,9909 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Ezetimibe (inoffizielle Übersetzung): „Ezetimib senkt den Cholesterinspiegel im Blut, indem es die Resorption von Cholesterin im Dünndarm hemmt. Als molekulares Target von Ezetimib wurde der Sterol-Transporter Niemann-Pick C1-Like 1 (NPC1L1) identifiziert, der an der intestinalen Aufnahme von Cholesterin und Phytosterolen beteiligt ist.“ Englischer Originalwortlaut: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), Fassung vom 2026-10-08; abgerufen am 2026-11-19). Bekannt ist, dass Ezetimib die NPC1L1-vermittelte intestinale Cholesterinaufnahme hemmt und dadurch das LDL-Cholesterin senkt. Seine Wirksamkeit bei Hypercholesterinämie ist belegt.

Ein möglicher Zusammenhang besteht über gemeinsame Stoffwechselwege der Lipoproteine: Beim CETP-Mangel ist der Austausch von Cholesterinestern zwischen Lipoproteinen gestört, typischerweise mit deutlich erhöhtem HDL-Cholesterin. Ein direkter Mechanismus, der die NPC1L1-Hemmung mit der Pathophysiologie des CETP-Mangels verbindet, ist jedoch nicht gezeigt.

Hinzu kommt: Der CETP-Mangel ist meist kein behandlungsbedürftiger Zustand, da er oft mit hohem HDL-Cholesterin einhergeht. Der klinische Bedarf für diese Indikation ist daher unklar. Der hohe TxGNN-Wert ist eine modellbasierte Vorhersage und nicht durch klinische Daten gestützt.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [40911366](https://pubmed.ncbi.nlm.nih.gov/40911366/) | 2025 | Review | European Heart Journal | Übersicht über Zielstrukturen der Lipidsenkung, von molekularen Mechanismen bis zur klinischen Anwendung; kein direkter Bezug zum CETP-Mangel |
| [31779098](https://pubmed.ncbi.nlm.nih.gov/31779098/) | 2019 | Tierstudie | International Journal of Molecular Sciences | Hamstermodell mit Ldlr-Defizienz zur Prüfung eines PCSK9-Antikörpers bei Hyperlipidämie und Atherosklerose; keine Untersuchung von Ezetimib bei CETP-Mangel |

Keine der beiden Publikationen untersucht Ezetimib bei CETP-Mangel direkt.

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004959 | Nustendi | bempedoic acid; ezetimibe | Hypercholesterolemia; Dyslipidemias | Gültig |
| EMEA/H/C/006517 | Evlarco | ezetimibe; obicetrapib hemicalcium | Hypercholesterolemia; Dyslipidemias | Noch nicht zugelassen (positives CHMP-Gutachten) |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Hinweis: Die hier gelistete Zulassung betrifft Nustendi, ein Kombinationspräparat. Sie beschreibt nicht die Zulassung von Ezetimib als Einzelsubstanz.

## Sicherheitsaspekte

- **Im Wissensgraphen verzeichnete Kontraindikationsbeziehungen** (keine Angaben aus dem Beipackzettel): Pankreatitis, Lebererkrankung, Gallenblasenerkrankung, Myopathie, Muskelerkrankung, Skelettmuskelerkrankung, familiäre periodische Paralyse, Substanzmissbrauch/-abhängigkeit, Rhabdomyolyse, noduläre Fasziitis.
- **Arzneimittelwechselwirkungen** (100 Einträge insgesamt, Auswahl): Moderat eingestuft sind Chenodeoxycholsäure, Eluxadolin, Rosuvastatin und Simvastatin. Weitere Einträge, etwa Calcitriol, Pantoprazol, Glimepirid, Metformin, Omeprazol oder Vancomycin, sind ohne Schweregrad („unbekannt“) aufgeführt.

Für weitere Sicherheitsinformationen bitte die Fachinformation heranziehen.

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf dem Modell (Evidenzstufe L5). Es gibt weder klinische Studien noch Literatur, die Ezetimib bei CETP-Mangel direkt untersuchen, und der klinische Bedarf ist fraglich.

**Für ein Weiterkommen sind erforderlich:**
- Klärung, ob der CETP-Mangel überhaupt eine behandlungsbedürftige Indikation darstellt
- Daten zum Wirkmechanismus und eine mechanistische Begründung für den Zusammenhang
- Präklinische oder klinische Studien, die die Erkrankung direkt untersuchen
- Auswertung der Fachinformation (Warnhinweise und Gegenanzeigen) aus der BfArM-Quelle

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

