---
layout: default
title: Dantrolene
parent: Nur Modellvorhersage (L5)
nav_order: 129
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
description: "Dantrolen: vorhergesagte neue Indikation moderate multiminicore disease with hand involvement (mittelschwere Multiminicore-Krankheit mit Handbeteiligung), Evidenzstufe L5"
monitor_inn: "dantrolene"
predicted_indications: ["moderate multiminicore disease with hand involvement", "King-Denborough syndrome", "congenital multicore myopathy with external ophthalmoplegia", "central core myopathy", "hypokalemic periodic paralysis", "thyrotoxic periodic paralysis", "myopathy, centronuclear"]
---

# Dantrolene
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

## Dantrolen: moderate multiminicore disease with hand involvement (mittelschwere Multiminicore-Krankheit mit Handbeteiligung)
{: .text-alpha }

## Zusammenfassung

Dantrolen wurde ursprünglich zur Behandlung der Malignen Hyperthermie zugelassen. Das TxGNN-Modell sagt als Top-Treffer **Maligne Hyperthermie (Suszeptibilität)** voraus, also im Kern die bereits bestehende Indikation. Für diese Richtung liegen **keine registrierten klinischen Studien**, aber **19 Publikationen** vor, darunter zwei Konsensus-Leitlinien. Es handelt sich daher nicht um ein echtes Repurposing, sondern um eine Bestätigung der Originalindikation.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Maligne Hyperthermie |
| Vorhergesagte neue Indikation | Maligne Hyperthermie, Suszeptibilität (identisch mit der Originalindikation) |
| TxGNN-Vorhersagewert | 0,9990 |
| Evidenzniveau | L5 laut Bewertung der Datenbasis (leitlinienbasiert; es sind jedoch keine Phase-3-RCTs aufgeführt, streng nach den Regeln entspräche dies eher L3) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Proceed with Guardrails |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Dantrolene (inoffizielle Übersetzung): „In isolierten Nerv-Muskel-Präparaten wurde gezeigt, dass Dantrolen eine Relaxation bewirkt, indem es die kontraktile Reaktion des Muskels an einer Stelle jenseits der neuromuskulären Verbindung beeinflusst. Im Skelettmuskel entkoppelt Dantrolen die elektromechanische Kopplung, wahrscheinlich durch Beeinträchtigung der Freisetzung von Ca ++ aus dem sarkoplasmatischen Retikulum.“ Englischer Originalwortlaut: "In isolated nerve-muscle preparation, dantrolene has been shown to produce relaxation by affecting the contractile response of the muscle at a site beyond the myoneural junction. In skeletal muscle, dantrolene dissociates the excitation-contraction coupling, probably by interfering with the release of Ca ++ from the sarcoplasmic reticulum." ([DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698), Fassung vom 2024-10-30; abgerufen am 2026-11-19). Aus der Literatur ist jedoch bekannt, dass Dantrolen den Ryanodin-Rezeptor des Skelettmuskels (RyR1) hemmt und die pathologische Ca²⁺-Freisetzung aus dem sarkoplasmatischen Retikulum verringert. Dieser Defekt steht im Zentrum der Malignen Hyperthermie. Eine Studie aus 2017 (PMID 28373535) zeigt zudem, dass Dantrolen Mg²⁺ benötigt, um die Krise zu beenden.

Da die vorhergesagte Erkrankung mit der Originalindikation praktisch identisch ist, ist die Vorhersage plausibel, liefert aber keine neue Therapieoption. Interessanter sind die weiteren Vorhersagen mit RYR1-Bezug: King-Denborough-Syndrom, zentrale Kernmyopathie (Central Core Disease), Multiminicore-Erkrankung und zentronukleäre Myopathie. Hier würde Dantrolen vor allem das MH-Risiko senken, nicht die zugrunde liegende Myopathie behandeln. Für periodische Lähmungen (hypokaliämisch, thyreotoxisch) ist ein Mechanismus anhand der vorliegenden Daten nicht erkennbar.

<!-- review:begin de-lic-20261031-dantrolene-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Hinweis: Der Marktstatus „nur erloschen" sollte geprüft werden, da andere Dantrolen-Formulierungen (z. B. Ryanodex) laut Bewertung erhältlich sind.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Bei der ersten Bereinigung war der Satz an der Abkürzung „z. B.“ abgeschnitten worden; der ganze Satz beruht auf dem falschen Status „nur erloschen“ und ist am 2026-11-12 vollständig entfernt. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-dantrolene-1 -->

---

## Literaturevidenz

Klinische Studien sind nicht registriert (aktuell keine zugehörigen klinischen Studien). Die Literatur besteht überwiegend aus Übersichtsarbeiten und Leitlinien:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [33399225](https://pubmed.ncbi.nlm.nih.gov/33399225/) | 2021 | Leitlinie | Anaesthesia | Leitlinie der Association of Anaesthetists zur Malignen Hyperthermie (2020) |
| [33131754](https://pubmed.ncbi.nlm.nih.gov/33131754/) | 2021 | Konsensus-Leitlinie | Br J Anaesth | Europäische MH-Gruppe: perioperatives Management bei Verdacht oder Suszeptibilität; keine interventionellen Studien verfügbar |
| [26238698](https://pubmed.ncbi.nlm.nih.gov/26238698/) | 2015 | Review | Orphanet J Rare Dis | Übersicht zu Pathophysiologie, Inzidenz (1:10.000 bis 1:250.000 Anästhesien) und Therapie |
| [39171998](https://pubmed.ncbi.nlm.nih.gov/39171998/) | 2024 | Review | Crit Care Med | Expertenübersicht zu Epidemiologie und Management bei kritisch Kranken |
| [32008650](https://pubmed.ncbi.nlm.nih.gov/32008650/) | 2020 | Review | Anesthesiol Clin | Aktuelles zur MH; verbesserte Mortalität |
| [28373535](https://pubmed.ncbi.nlm.nih.gov/28373535/) | 2017 | Mechanistisch | PNAS | Dantrolen benötigt Mg²⁺, um die MH-Krise zu beenden |
| [17456235](https://pubmed.ncbi.nlm.nih.gov/17456235/) | 2007 | Review | Orphanet J Rare Dis | Klinische Übersicht zur MH |
| [23198031](https://pubmed.ncbi.nlm.nih.gov/23198031/) | 2012 | Review | Korean J Anesthesiol | Autosomal-dominanter Erbgang mit variabler Expression |
| [25989378](https://pubmed.ncbi.nlm.nih.gov/25989378/) | 2015 | Übersicht | Acta Anaesthesiol Scand | Skandinavisches Update; RYR1-Mutationen in der Mehrzahl der Fälle |
| [9538480](https://pubmed.ncbi.nlm.nih.gov/9538480/) | 1998 | Übersicht | Postgrad Med J | Dantrolen-Natrium als wesentliche Therapie |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/006009 | Agilus | dantrolene sodium, hemiheptahydrate | Malignant Hyperthermia | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-dantrolene-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Agilus übernommen (EMA-Produktnummer EMEA/H/C/006009), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Agilus wird angewendet bei Erwachsenen und Kindern jeden Alters in Kombination mit geeigneten unterstützenden Maßnahmen zur Behandlung der malignen Hyperthermie.

Quelle: [Agilus — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/agilus-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006009; Fachinformation aktualisiert am 18/07/2024; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-dantrolene-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph (nicht aus Packungsbeilage):** Lebererkrankung, Gallenblasenerkrankung, Myopathie, Muskelerkrankung, Skelettmuskelerkrankung, familiäre periodische Paralyse, Lungenerkrankung, seltene Lungenerkrankung.
- **Arzneimittelwechselwirkungen:** 72 Wechselwirkungen erfasst. Als **schwerwiegend (Major)** eingestuft: Morphin und liposomales Morphin. Als **mäßig (Moderate)** eingestuft u. a.: Dronabinol, Metoclopramid, Nabilon, Naltrexon, Opium, Sibutramin, Ethanol, Promethazin. Weitere (z. B. Pantoprazol, Metformin, Omeprazol, Simvastatin, Clarithromycin, Clopidogrel) sind ohne Schweregrad („unbekannt") geführt.

Für Warnhinweise und Kontraindikationen der Fachinformation bitte die Packungsbeilage konsultieren.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Dantrolen ist bei Maligner Hyperthermie leitlinienkonform etabliert, die Vorhersage bestätigt jedoch nur die Originalindikation. Kontrollierte Studien fehlen, und die Marktverfügbarkeit in Deutschland ist unklar. Die RYR1-verwandten Myopathien (King-Denborough, Central Core Disease, zentronukleäre Myopathie) bleiben Forschungsfragen. Multiminicore-Erkrankung und die periodischen Lähmungen sind rein rechnerische Vorhersagen (Hold).

**Für das weitere Vorgehen erforderlich:**
- Prüfung der aktuellen Verfügbarkeit von Dantrolen-Präparaten in Deutschland
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Kontraindikationen); dies ist derzeit eine blockierende Datenlücke für das Sicherheits-Screening
- Ergänzung der Wirkmechanismus-Daten aus DrugBank
- Klärung der Sicherheit bei Leber- und Muskelerkrankungen sowie bei Opioid-Komedikation (insbesondere Morphin)
- Für die RYR1-assoziierten Erkrankungen: gezielte Bewertung des prophylaktischen Nutzens zur MH-Risikominderung

<!-- review:begin de-lic-20261106-dantrolene-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Prüfung der aktuellen Verfügbarkeit von Dantrolen-Präparaten in Deutschland (erloschene Agilus-Zulassung vs. andere Formulierungen)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-dantrolene-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Hinweis: Der Marktstatus „nur erloschen" sollte geprüft werden, da andere Dantrolen-Formulierungen (z“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „(erloschene Agilus-Zulassung vs. andere Formulierungen)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Ryanodex Dantrolene Sodium (dantrolene sodium) prescribing information, Eagle Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f7b3ac0-604d-4c78-b545-5e0f8ea3d698) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Agilus als Zitat ergänzt | Belegten Abschnitt ergänzt | [Agilus — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/agilus-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

