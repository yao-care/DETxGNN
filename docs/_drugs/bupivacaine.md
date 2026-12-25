---
layout: default
title: Bupivacaine
parent: Nur Modellvorhersage (L5)
nav_order: 81
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Bupivacaine: vorhergesagte neue Indikation Acrodermatitis chronica atrophicans (Evidenzstufe L5). Ursprüngliche Indikation: Akuter Schmerz"
monitor_inn: "BUPIVACAINE"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
---

# Bupivacaine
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

## Bupivacain: Von akutem Schmerz zu Acrodermatitis chronica atrophicans
{: .text-alpha }

## Zusammenfassung in einem Satz

Bupivacain ist ein Lokalanästhetikum vom Amid-Typ und wurde ursprünglich zur Behandlung von **akutem Schmerz** eingesetzt. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Acrodermatitis chronica atrophicans** voraus. Für diese Vorhersage liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor, sie beruht ausschließlich auf der Modellvorhersage.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Akuter Schmerz |
| Vorhergesagte neue Indikation | Acrodermatitis chronica atrophicans |
| TxGNN-Vorhersagewert | 0,9923 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Bupivacaine (inoffizielle Übersetzung): „Lokalanästhetika blockieren die Entstehung und die Weiterleitung von Nervenimpulsen, vermutlich indem sie die Schwelle für die elektrische Erregung im Nerv erhöhen, die Ausbreitung des Nervenimpulses verlangsamen und die Anstiegsgeschwindigkeit des Aktionspotenzials verringern. Im Allgemeinen hängt das Fortschreiten der Anästhesie vom Durchmesser, der Myelinisierung und der Leitungsgeschwindigkeit der betroffenen Nervenfasern ab.“ Englischer Originalwortlaut: "Local anesthetics block the generation and the conduction of nerve impulses presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66), Fassung vom 2026-11-09; abgerufen am 2026-11-19). Bekannt ist, dass Bupivacain ein Amid-Lokalanästhetikum ist, das spannungsabhängige Natriumkanäle blockiert. Seine Wirksamkeit bei akutem Schmerz gilt als belegt.

Ein plausibler mechanistischer Zusammenhang mit der neuen Indikation lässt sich aus den vorliegenden Daten **nicht** ableiten. Die Acrodermatitis chronica atrophicans ist das späte Hautstadium der Lyme-Borreliose und erfordert eine antibiotische Behandlung. Ein Lokalanästhetikum hat bei der zugrunde liegenden Infektion keine plausible Rolle. Der hohe TxGNN-Wert (0,9923) ist eine reine Modellvorhersage ohne klinische oder literarische Stützung.

Weitere vom Modell vorhergesagte Indikationen sind ebenfalls ohne belegten mechanistischen Zusammenhang und ohne Studien oder Publikationen:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Evidenzgrad | Einschätzung |
|------|------|------|------|------|
| 2 | Neonatale Dermatomyositis | 0,9915 | L5 | Hold. Immunvermittelte Erkrankung. Bupivacain ist in hohen lokalen Konzentrationen myotoxisch, zudem bestehen Sicherheitsbedenken bei Neugeborenen (systemische Toxizität von Lokalanästhetika). |
| 3 | Sekundäre interstitielle Lungenerkrankung des Kindesalters bei Bindegewebserkrankung | 0,9911 | L5 | Hold. Die Therapie beruht auf Immunsuppression. Der hohe Wert spiegelt vermutlich die Nähe im Netzwerk wider, nicht eine pharmakologische Begründung. |
| 4 | Amyopathische Dermatomyositis | 0,9903 | L5 | Hold. Allenfalls symptomatische Linderung lokaler Schmerzen oder von Juckreiz, keine Repurposing-Indikation. |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit ist keine zugehörige Literatur verfügbar.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004586 | Exparel liposomal | bupivacaine | Acute Pain | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Der Hersteller ist Pacira Ireland Limited.

<!-- review:begin de-lic-20261106-bupivacaine-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Diese Zulassung ist erloschen. Der Hersteller ist Pacira Ireland Limited.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-bupivacaine-1 -->

---

<!-- review:begin de-lsmpc-20261225-bupivacaine-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Exparel liposomal übernommen (EMA-Produktnummer EMEA/H/C/004586), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> EXPAREL liposomal ist angezeigt (siehe Abschnitt 5.1):
> • als Nervenblockade des Plexus brachialis oder des Nervus femoralis zur Behandlung von postoperativen Schmerzen bei Erwachsenen;
> • als Feldblock zur Behandlung von somatischen postoperativen Schmerzen bei kleinen bis mittelgroßen Operationswunden bei Erwachsenen und Kindern ab 6 Jahren.

Quelle: [Exparel liposomal — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/exparel-liposomal-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004586; Fachinformation aktualisiert am 13/08/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-bupivacaine-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen (PrimeKG, keine Angaben aus Fachinformationen):** Für folgende Erkrankungen sind Kontraindikations-Verknüpfungen hinterlegt: Bluthochdruck und Hypotonie, Leberversagen und Lebererkrankung, Epilepsie, COPD, Nierenerkrankung, Gallenblasenerkrankung, Hypothyreose (einschließlich Myxödem und angeborener Hypothyreose), chronisch-entzündliche Darmerkrankung, Kaliummangel, Diabetes mellitus und diabetische Ketoazidose, benigne Prostatahyperplasie, Vorhofflimmern, koronare Herzkrankheit, Myokardinfarkt, Koronarthrombose, plötzlicher Herzstillstand, Erregungsleitungsstörungen des Herzens, Hämoglobinopathie, Atemversagen, Engwinkelglaukom, Substanzmissbrauch/-abhängigkeit sowie Pyoureter.
- **Arzneimittelwechselwirkungen:** Insgesamt wurden 56 Wechselwirkungen erfasst. Als moderat eingestuft sind:
  - Aprepitant
  - Morphin (liposomal)

  Weitere erfasste Wechselwirkungen ohne Schweregrad-Einstufung sind unter anderem Pantoprazol, Omeprazol, Lansoprazol, Vancomycin, Atropin, Prednison, Prednisolon, Dexamethason, Hydrocortison, Triamcinolon, Simvastatin, Kaliumchlorid, Ranitidin, Famotidin, Ondansetron, Metoclopramid, Metronidazol und Naloxon.

Hinweise und Gegenanzeigen aus der Fachinformation lagen nicht vor. Bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf einem Modellwert (Evidenzgrad L5) ohne Studien oder Publikationen. Ein mechanistischer Zusammenhang ist nicht erkennbar, da die Acrodermatitis chronica atrophicans eine antibiotisch zu behandelnde Infektion ist. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-bupivacaine-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel zudem im Verkehr; es besteht 1 gültige Zulassung (von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-bupivacaine-1 -->

**Für ein Weiterkommen sind erforderlich:**
- Auswertung der Fachinformation (Warnhinweise und Gegenanzeigen) für die Sicherheitsprüfung
- Daten zum Wirkmechanismus (MOA), z. B. aus DrugBank
- Präklinische oder klinische Belege für einen plausiblen Wirkzusammenhang
- Prüfung der Anwendungswege und der Verträglichkeit in der Zielpopulation

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Diese Zulassung ist erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Exparel liposomal als Zitat ergänzt | Belegten Abschnitt ergänzt | [Exparel liposomal — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/exparel-liposomal-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

