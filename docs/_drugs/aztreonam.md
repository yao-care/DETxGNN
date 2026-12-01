---
layout: default
title: Aztreonam
parent: Nur Modellvorhersage (L5)
nav_order: 51
evidence_level: L5
indication_count: 10
monitor_inn: "AZTREONAM"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "gonococcal urethritis", "Ureaplasma urethritis", "blood group incompatibility", "premalignant hematological system disease", "epiglottitis", "monoclonal gammopathy", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-11-24
description: "Aztreonam: vorhergesagte neue Indikation Hyperamylasämie (hyperamylasemia) (Evidenzstufe L5). Ursprüngliche Indikation: Gram-Negative Bacterial Infections"
---

# Aztreonam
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

## Aztreonam: Monobactam-Antibiotikum → Hyperamylasämie (hyperamylasemia)
{: .text-alpha }

## Zusammenfassung in einem Satz

Aztreonam ist ein Monobactam-Antibiotikum, das gegen gramnegative Bakterien eingesetzt wird. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Hyperamylasämie (hyperamylasemia)** voraus. Dafür liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Gram-Negative Bacterial Infections;Urinary Tract Infections;Healthcare-Associated Pneumonia;Soft Tissue Infections |
| Vorhergesagte neue Indikation | Hyperamylasämie (hyperamylasemia) |
| TxGNN-Vorhersagewert | 0,9973 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Aztreonam (inoffizielle Übersetzung): „Aztreonam ist ein bakterizider Wirkstoff, der durch Hemmung der bakteriellen Zellwandsynthese wirkt. Aztreonam ist in Gegenwart einiger Beta-Lactamasen gramnegativer und grampositiver Bakterien, sowohl Penicillinasen als auch Cephalosporinasen, wirksam.“ Englischer Originalwortlaut: "Aztreonam is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Aztreonam has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6), Fassung vom 2024-06-03; abgerufen am 2026-11-19). Bekannt ist, dass Aztreonam als Monobactam die Zellwandsynthese gramnegativer aerober Bakterien durch Hemmung des Penicillin-bindenden Proteins 3 (PBP3) blockiert.

Hyperamylasämie ist jedoch ein biochemischer Laborbefund und keine Infektionskrankheit. Ein plausibler mechanistischer Zusammenhang zwischen der antibakteriellen Wirkung von Aztreonam und dieser Erkrankung ist nicht erkennbar. Der hohe Vorhersagewert ist daher sehr wahrscheinlich ein Artefakt des Modells und kein Hinweis auf einen echten therapeutischen Nutzen.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit ist keine zugehörige Literatur verfügbar.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/006113 | Emblaveo | avibactam; aztreonam | Gram-Negative Bacterial Infections; Urinary Tract Infections; Healthcare-Associated Pneumonia; Soft Tissue In… | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: In den zusammengestellten Daten sind 27 Wechselwirkungen verzeichnet. Als mittelschwer eingestuft sind:
  - Picosulfat (Picosulfuric acid)
  - Dicumarol (Dicoumarol)
  - Warfarin

  Weitere erfasste Wechselwirkungen ohne Schweregradangabe betreffen unter anderem Vancomycin, Amikacin, Tacrolimus, Amphotericin B, Heparin und Metronidazol.

Weitere Sicherheitsinformationen entnehmen Sie bitte der Packungsbeilage.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für Hyperamylasämie gibt es weder klinische Studien noch Publikationen, und ein mechanistischer Zusammenhang mit der antibakteriellen Wirkung von Aztreonam ist nicht erkennbar. Die Vorhersage ist rein modellbasiert (Evidenzgrad L5).

**Für ein weiteres Vorgehen ist Folgendes erforderlich:**
- Detaillierte Daten zum Wirkmechanismus (MOA)
- Warn- und Gegenanzeigen aus der Packungsbeilage
- Eine biologisch begründete Hypothese, die erklärt, warum ein Antibiotikum einen erhöhten Amylasespiegel beeinflussen sollte, bevor weitere Ressourcen eingesetzt werden

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

