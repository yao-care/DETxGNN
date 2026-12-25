---
layout: default
title: Ibuprofen
parent: Nur Modellvorhersage (L5)
nav_order: 225
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Ibuprofen: vorhergesagte neue Indikation Akromesomele Dysplasie, Typ Hunter-Thompson (Evidenzstufe L5). Ursprüngliche Indikation: Persistierender Ductus arteriosus (Ductus Arteriosus, Patent)"
monitor_inn: "IBUPROFEN"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "pseudoachondroplasia", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
---

# Ibuprofen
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

## Ibuprofen: Akromesomele Dysplasie, Typ Hunter-Thompson
{: .text-alpha }

## Zusammenfassung in einem Satz

Ibuprofen ist ein nicht-selektiver COX-Hemmer, der in der EU zur Behandlung des persistierenden Ductus arteriosus (PDA) zugelassen ist.
Das TxGNN-Modell sagt vorher, dass er bei der **akromesomelen Dysplasie, Typ Hunter-Thompson** wirksam sein könnte.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

<!-- review:begin de-lic-20261124b-ibuprofen-1 -->

> **Prüfkorrektur (2026-11-24)**: Ursprünglich stand hier: „des persistierenden Ductus arteriosus (PDA) zugelassen war.“ Korrigiert: Laut EMA-Daten (Stand 2026-11-16) sind die erfassten Zulassungen (Pedea, Ibuprofen Gen.Orph) gültig („Authorised“); die Vergangenheitsform „war … zugelassen“ legte nahe, die Zulassung bestehe nicht mehr. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261124b-ibuprofen-1 -->

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Persistierender Ductus arteriosus (Ductus Arteriosus, Patent) |
| Vorhergesagte neue Indikation | Akromesomele Dysplasie, Typ Hunter-Thompson |
| TxGNN-Vorhersagewert | 0,9974 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Ibuprofen (inoffizielle Übersetzung): „Ibuprofen besitzt analgetische, entzündungshemmende und antipyretische Eigenschaften. Der Wirkmechanismus von CALDOLOR ist, wie der anderer NSAR, nicht vollständig geklärt, beinhaltet jedoch die Hemmung der Cyclooxygenase (COX-1 und COX-2).“ Englischer Originalwortlaut: "Ibuprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of CALDOLOR, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684), Fassung vom 2026-01-29; abgerufen am 2026-11-19). Bekannt ist, dass Ibuprofen ein nicht-selektiver Hemmer von COX-1 und COX-2 ist und damit die Prostaglandinsynthese reduziert. Beim PDA nutzt man diesen Effekt, um den Verschluss des Ductus anzustoßen.

Die akromesomele Dysplasie vom Typ Hunter-Thompson ist eine Skelettdysplasie, die durch Funktionsverlust-Varianten im GDF5-Gen (BMP-Signalweg) verursacht wird. Ein etablierter mechanistischer Zusammenhang mit der COX-Hemmung besteht nicht, und die Daten stützen keine Beteiligung von Prostaglandinen an dieser Erkrankung. Ein möglicher Nutzen wäre allenfalls symptomatisch (Schmerzlinderung), nicht krankheitsmodifizierend.

Der hohe TxGNN-Wert (0,9974) ist daher eine reine Vorhersage des TxGNN-Modells (Deep Learning) und sollte nicht als Hinweis auf Wirksamkeit gewertet werden.

Weitere Vorhersagen des Modells (alle Evidenzlevel L5, alle ohne Studien oder Literatur, Empfehlung jeweils Hold):

| Rang | Erkrankung | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Brachyolmie-Amelogenesis-imperfecta-Syndrom | 0,9971 | Kein etablierter Mechanismus |
| 3 | Myosklerose | 0,9968 | Allenfalls symptomatisch (Schmerz/Entzündung) |
| 4 | Brachyolmie | 0,9967 | Kein etablierter Mechanismus |
| 5 | Brachydaktylie-Syndaktylie-Syndrom | 0,9966 | Kein plausibler Mechanismus; NSAR mit entwicklungs- und fetaltoxikologischen Vorbehalten |
| 6 | Pseudoachondroplasie | 0,9966 | Nur symptomatisch bei Gelenkschmerzen |
| 7 | Kolobomatöse Mikrophthalmie-rhizomele-Dysplasie-Syndrom | 0,9960 | Kein COX-bezogener Mechanismus |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000549 | Pedea | Ibuprofen | Ductus Arteriosus, Patent | Gültig |
| EMEA/H/C/006129 | Ibuprofen Gen.Orph | Ibuprofen | Ductus Arteriosus, Patent | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-ibuprofen-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Beide Zulassungen sind gültig; das Arzneimittel ist in Deutschland im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-ibuprofen-1 -->

---

<!-- review:begin de-lsmpc-20261225-ibuprofen-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Pedea übernommen (EMA-Produktnummer EMEA/H/C/000549), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung eines hämodynamisch wirksamen offenen Ductus arteriosus Botalli bei Frühgeborenen vor der 34. Schwangerschaftswoche.

Quelle: [Pedea — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/pedea-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000549; Fachinformation aktualisiert am 25/11/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-ibuprofen-1 -->

## Sicherheitsaspekte

- **Wissensgraph-basierte Kontraindikationen** (aus Arzneimittel-Krankheits-Beziehungen, nicht aus Fachinformationstexten): u. a. Bluthochdruck, Leberversagen und Lebererkrankungen, Nierenerkrankungen, Epilepsie, COPD, Thrombozytopenie, Magengeschwür, chronisch-entzündliche Darmerkrankungen, systemischer Lupus erythematodes, Diabetes mellitus, Gerinnungsstörungen, Schlaganfall und zerebrovaskuläre Erkrankungen, Herzinfarkt, Hypothyreose, Kaliummangel, benigne Prostatahyperplasie sowie Substanzabhängigkeit.
- **Arzneimittelwechselwirkungen** (100 Einträge in der Abfrage, hier eine Auswahl):
  - **Schwerwiegend (Major):** Acetylsalicylsäure
  - **Moderat:** Kortikosteroide (Betamethason, Budesonid, Dexamethason, Hydrocortison), Sulfonylharnstoffe (Acetohexamid, Chlorpropamid, Glimepirid, Glipizid, Glyburid), Exenatid, Aprepitant, Balsalazid, Fenfluramin, Dexfenfluramin, Kanamycin, Levofloxacin
  - **Gering (Minor):** Famotidin, Ranitidin, Cimetidin
- **Hinweis zu Entwicklungsrisiken:** Für das Brachydaktylie-Syndaktylie-Syndrom gelten NSAR-bedingte Vorbehalte zur Entwicklungs- und Fetalsicherheit.

Angaben aus der Fachinformation (Warnhinweise, Gegenanzeigen) liegen nicht vor; bitte die Fachinformation zu Rate ziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf einem Modellwert, ohne klinische Studien, Publikationen oder plausiblen Wirkmechanismus. Die Sicherheitsdaten sind jedoch unvollständig.

<!-- review:begin de-lic-20261201s-ibuprofen-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland zwar im Handel (2 von 2 Zulassungen gültig), die Sicherheitsdaten sind jedoch unvollständig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-ibuprofen-2 -->

**Für ein Weiterverfolgen sind erforderlich:**
- Fachinformation (Warnhinweise und Gegenanzeigen) der zuständigen Behörde beschaffen und auswerten, da dies die Sicherheitsprüfung derzeit blockiert
- Daten zum Wirkmechanismus (MOA) ergänzen
- Präklinische oder mechanistische Belege für eine Rolle des Prostaglandin-/COX-Signalwegs bei der Zielerkrankung (GDF5/BMP-Signalweg) erarbeiten
- Prüfung der Routen- bzw. Darreichungsform-Kompatibilität und der Ähnlichkeit zur ursprünglichen Indikation (derzeit offen)
- Klärung des Zulassungsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Caldolor (ibuprofen) prescribing information, Cumberland Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1eaa7790-f1a1-4f51-b10a-cbbaf033f684) |
| 2026-11-24 | „des persistierenden Ductus arteriosus (PDA) zugelassen war.“ → „des persistierenden Ductus arteriosus (PDA) zugelassen ist.“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „zwar im Handel (2 von 2 gültig), Sicherheitsdaten unvollständig“ → nur „Sicherheitsdaten unvollständig“ | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Pedea als Zitat ergänzt | Belegten Abschnitt ergänzt | [Pedea — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/pedea-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

