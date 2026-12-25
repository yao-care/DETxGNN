---
layout: default
title: Raltegravir
parent: Nur Modellvorhersage (L5)
nav_order: 379
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Raltegravir: vorhergesagte neue Indikation Felines erworbenes Immundefizienz-Syndrom (veterinärmedizinische Indi… (Evidenzstufe L5). Ursprüngliche Indikation: HIV-Infektionen"
monitor_inn: "RALTEGRAVIR"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
---

# Raltegravir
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

## Raltegravir: Von HIV-Infektion zu felinem erworbenem Immundefizienz-Syndrom
{: .text-alpha }

## Zusammenfassung

Raltegravir ist ein HIV-1-Integrase-Strangtransfer-Inhibitor und wurde ursprünglich zur Behandlung von **HIV-Infektionen** eingesetzt. Das TxGNN-Modell sagt eine mögliche Wirksamkeit gegen das **feline erworbene Immundefizienz-Syndrom** voraus. Dafür liegen in den für diesen Bericht zusammengestellten Daten **keine klinischen Studien und keine Publikationen** vor; es handelt sich um eine reine Modellvorhersage.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | HIV-Infektionen |
| Vorhergesagte neue Indikation | Felines erworbenes Immundefizienz-Syndrom (veterinärmedizinische Indikation) |
| TxGNN-Vorhersagewert | 0,9978 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut den Abschnitten „Mechanism of Action“ und „Microbiology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Raltegravir (inoffizielle Übersetzung): „Raltegravir ist ein antiviraler Wirkstoff gegen HIV-1. […] Raltegravir hemmt die katalytische Aktivität der HIV-1-Integrase, eines von HIV-1 kodierten Enzyms, das für die Virusreplikation erforderlich ist. Die Hemmung der Integrase verhindert die kovalente Insertion bzw. Integration der nicht integrierten linearen HIV-1-DNA in das Genom der Wirtszelle und verhindert so die Bildung des HIV-1-Provirus.“ Englischer Originalwortlaut: "Raltegravir is an HIV-1 antiviral drug. […] Raltegravir inhibits the catalytic activity of HIV-1 integrase, an HIV-1 encoded enzyme that is required for viral replication. Inhibition of integrase prevents the covalent insertion, or integration, of unintegrated linear HIV-1 DNA into the host cell genome preventing the formation of the HIV-1 provirus." ([DailyMed: Isentress (raltegravir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e659505-c902-4906-9461-1cc83e2236d2), Fassung vom 2026-09-16; abgerufen am 2026-11-19). Bekannt ist, dass Raltegravir die Integrase von HIV-1 hemmt und damit den Einbau der viralen DNA in das Wirtsgenom blockiert. Das Felines Immundefizienzvirus (FIV) ist ein Lentivirus mit einer strukturell verwandten Integrase. Ein mechanistischer Ansatz ist daher denkbar.

Der hohe TxGNN-Wert (0,9978) stammt vom TxGNN-Modell (Deep Learning) und spiegelt wahrscheinlich vor allem Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, und ist kein biologischer Beleg und kein eigenständiger Wirksamkeitsbeleg. Alle drei vorhergesagten Indikationen haben nahezu identische Werte, was auf eine Eigenheit der Score-Verteilung hindeuten kann. Zudem handelt es sich um eine veterinärmedizinische Indikation, sodass die Relevanz für das Repurposing beim Menschen begrenzt ist.

**Weitere Vorhersagen im Überblick:**
- **Infektion mit dem Simianen Immundefizienzvirus (SIV)** (Score 0,9978, Evidenzniveau L3): Es liegen präklinische Studien an Primaten und In-vitro-Arbeiten vor, z. B. zum Ansprechen von SIVmac251 auf Raltegravir (PMID 20233398), zu Resistenzmutationen bei SIV-infizierten Rhesusaffen (PMID 29466356) und zum Postexpositionsschutz von Makaken durch topische Integrase-Inhibitoren (PMID 24622515). Diese Daten sind vor allem als Tiermodell für HIV nützlich, nicht als neue Indikation beim Menschen. Es wurden nur 10 der 16 aufgeführten Publikationen bereitgestellt; die Einordnung beruht teils nur auf Titeln.
- **Neuroentwicklungsstörung mit ataktischem Gang, fehlender Sprache und verminderter kortikaler weißer Substanz** (Score 0,9977, Evidenzniveau L5): Es wurde kein plausibler mechanistischer Zusammenhang zur Integrase-Hemmung identifiziert, und es liegen keine Studien oder Literatur vor.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für die Hauptvorhersage (felines erworbenes Immundefizienz-Syndrom) liegen derzeit keine zugehörigen Publikationen vor.

Für die zweitplatzierte Vorhersage (SIV-Infektion) liegen ausschließlich präklinische Arbeiten vor, u. a.:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [20233398](https://pubmed.ncbi.nlm.nih.gov/20233398/) | 2010 | Präklinisch | Retrovirology | Ansprechen von SIVmac251 auf Raltegravir; neues ART-Schema aus zwei Nt/NRTIs plus Raltegravir bei Affen |
| [29466356](https://pubmed.ncbi.nlm.nih.gov/29466356/) | 2018 | Präklinisch | PloS one | Resistenzmutationen bei SIV-infizierten Rhesusaffen unter nicht supprimierender ART (u. a. mit Raltegravir) |
| [24622515](https://pubmed.ncbi.nlm.nih.gov/24622515/) | 2014 | Präklinisch | Science Translational Medicine | Postexpositionsschutz von Makaken vor vaginaler SHIV-Infektion durch topische Integrase-Inhibitoren |
| [29643246](https://pubmed.ncbi.nlm.nih.gov/29643246/) | 2018 | Präklinisch | Journal of Virology | Dynamik von SIV-2-LTR-Zirkeln unter Integrase-Hemmung mit und ohne CD8+-Zellen |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Präklinisch | PLoS Pathogens | Stark intensivierte ART führt zu langfristiger Virussuppression im Affenmodell |
| [26378179](https://pubmed.ncbi.nlm.nih.gov/26378179/) | 2015 | Präklinisch | Journal of Virology | Resistenzprofile von Integrase-Inhibitoren bei SIVmac239 |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000860 | Isentress | raltegravir | HIV Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-raltegravir-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Isentress übernommen (EMA-Produktnummer EMEA/H/C/000860), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> ISENTRESS ist angezeigt in Kombination mit anderen antiretroviralen Arzneimitteln zur Behandlung einer Infektion mit dem Humanen Immundefizienzvirus (HIV-1) (siehe Abschnitte 4.2, 4.4, 5.1 und 5.2).

Quelle: [Isentress — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/isentress-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000860; Fachinformation aktualisiert am 17/11/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-raltegravir-1 -->

## Sicherheitsaspekte

- **Mögliche Kontraindikationen (aus dem Wissensgraphen, nicht aus der Fachinformation):** Myopathie, Muskelerkrankung, Skelettmuskelerkrankung, familiäre periodische Paralyse, Rhabdomyolyse, noduläre Fasziitis.
- **Arzneimittelwechselwirkungen:** Insgesamt wurden 36 Wechselwirkungen erfasst. Wichtigste Einträge:
  - **Schwerwiegend (Major):** Zinksulfat, Zinkacetat, Aluminiumhydroxid, Calciumcarbonat
  - **Moderat:** Magnesiumoxid, Magnesiumsulfat, Magnesiumchlorid, Orlistat
  - **Gering (Minor):** u. a. Famotidin, Ranitidin, Cimetidin, Nizatidin sowie Protonenpumpenhemmer (Omeprazol, Pantoprazol, Esomeprazol, Lansoprazol, Rabeprazol, Dexlansoprazol), Pioglitazon, Dexamethason

Für weitere Sicherheitsinformationen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die Hauptvorhersage liegen weder klinische Studien noch Literatur vor (Evidenzniveau L5), und es handelt sich um eine veterinärmedizinische Indikation. Die SIV-Daten sind rein präklinisch und eher als Translationsmodell für HIV relevant.

<!-- review:begin de-lic-20261106-raltegravir-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die SIV-Daten sind rein präklinisch und eher als Translationsmodell für HIV relevant. Zudem ist die einzige deutsche Zulassung erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-raltegravir-1 -->

**Für ein Fortschreiten sind folgende Schritte erforderlich:**
- Daten zum Wirkmechanismus (MOA) ergänzen, z. B. über die DrugBank-API
- Fachinformation (Warnhinweise und Kontraindikationen) von der BfArM-Website beschaffen und auswerten; ohne diese ist ein Sicherheits-Screening nicht möglich
- Prüfung der Aktivität gegen FIV-Integrase in vitro bzw. in veterinärmedizinischen Studien
- Klärung, ob eine veterinärmedizinische Indikation im Rahmen des Humanarzneimittel-Repurposings überhaupt verfolgt werden soll
- Für die Neuroentwicklungsstörung: zunächst Target- bzw. Signalweg-Identifikation

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem ist die einzige deutsche Zulassung erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Isentress (raltegravir) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7e659505-c902-4906-9461-1cc83e2236d2) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Isentress als Zitat ergänzt | Belegten Abschnitt ergänzt | [Isentress — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/isentress-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

