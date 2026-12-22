---
layout: default
title: Relebactam
parent: Nur Modellvorhersage (L5)
nav_order: 389
drugbank_id: DB12377
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
description: "Relebactam: vorhergesagte neue Indikation Hyperamylasämie (hyperamylasemia) (Evidenzstufe L5). Ursprüngliche Indikation: Gram-Negative Bacterial Infections"
---

# Relebactam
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

## Relebactam: Hyperamylasämie (hyperamylasemia)
{: .text-alpha }

## Zusammenfassung

Relebactam ist ein Beta-Lactamase-Inhibitor, der ursprünglich zur Behandlung gramnegativer bakterieller Infektionen eingesetzt wird. Das TxGNN-Modell sagt voraus, dass er bei **Hyperamylasämie** wirksam sein könnte. Für diese Richtung liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor, die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Gram-Negative Bacterial Infections |
| Vorhergesagte neue Indikation | Hyperamylasämie (hyperamylasemia) |
| TxGNN-Vorhersagewert | 0.9922 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut ChEMBL (EMBL-EBI) ist für Relebactam folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Beta-Lactamase-SHV-1-Inhibitor; Inhibitor der bakteriellen Beta-Lactamase TEM; Beta-Lactamase-Inhibitor; Inhibitor der Carbapenem-hydrolysierenden Beta-Lactamase KPC“. Englischer Originalwortlaut: "Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor" ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist: Relebactam hemmt Serin-Beta-Lactamasen der Klassen A und C und wird mit Imipenem/Cilastatin kombiniert, um die Carbapenem-Aktivität gegen gramnegative Bakterien wiederherzustellen.

Ein mechanistischer Zusammenhang zwischen dieser Wirkung und der Regulation der Amylase, der Pankreasfunktion oder der Speicheldrüsenphysiologie konnte nicht hergestellt werden. Hyperamylasämie ist eher ein Laborbefund oder ein Signal für unerwünschte Wirkungen als eine behandelbare Indikation für ein antibakterielles Begleitmittel. Der hohe TxGNN-Wert ist eine rein graphbasierte Vorhersage.

Die weiteren Vorhersagen weisen ebenfalls keinen plausiblen Mechanismus auf:

- **Polyklonales Hyperviskositätssyndrom** (Wert 0,9922): Die Ursache sind erhöhte Immunglobuline oder Proteine; die Behandlung zielt auf die Grunderkrankung oder erfolgt per Plasmapherese. Relebactam hat keine immunmodulierende oder proteinsenkende Wirkung. Der identische Wert wie bei Hyperamylasämie stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz.
- **Kongenitale Analbuminämie** (Wert 0,9908): Es handelt sich um eine seltene autosomal-rezessive Erkrankung mit Funktionsverlust im ALB-Gen. Relebactam beeinflusst weder Expression noch Synthese von Albumin. Die Vorhersage spiegelt wahrscheinlich Netzwerknähe über gemeinsame Knoten wider, keine therapeutische Begründung.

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
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Gram-Negative Bacterial Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitsaspekte

Bitte entnehmen Sie die Sicherheitsinformationen der Packungsbeilage. Für Wechselwirkungen wurden in den zusammengestellten Daten keine Einträge gefunden.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für alle drei vorhergesagten Indikationen gibt es weder klinische Studien noch Literatur (Evidenzstufe L5), und ein plausibler pharmakologischer Zusammenhang ließ sich nicht herstellen. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-relebactam-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland im Handel; es besteht 1 gültige Zulassung (von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-relebactam-1 -->

**Für ein Weiterverfolgen sind folgende Schritte nötig:**
- Wirkmechanismusdaten (MOA) aus DrugBank ergänzen
- Packungsbeilage mit Warnhinweisen und Gegenanzeigen beschaffen und auswerten (Voraussetzung für die Sicherheitsprüfung)
- Prüfen, ob die Vorhersage durch ein unspezifisches Modellartefakt erklärt wird, und gegebenenfalls Präklinik- oder Mechanismusbelege suchen
- Klären, ob Hyperamylasämie eher als Nebenwirkungssignal denn als Therapieziel einzuordnen ist

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

