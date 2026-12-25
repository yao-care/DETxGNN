---
layout: default
title: Methoxy Polyethylene Glycol-Epoetin Beta
parent: Nur Modellvorhersage (L5)
nav_order: 296
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Methoxy Polyethylene Glycol-Epoetin Beta: vorhergesagte neue Indikation Primäre Freisetzungsstörung der Thrombozyten (Evidenzstufe L5). Ursprüngliche Indikation: Anämie"
monitor_inn: "METHOXY POLYETHYLENE GLYCOL-EPOETIN BETA"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "pseudo-von Willebrand disease", "severe nonproliferative diabetic retinopathy", "heparin cofactor 2 deficiency", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
---

# Methoxy Polyethylene Glycol-Epoetin Beta
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **7** 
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

## Methoxy-Polyethylenglykol-Epoetin beta: Von Anämie bei chronischer Niereninsuffizienz zu Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung in einem Satz

Methoxy-Polyethylenglykol-Epoetin beta (Handelsname Mircera) ist ein lang wirksamer Erythropoese-stimulierender Wirkstoff, der ursprünglich zur Behandlung der Anämie bei chronischer Niereninsuffizienz zugelassen wurde.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei der **primären Freisetzungsstörung der Thrombozyten** voraus.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Anämie; chronische Niereninsuffizienz |
| Vorhergesagte neue Indikation | Primäre Freisetzungsstörung der Thrombozyten |
| TxGNN-Vorhersagewert | 0,9936 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage nachvollziehbar?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Methoxy Polyethylene Glycol-Epoetin Beta (inoffizielle Übersetzung): „Mircera ist ein Erythropoetin-Rezeptor-Aktivator mit im Gegensatz zu Erythropoetin größerer Aktivität in vivo sowie verlängerter Halbwertszeit. Erythropoetin, ein primärer Wachstumsfaktor für die erythroide Entwicklung, wird in der Niere gebildet und als Reaktion auf Hypoxie in den Blutkreislauf freigesetzt.“ Englischer Originalwortlaut: "Mircera is an erythropoietin receptor activator with greater activity in vivo as well as increased half-life, in contrast to erythropoietin. A primary growth factor for erythroid development, erythropoietin is produced in the kidney and released into the bloodstream in response to hypoxia." ([DailyMed: Mircera (methoxy polyethylene glycol-epoetin beta) prescribing information, Vifor (International) Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=22c56f2a-f73c-60e7-e054-00144ff88e88), Fassung vom 2026-08-14; abgerufen am 2026-11-19). Bekannt ist, dass es sich um einen lang wirksamen Erythropoese-stimulierenden Wirkstoff (ESA) handelt, der am Erythropoetin-Rezeptor wirkt. Seine Wirksamkeit bei der renalen Anämie ist belegt.

Für eine Thrombozyten-Sekretionsstörung gibt es jedoch keinen etablierten Mechanismus. Der hohe TxGNN-Wert ist eine rein graphbasierte Vorhersage ohne unterstützende Studien oder Literatur. Zudem sind ESAs mit einem thromboembolischen Risiko verbunden, weshalb der Einsatz bei einer Thrombozytenfunktionsstörung sorgfältig sicherheitsrelevant geprüft werden müsste.

### Weitere vom Modell vorhergesagte Indikationen

Die Daten enthalten sechs weitere Vorhersagen, alle mit Evidenzstufe L5 und Empfehlung „Hold“:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Glanzmann-Thrombasthenie | 0,9930 | Defekt von Integrin αIIbβ3; EPO-Rezeptor-Agonismus wirkt nicht auf diesen Defekt. Allenfalls indirekter Nutzen über die Anämiekorrektur. |
| 3 | Pseudo-von-Willebrand-Erkrankung | 0,9925 | Gain-of-function-Defekt von GPIb-α; kein plausibler Bezug zur EPO-Signalwirkung. |
| 4 | Schwere nichtproliferative diabetische Retinopathie | 0,9915 | Präklinisch neuroprotektive und angiogene EPO-Effekte; biologisch plausibel, aber möglicherweise schädlich, da EPO-getriebene Angiogenese die Retinopathie verschlechtern könnte. |
| 5 | Heparin-Cofaktor-2-Mangel | 0,9910 | Thrombophiler Serpinmangel; ESAs erhöhen das Thromboserisiko, die Wirkrichtung wäre ungünstig. |
| 6 | Antithrombinmangel Typ 2 | 0,9907 | Qualitativer Defekt eines Antikoagulans; ESAs können das Thromboserisiko zusätzlich erhöhen. |
| 7 | Faktor-V-Überschuss mit spontaner Thrombose | 0,9904 | Prothrombotischer Zustand; ESAs mit gekennzeichnetem thromboembolischem Risiko sind hier mechanistisch eher kontraindiziert. |

---

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000739 | Mircera | Methoxy polyethylene glycol-epoetin beta | Anemia; Kidney Failure, Chronic | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber laut EMA-Daten: Roche Registration GmbH.

<!-- review:begin de-lic-20261201s-methoxy_polyethylene_glycol-epoetin_beta-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die einzige Zulassung (Roche Registration GmbH) ist gültig; das Arzneimittel ist in Deutschland im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-methoxy_polyethylene_glycol-epoetin_beta-1 -->

---

<!-- review:begin de-lsmpc-20261225-methoxy_polyethylene_glycol-epoetin_beta-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Mircera übernommen (EMA-Produktnummer EMEA/H/C/000739), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Zur Behandlung der symptomatischen Anämie bei erwachsenen Patienten mit chronischer Nierenerkrankung (CKD) (siehe Abschnitt 5.1).
> Zur Behandlung der symptomatischen Anämie bei pädiatrischen Patienten im Alter von 3 Monaten bis unter 18 Jahren mit chronischer Nierenerkrankung (CKD), die von einer anderen Erythropoese- stimulierenden Substanz (EPO) umgestellt werden, nachdem ihr Hämoglobinspiegel mit der vorherigen EPO stabilisiert wurde (siehe Abschnitt 5.1).

Quelle: [Mircera — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/mircera-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000739; Fachinformation aktualisiert am 09/07/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-methoxy_polyethylene_glycol-epoetin_beta-1 -->

## Sicherheitsaspekte

Zu Warnhinweisen und Gegenanzeigen liegen in den für diesen Bericht zusammengestellten Daten keine Angaben vor. Für Wechselwirkungen wurden keine Einträge gefunden. Bitte die Fachinformation zu Sicherheitsaspekten heranziehen.

Aus den mechanistischen Einschätzungen ergibt sich ergänzend: ESAs tragen ein thromboembolisches Risiko, was bei den vorhergesagten thrombophilen bzw. Thrombozytenfunktionsstörungen besondere Vorsicht erfordert. Bei der diabetischen Retinopathie besteht zudem die theoretische Gefahr einer Verschlechterung durch angiogene Effekte.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf dem Modell (Evidenzstufe L5), ohne klinische Studien oder Publikationen. Ein plausibler Wirkmechanismus fehlt, und das bekannte thromboembolische Risiko spricht eher dagegen.

<!-- review:begin de-lic-20261201s-methoxy_polyethylene_glycol-epoetin_beta-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Ein plausibler Wirkmechanismus fehlt, das bekannte thromboembolische Risiko spricht eher dagegen, und in Deutschland ist das Arzneimittel mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-methoxy_polyethylene_glycol-epoetin_beta-2 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) zur Sicherheitsprüfung
- Ergänzung der Daten zum Wirkmechanismus (z. B. über DrugBank)
- Systematische Literatur- und Studienrecherche zu Thrombozytenfunktionsstörungen und ESAs
- Klärung des aktuellen Zulassungsstatus in Deutschland
- Prüfung der Thromboserisiken, bevor eine weitere Betrachtung erfolgt

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Mircera (methoxy polyethylene glycol-epoetin beta) prescribing information, Vifor (International) Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=22c56f2a-f73c-60e7-e054-00144ff88e88) |
| 2026-12-01 | „Die einzige Zulassung (Roche) gültig; im Handel“ → Inhaber Roche Registration GmbH | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „…, Risiko spricht dagegen, und mit gültiger Zulassung im Handel“ → ohne Status | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Mircera als Zitat ergänzt | Belegten Abschnitt ergänzt | [Mircera — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/mircera-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

