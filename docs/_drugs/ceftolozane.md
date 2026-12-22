---
layout: default
title: Ceftolozane
parent: Nur Modellvorhersage (L5)
nav_order: 105
drugbank_id: DB09050
evidence_level: L5
indication_count: 10
monitor_inn: "Ceftolozane"
predicted_indications: ["Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "urogenital tuberculosis", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease"]
last_modified_at: 2026-11-24
description: "Ceftolozane: vorhergesagte neue Indikation Ureaplasma-Urethritis (Ureaplasma urethritis) (Evidenzstufe L5). Ursprüngliche Indikation: Bacterial Infections"
---

# Ceftolozane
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

## Ceftolozan: Cephalosporin-Antibiotikum (Beta-Laktam) → Ureaplasma-Urethritis (Ureaplasma urethritis)
{: .text-alpha }

## Zusammenfassung in einem Satz

Ceftolozan ist ein Cephalosporin-Antibiotikum, das auf Basis der lokalen Zulassungsdaten zur Behandlung bakterieller Infektionen eingesetzt wird.
Das TxGNN-Modell sagt voraus, dass es bei **Ureaplasma-Urethritis (Ureaplasma urethritis)** wirksam sein könnte.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Bacterial Infections |
| Vorhergesagte neue Indikation | Ureaplasma-Urethritis (Ureaplasma urethritis) |
| TxGNN-Vorhersagewert | 0,9989 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold (zurückstellen) |

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Ceftolozane folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Inhibitor bakterieller Penicillin-bindender Proteine“. Englischer Originalwortlaut: "Bacterial penicillin-binding protein inhibitor" ([ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250), CC BY-SA 3.0; abgerufen am 2026-12-01). Bekannt ist: Ceftolozan ist ein Cephalosporin und gehört damit zu den Beta-Laktamen, die die bakterielle Zellwandsynthese hemmen. Seine Aktivität liegt vor allem gegenüber *Pseudomonas aeruginosa* und Enterobacterales.

Aus mechanistischer Sicht ist die Vorhersage **nicht gut gestützt**: Ureaplasmen besitzen keine Zellwand, sodass Beta-Laktame gegen sie nicht wirksam sein sollten. Der hohe Vorhersagewert spiegelt wahrscheinlich nur die allgemeine Assoziation mit „bakterieller Infektion“ wider und ist kein Hinweis auf eine tatsächliche Wirksamkeit. Es handelt sich um eine reine Modellvorhersage.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/003772 | Zerbaxa | ceftolozane sulfate; tazobactam sodium | Bacterial Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** In der Interaktionsabfrage wurden 11 Wechselwirkungen mit mäßigem Schweregrad gefunden, u. a. mit:
  - Aminoglykosiden: Kanamycin, Neomycin, Streptomycin, Amikacin (auch liposomal), Gentamicin
  - Gerinnungshemmern: Warfarin, Dicoumarol
  - Weiteren Wirkstoffen: Chloramphenicol, Ethinylestradiol, Mycophenolsäure

Weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) entnehmen Sie bitte der Fachinformation.

## Fazit und nächste Schritte

**Entscheidung: Hold (zurückstellen)**

**Begründung:**
Für Ureaplasma-Urethritis liegen weder klinische Studien noch Literatur vor, und der Wirkmechanismus von Ceftolozan (Zellwandhemmung) passt nicht zu Ureaplasmen, die keine Zellwand besitzen. Der hohe Vorhersagewert allein reicht nicht aus.

**Für ein Weiterkommen sind erforderlich:**
- In-vitro-Empfindlichkeitsdaten von Ceftolozan gegenüber Ureaplasma-Spezies
- Detaillierte Daten zum Wirkmechanismus
- Auswertung der Warnhinweise und Gegenanzeigen aus der Fachinformation (BfArM)
- Bei positiven In-vitro-Daten: Planung erster klinischer Studien

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-01 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [ChEMBL CHEMBL1213250 (ceftolozane sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1213250) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

