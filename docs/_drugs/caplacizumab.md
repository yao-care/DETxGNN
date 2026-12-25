---
layout: default
title: Caplacizumab
parent: Nur Modellvorhersage (L5)
nav_order: 98
evidence_level: L5
indication_count: 9
monitor_inn: "CAPLACIZUMAB"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "hemophilia", "platelet-type bleeding disorder"]
last_modified_at: 2026-12-25
description: "Caplacizumab: vorhergesagte neue Indikation Primäre Thrombozytenfreisetzungsstörung (primary release disorder of platelets) (Evidenzstufe L5). Ursprüngliche Indikation: Purpura, Thrombotic Thrombocyt…"
---

# Caplacizumab
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **9** 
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

## Caplacizumab: Anti-vWF-Nanobody → primäre Thrombozytenfreisetzungsstörung (primary release disorder of platelets)
{: .text-alpha }

## Zusammenfassung

Caplacizumab ist ein Nanobody, der gegen die A1-Domäne des von-Willebrand-Faktors (vWF) gerichtet ist und die Bindung von vWF an Thrombozyten blockiert. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **primärer Thrombozytenfreisetzungsstörung (primary release disorder of platelets)** voraus. Für diese Vorhersage liegen in den zusammengestellten Daten **keine klinischen Studien** und **keine Publikationen** vor, die diese Erkrankung direkt untersuchen.

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Purpura, Thrombotic Thrombocytopenic |
| Vorhergesagte neue Indikation | Primäre Thrombozytenfreisetzungsstörung (primary release disorder of platelets) |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Caplacizumab (inoffizielle Übersetzung): „Caplacizumab-yhdp richtet sich gegen die A1-Domäne des vWF und hemmt die Interaktion zwischen vWF und Thrombozyten, wodurch sowohl die vWF-vermittelte Thrombozytenadhäsion als auch der Thrombozytenverbrauch verringert werden.“ Englischer Originalwortlaut: "Caplacizumab-yhdp targets the A1-domain of vWF, and inhibits the interaction between vWF and platelets, thereby reducing both vWF-mediated platelet adhesion and platelet consumption." ([DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905), Fassung vom 2026-04-24; abgerufen am 2026-11-19). Bekannt ist, dass es als Nanobody an die A1-Domäne des vWF bindet und so die Wechselwirkung zwischen vWF und dem Thrombozyten-Glykoprotein Ib (GPIb) hemmt. Dadurch wird die vWF-vermittelte Thrombozytenadhäsion verringert.

Bei der primären Thrombozytenfreisetzungsstörung liegt ein intrinsischer Defekt der Thrombozytensekretion vor. Ein Blockieren der vWF-Thrombozyten-Bindung korrigiert diesen Defekt nicht. Der hohe Vorhersagewert beruht auf einer graphbasierten Modellvorhersage ohne klinische oder literaturbasierte Unterstützung. Der Mechanismus könnte zudem die Blutungsneigung verstärken. Die mechanistische Plausibilität ist daher gering und rein theoretisch.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur zu dieser vorhergesagten Indikation vor.

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004426 | Cablivi | Caplacizumab | Purpura, Thrombotic Thrombocytopenic | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lsmpc-20261225-caplacizumab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Cablivi übernommen (EMA-Produktnummer EMEA/H/C/004426), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Cablivi wird zur Behandlung von Erwachsenen und Jugendlichen ab 12 Jahren und einem Körpergewicht von mindestens 40 kg, die an einer Episode von erworbener thrombotisch- thrombozytopenischer Purpura (acquired thrombotic thrombocytopenic purpura, aTTP) leiden, in Verbindung mit Plasmapherese und Immunsuppression angewendet.

Quelle: [Cablivi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cablivi-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004426; Fachinformation aktualisiert am 27/05/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-caplacizumab-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen** (in den Daten sind 100 Wechselwirkungen verzeichnet; Auswahl):
- **Schwerwiegend (Major):** Acetylsalicylsäure, Deferasirox, Abciximab, Acalabrutinib, Fondaparinux, Alteplase, Anagrelid, Ibritumomab tiuxetan, Tositumomab, Trastuzumab emtansin
- **Moderat (Moderate):** Ibuprofen, Ketorolac, Celecoxib, Fluvoxamin, Fenfluramin, Dexfenfluramin, Sibutramin

Die Wechselwirkungen betreffen überwiegend Substanzen mit Einfluss auf Blutgerinnung und Thrombozytenfunktion. Daraus ergibt sich ein erhöhtes Blutungsrisiko, das bei einer Blutungserkrankung besonders ins Gewicht fällt.

Weitere Sicherheitsinformationen entnehmen Sie bitte der Fachinformation.

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die vorhergesagte Indikation gibt es weder klinische Studien noch Publikationen, die diese Erkrankung direkt untersuchen (Evidenzstufe L5). Der Wirkmechanismus spricht eher gegen einen Nutzen, da eine Hemmung der vWF-vermittelten Thrombozytenadhäsion das Blutungsrisiko erhöhen könnte.

**Für ein Weiterverfolgen wären erforderlich:**
- Ein plausibler mechanistischer Nachweis, dass die Hemmung der vWF-GPIb-Interaktion bei dieser Störung nützt
- Präklinische Daten, insbesondere zur Blutungssicherheit
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) als Grundlage für eine Sicherheitsbewertung
- Daten zum detaillierten Wirkmechanismus

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Cablivi (caplacizumab) prescribing information, Genzyme Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2348f06e-8004-4040-832e-e9e86a39f905) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Cablivi als Zitat ergänzt | Belegten Abschnitt ergänzt | [Cablivi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cablivi-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

