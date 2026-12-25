---
layout: default
title: Tolvaptan
parent: Nur Modellvorhersage (L5)
nav_order: 473
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
monitor_inn: "TOLVAPTAN"
predicted_indications: ["renal-hepatic-pancreatic dysplasia", "karyomegalic interstitial nephritis", "thoracic malformation", "Joubert syndrome with renal defect", "adult familial nephronophthisis-spastic quadriparesia syndrome", "Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
description: "Tolvaptan: vorhergesagte neue Indikation Renal-hepatic-pancreatic dysplasia (Evidenzstufe L5). Ursprüngliche Indikation: Inappropriate ADH Syndrome"
---

# Tolvaptan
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

## Tolvaptan: Renal-hepatic-pancreatic dysplasia
{: .text-alpha }

## Zusammenfassung

Tolvaptan ist ein selektiver Vasopressin-V2-Rezeptor-Antagonist, der ursprünglich zur Behandlung des Syndroms der inadäquaten ADH-Sekretion (SIADH) und der autosomal-dominanten polyzystischen Nierenerkrankung (ADPKD) zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei der **polyzystischen Nierenerkrankung Typ 3 mit oder ohne polyzystische Lebererkrankung** wirksam sein könnte.
Dafür liegen derzeit **keine registrierten klinischen Studien**, aber **19 Publikationen** vor, darunter zwei Phase-3-RCTs bei ADPKD (TEMPO 3:4 und REPRISE), die jedoch nur indirekt aussagekräftig sind.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Inappropriate ADH Syndrome; Polycystic Kidney, Autosomal Dominant |
| Vorhergesagte neue Indikation | Renal-hepatic-pancreatic dysplasia |
| TxGNN-Vorhersagewert | 0.9998 |
| Evidenzgrad | L5 (laut Bewertung der Datenbasis; die Evidenz stammt aus ADPKD-RCTs und ist für die vorhergesagte Indikation eine Extrapolation) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Proceed with Guardrails |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Tolvaptan (inoffizielle Übersetzung): „Tolvaptan ist ein selektiver Vasopressin-V 2 -Rezeptor-Antagonist mit einer Affinität zum V 2 -Rezeptor, die das 1,8-Fache derjenigen des nativen Arginin-Vasopressins (AVP) beträgt. Die Affinität von Tolvaptan zum V 2 -Rezeptor ist 29-mal so hoch wie die zum V 1a -Rezeptor.“ Englischer Originalwortlaut: "Tolvaptan is a selective vasopressin V 2 -receptor antagonist with an affinity for the V 2 -receptor that is 1.8 times that of native arginine vasopressin (AVP). Tolvaptan affinity for the V 2 -receptor is 29 times that for the V 1a -receptor." ([DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4), Fassung vom 2026-09-30; abgerufen am 2026-11-19). Bekannt ist jedoch: Tolvaptan ist ein selektiver Vasopressin-V2-Rezeptor-Antagonist. Bei polyzystischen Nierenerkrankungen treibt ein erhöhter cAMP-Spiegel die Flüssigkeitssekretion in die Zysten und die Proliferation des Epithels an. Die Blockade des V2-Rezeptors senkt den cAMP-Spiegel in den Zellen des Sammelrohrs.

Tolvaptan ist bereits für ADPKD indiziert. Die polyzystische Nierenerkrankung Typ 3 (GANAB-assoziiert) weist denselben zystischen Phänotyp und einen ähnlichen cAMP-getriebenen Signalweg auf. Die Evidenz für diese Indikation ist daher eine Extrapolation aus der ADPKD-Klasse und kein direkter Nachweis.

Die Literatur enthält die Studien TEMPO 3:4 (PMID 23121377) und REPRISE (PMID 29105594), beides Phase-3-RCTs bei ADPKD. Ob der Nutzen auch bei Leberzysten besteht, müsste separat geprüft werden.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [23121377](https://pubmed.ncbi.nlm.nih.gov/23121377/) | 2012 | RCT | N Engl J Med | TEMPO 3:4: Tolvaptan bei ADPKD; V2-Antagonisten hemmen Zystenwachstum und verlangsamen den Funktionsverlust der Niere |
| [29105594](https://pubmed.ncbi.nlm.nih.gov/29105594/) | 2017 | RCT | N Engl J Med | REPRISE: Wirksamkeit und Sicherheit bei ADPKD im fortgeschrittenen Stadium; frühere Studie zeigte mehr Transaminase- und Bilirubinerhöhungen |
| [39356039](https://pubmed.ncbi.nlm.nih.gov/39356039/) | 2024 | Systematische Übersichtsarbeit | Cochrane Database Syst Rev | Interventionen zur Verhinderung der ADPKD-Progression, u. a. krankheitsmodifizierende Substanzen |
| [40126492](https://pubmed.ncbi.nlm.nih.gov/40126492/) | 2025 | Review | JAMA | Übersicht zu ADPKD, der häufigsten erblichen Nierenerkrankung |
| [41771281](https://pubmed.ncbi.nlm.nih.gov/41771281/) | 2026 | Review | Lancet | Starke Evidenzbasis für Tolvaptan als krankheitsmodifizierende Therapie bei hohem Risiko für Nierenversagen |
| [40268755](https://pubmed.ncbi.nlm.nih.gov/40268755/) | 2025 | Review | Renal Failure | Genetische und klinische Fortschritte bei ADPKD |
| [40726372](https://pubmed.ncbi.nlm.nih.gov/40726372/) | 2025 | Review | Curr Opin Nephrol Hypertens | Tolvaptan bleibt die einzige zugelassene krankheitsmodifizierende Therapie; neue Therapien in Entwicklung |
| [40844441](https://pubmed.ncbi.nlm.nih.gov/40844441/) | 2025 | Review | Am J Kidney Dis | Core Curriculum ADPKD: Diagnose, Prognose und Therapie |
| [35487607](https://pubmed.ncbi.nlm.nih.gov/35487607/) | 2022 | Review | Clin Liver Dis | Polyzystische Nieren-/Lebererkrankung; Tolvaptan kann bei ADPKD die Verschlechterung der Nierenfunktion verlangsamen |
| [33376103](https://pubmed.ncbi.nlm.nih.gov/33376103/) | 2020 | Kommentar | Clin J Am Soc Nephrol | Langzeitsicherheit von Tolvaptan bei ADPKD |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000980 | Samsca | tolvaptan | Inappropriate ADH Syndrome | Gültig |
| EMEA/H/C/002788 | Jinarc | tolvaptan | Polycystic Kidney, Autosomal Dominant | Gültig |
| EMEA/H/C/005961 | Tolvaptan Accord | tolvaptan | Inappropriate ADH Syndrome | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-tolvaptan-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Jinarc übernommen (EMA-Produktnummer EMEA/H/C/002788), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Jinarc wird angewendet, um die Progression von Zystenentwicklung und Niereninsuffizienz bei autosomal-dominanter polyzystischer Nierenerkrankung (ADPKD) bei Erwachsenen mit chronischer Nierenerkrankung (CKD) im Stadium 1 bis 4 zu Behandlungsbeginn mit Anzeichen für rasch fortschreitende Erkrankung zu verlangsamen (siehe Abschnitt 5.1).

Quelle: [Jinarc — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/jinarc-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002788; Fachinformation aktualisiert am 19/08/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-tolvaptan-1 -->

## Sicherheitsaspekte

- **Hinweise aus dem Wissensgraphen (keine Packungsbeilage):** Im TxGNN-Wissensgraphen sind folgende Kontraindikationen hinterlegt: Leberversagen, Leberzirrhose, Substanzmissbrauch/-abhängigkeit, aktive Magengeschwürerkrankung, demyelinisierende Erkrankung.
- **Hepatotoxizität:** Das Risiko von Leberschäden ist bekannt (Transaminase- und Bilirubinerhöhungen in der Literatur); die Leberwerte müssen engmaschig überwacht werden.
- **Arzneimittelwechselwirkungen:** Insgesamt 100 Wechselwirkungen wurden gefunden. Wichtige Beispiele:
  - **Schwerwiegend (Major):** Clarithromycin
  - **Mittelschwer (Moderate):** Aprepitant, Dexamethason, Kaliumpräparate (Kaliumcitrat, -bicarbonat, -chlorid, -gluconat), Eliglustat, Empagliflozin, Loperamid, Miconazol, Naltrexon, Rifaximin, Rolapitant u. a.
  - **Gering (Minor):** Fidaxomicin, Naloxegol, Prucalopirol

Angaben zu Warnhinweisen und Kontraindikationen aus der Packungsbeilage konnten nicht ausgewertet werden; bitte die Fachinformation konsultieren.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Für ADPKD liegen zwei Phase-3-RCTs und mehrere Übersichtsarbeiten vor, und der zugrunde liegende cAMP-Mechanismus ist auf PKD3 plausibel übertragbar. Für PKD3 selbst gibt es jedoch keine direkten Studien, die Evidenz ist eine Extrapolation.

<!-- review:begin de-lic-20261106-tolvaptan-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Für PKD3 selbst gibt es jedoch keine direkten Studien, die Evidenz ist eine Extrapolation, und die Hepatotoxizität sowie der erloschene Zulassungsstatus erfordern Vorsicht.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-tolvaptan-2 -->

**Für das weitere Vorgehen sind erforderlich:**
- Bestätigung des Genotyps (GANAB-assoziierte PKD3)
- Engmaschiges Monitoring der Leberenzyme wegen des bekannten Hepatotoxizitätsrisikos
- Gesonderte Beurteilung des möglichen Nutzens bei Leberzysten
- Auswertung der Packungsbeilage (Warnhinweise und Kontraindikationen)
- Daten zum detaillierten Wirkmechanismus (MOA)

<!-- review:begin de-lic-20261031-tolvaptan-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Prüfung der regionalen Verfügbarkeit, da in Deutschland nur erloschene Zulassungen vorliegen / Auswertung der Packungsbeilage (Warnhinweise und Kontraindikationen)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-tolvaptan-1 -->

---

### Anmerkung zu weiteren Vorhersagen

Die übrigen neun Vorhersagen (u. a. renal-hepatisch-pankreatische Dysplasie, karyomegale interstitielle Nephritis, Joubert-Syndrom mit Nierenbeteiligung) haben sehr hohe Modellwerte, aber keine oder nur indirekte Evidenz. Sie wurden mit „Hold" bzw. „Research Question" bewertet. Das Joubert-Syndrom mit Nierenbeteiligung wäre am ehesten ein Kandidat für präklinische Untersuchungen in Nephronophthise-Modellen.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Prüfung der regionalen Verfügbarkeit, da in Deutschland nur erloschene Zulassungen vorliegen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „und die Hepatotoxizität sowie der erloschene Zulassungsstatus erfordern Vorsicht“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Jinarc als Zitat ergänzt | Belegten Abschnitt ergänzt | [Jinarc — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/jinarc-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

