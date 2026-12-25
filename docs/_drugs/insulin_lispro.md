---
layout: default
title: Insulin Lispro
parent: Nur Modellvorhersage (L5)
nav_order: 245
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Insulin Lispro: vorhergesagte neue Indikation Autoimmune Oophoritis (Evidenzstufe L5). Ursprüngliche Indikation: Diabetes mellitus"
monitor_inn: "INSULIN LISPRO"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "focal stiff limb syndrome", "classic stiff person syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin lispro: Autoimmune Oophoritis
{: .text-alpha }

## Zusammenfassung in einem Satz

Insulin lispro ist ein schnell wirksames Insulinanalogon, das ursprünglich zur Behandlung von Diabetes mellitus eingesetzt wird.
Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **autoimmuner Oophoritis** voraus,
hierfür liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor – die Vorhersage beruht ausschließlich auf der Modellrechnung.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Diabetes mellitus |
| Vorhergesagte neue Indikation | Autoimmune Oophoritis |
| TxGNN-Vorhersagewert | 0,9978 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 5 von 5) |
| Anzahl der Zulassungen | 5 (gültig: 5) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Insulin Lispro (inoffizielle Übersetzung): „Die Regulierung des Glukosestoffwechsels ist die primäre Wirkung von Insulinen und Insulinanaloga, einschließlich Insulin-lispro-Produkten. Insuline senken den Blutzucker, indem sie die periphere Glukoseaufnahme durch Skelettmuskulatur und Fettgewebe stimulieren und die hepatische Glukoseproduktion hemmen.“ Englischer Originalwortlaut: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), Fassung vom 2026-09-03; abgerufen am 2026-11-19). Bekannt ist: Insulin lispro ist ein schnell wirksames Insulinanalogon, das am Insulinrezeptor wirkt und den Glukosestoffwechsel reguliert. Seine Wirksamkeit bei Diabetes mellitus ist gut belegt.

Ein direkter mechanistischer Zusammenhang mit autoimmuner Oophoritis ist nicht erkennbar. Denkbar ist allenfalls eine indirekte Verbindung über die Überlappung autoimmuner polyendokriner Erkrankungen (z. B. gemeinsam mit Typ-1-Diabetes). Diese Verbindung ist spekulativ und stützt Insulin nicht als Therapie der ovariellen Autoimmunität. Der hohe TxGNN-Wert ist eine rein rechnerische Vorhersage.

**Weitere vom Modell vorhergesagte Indikationen (alle ohne belastbare Evidenz):**

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Evidenzniveau | Einordnung |
|---|---|---|---|---|
| 2 | Thiaminabhängiges Dysfunktionssyndrom | 0,9937 | L5 | Insulin kann nur die diabetische Komponente symptomatisch behandeln, nicht die Grunderkrankung |
| 3 | Fokales Stiff-Limb-Syndrom | 0,9936 | L5 | Gemeinsame Anti-GAD65-Autoimmunität, Insulin wirkt nicht auf die Steifigkeit |
| 4 | Klassisches Stiff-Person-Syndrom | 0,9936 | L5 | Behandlung der Begleiterkrankung Diabetes, nicht krankheitsmodifizierend |
| 5 | Opsismodysplasie | 0,9934 | L5 | INPPL1 (SHIP2) reguliert den Insulin-/PI3K-Signalweg, Nutzen von Insulin unklar |
| 6 | Arzneimittelinduzierte lokalisierte Lipodystrophie | 0,9909 | L5 | Insulin ist selbst eine bekannte Ursache, daher keine Therapieoption |
| 7 | Pankreasagenesie | 0,9909 | L5 | Insulinersatz rational, entspricht aber der ursprünglichen Indikation (Diabetes) |
| 8 | Zentrifugale Lipodystrophie | 0,9904 | L5 | Keine etablierte mechanistische Begründung |
| 9 | Druckinduzierte lokalisierte Lipoatrophie | 0,9903 | L5 | Insulininjektionen können selbst Lipoatrophie verursachen, Sicherheitsbedenken |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für die Top-Vorhersage (autoimmune Oophoritis) ist derzeit keine zugehörige Literatur verfügbar.

Für die weiter unten gelistete Vorhersage Pankreasagenesie liegt eine einzelne, nur indirekt relevante Referenz vor:

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | Journal of the American Pharmaceutical Association | Übersicht zur zunehmenden Insulintherapie bei Typ-2-Diabetes und zum praktischen Therapiebeginn; betrifft nicht direkt die Pankreasagenesie |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000088 | Humalog | insulin lispro | Diabetes Mellitus | Gültig |
| EMEA/H/C/000393 | Liprolog | insulin lispro | Diabetes Mellitus | Gültig |
| EMEA/H/C/004303 | Insulin lispro Sanofi | insulin lispro | Diabetes Mellitus | Gültig |
| EMEA/H/C/005037 | Lyumjev (previously Liumjev) | insulin lispro | Diabetes Mellitus | Gültig |
| EMEA/H/C/006158 | Bysumlog | insulin lispro | Diabetes Mellitus | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-insulin_lispro-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Von den fünf Zulassungen sind derzeit fünf gültig; das Arzneimittel ist in Deutschland im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-insulin_lispro-1 -->

---

<!-- review:begin de-lsmpc-20261225-insulin_lispro-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Bysumlog übernommen (EMA-Produktnummer EMEA/H/C/006158), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Zur Behandlung von Erwachsenen und Kindern mit Diabetes mellitus, die Insulin für die Aufrechterhaltung eines normalen Glukosehaushaltes benötigen. Bysumlog ist ebenfalls angezeigt bei der Ersteinstellung des Diabetes mellitus.

Quelle: [Bysumlog — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/bysumlog-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/006158; Fachinformation aktualisiert am 02/10/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-insulin_lispro-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** Die Abfrage ergab 100 Wechselwirkungen. Unter den ersten 20 Treffern sind überwiegend Wechselwirkungen mittleren Schweregrads (moderat), z. B. mit:
  - Sympathomimetika/Beta-Agonisten: Phenylephrin, Pseudoephedrin, Epinephrin, Formoterol, Salbutamol
  - Betablocker: Acebutolol
  - Weitere Antidiabetika: Metformin, Alogliptin, Albiglutide
  - Hormone: Estradiol, Ethinylestradiol, Levonorgestrel, Hydrocortisol (Hydrocortison)
  - Sonstige: Acetazolamid, Doxycyclin, Hydrochlorothiazid, Alpelisib, Ethanol
  - Geringfügige Wechselwirkungen (minor): topische Kortikosteroide (Hydrocortison topisch, Alclometason topisch)
- **Weitere Hinweise:** Lokalisierte Lipodystrophie an der Injektionsstelle ist eine bekannte Nebenwirkung von Insulin einschließlich Insulinanaloga. Das ist relevant für die vorhergesagten Indikationen Lipodystrophie und Lipoatrophie.

Für Warnhinweise und Gegenanzeigen siehe die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die vorhergesagte Indikation autoimmune Oophoritis gibt es weder klinische Studien noch Literatur, und ein mechanistischer Zusammenhang ist nicht belegt (Evidenzniveau L5). Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Auch die übrigen Vorhersagen sind entweder mechanistisch nicht plausibel, symptomatisch (Begleiterkrankung Diabetes) oder betreffen Zustände, die Insulin selbst verursachen kann.

<!-- review:begin de-lic-20261106-insulin_lispro-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem sind derzeit 4 von 5 Zulassungen gültig, das Arzneimittel ist im Handel.“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Aktualisiert am 2026-12-01: feste Angaben zu Zahl oder Status der Zulassungen entfernt; den aktuellen Stand zeigen die Kurzübersicht und die Tabelle. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-insulin_lispro-1 -->

**Für ein Weiterverfolgen ist Folgendes erforderlich:**
- Fachinformation (Warnhinweise und Gegenanzeigen) zur Sicherheitsbewertung
- Daten zum Wirkmechanismus (MOA)
- Gezielte Literaturrecherche und Studienrecherche zu autoimmuner Oophoritis und Insulin bzw. Autoimmun-Polyendokrinopathie
- Klärung des aktuellen Zulassungs- und Marktstatus in Deutschland
- Prüfung der Anwendungswege und der Plausibilität einer Wirkung auf die ovarielle Autoimmunität

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-01 | Entfernt: „Zudem sind derzeit 4 von 5 Zulassungen gültig, d“ | Korrigiert (überarbeitet am 2026-12-01; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Bysumlog als Zitat ergänzt | Belegten Abschnitt ergänzt | [Bysumlog — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/bysumlog-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

