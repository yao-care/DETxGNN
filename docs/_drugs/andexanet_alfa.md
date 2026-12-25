---
layout: default
title: Andexanet Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 34
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Andexanet Alfa: vorhergesagte neue Indikation Glanzmann-Thrombasthenie (Evidenzstufe L5). Ursprüngliche Indikation: Arzneimittelbedingte Nebenwirkungen (Drug-Related Side Effects and Ad…"
monitor_inn: "ANDEXANET ALFA"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **4** 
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

## Andexanet alfa: Von arzneimittelbedingten Nebenwirkungen zu Glanzmann-Thrombasthenie
{: .text-alpha }

## Zusammenfassung

Andexanet alfa ist ein rekombinantes Protein, das ursprünglich zur Aufhebung der Wirkung von Faktor-Xa-Inhibitoren bei arzneimittelbedingten Nebenwirkungen (Blutungen unter Antikoagulation) zugelassen wurde.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Glanzmann-Thrombasthenie** voraus, jedoch gibt es dafür **0 klinische Studien** und **0 Publikationen**. Die Vorhersage beruht allein auf dem Modell (Evidenzstufe L5).

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Arzneimittelbedingte Nebenwirkungen (Drug-Related Side Effects and Adverse Reactions) |
| Vorhergesagte neue Indikation | Glanzmann-Thrombasthenie |
| TxGNN-Vorhersagewert | 0,9977 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Andexanet Alfa (inoffizielle Übersetzung): „Koagulationsfaktor Xa (rekombinant), inaktiviert-zhzo, entfaltet seine prokoagulatorische Wirkung durch Bindung und Sequestrierung der FXa-Inhibitoren Rivaroxaban und Apixaban. Eine weitere beobachtete prokoagulatorische Wirkung des ANDEXXA-Proteins ist seine Fähigkeit, an den Tissue Factor Pathway Inhibitor (TFPI) zu binden und dessen Aktivität zu hemmen.“ Englischer Originalwortlaut: "Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)." ([DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c), Fassung vom 2025-05-23; abgerufen am 2026-11-19). Bekannt ist: Andexanet alfa ist ein rekombinanter, katalytisch inaktiver Faktor-Xa-Köder („Decoy"), der direkte und indirekte FXa-Inhibitoren bindet und neutralisiert.

Die Glanzmann-Thrombasthenie ist eine Thrombozytenerkrankung, die durch einen Defekt des Integrins αIIbβ3 (GPIIb/IIIa) entsteht und die Thrombozytenaggregation beeinträchtigt. Andexanet alfa wirkt auf die Aktivität von FXa-Inhibitoren, nicht auf die Thrombozytenaggregation. Ein mechanistischer Zusammenhang ist daher nicht bekannt.

Der sehr hohe TxGNN-Wert (0,9977) stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz.

Weitere vorhergesagte Indikationen zeigen dasselbe Bild:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Evidenzstufe | Einschätzung |
|---|---|---|---|---|
| 2 | Primäre Thrombozyten-Freisetzungsstörung | 0,9976 | L5 | Kein plausibler Mechanismus; keine Studien oder Literatur |
| 3 | Pseudo-von-Willebrand-Krankheit | 0,9965 | L5 | Kein bekannter Effekt auf die GPIbα-VWF-Achse |
| 4 | Hämophilie | 0,9910 | L5 | Nur indirekte Literaturbezüge; Thromboserisiko wäre ein Sicherheitsproblem |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für die Hauptvorhersage (Glanzmann-Thrombasthenie) liegt keine Literatur vor. Für die viertplatzierte Vorhersage Hämophilie wurden Publikationen gefunden, die jedoch nur indirekt (Mitnennung in Gerinnungsthemen) und nicht als Beleg für einen therapeutischen Nutzen zu verstehen sind:

<!-- review:begin de-lic-20261106-andexanet_alfa-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Status dieser Zulassung: erloschen/aufgehoben (cancelled).“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-andexanet_alfa-1 -->

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [38620086](https://pubmed.ncbi.nlm.nih.gov/38620086/) | 2024 | Kohorte | Circulation | ANNEXA-4-Subanalyse: Wirksamkeit und Sicherheit von Andexanet alfa bei akuten Magen-Darm-Blutungen unter FXa-Inhibitoren |
| [33742436](https://pubmed.ncbi.nlm.nih.gov/33742436/) | 2021 | Leitlinie/Review | Thromb Haemost | Aktualisierte ICSH-Empfehlungen zur Labormessung direkter oraler Antikoagulanzien, inkl. Umkehrmittel |
| [31962376](https://pubmed.ncbi.nlm.nih.gov/31962376/) | 2020 | Laborstudie | Haemophilia | DOAC-Interferenz bei Faktor-VIII/IX-Tests; Neutralisierung von Rivaroxaban mit Andexanet alfa im Labor |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Review | Curr Pharm Des | Neue Hämostatika und Antidote: perioperative anästhesiologische Aspekte |
| [30309890](https://pubmed.ncbi.nlm.nih.gov/30309890/) | 2018 | Review | Blood | Aufhebung von Anti-FXa-Wirkstoffen und ungedeckter Bedarf bei Traumapatienten |
| [26519420](https://pubmed.ncbi.nlm.nih.gov/26519420/) | 2016 | Review | Drug Saf | Umkehrstrategien für NOAK: Entwicklungsstand und Perspektiven |
| [27254626](https://pubmed.ncbi.nlm.nih.gov/27254626/) | 2016 | Review | Dtsch Med Wochenschr | Gerinnungsstörungen auf der Intensivstation; Antidote für NOAK |
| [36819179](https://pubmed.ncbi.nlm.nih.gov/36819179/) | 2023 | Review (Protokollerhebung) | EJHaem | Übersicht lokaler Protokolle zur Anwendung von Andexanet alfa in britischen Kliniken |
| [42033142](https://pubmed.ncbi.nlm.nih.gov/42033142/) | 2026 | Positionspapier | Br J Haematol | Positionspapier der British Society for Haematology zur Anwendung von Andexanet alfa |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004108 | Ondexxya | andexanet alfa | Drug-Related Side Effects and Adverse Reactions | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-andexanet_alfa-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Ondexxya übernommen (EMA-Produktnummer EMEA/H/C/004108), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Zur Anwendung bei erwachsenen Patienten, die mit einem direkten Faktor Xa (FXa)-Inhibitor (Apixaban oder Rivaroxaban) behandelt werden, wenn aufgrund lebensbedrohlicher oder nicht kontrollierbarer Blutungen eine Aufhebung der Antikoagulation erforderlich ist.

Quelle: [Ondexxya — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ondexxya-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004108; Fachinformation aktualisiert am 14/11/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-andexanet_alfa-1 -->

## Sicherheitshinweise

Bitte die Packungsbeilage für Sicherheitsinformationen beachten. Für die zusammengestellten Daten liegen keine Warnhinweise, Gegenanzeigen oder Wechselwirkungen vor.

Aus der Literatur- und Mechanismusbewertung ergibt sich ein relevanter Hinweis: Wegen der prokoagulatorischen Effekte von Andexanet alfa wäre ein Thromboserisiko bei Patienten mit veränderter Hämostase (z. B. Hämophilie) ein ernstzunehmendes Sicherheitsproblem.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die hohen TxGNN-Werte stammen vom TxGNN-Modell (Deep Learning) und können Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-andexanet_alfa-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Produkt aktuell im Handel; 1 von 1 Zulassungen ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-andexanet_alfa-1 -->

**Für ein Weiterkommen erforderlich:**
- Beschaffung und Auswertung der Packungsbeilage (Warnhinweise, Gegenanzeigen) – derzeit blockierende Datenlücke für die Sicherheitsprüfung
- Daten zum Wirkmechanismus (z. B. aus DrugBank) zur Prüfung eines möglichen mechanistischen Zusammenhangs
- Klärung des Zulassungsstatus in Deutschland bzw. der EU
- Präklinische Evidenz, die einen Effekt auf Thrombozytenfunktion oder Hämostase bei den vorhergesagten Erkrankungen belegt, bevor klinische Studien erwogen werden
- Bewertung des Thromboserisikos in Populationen mit Blutgerinnungsstörungen

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Status dieser Zulassung: erloschen/aufgehoben (cancelled)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Ondexxya als Zitat ergänzt | Belegten Abschnitt ergänzt | [Ondexxya — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ondexxya-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

