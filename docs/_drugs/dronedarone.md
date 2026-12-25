---
layout: default
title: Dronedarone
parent: Mittlere Evidenz (L3-L4)
nav_order: 151
evidence_level: L4
indication_count: 9
last_modified_at: 2026-12-25
description: "Dronedarone: vorhergesagte neue Indikation Schlaganfall (stroke disorder) (Evidenzstufe L4). Ursprüngliche Indikation: Vorhofflimmern"
monitor_inn: "DRONEDARONE"
predicted_indications: ["stroke disorder", "ABri amyloidosis", "cerebrovascular disorder", "brain stem infarction", "sick sinus syndrome 2, autosomal dominant", "duodenal obstruction", "cerebral artery occlusion", "sarcoglycanopathy", "Wildervanck syndrome"]
---

# Dronedarone
{: .fs-9 }

Evidenzniveau: **L4** | Vorhergesagte Indikationen: **9** 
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

## Dronedaron: Von Vorhofflimmern zu Schlaganfall (Stroke Disorder)
{: .text-alpha }

## Zusammenfassung in einem Satz

Dronedaron ist ein Antiarrhythmikum mit Mehrkanal-Blockade, das ursprünglich zur Behandlung von Vorhofflimmern zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **Schlaganfall (Stroke Disorder)** wirksam sein könnte.
Dafür liegen jedoch **keine registrierten klinischen Studien** und nur **indirekte Literatur** (20 Publikationen, fast ausschließlich zu Vorhofflimmern) vor.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Vorhofflimmern |
| Vorhergesagte neue Indikation | Schlaganfall (stroke disorder) |
| TxGNN-Vorhersagewert | 0,9997 |
| Evidenzlevel | L4 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Dronedarone (inoffizielle Übersetzung): „Der Wirkmechanismus von Dronedaron ist nicht bekannt. Dronedaron besitzt antiarrhythmische Eigenschaften, die allen vier Vaughan-Williams-Klassen zuzuordnen sind, der Beitrag jeder dieser Aktivitäten zur klinischen Wirkung ist jedoch nicht bekannt.“ Englischer Originalwortlaut: "The mechanism of action of dronedarone is unknown. Dronedarone has antiarrhythmic properties belonging to all four Vaughan-Williams classes, but the contribution of each of these activities to the clinical effect is unknown." ([DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c), Fassung vom 2026-01-27; abgerufen am 2026-11-19). Bekannt ist: Dronedaron ist ein nicht-iodiertes Amiodaron-Analogon der Klasse III, das Natrium-, Kalium- und Calciumströme hemmt (Literaturangabe: PMID 20221977). Seine Wirksamkeit bei Vorhofflimmern ist belegt, und mechanistisch könnte es auch bei der Schlaganfallprävention eine Rolle spielen.

Der Zusammenhang ist indirekt: Vorhofflimmern ist eine Hauptursache kardioembolischer Schlaganfälle. Eine wirksame Rhythmuskontrolle könnte das Schlaganfallrisiko daher mittelbar senken. Eine Post-hoc-Analyse der ATHENA-Studie (Meta-Analyse PMID 22149318) deutete auf ein geringeres Schlaganfallrisiko bei paroxysmalem oder persistierendem Vorhofflimmern hin. Eine präklinische Arbeit beschreibt zudem pleiotrope Effekte bei Ischämie/Reperfusion in Herz und Gehirn (PMID 22366819). Eine Studie fand außerdem gerinnungs- und thrombozytenhemmende Effekte unabhängig von der antiarrhythmischen Wirkung (PMID 28992468).

Wichtig: Der sehr hohe Wert des TxGNN-Modells (Deep Learning) ist eine rechnerische Vorhersage und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz. Die Evidenz ist indirekt, auf Vorhofflimmern-Populationen beschränkt und sollte nicht als unabhängiger Beleg für eine Neuindikation gewertet werden.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Die folgende Auswahl stammt aus der Literatur zu Schlaganfall und der verwandten Vorhersage „cerebrovascular disorder“; sie ist nach Studientyp priorisiert.

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [22149318](https://pubmed.ncbi.nlm.nih.gov/22149318/) | 2011 | Meta-Analyse randomisierter Studien (Post-hoc) | Am J Cardiovasc Drugs | Dronedaron und Schlaganfallinzidenz bei paroxysmalem/persistierendem Vorhofflimmern; Hinweis auf Risikoreduktion |
| [22082198](https://pubmed.ncbi.nlm.nih.gov/22082198/) | 2011 | RCT (PALLAS) | N Engl J Med | Dronedaron bei Hochrisiko-Patienten mit permanentem Vorhofflimmern; Sicherheitsbedenken |
| [40387892](https://pubmed.ncbi.nlm.nih.gov/40387892/) | 2025 | RCT (Sekundäranalyse) | Clin Res Cardiol | Sicherheit und Wirksamkeit von Amiodaron und Dronedaron zur frühen Rhythmuskontrolle in EAST-AFNET 4 |
| [25820938](https://pubmed.ncbi.nlm.nih.gov/25820938/) | 2015 | Systematischer Review/Meta-Analyse | Cochrane Database Syst Rev | Antiarrhythmika zur Erhaltung des Sinusrhythmus nach Kardioversion |
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | Kohortenstudie | Circ Arrhythm Electrophysiol | Dronedaron vs. Sotalol bei Veteranen mit Vorhofflimmern |
| [41152878](https://pubmed.ncbi.nlm.nih.gov/41152878/) | 2025 | Kohortenstudie | BMC Med | Gleichzeitige Anwendung von DOAK und interagierenden Antiarrhythmika; Schlaganfall- und Blutungsrisiko |
| [20396635](https://pubmed.ncbi.nlm.nih.gov/20396635/) | 2010 | Review | Clin Interv Aging | Einfluss von Dronedaron auf die Schlaganfallreduktion bei Vorhofflimmern/-flattern |
| [22366819](https://pubmed.ncbi.nlm.nih.gov/22366819/) | 2012 | Präklinisch/Review | Cardiovasc Drugs Ther | Pleiotrope Effekte auf Ischämie/Reperfusionsschaden in Herz und Gehirn |
| [28992468](https://pubmed.ncbi.nlm.nih.gov/28992468/) | 2017 | Studie | Atherosclerosis | Gerinnungs- und thrombozytenhemmende Effekte unabhängig von der antiarrhythmischen Wirkung |
| [22166900](https://pubmed.ncbi.nlm.nih.gov/22166900/) | 2012 | Review | Lancet | Übersicht zum Management von Vorhofflimmern und zur Schlaganfall-Risikostratifizierung |

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/001043 | Multaq | dronedarone | Atrial Fibrillation | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-dronedarone-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Hinweis: Diese Zulassung ist gültig; das Arzneimittel ist im Handel (1 von 1 Zulassung gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-dronedarone-1 -->

---

<!-- review:begin de-lsmpc-20261225-dronedarone-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Multaq übernommen (EMA-Produktnummer EMEA/H/C/001043), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> MULTAQ ist angezeigt zum Erhalt des Sinusrhythmus nach einer erfolgreichen Kardioversion bei erwachsenen, klinisch stabilen Patienten mit paroxysmalem oder persistierendem Vorhofflimmern (VHF). Aufgrund des Sicherheitsprofils (siehe Abschnitte 4.3 und 4.4) sollte MULTAQ nur verschrieben werden, nachdem alternative Behandlungsoptionen in Erwägung gezogen wurden.

Quelle: [Multaq — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/multaq-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/001043; Fachinformation aktualisiert am 31/07/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-dronedarone-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph** (aus den Beziehungen im TxGNN-Wissensgraphen, nicht aus der Fachinformation): Long-QT-Syndrom (auch familiär), Torsade de pointes, Leberversagen, Kaliummangel, AV-Block, Sick-Sinus-Syndrom (auch familiär).
- **Hinweise aus der Literatur:** Dronedaron ist bei permanentem Vorhofflimmern und dekompensierter Herzinsuffizienz problematisch (PALLAS, PMID 22082198). Zudem bestehen relevante Wechselwirkungen mit direkten oralen Antikoagulanzien (PMID 41152878).
- **Arzneimittelwechselwirkungen** (100 Einträge insgesamt; Auswahl):
  - Schwerwiegend (Major): Hydrocortison, Amphotericin B (inkl. lipidbasierter, Cholesterylsulfat- und liposomaler Formen), Loperamid, Clarithromycin, Picosulfat, Polyethylenglykol (3350 mit Elektrolyten), Dolasetron
  - Moderat: Famotidin, Alvimopan, Aprepitant, Dexamethason, Bisacodyl, Budesonid, Cimetidin, Saxagliptin, Rizinusöl

Für vollständige Sicherheitsangaben zu Warnhinweisen und Gegenanzeigen ist die Fachinformation heranzuziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich auf indirekte Evidenz aus Vorhofflimmern-Populationen (überwiegend Post-hoc- und Sekundäranalysen), es gibt keine registrierten Studien mit Schlaganfall als Endpunkt. Hinzu kommen erhebliche Sicherheitsbeschränkungen.

<!-- review:begin de-lic-20261106-dronedarone-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Hinzu kommen erhebliche Sicherheitsbeschränkungen und eine nur noch gelöschte Zulassung in Deutschland.“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-dronedarone-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da diese Daten bislang fehlen und eine Sicherheitsprüfung blockieren
- Ergänzung von Wirkmechanismus-Daten (z. B. aus DrugBank)
- Klärung, ob der mögliche Schlaganfallnutzen über die Rhythmuskontrolle bei Vorhofflimmern hinausgeht (dediziertes Studiendesign mit Schlaganfall als primärem Endpunkt)
- Bewertung der Wechselwirkungen mit Antikoagulanzien und des Nutzen-Risiko-Profils bei Herzinsuffizienz und permanentem Vorhofflimmern
- Klärung der regulatorischen Situation
- Zusammenführung redundanter Vorhersagen (Schlaganfall, zerebrovaskuläre Erkrankung, Hirnarterienverschluss, Hirnstamminfarkt) zu einer gemeinsamen Fragestellung

<!-- review:begin de-lic-20261106-dronedarone-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der regulatorischen Situation (gelöschte Zulassung)“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-dronedarone-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „und eine nur noch gelöschte Zulassung in Deutschland“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „(gelöschte Zulassung)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Multaq als Zitat ergänzt | Belegten Abschnitt ergänzt | [Multaq — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/multaq-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

