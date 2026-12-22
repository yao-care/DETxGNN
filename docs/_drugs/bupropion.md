---
layout: default
title: Bupropion
parent: Hohe Evidenz (L1-L2)
nav_order: 84
drugbank_id: DB01156
evidence_level: L1
indication_count: 10
last_modified_at: 2026-11-24
description: "Bupropion: vorhergesagte neue Indikation Aufmerksamkeitsdefizit-/Hyperaktivitätsstörung (ADHS) (Evidenzstufe L1). Ursprüngliche Indikation: Adipositas"
monitor_inn: "Bupropion"
predicted_indications: ["attention deficit-hyperactivity disorder", "attention deficit hyperactivity disorder, inattentive type", "faciodigitogenital syndrome", "specific developmental disorder", "chondromyxoid fibroma", "proximal 16p11.2 microdeletion syndrome", "hypervitaminosis", "benign paroxysmal torticollis of infancy", "trigeminal nerve neoplasm", "obsolete hypertelorism (disease)"]
---

# Bupropion
{: .fs-9 }

Evidenzniveau: **L1** | Vorhergesagte Indikationen: **10** 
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

## Bupropion: Von Adipositas/Übergewicht zu Aufmerksamkeitsdefizit-/Hyperaktivitätsstörung (ADHS)
{: .text-alpha }

## Zusammenfassung

Bupropion ist in der EU als Bestandteil des Kombinationspräparats Mysimba zur Behandlung von Adipositas und Übergewicht zentral zugelassen. Das TxGNN-Modell sagt voraus, dass es bei **Aufmerksamkeitsdefizit-/Hyperaktivitätsstörung (ADHS)** wirksam sein könnte. Diese Richtung wird derzeit durch **6 klinische Studien** (davon 1 abgeschlossene Phase-3-Studie) und **20 Publikationen** gestützt.

<!-- review:begin de-lic-20261124b-bupropion-1 -->

> **Prüfkorrektur (2026-11-24)**: Ursprünglich stand hier: „Bupropion war in Deutschland bzw. der EU als Bestandteil des Kombinationspräparats Mysimba zur Behandlung von Adipositas und Übergewicht zugelassen.“ Korrigiert: Laut EMA-Daten (Stand 2026-11-16) ist Mysimba (EMEA/H/C/003687, Bupropion/Naltrexon) gültig („Authorised“); die Vergangenheitsform „war … zugelassen“ legte ein Erlöschen nahe. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261124b-bupropion-1 -->

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Adipositas; Übergewicht |
| Vorhergesagte neue Indikation | Aufmerksamkeitsdefizit-/Hyperaktivitätsstörung (ADHS) |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzgrad | L1 (laut Datenbasis; siehe Hinweis unten) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Proceed with Guardrails (Fortführung mit Schutzmaßnahmen) |

*Hinweis zum Evidenzgrad:* Streng nach den Regeln (≥2 abgeschlossene Phase-3-RCTs für L1) liegt nur eine abgeschlossene Phase-3-Studie vor, ergänzt durch eine Phase-2/3-Studie, eine Phase-4-Studie und mehrere systematische Übersichtsarbeiten. Die Einstufung L1 stammt aus der Bewertung der Datenbasis; konservativ betrachtet wäre L2 angemessen.

---

## Warum ist diese Vorhersage plausibel?

Detaillierte Daten zum Wirkmechanismus sind in der Datenbasis nicht hinterlegt. Pharmakologische Daten zeigen jedoch, dass Bupropion an den Transportern für Noradrenalin (NET, SLC6A2) und Dopamin (DAT, SLC6A3) ansetzt und deren Wiederaufnahme hemmt. Es besitzt keine serotonerge Aktivität.

Die ursprüngliche Indikation (Adipositas) wurde mit der Fixkombination Bupropion/Naltrexon (Mysimba) adressiert. Die ADHS ist hingegen durch eine Dysfunktion der noradrenergen und dopaminergen Signalwege gekennzeichnet. Genau diese Systeme werden von etablierten ADHS-Therapien (Stimulanzien, Atomoxetin) beeinflusst. Daher ist ein Nutzen von Bupropion bei Aufmerksamkeit, Hyperaktivität und Impulsivität mechanistisch nachvollziehbar. Es wird in Übersichtsarbeiten als Nicht-Stimulanzien-Option für Erwachsene geführt, die Stimulanzien nicht vertragen oder nicht ausreichend darauf ansprechen.

Weitere vorhergesagte Indikationen (z. B. ADHS, vorwiegend unaufmerksamer Typ) haben nur indirekte Evidenz. Für die übrigen Vorhersagen mit hohem Modellwert (u. a. faziodigitogenitales Syndrom, Chondromyxoidfibrom, Hypervitaminose) besteht weder ein erkennbarer Mechanismus noch klinische Evidenz; sie sind vermutlich Modellartefakte.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmer | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT00048360](https://clinicaltrials.gov/study/NCT00048360) | Phase 3 | Abgeschlossen | 162 | Randomisierte, doppelblinde, placebokontrollierte 8-Wochen-Studie mit Bupropion XL (300–450 mg/Tag) bei Erwachsenen mit ADHS; direkte Wirksamkeitsevidenz |
| [NCT00936299](https://clinicaltrials.gov/study/NCT00936299) | Phase 4 | Abgeschlossen | 105 | Bupropion bei Jugendlichen mit ADHS und Substanzgebrauchsstörung |
| [NCT00061087](https://clinicaltrials.gov/study/NCT00061087) | Phase 2/3 | Abgeschlossen | 115 | Behandlung von ADHS bei Erwachsenen unter Methadonsubstitution (Bupropion-Arm zu bestätigen) |
| [NCT01270555](https://clinicaltrials.gov/study/NCT01270555) | Nicht zutreffend | Abgeschlossen | 32 | Offene Studie zu Bupropion SR bei erwachsenen ADHS-Patienten mit Substanzgebrauchsstörung |
| [NCT00000268](https://clinicaltrials.gov/study/NCT00000268) | Nicht zutreffend | Abgeschlossen | 32 | Kokainabhängigkeit und Aufmerksamkeitsdefizitstörung; nur indirekte ADHS-Evidenz |
| [NCT04553263](https://clinicaltrials.gov/study/NCT04553263) | Frühe Phase 1 | Zurückgezogen | 0 | Rückfallprävention bei Stimulanzienabhängigkeit; keine Daten, nicht ADHS-spezifisch |

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Zeitschrift | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [28965364](https://pubmed.ncbi.nlm.nih.gov/28965364/) | 2017 | Cochrane-Review | Cochrane Database Syst Rev | Bupropion bei ADHS im Erwachsenenalter als Alternative zu Stimulanzien |
| [30097390](https://pubmed.ncbi.nlm.nih.gov/30097390/) | 2018 | Systematischer Review/Netzwerk-Metaanalyse | Lancet Psychiatry | Vergleichende Wirksamkeit und Verträglichkeit von ADHS-Medikamenten bei Kindern, Jugendlichen und Erwachsenen |
| [33085721](https://pubmed.ncbi.nlm.nih.gov/33085721/) | 2020 | Systematischer Review/Netzwerk-Metaanalyse | PLoS One | Pharmakologische Behandlung von ADHS bei Erwachsenen im Vergleich |
| [40203844](https://pubmed.ncbi.nlm.nih.gov/40203844/) | 2025 | Systematischer Review/Netzwerk-Metaanalyse | Lancet Psychiatry | Kardiovaskuläre Sicherheit von ADHS-Medikamenten |
| [27738872](https://pubmed.ncbi.nlm.nih.gov/27738872/) | 2017 | Netzwerk-Metaanalyse | Mol Neurobiol | Wirksamkeit und Sicherheit von ADHS-Behandlungen bei Kindern und Jugendlichen |
| [37405312](https://pubmed.ncbi.nlm.nih.gov/37405312/) | 2023 | Review | Health Psychol Res | Pharmakologie von Bupropion bei Depression, ADHS und Raucherentwöhnung |
| [38915262](https://pubmed.ncbi.nlm.nih.gov/38915262/) | 2024 | Review | Expert Rev Neurother | Nicht-Stimulanzien bei ADHS im Erwachsenenalter |
| [39172673](https://pubmed.ncbi.nlm.nih.gov/39172673/) | 2024 | Review | Am Fam Physician | ADHS bei Erwachsenen: Diagnostik und Therapie |
| [26601963](https://pubmed.ncbi.nlm.nih.gov/26601963/) | 2016 | Review | Curr Pharm Des | Wirkungen und Nebenwirkungen von ADHS-Medikamenten; Bupropion als gebräuchliche Option |
| [19023824](https://pubmed.ncbi.nlm.nih.gov/19023824/) | 2008 | Post-hoc-Analyse | Nicotine Tob Res | Raucherentwöhnung mit Bupropion und Nikotinpflaster in Abhängigkeit von ADHS-Symptomtyp |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/003687 | Mysimba | bupropion hydrochloride; naltrexone hydrochloride | Obesity; Overweight | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Zytotoxizität

Bupropion ist kein Antineoplastikum; dieser Abschnitt entfällt.

---

## Sicherheitsaspekte

Die folgenden Punkte stammen aus dem Wissensgraphen (Gegenanzeigen-Beziehungen zwischen Wirkstoff und Erkrankung), nicht aus dem Beipackzettel:

- **Mögliche Kontraindikationen/Risikokonstellationen (Wissensgraph):** Epilepsie, Bluthochdruck, Leberinsuffizienz/Lebererkrankung/Leberzirrhose, Nierenerkrankung, Herzinfarkt, bipolare Störung (manische Phase), psychotische Störungen, Schizophrenie-ähnliche und schizoaffektive Störungen, Angststörungen, Anorexia nervosa, Bulimia nervosa, Substanzmissbrauch/-abhängigkeit (u. a. Opiat-/Morphinabhängigkeit), Tumoren des zentralen Nervensystems, Gallenblasenerkrankungen, Hämoglobinopathie.
- **Pharmakologische Zielstrukturen:** Noradrenalin-Transporter (NET) und Dopamin-Transporter (DAT). Klassische Wechselwirkungsdaten mit anderen Arzneimitteln liegen nicht vor.
- **Spezifische Schutzmaßnahmen für ADHS:** Krampfanfallrisiko (Senkung der Krampfschwelle), Blutdruckeffekte sowie Vorsicht bei Begleiterkrankungen wie Substanzgebrauchsstörung oder Essstörungen.

Angaben aus dem Beipackzettel (Warnhinweise, Gegenanzeigen) liegen nicht vor. Bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails (Fortführung mit Schutzmaßnahmen)**

**Begründung:**
Es gibt eine abgeschlossene, placebokontrollierte Phase-3-Studie sowie weitere Studien und Übersichtsarbeiten (u. a. ein Cochrane-Review), die Bupropion bei ADHS im Erwachsenenalter stützen. Der Mechanismus (Hemmung der Noradrenalin-/Dopamin-Wiederaufnahme) ist plausibel. Die Sicherheitsdaten sind jedoch lückenhaft.

<!-- review:begin de-lic-20261106-bupropion-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die Sicherheitsdaten sind jedoch lückenhaft, und die deutsche Zulassung ist erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-bupropion-1 -->

**Für das weitere Vorgehen sind erforderlich:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) – derzeit blockierende Datenlücke für die Sicherheitsprüfung
- Detaillierte Mechanismusdaten (z. B. aus DrugBank)
- Prüfung weiterer Phase-3-Studien zur Absicherung des Evidenzgrads
- Sicherheitsplan für Risikogruppen (Krampfanfälle, Hypertonie, Substanzgebrauch, Essstörungen)
- Klärung des regulatorischen Weges
- Überprüfung der Bupropion-Arme in NCT00061087 sowie der Formulierung in NCT00048360

<!-- review:begin de-lic-20261201s-bupropion-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Klärung des regulatorischen Weges, da in Deutschland aktuell eine gültige Zulassung besteht (1 von 1)“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-bupropion-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „und die deutsche Zulassung ist erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-24 | „Bupropion war in Deutschland bzw. der EU als Bestandteil des Kombinationspräpara“ → „Bupropion ist in der EU als Bestandteil des Kombinationspräparats Mysimba zur Be“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Klärung …, da gültige Zulassung (1 von 1)“ → ohne Begründung | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

