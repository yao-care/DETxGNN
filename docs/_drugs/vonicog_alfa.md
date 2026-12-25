---
layout: default
title: Vonicog Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 501
evidence_level: L5
indication_count: 8
monitor_inn: "VONICOG ALFA"
predicted_indications: ["primary release disorder of platelets", "Glanzmann thrombasthenia", "hemophilia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "flood factor deficiency"]
last_modified_at: 2026-12-25
description: "Vonicog Alfa: vorhergesagte neue Indikation Primäre Freisetzungsstörung der Thrombozyten (Evidenzstufe L5). Ursprüngliche Indikation: Von-Willebrand-Erkrankung"
---

# Vonicog Alfa
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **8** 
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

## Vonicog alfa: Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung in einem Satz

Vonicog alfa ist rekombinanter von-Willebrand-Faktor (VWF) und wird zur Behandlung der von-Willebrand-Erkrankung eingesetzt.
Das TxGNN-Modell sagt voraus, dass er bei der **primären Freisetzungsstörung der Thrombozyten** wirksam sein könnte, doch für diese Vorhersage liegen **keine klinischen Studien** und **keine Publikationen** vor. Sie beruht allein auf der Modellvorhersage.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Von-Willebrand-Erkrankung |
| Vorhergesagte neue Indikation | Primäre Freisetzungsstörung der Thrombozyten |
| TxGNN-Vorhersagewert | 0,9998 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Vonicog Alfa folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Exogenes Von-Willebrand-Faktor-Protein“. Englischer Originalwortlaut: "von Willebrand factor exogenous protein" ([ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist: Vonicog alfa ist rekombinanter VWF, der die Anheftung und Aggregation von Thrombozyten vermittelt und den Gerinnungsfaktor VIII transportiert und stabilisiert. Seine Wirksamkeit bei der von-Willebrand-Erkrankung ist gezeigt.

Bei der Freisetzungsstörung der Thrombozyten handelt es sich um einen intrinsischen Defekt der Plättchengranula oder der Signalwege. Ein von außen zugeführter VWF kann diesen Defekt voraussichtlich nicht beheben. Der hohe TxGNN-Wert ist eine netzwerkbasierte Vorhersage ohne klinische Stütze. Die mechanistische Plausibilität ist daher gering.

### Weitere vorhergesagte Indikationen (zur Einordnung)

| Rang | Vorhergesagte Erkrankung | TxGNN-Wert | Evidenzgrad | Einschätzung |
|---|---|---|---|---|
| 2 | Glanzmann-Thrombasthenie | 0,9998 | L5 | Defekt des Integrins αIIbβ3 liegt nach dem VWF-Schritt; VWF kann den Fibrinogenrezeptor nicht ersetzen |
| 3 | Hämophilie | 0,9995 | L5 | Plausibler, aber indirekter Bezug (Stabilisierung von Faktor VIII); keine Studie an Hämophilie-Patienten |
| 4 | Scott-Syndrom | 0,9995 | L5 | Defekt der Phosphatidylserin-Exposition (TMEM16F); VWF wirkt hier nicht |
| 5 | Erworbener Gerinnungsfaktormangel | 0,9994 | L5 | Zu breite Kategorie; nur bei Teilformen (z. B. erworbenes von-Willebrand-Syndrom) denkbar |
| 6 | Blutungsneigung durch Kollagenrezeptor-Defekt | 0,9992 | L5 | Defekt liegt auf Thrombozytenseite und wird durch VWF nicht korrigiert |
| 7 | Hämorrhagische Störung durch konstitutionelle Thrombozytopenie | 0,9992 | L5 | VWF erhöht die Thrombozytenzahl nicht |
| 8 | „Flood factor deficiency“ | 0,9990 | L5 | Bezeichnung unklar, möglicherweise ein Datenartefakt; keine Bewertung möglich |

---

## Klinische Studien

Derzeit sind keine einschlägigen klinischen Studien registriert.

---

## Literatur

Für die vorhergesagte Hauptindikation (primäre Freisetzungsstörung der Thrombozyten) liegt keine Literatur vor.

Für die Hämophilie (Rang 3) wurden vier Publikationen gefunden. Sie untersuchen jedoch Vonicog alfa nicht bei Hämophilie-Patienten, sondern betreffen die von-Willebrand-Erkrankung, perioperative Aspekte, Pharmakokinetik und Labormethoden:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [35439298](https://pubmed.ncbi.nlm.nih.gov/35439298/) | 2022 | RCT (Phase 3) | Blood | Prophylaxe mit rekombinantem VWF bei Erwachsenen mit schwerer von-Willebrand-Erkrankung |
| [37332615](https://pubmed.ncbi.nlm.nih.gov/37332615/) | 2023 | Pharmakokinetische Studie | Journal of Blood Medicine | Vergleich von rekombinantem und plasmatischem VWF bei von-Willebrand-Erkrankung Typ 3 |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Review | Current Pharmaceutical Design | Neue Hämostatika: perioperative anästhesiologische Aspekte |
| [37926687](https://pubmed.ncbi.nlm.nih.gov/37926687/) | 2024 | Laborfeldstudie/Umfrage | Haemophilia | Analyse von rekombinanten und plasmatischen VWF-Produkten in Gerinnungslaboren |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004454 | Veyvondi | vonicog alfa | von Willebrand Diseases | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-vonicog_alfa-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Veyvondi übernommen (EMA-Produktnummer EMEA/H/C/004454), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Vorbeugung und Behandlung von Blutungen oder Blutungen bei Operationen bei Erwachsenen (ab 18 Jahren) mit Von-Willebrand-Syndrom (VWS), wenn die alleinige Behandlung mit Desmopressin (DDAVP) unwirksam oder kontraindiziert ist.

Quelle: [Veyvondi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/veyvondi-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004454; Fachinformation aktualisiert am 15/07/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-vonicog_alfa-1 -->

## Sicherheitsaspekte

Zu Warnhinweisen, Gegenanzeigen und Wechselwirkungen liegen in den zusammengestellten Daten keine Angaben vor. Bitte die Fachinformation zur Sicherheit heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die vorhergesagte Indikation gibt es weder Studien noch Publikationen (Evidenzgrad L5), und der Mechanismus spricht eher gegen eine Wirkung, da der Defekt auf Thrombozytenseite liegt. Der hohe TxGNN-Wert allein genügt nicht, um weiterzugehen.

**Für ein Weiterkommen ist Folgendes nötig:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank
- Warnhinweise und Gegenanzeigen aus der Fachinformation (BfArM bzw. EMA)
- Gezielte Literaturrecherche und präklinische Belege für Thrombozyten-Funktionsstörungen
- Falls weiterverfolgt: Priorisierung plausiblerer Kandidaten, z. B. Hämophilie A oder das erworbene von-Willebrand-Syndrom, mit klar definierter Teilindikation

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL2107873 (vonicog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107873) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Veyvondi als Zitat ergänzt | Belegten Abschnitt ergänzt | [Veyvondi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/veyvondi-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

