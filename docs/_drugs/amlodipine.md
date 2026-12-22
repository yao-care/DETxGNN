---
layout: default
title: Amlodipine
parent: Nur Modellvorhersage (L5)
nav_order: 31
drugbank_id: DB00381
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Amlodipine: vorhergesagte neue Indikation Hirnstamminfarkt (Evidenzstufe L5). Ursprüngliche Indikation: Hypertonie"
monitor_inn: "AMLODIPINE"
predicted_indications: ["brain stem infarction", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "cerebral artery occlusion", "Braddock syndrome", "MRI defined brain infarct", "ABri amyloidosis", "intracerebral hemorrhage"]
---

# Amlodipine
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **9** 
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

## Amlodipin: Von Hypertonie zu Hirnstamminfarkt
{: .text-alpha }

## Zusammenfassung in einem Satz

Amlodipin ist ein Calciumkanalblocker, der ursprünglich zur Behandlung von Bluthochdruck eingesetzt wird.
Das TxGNN-Modell sagt voraus, dass er bei **Hirnstamminfarkt** wirksam sein könnte (Rang 1 der Vorhersagen). Für diese Indikation liegen jedoch **keine klinischen Studien und keine Publikationen** vor.
Die am besten belegte Richtung unter den Vorhersagen ist die **intrazerebrale Blutung** (Sekundärprävention) mit **4 klinischen Studien** und **8 Publikationen**, allerdings nur als Bestandteil einer Dreifachkombination.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hypertonie |
| Vorhergesagte neue Indikation | Hirnstamminfarkt |
| TxGNN-Vorhersagewert | 0,9994 |
| Evidenzgrad | L5 (nur Modellvorhersage) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 8 von 8) |
| Anzahl der Zulassungen | 8 (gültig: 8) |
| Empfohlene Entscheidung | Hold |

Hinweis: Weitere Vorhersagen weisen höhere Evidenzgrade auf, z. B. die intrazerebrale Blutung (L1, mit Einschränkungen, siehe unten) und der Verschluss zerebraler Arterien (L3, überwiegend präklinisch).

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Amlodipine (inoffizielle Übersetzung): „Amlodipin ist ein Dihydropyridin-Calciumantagonist (Calciumionen-Antagonist oder Slow-Channel-Blocker), der den transmembranären Einstrom von Calciumionen in die glatte Gefäßmuskulatur und den Herzmuskel hemmt. Experimentelle Daten deuten darauf hin, dass Amlodipin sowohl an Dihydropyridin- als auch an Nicht-Dihydropyridin-Bindungsstellen bindet.“ Englischer Originalwortlaut: "Amlodipine is a dihydropyridine calcium antagonist (calcium ion antagonist or slow-channel blocker) that inhibits the transmembrane influx of calcium ions into vascular smooth muscle and cardiac muscle. Experimental data suggest that amlodipine binds to both dihydropyridine and nondihydropyridine binding sites." ([DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487), Fassung vom 2026-09-28; abgerufen am 2026-11-19). Bekannt ist: Amlodipin ist ein Calciumkanalblocker vom Dihydropyridin-Typ. Er erweitert die Gefäße und senkt den Blutdruck. Seine Wirksamkeit bei Hypertonie ist belegt.

Der Blutdruck ist der wichtigste beeinflussbare Risikofaktor für Schlaganfälle. Mechanistisch ist daher denkbar, dass Amlodipin über Blutdrucksenkung und Gefäßwirkung das zerebrovaskuläre Risiko verringert. Für den Hirnstamminfarkt selbst wurden jedoch weder Studien noch Literatur gefunden, die Vorhersage beruht allein auf dem Modell.

Präklinische Daten stützen eine neuroprotektive Wirkung bei zerebraler Ischämie (verkleinerte Infarktgröße, antiapoptotische und antioxidative Effekte, additive Wirkung mit Atorvastatin in Tiermodellen). Die klinischen Belege stammen dagegen aus Kombinationsregimen, sodass ein amlodipinspezifischer Beitrag nicht abgrenzbar ist.

---

## Evidenz aus klinischen Studien

Für den Spitzenkandidaten **Hirnstamminfarkt** sind derzeit keine einschlägigen klinischen Studien registriert.

Für die klinisch am besten belegte Vorhersage, **intrazerebrale Blutung** (TxGNN-Wert 0,9979), liegen folgende Studien vor:

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT02699645](https://clinicaltrials.gov/study/NCT02699645) | Phase 3 | Abgeschlossen | 1671 | TRIDENT: intensivere Blutdrucksenkung mit einer Dreifachkombinations-Pille (niedrig dosiert) zur Verhinderung eines erneuten Schlaganfalls nach intrazerebraler Blutung |
| [NCT07458880](https://clinicaltrials.gov/study/NCT07458880) | Nicht zugeordnet | Rekrutierend | 140 | Dreifache antihypertensive Therapie nach intrazerebraler Blutung mit TRICH-Score; Ergebnisse noch nicht verfügbar |
| [NCT03783754](https://clinicaltrials.gov/study/NCT03783754) | Nicht zugeordnet | Abgebrochen | 4 | MRT-Teilstudie von TRIDENT; Daten kaum verwertbar |
| [NCT03785067](https://clinicaltrials.gov/study/NCT03785067) | Phase 3 | Abgebrochen | 1 | Kognitive Teilstudie von TRIDENT; Daten praktisch nicht verwertbar |

Für **Verschluss zerebraler Arterien** sind drei Studien registriert (NCT03783754, NCT03785067 und die Phase-4-Studie [NCT00805311](https://clinicaltrials.gov/study/NCT00805311) zur Endarteriektomie versus optimale medikamentöse Therapie, 400 Teilnehmer); alle wurden abgebrochen, und Amlodipin ist nicht die geprüfte Einzelintervention.

---

## Literaturevidenz

Zur intrazerebralen Blutung (Auswahl):

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [42019018](https://pubmed.ncbi.nlm.nih.gov/42019018/) | 2026 | RCT | N Engl J Med | TRIDENT-Hauptergebnisse: Dreifach-Niedrigdosis-Pille nach intrazerebraler Blutung |
| [34994269](https://pubmed.ncbi.nlm.nih.gov/34994269/) | 2022 | Studiendesign | Int J Stroke | TRIDENT: Begründung, Design und Fortschritt |
| [14717341](https://pubmed.ncbi.nlm.nih.gov/14717341/) | 2003 | RCT (indirekt) | Hypertens Res | CASE-J: Candesartan versus Amlodipin bei Hypertonie |
| [3154329](https://pubmed.ncbi.nlm.nih.gov/3154329/) | 1988 | Übersichtsarbeit | Cardiovasc Drugs Ther | Calciumantagonisten bei Hypertonie und Arrhythmien |
| [19299323](https://pubmed.ncbi.nlm.nih.gov/19299323/) | 2009 | Fallbericht | Ann Pharmacother | Wahrscheinliches Amlodipin-induziertes Angioödem bei Thalamusblutung |

Zum Verschluss zerebraler Arterien (präklinisch):

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [17070425](https://pubmed.ncbi.nlm.nih.gov/17070425/) | 2006 | Präklinisch | Am J Hypertens | Amlodipin verkleinert die Infarktgröße bei ApoE-defizienten Mäusen |
| [17904110](https://pubmed.ncbi.nlm.nih.gov/17904110/) | 2007 | Präklinisch | Brain Res | Calciumkanalblocker mit antioxidativer Wirkung schützen Neuronen nach transienter Ischämie |
| [21538457](https://pubmed.ncbi.nlm.nih.gov/21538457/) | 2011 | Präklinisch | J Neurosci Res | Amlodipin plus Atorvastatin: antiapoptotische und antiautophagische Schutzwirkung nach MCAO |
| [20971084](https://pubmed.ncbi.nlm.nih.gov/20971084/) | 2011 | Präklinisch | Brain Res | Synergistischer Nutzen von Amlodipin plus Atorvastatin |
| [21276424](https://pubmed.ncbi.nlm.nih.gov/21276424/) | 2011 | Präklinisch | Brain Res | Schutz vor ischämischem Schlaganfallschaden durch die Kombination |

---

## Marktinformationen Deutschland

Es handelt sich um zentrale EU-Zulassungen (EMEA) von Kombinationspräparaten; Anzahl und Status der Zulassungen zeigt die Tabelle unten.

<!-- review:begin de-lic-20261201s-amlodipine-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle acht Zulassungen sind gültig. Es handelt sich um zentrale EU-Zulassungen (EMEA) von Kombinationspräparaten.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-amlodipine-1 -->

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000716 | Exforge | valsartan; amlodipine (as amlodipine besilate) | Hypertension | Gültig |
| EMEA/H/C/000774 | Copalia | valsartan; amlodipine (as amlodipine besilate) | Hypertension | Gültig |
| EMEA/H/C/000776 | Dafiro | amlodipine; valsartan | Hypertension | Gültig |
| EMEA/H/C/001068 | Exforge HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Hypertension | Gültig |
| EMEA/H/C/001159 | Copalia HCT | amlodipine; valsartan; hydrochlorothiazide | Hypertension | Gültig |
| EMEA/H/C/001160 | Dafiro HCT | valsartan; hydrochlorothiazide; amlodipine besilate | Hypertension | Gültig |
| EMEA/H/C/001224 | Twynsta | telmisartan; amlodipine | Hypertension | Gültig |
| EMEA/H/C/004037 | Amlodipine / Valsartan Mylan | amlodipine besilate; valsartan | Hypertension | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen (keine Packungsbeilagen-Angaben):** Leberversagen, Nierenerkrankung, Pankreatitis, Lebererkrankung, Gallenblasenerkrankung, Hypothyreose, Angioödem (inkl. hereditäres), systemischer Lupus erythematodes, Myopathie, familiäre periodische Paralyse, Kaliummangel, Diabetes mellitus bzw. diabetische Ketoazidose, Neutropenie/Agranulozytose, hypotensive Störungen, Hyperparathyreoidismus.
- **Arzneimittelwechselwirkungen:** 100 Wechselwirkungen erfasst; die aufgeführten sind überwiegend von mittlerem Schweregrad, z. B. mit Hydrocortison, Dexamethason, Betamethason, Budesonid, Aprepitant, Acetylsalicylsäure, Bupropion, Clarithromycin, Clotrimazol, Canagliflozin, Dapagliflozin sowie verschiedenen Calciumsalzen.
- **Hinweise aus der Literatur:** Fallberichte zu Angioödem, Überdosierung mit nichtkardiogenem Lungenödem und Hypoxie während Einlungenventilation. Bei hypoxischer Lungenerkrankung können Vasodilatatoren das Ventilations-Perfusions-Verhältnis verschlechtern.

Für Warnhinweise und Gegenanzeigen aus der Packungsbeilage ist die Fachinformation heranzuziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für den Spitzenkandidaten Hirnstamminfarkt gibt es ausschließlich eine Modellvorhersage ohne Studien oder Literatur (L5). Die stärkste klinische Evidenz (TRIDENT, intrazerebrale Blutung) betrifft eine Dreifachkombination; ein amlodipinspezifischer Effekt ist nicht abgrenzbar. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-amlodipine-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland aktuell im Handel, alle 8 Zulassungen sind gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-amlodipine-2 -->

**Für ein Weiterkommen sind erforderlich:**
- Detaillierte Mechanismusdaten (MOA), z. B. aus DrugBank
- Warnhinweise und Gegenanzeigen aus der Packungsbeilage (BfArM); ohne diese ist ein Sicherheitsscreening nicht möglich
- Auswertung der TRIDENT-Daten hinsichtlich des Beitrags einzelner Komponenten
- Klinische oder zumindest gezielte Beobachtungsdaten zu Hirnstamminfarkt bzw. zerebralem Arterienverschluss
- Klärung des Zulassungs- und Marktstatus in Deutschland (Einzelpräparate, Darreichungsformen)

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Sdamlo (amlodipine) prescribing information, Pangea Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=886a7f97-60a4-4206-a6c7-5206069ed487) |
| 2026-12-01 | „Alle acht Zulassungen gültig“ → entfernt; zentrale EU-Zulassungen von Kombinationspräparaten bleibt | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

