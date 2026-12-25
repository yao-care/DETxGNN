---
layout: default
title: Lefamulin
parent: Nur Modellvorhersage (L5)
nav_order: 263
drugbank_id: DB12825
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Lefamulin: vorhergesagte neue Indikation Diffuse kutane Leishmaniose (Evidenzstufe L5). Ursprüngliche Indikation: Bakterielle Pneumonie"
monitor_inn: "Lefamulin"
predicted_indications: ["leishmaniasis, diffuse cutaneous", "polyclonal hyperviscosity syndrome", "hyperamylasemia"]
---

# Lefamulin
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

## Lefamulin: Von bakterieller ambulant erworbener Pneumonie zu Diffuse kutane Leishmaniose
{: .text-alpha }

## Zusammenfassung in einem Satz

Lefamulin ist ein Pleuromutilin-Antibiotikum, das ursprünglich zur Behandlung der bakteriellen, ambulant erworbenen Pneumonie zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass es bei **diffuser kutaner Leishmaniose** wirksam sein könnte.
Dafür liegen bislang **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht ausschließlich auf einem Computermodell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Bakterielle Pneumonie; ambulant erworbene Infektionen |
| Vorhergesagte neue Indikation | Diffuse kutane Leishmaniose |
| TxGNN-Vorhersagewert | 0,9924 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Lefamulin folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Inhibitor des bakteriellen 70S-Ribosoms“. Englischer Originalwortlaut: "Bacterial 70S ribosome inhibitor" ([ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309), CC BY-SA 3.0; abgerufen am 2026-12-01). Bekannt ist, dass Lefamulin ein Pleuromutilin-Antibiotikum ist. Es hemmt die bakterielle Proteinsynthese, indem es an das Peptidyltransferase-Zentrum der 50S-Ribosomenuntereinheit bindet. Seine Wirksamkeit bei bakterieller Pneumonie ist belegt.

Leishmanien sind eukaryotische Protozoen, daher ist das bakterielle ribosomale Zielmolekül nicht direkt anwendbar. Eine rein spekulative Verbindung wäre die Hemmung der mitochondrialen (Kinetoplast-)Ribosomen des Parasiten, die bakterienähnliche Merkmale aufweisen. Hierfür gibt es jedoch keine Daten. Der hohe TxGNN-Wert ist eine rechnerische Vorhersage ohne klinische oder literarische Stützung.

Die beiden weiteren vorhergesagten Indikationen sind noch weniger plausibel:
- **Polyklonales Hyperviskositätssyndrom** (Wert 0,9910): Es entsteht durch erhöhte Immunglobuline bzw. Proteine. Der antibakterielle Mechanismus von Lefamulin adressiert diese Pathophysiologie nicht.
- **Hyperamylasämie** (Wert 0,9910): Dies ist ein Laborbefund und kein Krankheitsziel für ein Antibiotikum. Der identische Wert wie beim Hyperviskositätssyndrom deutet eher auf ein Artefakt der Graphstruktur als auf ein biologisches Signal hin.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005048 | Xenleta | lefamulin acetate | Pneumonia, Bacterial; Community-Acquired Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-lefamulin-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung ist gültig. Aktuell gibt es eine gültige Zulassung (1 von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-lefamulin-2 -->

---

<!-- review:begin de-lsmpc-20261225-lefamulin-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Xenleta übernommen (EMA-Produktnummer EMEA/H/C/005048), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Xenleta wird angewendet bei Erwachsenen zur Behandlung der ambulant erworbenen Pneumonie (CAP), wenn die Anwendung von antibakteriellen Mitteln, die allgemein für die anfängliche Behandlung der CAP empfohlen werden, nicht geeignet ist oder wenn die Behandlung mit diesen erfolglos war (siehe Abschnitt 5.1).
> Es sollten offizielle Leitlinien für den adäquaten Einsatz von antibakteriellen Mitteln in Betracht gezogen werden.

Quelle: [Xenleta — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/xenleta-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005048; Fachinformation aktualisiert am 27/05/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-lefamulin-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Insgesamt wurden 100 Wechselwirkungen erfasst. Ausgewertet wurden die ersten 20, davon vier mit der Einstufung **schwerwiegend (Major)**:
- Dexamethason
- Clarithromycin
- Dolasetron

(Hinweis: Unter den dargestellten Einträgen sind genau drei als „Major" eingestuft: Dexamethason, Clarithromycin und Dolasetron.)

Übrige dargestellte Wechselwirkungen sind **moderat**, u. a. mit Famotidin, Rabeprazol, Omeprazol, Cimetidin, Hydrocortison, Betamethason, Budesonid, Triamcinolon, Pioglitazon, Saxagliptin, Loperamid, Aprepitant, Bisacodyl, Picosulfat, Polyethylenglykol, Dexlansoprazol und Dronabinol.

Für Warnhinweise und Gegenanzeigen siehe die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht allein auf dem Modellwert (Evidenzstufe L5). Es gibt weder klinische Studien noch Publikationen, und der mechanistische Zusammenhang ist spekulativ.

<!-- review:begin de-lic-20261201s-lefamulin-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Es gibt weder klinische Studien noch Publikationen, der mechanistische Zusammenhang ist spekulativ, und das Arzneimittel ist in Deutschland mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-lefamulin-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) als Voraussetzung für die Sicherheitsprüfung
- Daten zum Wirkmechanismus (MOA), z. B. aus DrugBank
- Präklinische In-vitro-Daten zur Aktivität gegen Leishmania (insbesondere zur mitochondrialen Translation)
- Prüfung der Verfügbarkeit und der Applikationswege (derzeit nicht bewertet)
- Klärung des regulatorischen Status in Deutschland nach Erlöschen der Zulassung

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-01 | „…, spekulativ, und mit gültiger Zulassung im Handel“ → ohne Status | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [ChEMBL CHEMBL3545309 (lefamulin acetate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3545309) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Xenleta als Zitat ergänzt | Belegten Abschnitt ergänzt | [Xenleta — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/xenleta-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

