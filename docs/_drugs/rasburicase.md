---
layout: default
title: Rasburicase
parent: Nur Modellvorhersage (L5)
nav_order: 385
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Rasburicase: vorhergesagte neue Indikation Renale Hypourikämie (Evidenzstufe L5). Ursprüngliche Indikation: Hyperurikämie"
monitor_inn: "RASBURICASE"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "hepatic porphyria", "primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "early-onset familial noncirrhotic portal hypertension", "hepatoportal sclerosis", "hepatopulmonary syndrome", "renal tubular acidosis", "disorder of phenylalanine metabolism"]
---

# Rasburicase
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

## Rasburicase: Renale Hypourikämie
{: .text-alpha }

## Zusammenfassung

Rasburicase ist eine rekombinante Urat-Oxidase, die ursprünglich zur Behandlung der Hyperurikämie zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass sie bei **renaler Hypourikämie** wirksam sein könnte. Für diese Vorhersage liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor, und die mechanistische Plausibilität ist sehr gering.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hyperurikämie |
| Vorhergesagte neue Indikation | Renale Hypourikämie |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Rasburicase (inoffizielle Übersetzung): „Beim Menschen ist Harnsäure der letzte Schritt im katabolen Abbauweg der Purine. Rasburicase katalysiert die enzymatische Oxidation der schwer löslichen Harnsäure zu einem inaktiven und besser löslichen Metaboliten (Allantoin).“ Englischer Originalwortlaut: "In humans, uric acid is the final step in the catabolic pathway of purines. Rasburicase catalyzes enzymatic oxidation of poorly soluble uric acid into an inactive and more soluble metabolite (allantoin)." ([DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922), Fassung vom 2026-07-30; abgerufen am 2026-11-19). Bekannt ist: Rasburicase wandelt Harnsäure in Allantoin um und senkt so den Serum-Harnsäurespiegel. Ihre Wirksamkeit bei Hyperurikämie ist belegt.

Die renale Hypourikämie ist jedoch gerade durch einen **zu niedrigen** Serum-Harnsäurespiegel gekennzeichnet, verursacht durch eine gestörte renale Urat-Rückresorption (z. B. Varianten in SLC22A12/URAT1 oder SLC2A9). Eine weitere Harnsäuresenkung hat keine therapeutische Begründung und könnte sogar das Risiko erhöhen. Der hohe Wert von 0.9999 stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, und ist kein biologischer Beleg für einen echten Nutzen.

### Weitere vorhergesagte Indikationen (Rang 2–10)

Alle weiteren Vorhersagen haben ebenfalls Evidenzgrad L5 und die Empfehlung „Hold“:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|---|---|---|---|
| 2 | Partieller HPRT-Mangel | 0,9997 | Indirekt plausibel (akute Harnsäuresenkung), korrigiert aber nicht den Enzymdefekt. Für die Langzeitanwendung wegen Immunogenität ungeeignet; Xanthinoxidase-Hemmer sind der Standard. |
| 3 | Hepatische Porphyrie | 0,9997 | Kein erkennbarer Mechanismus, Wert wahrscheinlich durch vom Modell gelernte Ähnlichkeiten zwischen verwandten Erkrankungen, keine biologische Evidenz |
| 4 | Primäre Pfortaderthrombose | 0,9997 | Kein Mechanismus; Behandlung erfolgt durch Antikoagulation |
| 5 | Idiopathische kupferassoziierte Zirrhose | 0,9997 | Kupferakkumulation, unabhängig vom Purinabbau |
| 6 | Früh beginnende familiäre nichtzirrhotische portale Hypertonie | 0,9997 | Kein plausibler Mechanismus, Wert wahrscheinlich durch vom Modell gelernte Ähnlichkeiten zwischen verwandten Erkrankungen, keine biologische Evidenz |
| 7 | Hepatoportale Sklerose | 0,9997 | Kein mechanistischer Bezug, gleiches Artefakt |
| 8 | Hepatopulmonales Syndrom | 0,9997 | Urat-Oxidase spielt hier keine bekannte Rolle |
| 9 | Renale tubuläre Azidose | 0,9985 | Nur lose Verbindung über die renale Uratverarbeitung; zusätzlich Risiken (Hämolyse bei G6PD-Mangel, Methämoglobinämie, Überempfindlichkeit) |
| 10 | Störung des Phenylalanin-Stoffwechsels | 0,9983 | Kein Bezug zur Urat-Oxidase-Aktivität |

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
| EMEA/H/C/000331 | Fasturtec | rasburicase | Hyperuricemia | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber laut EMA-Daten: Sanofi Winthrop Industrie.

<!-- review:begin de-lic-20261201s-rasburicase-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die einzige Zulassung (Inhaber: Sanofi Winthrop Industrie) ist gültig; das Arzneimittel ist in Deutschland im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-rasburicase-1 -->

---

<!-- review:begin de-lsmpc-20261225-rasburicase-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Fasturtec übernommen (EMA-Produktnummer EMEA/H/C/000331), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Zur Behandlung und zur Prophylaxe einer akuten Hyperurikämie, um ein akutes Nierenversagen bei Erwachsenen, Kindern und Jugendlichen (im Alter von 0 bis 17 Jahren) mit hämatologischen Malignomen mit hoher Tumorlast und dem Risiko einer raschen Tumorlyse oder -verringerung nach Beginn der Chemotherapie zu verhindern.

Quelle: [Fasturtec — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/fasturtec-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000331; Fachinformation aktualisiert am 12/08/2024; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-rasburicase-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: Insgesamt wurden 13 Wechselwirkungen identifiziert.
  - **Schwerwiegend (Major)**: Prilocain, Salpetrige Säure (Nitrit)
  - **Mäßig (Moderate)**: Lokalanästhetika wie Tetracain (ophthalmisch/topisch), Lidocain (topisch/ophthalmisch), Benzocain, Cocain (topisch/nasal), Proparacain, Oxybuprocain und Cinchocain sowie Idelalisib
- **Hinweise aus dem Wissensgraphen**: Aus dem Wissensgraphen wurden keine Kontraindikationen für Krankheiten abgeleitet.
- **Ergänzende Risiken laut Bewertung**: Bei Rasburicase sind Hämolyse bei G6PD-Mangel, Methämoglobinämie und Überempfindlichkeitsreaktionen zu beachten; die Immunogenität schränkt die chronische Anwendung ein.

Für Warnhinweise und Gegenanzeigen aus der Fachinformation siehe die Packungsbeilage bzw. Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf dem Modell (L5), ohne Studien oder Publikationen. Zudem spricht der Mechanismus gegen den Einsatz bei renaler Hypourikämie, da der Harnsäurespiegel dort bereits zu niedrig ist. Auch bei den übrigen neun Vorhersagen fehlen Evidenz und plausible Mechanismen. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-rasburicase-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Das Arzneimittel ist in Deutschland mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-rasburicase-2 -->

**Für ein Weiterverfolgen wären erforderlich:**
- Auswertung der Fachinformation (Warnhinweise und Gegenanzeigen) als Voraussetzung für eine Sicherheitsprüfung
- Detaillierte Daten zum Wirkmechanismus
- Prüfung der Zulassungs- und Verfügbarkeitssituation
- Mechanistische und klinische Belege für jede vorgeschlagene Indikation. Am ehesten kommt der partielle HPRT-Mangel in Frage, und dort nur für die akute Harnsäuresenkung.

<!-- review:begin de-lic-20261106-rasburicase-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Prüfung der Zulassungs- und Verfügbarkeitssituation (erloschene Zulassung)“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-rasburicase-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „(erloschene Zulassung)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Elitek (rasburicase) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0ae10bc4-6b65-402f-9db5-2d7753054922) |
| 2026-12-01 | „Die einzige Zulassung (Sanofi) gültig; im Handel“ → Inhaber Sanofi Winthrop Industrie | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Fasturtec als Zitat ergänzt | Belegten Abschnitt ergänzt | [Fasturtec — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/fasturtec-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

