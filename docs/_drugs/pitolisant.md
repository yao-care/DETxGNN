---
layout: default
title: Pitolisant
parent: Nur Modellvorhersage (L5)
nav_order: 361
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Pitolisant: vorhergesagte neue Indikation Insomnie (Evidenzstufe L5). Ursprüngliche Indikation: Narkolepsie"
monitor_inn: "PITOLISANT"
predicted_indications: ["insomnia (disease)", "attention deficit-hyperactivity disorder", "faciodigitogenital syndrome"]
---

# Pitolisant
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

## Pitolisant: Von Narkolepsie und obstruktiver Schlafapnoe zu Insomnie
{: .text-alpha }

## Zusammenfassung

Pitolisant ist ein Histamin-H3-Rezeptor-Antagonist bzw. inverser Agonist, der ursprünglich zur Behandlung von Narkolepsie und obstruktiver Schlafapnoe (Tagesschläfrigkeit) eingesetzt wurde. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Insomnie** voraus. Dafür liegen jedoch **keine klinischen Studien** und **keine Publikation vor, die Pitolisant bei Insomnie prüft**; die vorhandene Literatur betrifft Narkolepsie, Schlafapnoe und Histamin-Pharmakologie.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Narkolepsie; obstruktive Schlafapnoe |
| Vorhergesagte neue Indikation | Insomnie |
| TxGNN-Vorhersagewert | 0,9971 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold (zurückstellen) |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Pitolisant (inoffizielle Übersetzung): „Der Wirkmechanismus von Pitolisant bei exzessiver Tagesschläfrigkeit (EDS) oder Kataplexie bei Patienten ab 6 Jahren mit Narkolepsie ist unklar. Seine Wirksamkeit könnte jedoch über seine Aktivität als Antagonist/inverser Agonist an Histamin-3 (H3)-Rezeptoren vermittelt werden.“ Englischer Originalwortlaut: "The mechanism of action of pitolisant in excessive daytime sleepiness (EDS) or cataplexy in patients 6 years and older with narcolepsy is unclear. However, its efficacy could be mediated through its activity as an antagonist/inverse agonist at histamine-3 (H3) receptors." ([DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e), Fassung vom 2026-02-13; abgerufen am 2026-11-19). Aus der Literatur ist bekannt: Pitolisant blockiert Histamin-H3-Autorezeptoren als inverser Agonist, steigert die Histaminfreisetzung im Gehirn und fördert so die Wachheit.

Genau hier liegt das Problem: Insomnie ist eine Störung mit übermäßiger Erregung bzw. gestörtem Schlaf. Ein wachheitsförderndes Mittel steht dem Therapieziel mechanistisch entgegen und könnte die Beschwerden verschlimmern. Schlaflosigkeit ist zudem eine bekannte Nebenwirkung von Pitolisant. Der hohe TxGNN-Wert spiegelt vermutlich die Nähe im Netzwerk zu Schlaf-Wach-Pfaden (Narkolepsie, Schlafapnoe) wider und keine echte therapeutische Beziehung.

Hinweis zu weiteren Vorhersagen: Für **ADHS** (Score 0,9936, Evidenzniveau L4, Einstufung „Forschungsfrage") gibt es eine plausible, aber rein indirekte mechanistische Begründung (H3-Antagonismus erhöht Acetylcholin, Dopamin und Noradrenalin im präfrontalen Kortex); ADHS-spezifische Studien zu Pitolisant sind nicht registriert. Für das **faziodigitogenitale Syndrom** (Score 0,9929, L5) wurde keine mechanistische Begründung gefunden.

---

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Die folgenden Arbeiten betreffen die Pitolisant-Pharmakologie und die ursprünglichen Indikationen; **keine** untersucht Pitolisant bei Insomnie.

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [36931805](https://pubmed.ncbi.nlm.nih.gov/36931805/) | 2023 | RCT | The Lancet. Neurology | Phase-3-Studie zu Sicherheit und Wirksamkeit von Pitolisant bei Kindern ab 6 Jahren mit Narkolepsie |
| [33121980](https://pubmed.ncbi.nlm.nih.gov/33121980/) | 2021 | RCT | Chest | Pitolisant bei persistierender Tagesschläfrigkeit trotz CPAP-Therapie bei Schlafapnoe |
| [31917607](https://pubmed.ncbi.nlm.nih.gov/31917607/) | 2020 | RCT | Am J Respir Crit Care Med | Pitolisant bei Tagesschläfrigkeit von Schlafapnoe-Patienten, die CPAP ablehnen |
| [30214155](https://pubmed.ncbi.nlm.nih.gov/30214155/) | 2018 | Review | Drug Des Devel Ther | Profil von Pitolisant in der Narkolepsie-Therapie |
| [34521328](https://pubmed.ncbi.nlm.nih.gov/34521328/) | 2022 | Review | Curr Neuropharmacol | Veränderungen des histaminergen Systems bei neuropsychiatrischen Erkrankungen und Behandlungsfolgen |
| [34225942](https://pubmed.ncbi.nlm.nih.gov/34225942/) | 2021 | Review | Handb Clin Neurol | Histaminrezeptoren, Agonisten und Antagonisten bei Gesundheit und Krankheit |
| [42525367](https://pubmed.ncbi.nlm.nih.gov/42525367/) | 2026 | Review | Neurol Ther | Aktuelle und neue Therapien bei pädiatrischen Schlafstörungen |
| [36169322](https://pubmed.ncbi.nlm.nih.gov/36169322/) | 2022 | Kohorte | Rev Neurol | Real-Life-Studie (WAKE) bei Narkolepsie mit Kataplexie und Therapieversagen |
| [41588264](https://pubmed.ncbi.nlm.nih.gov/41588264/) | 2026 | Kohorte | Neurol Sci | Real-World-Studie bei pädiatrischer Narkolepsie in China (40 Patienten) |
| [22356925](https://pubmed.ncbi.nlm.nih.gov/22356925/) | 2012 | Übersicht/Fallserie | Clin Neuropharmacol | Pitolisant bei Jugendlichen mit Narkolepsie-Kataplexie und therapierefraktärer Schläfrigkeit |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002616 | Wakix | pitolisant | Narcolepsy | Gültig |
| EMEA/H/C/005117 | Ozawade | pitolisant | Sleep Apnea, Obstructive | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-pitolisant-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Ozawade übernommen (EMA-Produktnummer EMEA/H/C/005117), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Ozawade wird angewendet, zur Verbesserung der Wachheit und zur Reduktion übermäßiger Schläfrigkeit während des Tages bei erwachsenen Patienten mit obstruktiver Schlafapnoe (OSA), deren übermäßige Tagesschläfrigkeit (EDS – Excessive Daytime Sleepiness) durch eine primäre OSA- Therapie, wie z. B. eine CPAP-Beatmung (CPAP, continuous positive airway pressure), nicht zufriedenstellend behandelt werden konnte oder wenn eine solche Therapie nicht vertragen wurde.

Quelle: [Ozawade — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ozawade-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005117; Fachinformation aktualisiert am 06/08/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-pitolisant-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** In den Daten sind 100 Wechselwirkungen verzeichnet. Als **schwerwiegend (Major)** eingestuft sind u. a. **Bupropion** und **Dolasetron**. Als **mäßig (Moderate)** eingestuft sind u. a. Famotidin, Cimetidin, Hydrocortison, Dexamethason, Betamethason, Budesonid, Triamcinolon, Metformin, Loperamid, Morphin, Acetylsalicylsäure, Clarithromycin, Eliglustat, Empagliflozin und Methylnaltrexon.
- **Weitere Hinweise:** Schlaflosigkeit ist eine bekannte Nebenwirkung von Pitolisant, was für die vorhergesagte Indikation besonders relevant ist.

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage „Insomnie" widerspricht dem Wirkmechanismus (wachheitsfördernd), Schlaflosigkeit ist eine bekannte Nebenwirkung, und es gibt weder klinische Studien noch spezifische Literatur.

<!-- review:begin de-lic-20261106-pitolisant-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die Vorhersage „Insomnie" widerspricht dem Wirkmechanismus (wachheitsfördernd), Schlaflosigkeit ist eine bekannte Nebenwirkung, und es gibt weder klinische Studien noch spezifische Literatur. Zudem sind beide deutschen bzw. europäischen Zulassungen erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pitolisant-1 -->

**Für ein Weiterkommen erforderlich:**
- Fachinformation (Warnhinweise, Gegenanzeigen) vom BfArM beschaffen und auswerten
- Detaillierte Wirkmechanismus-Daten (MOA) ergänzen
- Falls Interesse besteht: ADHS als aussichtsreichere Hypothese mit präklinischen bzw. explorativen klinischen Arbeiten prüfen

<!-- review:begin de-lic-20261106-pitolisant-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der Gründe für den Zulassungsstatus „erloschen" / Falls Interesse besteht: ADHS als aussichtsreichere Hypothese mit präklinischen bzw. explorativen klinischen Arbeiten prüfen“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-pitolisant-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem sind beide deutschen bzw. europäischen Zulassungen erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Klärung der Gründe für den Zulassungsstatus „erloschen"“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Wakix (pitolisant hydrochloride) prescribing information, Harmony Biosciences, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8daa5562-824e-476c-9652-26ceef3d4b0e) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Ozawade als Zitat ergänzt | Belegten Abschnitt ergänzt | [Ozawade — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ozawade-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

