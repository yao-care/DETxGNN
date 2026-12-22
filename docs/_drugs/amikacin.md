---
layout: default
title: Amikacin
parent: Nur Modellvorhersage (L5)
nav_order: 30
drugbank_id: DB00479
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Amikacin: vorhergesagte neue Indikation Paratyphus (paratyphoid fever) (Evidenzstufe L5). Ursprüngliche Indikation: Atemwegsinfektionen"
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "hyperamylasemia", "polyclonal hyperviscosity syndrome", "meningococcemia"]
---

# Amikacin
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

## Amikacin: Von Atemwegsinfektionen zu Paratyphus
{: .text-alpha }

## Zusammenfassung

Amikacin ist ein Aminoglykosid-Antibiotikum, das in Deutschland (liposomale Formulierung Arikayce) zur Behandlung von Atemwegsinfektionen zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **Paratyphus** wirksam sein könnte.
Die Evidenz ist jedoch schwach: Es gibt **keine klinischen Studien** und **8 Publikationen**, überwiegend Epidemiologie, Antibiogramm-Erhebungen und Fallberichte, ohne klinischen Wirksamkeitsnachweis für Amikacin.

---

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Atemwegsinfektionen |
| Vorhergesagte neue Indikation | Paratyphus (paratyphoid fever) |
| TxGNN-Vorhersagewert | 0,9982 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Amikacin (inoffizielle Übersetzung): „Amikacin, ein Aminoglykosid, bindet an das prokaryotische Ribosom und hemmt die Proteinsynthese in empfindlichen Bakterien. Es wirkt in vitro bakterizid gegen grampositive und gramnegative Bakterien.“ Englischer Originalwortlaut: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), Fassung vom 2026-07-27; abgerufen am 2026-11-19). Amikacin gehört jedoch zur Klasse der Aminoglykoside, ist gegen viele gramnegative Bakterien wirksam, und seine Wirksamkeit bei Atemwegsinfektionen ist belegt. Eine Aktivität gegen *Salmonella paratyphi* ist daher biologisch plausibel.

Dem stehen erhebliche Einschränkungen gegenüber: Aminoglykoside dringen schlecht in Zellen ein, *Salmonella* ist aber ein fakultativ intrazellulärer Erreger. In der klinischen Praxis gelten Aminoglykoside bei Typhus bzw. Paratyphus deshalb generell nicht als wirksam. Standardtherapien sind Fluorchinolone, Cephalosporine der dritten Generation und Azithromycin. Die abgerufene Literatur belegt keine klinische Wirksamkeit von Amikacin.

Hinweis zu weiteren Vorhersagen: Für Typhus (Rang 4) existiert eine In-vitro-Studie (PMID 19554971) mit Empfindlichkeit von *S. Typhi* gegenüber Amikacin. Eine chinesische Vergleichsstudie (PMID 2598731) berichtete zudem eine klinische Ansprechrate von nur 36,4 % unter Amikacin gegenüber 100 % unter Ofloxacin.

---

## Evidenz aus klinischen Studien

Derzeit sind keine einschlägigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Fachzeitschrift | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Epidemiologie/Surveillance | The new microbiologica | Auftreten von *S. typhi* und *S. paratyphi* bei Durchfallerkrankungen in Jordanien 1988–2000 |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Kohorte/Antibiogramm | Med J Armed Forces India | Erneute Chloramphenicol-Empfindlichkeit bei Enterischem Fieber (45 Fälle, Nordindien) |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Prospektive Kohorte | J Indian Med Assoc | Klinisches Profil und Antibiotika-Empfindlichkeit bei 145 Kindern mit Enterischem Fieber |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Antibiogramm-Erhebung | JNMA | Häufigkeit von Blutkultur-Isolaten und deren Resistenzmuster in einem Lehrkrankenhaus |
| [16410091](https://pubmed.ncbi.nlm.nih.gov/16410091/) | 2006 | Fallserie | J Pediatr Surg | Milzabszess bei 4 Kindern, behandelt mit Drainage und Antibiotika |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Mikrobiologische Erhebung | Pak J Biol Sci | Isolierung von *S. paratyphi* bei Patienten mit Enterischem Fieber in Quetta |
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Klinischer Bericht | Mikrobiyoloji bulteni | Antibiotika und Behandlungsergebnisse bei 48 Patienten mit Paratyphus-B-Infektion |
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Fallbericht | Pediatr Hematol Oncol | Akalkulöse Cholezystitis durch *S. paratyphi* B bei einem Kind mit Leukämie, erfolgreich mit Cefepim, Amikacin und G-CSF behandelt |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005264 | Arikayce liposomal | amikacin sulfate | Respiratory Tract Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitshinweise

- **Aus dem Wissensgraphen abgeleitete Kontraindikationen** (keine Angaben aus dem Beipackzettel): Nierenerkrankung, Pyoureter, Hyperkalzämie, Nephrokalzinose, Störungen des Phosphorstoffwechsels, zentral bedingter Schwindel, Myasthenia gravis (auch adulte Form), Erkrankungen der neuromuskulären Endplatte, Parkinson-Syndrome und Morbus Parkinson.
- **Arzneimittelwechselwirkungen** (100 Einträge erfasst; Auswahl):
  - **Schwerwiegend (Major):** Magnesiumsulfat, Mannitol
  - **Moderat:** Amphotericin B (inkl. liposomaler, Lipidkomplex- und Cholesterylsulfat-Formen), Kanamycin, Neomycin (auch topisch), Acetylsalicylsäure, Exenatid, Protonenpumpenhemmer (Omeprazol, Esomeprazol, Lansoprazol, Dexlansoprazol, Pantoprazol, Rabeprazol), Mesalazin, Balsalazid, Olsalazin

<!-- review:begin de-lic-20261106-amikacin-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Diese Zulassung ist erloschen bzw. widerrufen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-amikacin-1 -->

Weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) sind der Fachinformation zu entnehmen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich ausschließlich auf ein Modell und auf indirekte Literatur ohne klinischen Wirksamkeitsnachweis. Zusätzlich sprechen die schlechte intrazelluläre Penetration, die schwache klinische Ansprechrate in einer Vergleichsstudie und die etablierten Standardtherapien gegen einen Nutzen. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-amikacin-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland im Handel, 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-amikacin-1 -->

**Für ein Weiterverfolgen wären erforderlich:**
- Daten zum Wirkmechanismus (MOA)
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) als Grundlage für ein Sicherheitsscreening
- Kontrollierte klinische Daten zur Wirksamkeit von Amikacin bei Paratyphus/Typhus im Vergleich zur Standardtherapie
- Klärung der Zulassungs- und Verfügbarkeitssituation in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Diese Zulassung ist erloschen bzw. widerrufen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

