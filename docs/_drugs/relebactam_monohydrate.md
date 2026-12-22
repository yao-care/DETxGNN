---
layout: default
title: Relebactam Monohydrate
parent: Nur Modellvorhersage (L5)
nav_order: 456
evidence_level: L5
indication_count: 3
drugbank_id: DB12377
monitor_inn: "Relebactam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia"]
last_modified_at: 2026-12-22
description: "Relebactam Monohydrate: vorhergesagte neue Indikation Hyperamylasämie (hyperamylasemia) (Evidenzstufe L5). Zentrale EU-Zulassungen (EMA): 1 (gültig: 1)"
---

# Relebactam Monohydrate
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

## Relebactam Monohydrate: Hyperamylasämie (hyperamylasemia)
{: .text-alpha }

## Zusammenfassung

Relebactam ist ein Beta-Laktamase-Inhibitor aus der Gruppe der Diazabicyclooctane und wird zusammen mit Imipenem/Cilastatin angewendet. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Hyperamylasämie (hyperamylasemia)** voraus. Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor, die Vorhersage beruht allein auf dem Modell.

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | In den lokalen Daten nicht erfasst |
| Vorhergesagte neue Indikation | Hyperamylasämie (hyperamylasemia) |
| TxGNN-Vorhersagewert | 0.9922 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

## Warum ist diese Vorhersage (nicht) plausibel?

Laut ChEMBL (EMBL-EBI) ist für Relebactam Monohydrate folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Beta-Lactamase-SHV-1-Inhibitor; Inhibitor der bakteriellen Beta-Lactamase TEM; Beta-Lactamase-Inhibitor; Inhibitor der Carbapenem-hydrolysierenden Beta-Lactamase KPC“. Englischer Originalwortlaut: "Beta-lactamase SHV-1 inhibitor; Bacterial beta-lactamase TEM inhibitor; Beta-lactamase inhibitor; Carbapenem-hydrolyzing beta-lactamase KPC inhibitor" ([ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605), CC BY-SA 3.0; abgerufen am 2026-12-22). Bekannt ist, dass Relebactam Beta-Laktamasen hemmt und so die antibakterielle Wirkung des Kombinationspartners Imipenem gegenüber resistenten gramnegativen Erregern wiederherstellt.

Ein plausibler mechanistischer Zusammenhang mit der vorhergesagten Indikation ist nicht erkennbar. Relebactam besitzt keine bekannte Pharmakologie, die die Serumamylase senken würde. Hyperamylasämie ist zudem ein Laborbefund und keine Erkrankung mit einem definierten therapeutischen Angriffspunkt. Die Vorhersage könnte daher eher ein Artefakt der Modellrepräsentation als echte Biologie widerspiegeln.

Auch die weiteren in der Vorhersageliste geführten Einträge, polyklonales Hyperviskositätssyndrom und kongenitale Analbuminämie, haben keine belegbare biologische Grundlage und keine Studiendaten. Beide sind ebenfalls dem Evidenzlevel L5 zugeordnet. Für das polyklonale Hyperviskositätssyndrom ist der Modellwert identisch mit dem der Hyperamylasämie, was auf ein unspezifisches Modellsignal hindeutet und nicht auf krankheitsspezifische Evidenz.

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

## Sicherheitshinweise

Bitte entnehmen Sie die Sicherheitsinformationen der Packungsbeilage bzw. der Fachinformation.

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004808 | Recarbrio | imipenem monohydrate; cilastatin sodium; relebactam monohydrate | Gram-Negative Bacterial Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für Hyperamylasämie gibt es weder klinische Studien noch Publikationen, und ein biologisch plausibler Wirkmechanismus ist nicht erkennbar. Der hohe Modellwert allein reicht als Grundlage für eine Weiterverfolgung nicht aus (Evidenzlevel L5).

**Um fortzufahren, wäre Folgendes erforderlich:**
- Daten zum Wirkmechanismus von Relebactam (z. B. aus DrugBank), um einen möglichen Bezug zur Amylase-Regulation zu prüfen
- Auswertung der Warnhinweise und Gegenanzeigen aus der Fachinformation für ein Sicherheitsscreening
- Prüfung, ob Hyperamylasämie als Laborbefund überhaupt ein sinnvolles therapeutisches Ziel darstellt
- Erste präklinische oder retrospektive klinische Hinweise auf einen Effekt auf die Serumamylase

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-22 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |
| 2026-12-22 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [ChEMBL CHEMBL3301605 (relebactam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3301605) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

