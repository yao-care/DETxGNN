---
layout: default
title: Cobimetinib
parent: Nur Modellvorhersage (L5)
nav_order: 122
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Cobimetinib: vorhergesagte neue Indikation Amyotrophe Lateralsklerose (Evidenzstufe L5). Ursprüngliche Indikation: Melanom"
monitor_inn: "cobimetinib"
predicted_indications: ["amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "Mills syndrome", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "amyotrohpic lateral sclerosis type 22", "monomelic amyotrophy"]
---

# Cobimetinib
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

## Cobimetinib: Von Melanom zu Amyotrophe Lateralsklerose
{: .text-alpha }

## Zusammenfassung in einem Satz

Cobimetinib (Handelsname Cotellic) wurde ursprünglich zur Behandlung des Melanoms zugelassen. Das TxGNN-Modell sagt voraus, dass es bei **amyotropher Lateralsklerose (ALS)** wirksam sein könnte. Dafür liegen in den für diesen Bericht zusammengestellten Daten **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Melanom |
| Vorhergesagte neue Indikation | Amyotrophe Lateralsklerose |
| TxGNN-Vorhersagewert | 0,9973 |
| Evidenzniveau | L5 (nur Modellvorhersage) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Cobimetinib (inoffizielle Übersetzung): „Cobimetinib ist ein reversibler Inhibitor der Mitogen-aktivierten Proteinkinase (MAPK)/extrazellulär signalregulierten Kinase 1 (MEK1) und MEK2. MEK-Proteine sind vorgeschaltete Regulatoren des Signalwegs der extrazellulär signalverwandten Kinase (ERK), der die Zellproliferation fördert.“ Englischer Originalwortlaut: "Cobimetinib is a reversible inhibitor of mitogen-activated protein kinase (MAPK)/extracellular signal regulated kinase 1 (MEK1) and MEK2. MEK proteins are upstream regulators of the extracellular signal-related kinase (ERK) pathway, which promotes cellular proliferation." ([DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6), Fassung vom 2026-07-29; abgerufen am 2026-11-19). Cobimetinib gehört nach Wirkstoffklasse jedoch zu den MEK1/2-Inhibitoren, die den MAPK/ERK-Signalweg hemmen. Seine Wirksamkeit beim Melanom, wo dieser Signalweg häufig überaktiviert ist, ist belegt.

Die Verbindung zur ALS ist spekulativ: Eine Aktivierung des ERK-Signalwegs und Neuroinflammation werden in der ALS-Biologie diskutiert. Dies liefert eine plausible, aber nicht validierte Begründung. Ein wichtiger Einwand ist die begrenzte ZNS-Gängigkeit von Cobimetinib (P-Glykoprotein-Substrat), die den Ansatz zusätzlich schwächt.

Der hohe Modellwert (0,9973) allein ist kein Wirksamkeitsnachweis. Auch die übrigen Top-10-Vorhersagen sind überwiegend seltene Erkrankungen, bei denen kein belastbarer Mechanismus erkennbar ist:

- **Motoneuron-Erkrankungen mit ALS-Bezug** (Mills-Syndrom, ALS-Suszeptibilität, spät beginnendes Syndrom des unteren Motoneurons, ALS Typ 22, monomele Amyotrophie): nur Analogieschluss. Die „ALS-Suszeptibilität" ist zudem eine doppelte Ontologie-Entität und keine unabhängige Indikation.
- **Strukturelle oder entwicklungsbedingte Erkrankungen** (bilaterale parasagittale parieto-okzipitale Polymikrogyrie, axiale spondylometaphysäre Dysplasie): kein erkennbarer Mechanismus. Ein MEK-Inhibitor dürfte einen bestehenden strukturellen Defekt nicht umkehren.
- **Trichomegalie-Retinadegeneration-Zwergwuchs-Syndrom**: Netzhauttoxizität (seröse Retinopathie) ist eine bekannte Nebenwirkung von MEK-Inhibitoren und damit ein Sicherheitsbedenken.
- **Letales Arthrogryposis-Vorderhornzell-Syndrom**: Beginn pränatal/neonatal sowie embryo-fetale Toxizität machen einen Anwendungspfad sehr unwahrscheinlich.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/003960 | Cotellic | cobimetinib hemifumarate | Melanoma | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber laut EMA-Daten: Roche Registration GmbH.

<!-- review:begin de-lic-20261201s-cobimetinib-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung ist gültig (Inhaber: Roche Registration GmbH). Das Arzneimittel ist in Deutschland im Handel; 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-cobimetinib-1 -->

---

<!-- review:begin de-lsmpc-20261225-cobimetinib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Cotellic übernommen (EMA-Produktnummer EMEA/H/C/003960), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Cotellic wird in Kombination mit Vemurafenib angewendet zur Behandlung bei erwachsenen Patienten mit nicht resezierbarem oder metastasiertem Melanom mit einer BRAF-V600-Mutation (siehe Abschnitte 4.4 und 5.1).

Quelle: [Cotellic — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cotellic-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/003960; Fachinformation aktualisiert am 24/06/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-cobimetinib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Zielgerichtete Therapie (MEK-Inhibitor), kein klassisches Zytostatikum |
| Myelosuppressionsrisiko | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenität | Bitte die Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte die Fachinformation beachten |
| Schutzmaßnahmen beim Umgang | Bitte die Fachinformation beachten |

---

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Insgesamt sind **266 Wechselwirkungen** verzeichnet. Aus den vorliegenden Daten (Auswahl):

- **Schwerwiegend (Major):** Aprepitant, Dexamethason, Clarithromycin, Cobicistat, Samarium-(153Sm)-Lexidronam
- **Moderat (Moderate):** u. a. Cimetidin, Clotrimazol, Eliglustat, Metreleptin, Miconazol, Naltrexon, Rolapitant, Troglitazon, Deferasirox, Palifermin, Strontiumchlorid Sr-89, Fostamatinib, Ticagrelor, Chinin, Ivacaftor

**Weitere Hinweise aus der Bewertung:**
- Embryo-fetale Toxizität
- Netzhauttoxizität (seröse Retinopathie) als bekannte MEK-Inhibitor-Nebenwirkung, relevant bei Netzhauterkrankungen

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich ausschließlich auf ein Modell (L5), ohne klinische Studien oder Publikationen. Der Mechanismus ist spekulativ, die ZNS-Gängigkeit ist begrenzt und das Wechselwirkungsprofil umfangreich. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-cobimetinib-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-cobimetinib-2 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank ergänzen
- Fachinformation (Warnhinweise, Gegenanzeigen) des BfArM beschaffen und auswerten; dies ist Voraussetzung für das Sicherheits-Screening
- Präklinische Belege zu MEK/ERK-Hemmung in ALS-Modellen sowie zur ZNS-Penetration prüfen
- Systematische Literatur- und Studienrecherche zu ALS und MEK-Inhibitoren
- Klärung des Zulassungsstatus und der verfügbaren Darreichungsformen und Applikationswege in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Cotellic (cobimetinib) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c387579e-cee0-4334-bd1e-73f93ac1bde6) |
| 2026-12-01 | „Zulassung gültig (Roche); im Handel; 1 von 1“ → Inhaber Roche Registration GmbH | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Cotellic als Zitat ergänzt | Belegten Abschnitt ergänzt | [Cotellic — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cotellic-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

