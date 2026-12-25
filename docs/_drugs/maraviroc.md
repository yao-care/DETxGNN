---
layout: default
title: Maraviroc
parent: Nur Modellvorhersage (L5)
nav_order: 285
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Maraviroc: vorhergesagte neue Indikation Multiple endokrine Neoplasie (Evidenzstufe L5). Ursprüngliche Indikation: HIV-Infektionen"
monitor_inn: "MARAVIROC"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
---

# Maraviroc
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

## Maraviroc: Multiple endokrine Neoplasie
{: .text-alpha }

## Zusammenfassung

Maraviroc ist ein CCR5-Antagonist, der ursprünglich zur Behandlung von HIV-Infektionen zugelassen wurde. Das TxGNN-Modell sagt voraus, dass es bei **multipler endokriner Neoplasie** wirksam sein könnte. Für diese Vorhersage liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor; sie beruht ausschließlich auf einer Modellberechnung.

## Kurzübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | HIV-Infektionen |
| Vorhergesagte neue Indikation | Multiple endokrine Neoplasie |
| TxGNN-Vorhersagewert | 0,9982 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

## Warum ist diese Vorhersage plausibel?

Laut den Abschnitten „Mechanism of Action“ und „Microbiology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Maraviroc (inoffizielle Übersetzung): „Maraviroc ist ein antivirales Arzneimittel gegen HIV-1. […] Maraviroc gehört zu einer therapeutischen Klasse, die als CCR5-Korezeptor-Antagonisten bezeichnet wird. Maraviroc bindet selektiv an den auf der Zellmembran vorhandenen humanen Chemokinrezeptor CCR5 und verhindert so die Wechselwirkung zwischen HIV-1-gp120 und CCR5, die für den Eintritt von CCR5-tropem HIV-1 in die Zellen erforderlich ist.“ Englischer Originalwortlaut: "Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells." ([DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5), Fassung vom 2023-11-10; abgerufen am 2026-11-19). Bekannt ist, dass Maraviroc den Chemokinrezeptor CCR5 blockiert, was seine Wirkung bei HIV erklärt. Für eine Rolle von CCR5 in der Pathogenese der multiplen endokrinen Neoplasie gibt es in den vorliegenden Daten keinen Beleg.

Zwischen der ursprünglichen Indikation (Virusinfektion) und der vorhergesagten Indikation (hereditäre endokrine Tumorerkrankung) besteht keine erkennbare mechanistische Verbindung. Der sehr hohe Modellwert (0,9982) ist daher mit Vorsicht zu interpretieren: Er ist ein rein rechnerisches Ergebnis ohne experimentelle oder klinische Bestätigung.

**Weitere vorhergesagte Indikationen (zur Einordnung):**

| Rang | Erkrankung | TxGNN-Wert | Evidenz | Anmerkung |
|---|---|---|---|---|
| 2 | Akne | 0,9976 | L5 | Spekulativ (CCR5-vermittelte Entzündung), keine Belege |
| 3 | Primäres kutanes T-Zell-Lymphom | 0,9972 | L5 | Plausible Rolle von Chemokinrezeptoren beim T-Zell-Homing; nur ein allgemeiner Übersichtsartikel |
| 4 | Pädiatrischer systemischer Lupus erythematodes | 0,9971 | L5 | Nur Modellvorhersage |
| 5 | Primäres kutanes T-Zell-Non-Hodgkin-Lymphom | 0,9950 | L5 | Gleiche Evidenz wie Rang 3 |
| 6 | Primäres kutanes B-Zell-Lymphom | 0,9938 | L5 | Nur Modellvorhersage |
| 7 | Candidiasis | 0,9928 | L5 | Kein antimykotischer Mechanismus erkennbar |
| 8 | Komplement-C4A-Mangel | 0,9924 | L5 | Kein plausibler Mechanismus |
| 9 | Zytomegalievirus-Infektion | 0,9923 | L5 | Nur indirekte Evidenz aus einer HIV-Kohortenstudie |
| 10 | HER2-positives Mammakarzinom | 0,9922 | L4 | Präklinischer Hinweis: CCL5/CCR5 und Trastuzumab-Resistenz |

Am plausibelsten erscheint mechanistisch das HER2-positive Mammakarzinom: Eine präklinische Studie zeigt, dass autokrines CCL5 über den ERK-Signalweg zur Trastuzumab-Resistenz beiträgt. Da CCL5 über CCR5 signalisiert, wäre eine CCR5-Blockade durch Maraviroc denkbar. Klinische Wirksamkeit ist damit nicht belegt.

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

## Literaturevidenz

Für die Hauptvorhersage (multiple endokrine Neoplasie) liegt keine Literatur vor. Für die weiteren Vorhersagen gibt es nur wenige, überwiegend indirekte Publikationen:

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [32404410](https://pubmed.ncbi.nlm.nih.gov/32404410/) | 2020 | Präklinische/mechanistische Studie | Molecular Cancer Therapeutics | Autokrines CCL5 vermittelt Trastuzumab-Resistenz über ERK-Aktivierung beim HER2-positiven Mammakarzinom (relevant für Rang 10) |
| [37006247](https://pubmed.ncbi.nlm.nih.gov/37006247/) | 2023 | Review | Frontiers in Immunology | Übersicht zur Zielstruktur ACKR1 bei Krebs und anderen Erkrankungen; kein maravirocspezifischer Beleg (Rang 3 und 5) |
| [25397464](https://pubmed.ncbi.nlm.nih.gov/25397464/) | 2014 | Kohortenstudie | Journal of the International AIDS Society | Angeborene Immunität und lösliche Marker bei HIV-Patienten unter ART; nur indirekte Evidenz (Rang 9) |
| [21671545](https://pubmed.ncbi.nlm.nih.gov/21671545/) | 2011 | Review | American Family Physician | Häufige Nebenwirkungen der antiretroviralen Therapie; keine Evidenz für Maraviroc bei Candidiasis (Rang 7) |

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000811 | Celsentri | maraviroc | HIV Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber laut EMA-Daten: ViiV Healthcare B.V..

<!-- review:begin de-lic-20261201s-maraviroc-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die einzige Zulassung (ViiV Healthcare B.V.) ist gültig; das Arzneimittel ist derzeit im Verkehr.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-maraviroc-1 -->

<!-- review:begin de-lsmpc-20261225-maraviroc-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Celsentri übernommen (EMA-Produktnummer EMEA/H/C/000811), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> CELSENTRI Filmtabletten sind angezeigt in Kombination mit anderen antiretroviralen Arzneimitteln zur Therapie vorbehandelter Erwachsener, Jugendlicher und Kinder mit einem Körpergewicht von mindestens 30 kg, bei denen ausschließlich CCR5-trope HI-Viren Typ-1 (HIV-1) nachgewiesen wurden (siehe Abschnitte 4.2 und 5.1).

Quelle: [Celsentri — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/celsentri-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000811; Fachinformation aktualisiert am 12/01/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-maraviroc-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen (nicht aus dem Beipackzettel):** Im TxGNN-Wissensgraphen (PrimeKG) sind unter anderem folgende Erkrankungen als Kontraindikationen hinterlegt: Multisystematrophie, posturales orthostatisches Tachykardiesyndrom, orthostatische Hypotonie, Nierenerkrankung (einschließlich chronischer Niereninsuffizienz und terminalem Nierenversagen), Lebererkrankung (einschließlich arzneimittelinduzierter Leberschädigung), Gallenblasenerkrankung, chronische Hepatitis-B- und Hepatitis-C-Infektion, koronare Herzkrankheit, Myokardinfarkt, Myokardischämie, Koronarthrombose, Hämoglobinopathie sowie Pyoureter und Infektionskrankheiten.
- **Arzneimittelwechselwirkungen:** Insgesamt wurden 93 Wechselwirkungen identifiziert. Als **schwerwiegend (Major)** gilt die Kombination mit **Clarithromycin**. Beispiele für Wechselwirkungen mit **mittlerem (Moderate)** Schweregrad: Aprepitant, Dexamethason, Cimetidin, Eliglustat, Naltrexon, Mannitol, Clotrimazol, Miconazol, Papaverin, Rolapitant, Troglitazon, Cobicistat, Deferasirox, Diazoxid, Phentolamin, Promethazin, Amylnitrit, Epoprostenol und Fostamatinib.

Angaben aus der Fachinformation zu Warnhinweisen und Gegenanzeigen liegen nicht vor. Bitte die Fachinformation ergänzend heranziehen.

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage für die multiple endokrine Neoplasie beruht ausschließlich auf einem Modellwert (Evidenzniveau L5), ohne Studien, Literatur oder erkennbaren Mechanismus. Zudem fehlen die Sicherheitsdaten der Fachinformation. Das HER2-positive Mammakarzinom könnte als Forschungsfrage weiterverfolgt werden (präklinische Hinweise, L4).

<!-- review:begin de-lic-20261201s-maraviroc-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zwar ist das Arzneimittel in Deutschland mit einer gültigen Zulassung (1 von 1) im Verkehr, die Sicherheitsdaten der Fachinformation fehlen jedoch.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-maraviroc-2 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Fachinformation (Warnhinweise, Gegenanzeigen) beschaffen und auswerten, da die Sicherheitsprüfung sonst nicht fortgesetzt werden kann
- Daten zum Wirkmechanismus ergänzen (z. B. aus DrugBank)
- Prüfung einer mechanistischen Verbindung zwischen CCR5 und multipler endokriner Neoplasie in der Literatur
- Für das HER2-positive Mammakarzinom: weitere präklinische Studien zur CCR5-Blockade bei Trastuzumab-Resistenz
- Klärung der regulatorischen Situation

<!-- review:begin de-lic-20261106-maraviroc-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung der regulatorischen Situation, da die deutsche Zulassung erloschen ist“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-maraviroc-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „da die deutsche Zulassung erloschen ist“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-01 | „Die einzige Zulassung (ViiV) gültig; im Verkehr“ → Inhaber ViiV Healthcare B.V. | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „zwar mit gültiger Zulassung im Verkehr, Sicherheitsdaten fehlen“ → nur Sicherheitsdaten | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Celsentri als Zitat ergänzt | Belegten Abschnitt ergänzt | [Celsentri — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/celsentri-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

