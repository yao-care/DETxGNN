---
layout: default
title: Meloxicam
parent: Nur Modellvorhersage (L5)
nav_order: 287
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Meloxicam: vorhergesagte neue Indikation Akromesomele Dysplasie, Typ Hunter-Thompson (Evidenzstufe L5). Ursprüngliche Indikation: Rheumatoide Arthritis, Arthrose, Arthropathie…"
monitor_inn: "MELOXICAM"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "WHIM syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Meloxicam
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **8** 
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

## Meloxicam: Von rheumatoider Arthritis zu Akromesomele Dysplasie, Typ Hunter-Thompson
{: .text-alpha }

## Zusammenfassung

Meloxicam ist ein nichtsteroidales Antirheumatikum (NSAR), das ursprünglich bei rheumatoider Arthritis, Arthrose und juveniler idiopathischer Arthritis eingesetzt wird.
Das TxGNN-Modell sagt für **Akromesomele Dysplasie, Typ Hunter-Thompson** eine mögliche Wirksamkeit voraus.
Dafür liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor. Die Vorhersage beruht allein auf dem Modell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Rheumatoide Arthritis, Arthrose, Arthropathie, juvenile idiopathische Arthritis, Spondyloarthropathie |
| Vorhergesagte neue Indikation | Akromesomele Dysplasie, Typ Hunter-Thompson |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Keine zentrale EU-Zulassung (EMA) erfasst – nationale Zulassungen (BfArM) sind in den hier ausgewerteten Daten nicht enthalten |
| Anzahl der Zulassungen | 0 (gültig: 0) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel (oder nicht)?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Meloxicam (inoffizielle Übersetzung): „Meloxicam hat analgetische, entzündungshemmende und fiebersenkende Eigenschaften. Der Wirkmechanismus von Zybic™ ist, wie der anderer NSAR, nicht vollständig geklärt, beinhaltet jedoch eine Hemmung der Cyclooxygenase (COX-1 und COX-2).“ Englischer Originalwortlaut: "Meloxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Zybic™, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec), Fassung vom 2026-09-25; abgerufen am 2026-11-19). Meloxicam ist bekanntermaßen ein NSAR mit bevorzugter COX-2-Hemmung, das prostaglandinvermittelte Entzündung und Schmerz reduziert. Seine Wirksamkeit bei entzündlichen Gelenkerkrankungen ist belegt.

Die vorhergesagte Erkrankung ist eine genetische Skelettdysplasie, die durch Funktionsverlustmutationen in CDMP1/GDF5 verursacht wird. Meloxicam wirkt nicht auf den zugrunde liegenden Defekt im BMP/GDF-Signalweg. Ein klarer mechanistischer Zusammenhang besteht daher nicht. Der hohe Vorhersagewert stammt vom TxGNN-Modell (Deep Learning) und spiegelt vermutlich Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, und keine biologische Begründung.

**Weitere Vorhersagen im Überblick (Rang 2–10):**

| Rang | Erkrankung | Score | Evidenzstufe | Einschätzung |
|---|---|---|---|---|
| 2 | Brachyolmie-Amelogenesis-imperfecta-Syndrom | 0,9992 | L5 | Kein plausibler Mechanismus |
| 3 | Myosklerose | 0,9990 | L5 | Schwach, spekulativ |
| 4 | Brachyolmie | 0,9989 | L5 | Höchstens symptomatische Schmerzlinderung |
| 5 | Pseudoachondroplasie | 0,9981 | L5 | Indirekt; nur Symptomlinderung bei Gelenkschmerz |
| 7 | Rheumatoide Nodulose | 0,9951 | L5 | Indirekt, aus RA-Indikation extrapoliert |
| 9 | WHIM-Syndrom | 0,9938 | L5 | Kein Zusammenhang (CXCR4) |
| 10 | Kolobomatöse Mikrophthalmie-rhizomele Dysplasie | 0,9936 | L5 | Kein plausibler Zusammenhang |

Die Ränge 6 bis 8 liegen nahe an den bereits bestehenden Indikationen und sind daher biologisch deutlich plausibler als die übrigen Vorhersagen.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für die Top-Vorhersage liegt derzeit keine Literatur vor.

Für Rang 8 (RF-positive polyartikuläre juvenile idiopathische Arthritis) wurde eine Publikation identifiziert:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [25057265](https://pubmed.ncbi.nlm.nih.gov/25057265/) | 2014 | Review/Sicherheitsanalyse (Studiendesign anhand des Titels nicht bestätigt) | Pediatric Rheumatology Online Journal | Sicherheit von Celecoxib und nichtselektiven NSAR bei juveniler idiopathischer Arthritis (Phase-4-Register). Betrifft nicht Meloxicam und keine Wirksamkeit bei diesem Subtyp. |

---

## Marktinformationen Deutschland

Laut EMA-Daten (Stand 2026-11-09) waren alle erfassten Zulassungen gültig (EMA-Status „Authorised“). Es handelt sich um Zentralzulassungen der EMA (Nummern EMEA/V/C/…). Angaben zu Darreichungsform und zugelassener Indikation liegen nicht vor. Laut den Daten sind es Tierarzneimittel (EMEA/V = Verfahren für Tierarzneimittel); eine zentrale EU-Zulassung für Menschen ist nicht erfasst.

<!-- review:begin de-lic-20261112-meloxicam-1 -->

> **Prüfkorrektur (2026-11-12)**: Ursprünglich stand hier: „Alle 16 erfassten Zulassungen sind aufgehoben.“ Laut den EMA-Daten (Stand 2026-11-09) waren alle erfassten Zulassungen (Nummern EMEA/V/C/…) gültig („Authorised“); es sind Tierarzneimittel, eine zentrale EU-Zulassung für Menschen ist nicht erfasst. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261112-meloxicam-1 -->

<!-- review:begin de-lic-20261112-meloxicam-2 -->

> **Prüfkorrektur (2026-11-12)**: Ursprünglich stand hier: „Die Produktnamen deuten auf Tierarzneimittel hin; das ist aus den Daten jedoch nicht eindeutig belegt.“ Laut den EMA-Daten (Stand 2026-11-09) waren alle erfassten Zulassungen (Nummern EMEA/V/C/…) gültig („Authorised“); es sind Tierarzneimittel, eine zentrale EU-Zulassung für Menschen ist nicht erfasst. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261112-meloxicam-2 -->

<!-- licenses:begin -->

In den ausgewerteten EMA-Daten ist für diesen Wirkstoff keine zentrale EU-Zulassung eines Humanarzneimittels erfasst; nationale Zulassungen (BfArM) sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitsaspekte

Die Fach- und Gebrauchsinformation konnte nicht ausgewertet werden. Bitte die Packungsbeilage zu Warnhinweisen und Gegenanzeigen konsultieren.

- **Kontraindikationen laut Wissensgraph (nicht Packungsbeilage):** Bluthochdruck, Nierenerkrankung bzw. eingeschränkte Nierenfunktion, Herzinsuffizienz, Herz-Kreislauf-Erkrankungen, Herzinfarkt, Schlaganfall und zerebrovaskuläre Erkrankungen, Gastritis und aktives Magengeschwür, Blutgerinnungsstörungen, Diabetes mellitus, diabetische Ketoazidose, Hyperlipidämie, Anämie und Hämoglobinopathie, Substanzmissbrauch/-abhängigkeit.
- **Arzneimittelwechselwirkungen:** Es wurden 100 Wechselwirkungen erfasst, in der Stichprobe überwiegend mit mäßigem Schweregrad. Wichtige Beispiele:
  - Kortikosteroide (Hydrocortison, Dexamethason, Betamethason, Triamcinolon, Budesonid)
  - Acetylsalicylsäure
  - Metformin sowie Sulfonylharnstoffe (Glimepirid, Chlorpropamid)
  - Mesalazin und Balsalazid
  - Aprepitant
  - Vancomycin und Kanamycin
  - Kaliumcitrat und Kaliumbicarbonat
  - Abführmittel bzw. Darmreinigungsmittel (Natriumsulfat, Picosulfat, Polyethylenglykol)
  - Linaclotid (gering)

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die Top-Vorhersage gibt es weder Studien noch Literatur und keinen plausiblen Mechanismus (Evidenzstufe L5). Zudem ist keine zentrale EU-Zulassung für Menschen erfasst (nur gültige Zulassungen für Tierarzneimittel), und die Sicherheitsdaten aus der Packungsbeilage fehlen.

<!-- review:begin de-lic-20261112-meloxicam-3 -->

> **Prüfkorrektur (2026-11-12)**: Ursprünglich stand hier: „Zudem sind alle Zulassungen in Deutschland aufgehoben,“ Laut den EMA-Daten (Stand 2026-11-09) waren alle erfassten Zulassungen (Nummern EMEA/V/C/…) gültig („Authorised“); es sind Tierarzneimittel, eine zentrale EU-Zulassung für Menschen ist nicht erfasst. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261112-meloxicam-3 -->

**Für ein Weiterkommen sind erforderlich:**
- Packungsbeilage mit Warnhinweisen und Gegenanzeigen beschaffen (blockierende Datenlücke für das Sicherheits-Screening)
- Detaillierte Wirkmechanismus-Daten ergänzen
- Prüfung der näher an der bestehenden Indikation liegenden Kandidaten (Spondyloarthropathie, rheumatoide Nodulose, juvenile idiopathische Arthritis) als priorisierte Forschungsfragen
- Klärung des aktuellen Zulassungs- und Marktstatus in Deutschland, einschließlich humanmedizinischer Präparate

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-12 | Status der 16 erfassten Zulassungen: „aufgehoben“ → „gültig“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | Tierarzneimittel: in den EMA-Daten belegt (EMEA/V/C) | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-12 | „alle Zulassungen aufgehoben“ → keine zentrale EU-Zulassung für Menschen, 16 gültige für Tierarzneimittel | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Zybic (meloxicam) prescribing information, Redmont Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a1c2d65f-ebb1-48bf-8fa1-c216f7d570ec) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

