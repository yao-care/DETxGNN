---
layout: default
title: Hydroxocobalamin
parent: Nur Modellvorhersage (L5)
nav_order: 224
evidence_level: L5
indication_count: 2
monitor_inn: "HYDROXOCOBALAMIN"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
last_modified_at: 2026-12-25
description: "Hydroxocobalamin: vorhergesagte neue Indikation Ösophagusvarizen mit Blutung (esophageal varices with bleeding) (Evidenzstufe L5). Ursprüngliche Indikation: Poisoning"
---

# Hydroxocobalamin
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **2** 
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

## Hydroxocobalamin: Vitamin-B12-Form und Cyanid-Antidot → Ösophagusvarizen mit Blutung (esophageal varices with bleeding)
{: .text-alpha }

## Zusammenfassung

Hydroxocobalamin ist eine Form von Vitamin B12 und wird als Antidot bei Vergiftungen eingesetzt. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Ösophagusvarizen mit Blutung (esophageal varices with bleeding)** voraus. Dafür liegen in den zusammengestellten Daten **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Poisoning |
| Vorhergesagte neue Indikation | Ösophagusvarizen mit Blutung (esophageal varices with bleeding) |
| TxGNN-Vorhersagewert | 0,9923 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

## Warum ist diese Vorhersage (nicht) plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Hydroxocobalamin (inoffizielle Übersetzung): „Cyanid ist ein äußerst toxisches Gift. Ohne rasche und angemessene Behandlung kann die Exposition gegenüber einer hohen Cyaniddosis innerhalb von Minuten zum Tod führen, bedingt durch die Hemmung der Cytochromoxidase, die einen Stillstand der Zellatmung zur Folge hat. […] Jedes Hydroxocobalamin-Molekül kann ein Cyanid-Ion binden, indem es dieses gegen den an das dreiwertige Cobalt-Ion gebundenen Hydroxo-Liganden austauscht, wobei Cyanocobalamin entsteht, das anschließend mit dem Urin ausgeschieden wird.“ Englischer Originalwortlaut: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), Fassung vom 2023-04-27; abgerufen am 2026-11-19). Bekannt ist, dass Hydroxocobalamin Cyanid bindet und Stickstoffmonoxid abfangen kann, wodurch der Blutdruck steigen kann.

Diese Wirkungen betreffen nicht die Pathophysiologie der Varizenblutung (portale Hypertonie, Wandspannung der Varizen, Gerinnungsstörung). Ein spekulativer Ansatz über das Abfangen von Stickstoffmonoxid und eine veränderte splanchnische bzw. intrahepatische Vasodilatation ist durch keine Evidenz gestützt und könnte sich sogar nachteilig auswirken.

Der hohe Vorhersagewert (0,9923) ist ein reines Modellergebnis. Er ist für die Variante ohne Blutung identisch, was eher auf eine Assoziation mit der Krankheitsklasse als auf ein indikationsspezifisches Signal hindeutet.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000806 | Cyanokit | hydroxocobalamin | Poisoning | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lsmpc-20261225-hydroxocobalamin-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Cyanokit übernommen (EMA-Produktnummer EMEA/H/C/000806), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung einer bekannten oder vermuteten Zyanidvergiftung in jeder Altersgruppe.
> Cyanokit ist zusammen mit einer geeigneten Dekontamination sowie unterstützenden Maßnahmen anzuwenden (siehe Abschnitt 4.4).

Quelle: [Cyanokit — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cyanokit-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000806; Fachinformation aktualisiert am 16/12/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-hydroxocobalamin-1 -->

## Sicherheitsaspekte

- **Kontraindikationen/Warnhinweise aus der Datenbasis:** In den Daten sind für Hypertonie (hypertensive disorder, hypertension) Gegenanzeigen verzeichnet. Dies ist keine Angabe aus dem Beipackzettel.
- **Arzneimittelwechselwirkungen:** Insgesamt wurden 32 Wechselwirkungen erfasst. Als **moderat** eingestuft sind Arsentrioxid, Chloramphenicol, Iod-I-131 und Iod-I-123. Weitere, u. a. Omeprazol, Lansoprazol, Simvastatin, Loperamid, Prednisolon, Ranitidin, Acetylsalicylsäure, Budesonid, Folsäure, Valsartan, Ramipril, Lorazepam, Citalopram, Paracetamol, Mirtazapin und Levothyroxin, sind ohne bekannte Schweregradeinstufung.

Für weitere Sicherheitsinformationen bitte die Fachinformation heranziehen.

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Es gibt weder klinische Studien noch Publikationen zu dieser Indikation, und ein plausibler Wirkmechanismus ist nicht erkennbar. Die Vorhersage stützt sich ausschließlich auf das Modell (Evidenzniveau L5). Zudem sind Hypertonie-Gegenanzeigen und eine mögliche Verschlechterung der portalen Hypertonie zu bedenken.

**Für ein Weiterkommen wären erforderlich:**
- Daten zum Wirkmechanismus
- Auswertung der Warnhinweise und Gegenanzeigen aus der Fachinformation des BfArM
- Präklinische Daten, die einen Effekt auf portale Hypertonie oder Varizenblutung belegen
- Prüfung, ob der identische Vorhersagewert für beide Varizen-Varianten ein Artefakt der Krankheitsklasse ist

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Cyanokit als Zitat ergänzt | Belegten Abschnitt ergänzt | [Cyanokit — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cyanokit-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

