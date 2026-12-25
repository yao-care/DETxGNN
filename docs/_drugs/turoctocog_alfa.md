---
layout: default
title: Turoctocog Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 485
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Turoctocog Alfa: vorhergesagte neue Indikation Primäre Thrombozyten-Freisetzungsstörung (primary release disorder of… (Evidenzstufe L5). Ursprüngliche Indikation: Hämophilie A"
monitor_inn: "TUROCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency", "thrombotic thrombocytopenic purpura", "hereditary thrombocytosis with transverse limb defect"]
---

# Turoctocog Alfa
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **10** 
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

## Turoctocog alfa: Von Hämophilie A zu Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung in einem Satz

Turoctocog alfa ist ein rekombinanter Faktor-VIII-Ersatz mit verkürzter B-Domäne und wurde ursprünglich zur Behandlung der Hämophilie A zugelassen.
Das TxGNN-Modell sagt voraus, dass der Wirkstoff bei der **primären Thrombozyten-Freisetzungsstörung** wirksam sein könnte.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hämophilie A |
| Vorhergesagte neue Indikation | Primäre Thrombozyten-Freisetzungsstörung (primary release disorder of platelets) |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut ChEMBL (EMBL-EBI) ist für Turoctocog Alfa folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Exogenes Gerinnungsfaktor-VIII-Protein“. Englischer Originalwortlaut: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist, dass Turoctocog alfa ein rekombinanter Faktor VIII (FVIII) mit verkürzter B-Domäne ist und bei Hämophilie A den fehlenden Gerinnungsfaktor ersetzt.

Bei Störungen der Thrombozyten-Freisetzung liegt der Defekt dagegen in den Blutplättchen selbst (Granulainhalt oder Signalwege), nicht in einem FVIII-Mangel. Ein FVIII-Ersatz hat daher keine klare mechanistische Grundlage. Der hohe TxGNN-Wert stammt aus dem TxGNN-Modell (Deep Learning) und spiegelt wahrscheinlich Ähnlichkeiten wider, die das Modell zwischen verwandten Erkrankungen gelernt hat, keinen biologischen Beleg.

Auch die übrigen vorhergesagten Indikationen sind überwiegend plausibel nicht gestützt:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|---|---|---|---|
| 1 | Primäre Thrombozyten-Freisetzungsstörung | 0,9999 | Thrombozytendefekt, FVIII ohne klare Grundlage |
| 2 | Pseudo-von-Willebrand-Erkrankung | 0,9999 | Thrombozytärer GPIbα-Defekt; nur lose Verbindung über VWF |
| 3 | Glanzmann-Thrombasthenie | 0,9999 | Defekt von αIIbβ3; Standard sind Thrombozytentransfusion und rFVIIa |
| 4 | Scott-Syndrom | 0,9995 | Theoretischer Bezug über den Tenase-Komplex, Defekt liegt aber in der Membran |
| 5 | Erworbener Gerinnungsfaktormangel | 0,9995 | Mechanistisch am plausibelsten, aber Forschungsfrage (z. B. erworbene Hämophilie A mit Inhibitoren) |
| 6 | Blutungsneigung bei Kollagenrezeptor-Defekt | 0,9991 | Thrombozytärer Defekt, FVIII wirkt nicht |
| 7 | Blutungsstörung bei konstitutioneller Thrombozytopenie | 0,9991 | FVIII normal, keine Rationale |
| 8 | „Flood factor deficiency“ | 0,9961 | Entität unklar, vorab zu klären |
| 9 | Thrombotisch-thrombozytopenische Purpura | 0,9954 | ADAMTS13-Mangel; FVIII könnte das Thromboserisiko erhöhen |
| 10 | Hereditäre Thrombozytose mit transversem Gliedmaßendefekt | 0,9952 | Keine plausible Verbindung, mögliches Thromboserisiko |

Am ehesten als Forschungsfrage eignet sich der **erworbene Gerinnungsfaktormangel**, sofern er nach Subtyp präzise definiert wird.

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
| EMEA/H/C/002719 | NovoEight | turoctocog alfa | Hemophilia A | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-turoctocog_alfa-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-turoctocog_alfa-1 -->

---

<!-- review:begin de-lsmpc-20261225-turoctocog_alfa-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von NovoEight übernommen (EMA-Produktnummer EMEA/H/C/002719), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung und Prophylaxe von Blutungen bei Patienten mit Hämophilie A (angeborener Mangel an Faktor VIII).
> NovoEight kann bei allen Altersgruppen angewendet werden.

Quelle: [NovoEight — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/novoeight-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002719; Fachinformation aktualisiert am 19/05/2021; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-turoctocog_alfa-1 -->

## Sicherheitshinweise

Bitte entnehmen Sie die Sicherheitsinformationen der Packungsbeilage. Für den Wirkstoff liegen in den zusammengestellten Daten weder Warnhinweise noch Gegenanzeigen vor, und es wurden keine Arzneimittelwechselwirkungen gefunden.

Zu beachten ist ein theoretisches Sicherheitsrisiko bei der **thrombotisch-thrombozytopenischen Purpura** und der **hereditären Thrombozytose**: Erhöhte FVIII-Spiegel wirken prothrombotisch und könnten das Thromboserisiko steigern.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für alle zehn vorhergesagten Indikationen liegen weder klinische Studien noch Publikationen vor (Evidenzstufe L5). Die Vorhersagen stammen aus dem TxGNN-Modell (Deep Learning) und können Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, keinen biologischen Beleg; die zugrunde liegenden Defekte (meist thrombozytär) werden durch FVIII-Ersatz nicht behoben. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-turoctocog_alfa-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel mit 1 gültigen Zulassung (von 1) im Verkehr.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-turoctocog_alfa-2 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Packungsbeilage mit Warnhinweisen und Gegenanzeigen (Blockierende Datenlücke für das Sicherheits-Screening)
- Daten zum Wirkmechanismus (MOA)
- Klärung der unklaren Entität „flood factor deficiency“
- Präzise Definition der Subtypen des erworbenen Gerinnungsfaktormangels (z. B. erworbene Hämophilie A) als einzig plausible Forschungsfrage
- Systematische Literatur- und Studienrecherche zu den priorisierten Indikationen

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL2108286 (turoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108286) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „im Handel / N von N Zulassungen gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von NovoEight als Zitat ergänzt | Belegten Abschnitt ergänzt | [NovoEight — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/novoeight-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

