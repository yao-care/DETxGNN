---
layout: default
title: Raloxifene
parent: Nur Modellvorhersage (L5)
nav_order: 377
drugbank_id: DB00481
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
description: "Raloxifene: vorhergesagte neue Indikation Duodenal ulcer (disease) (Evidenzstufe L5). Ursprüngliche Indikation: Osteoporosis, Postmenopausal"
---

# Raloxifene
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **4** 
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

## Raloxifene: Duodenal ulcer (disease)
{: .text-alpha }

## Zusammenfassung

Raloxifen ist ein selektiver Estrogenrezeptor-Modulator (SERM) und war ursprünglich zur Behandlung der postmenopausalen Osteoporose zugelassen.
Das TxGNN-Modell sagt voraus, dass es bei **Zwölffingerdarmgeschwür (Ulcus duodeni)** wirksam sein könnte.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Osteoporosis, Postmenopausal |
| Vorhergesagte neue Indikation | Duodenal ulcer (disease) |
| TxGNN-Vorhersagewert | 0.9972 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Raloxifene (inoffizielle Übersetzung): „Raloxifen ist ein Estrogen-Agonist/-Antagonist, der üblicherweise als selektiver Estrogenrezeptormodulator (SERM) bezeichnet wird. Die biologischen Wirkungen von Raloxifen werden größtenteils über die Bindung an Estrogenrezeptoren vermittelt. Diese Bindung führt in einigen Geweben zur Aktivierung estrogener Signalwege (Agonismus) und in anderen zur Blockade estrogener Signalwege (Antagonismus).“ Englischer Originalwortlaut: "Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)." ([DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9), Fassung vom 2026-02-11; abgerufen am 2026-11-19). Bekannt ist, dass Raloxifen als SERM an die Estrogenrezeptoren α (ESR1) und β (ESR2) sowie an den G-Protein-gekoppelten Estrogenrezeptor GPER bindet. Seine Wirksamkeit bei postmenopausaler Osteoporose ist belegt.

Ein mechanistischer Zusammenhang zwischen dieser Rezeptoraktivität und dem Schutz der Magen- bzw. Duodenalschleimhaut ist in den vorliegenden Daten **nicht belegt**. Eine solche Verbindung wäre derzeit spekulativ. Der hohe TxGNN-Wert (0,9972) stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat. Er ist kein biologischer Nachweis einer therapeutischen Wirkung.

Weitere vom Modell vorhergesagte Indikationen sind ebenfalls ohne Studien- oder Literaturbelege:

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Hypoalphalipoproteinämie | 0,9965 | Raloxifen senkt LDL- und Gesamtcholesterin moderat, erhöht aber nachweislich nicht das HDL-C; Zusammenhang schwach |
| 3 | Duodenalobstruktion | 0,9964 | Überwiegend mechanische Erkrankung; pharmakologischer SERM-Effekt unwahrscheinlich |
| 4 | Duodenogastrischer Reflux | 0,9959 | Kein erkennbarer Mechanismus; präklinische Validierung nötig |

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000184 | Evista | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Gültig |
| EMEA/H/C/001075 | Raloxifene Teva | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Gültig |
| EMEA/H/C/000185 | Optruma | raloxifene hydrochloride | Osteoporosis, Postmenopausal | Zurückgezogen |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-raloxifene-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Evista übernommen (EMA-Produktnummer EMEA/H/C/000184), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Evista ist angezeigt zur Behandlung und Prävention der Osteoporose bei postmenopausalen Frauen. Es wurde eine signifikante Verminderung in der Inzidenz von vertebralen Frakturen, aber nicht von Hüftfrakturen, nachgewiesen.

Quelle: [Evista — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/evista-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000184; Fachinformation aktualisiert am 01/04/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-raloxifene-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph** (Wirkstoff-Erkrankungs-Beziehungen aus PrimeKG, kein Packungsbeilagentext): Bluthochdruck, Lebererkrankung, Gallenblasenerkrankung, Vorhofflimmern, Hypertriglyceridämie, Thrombophlebitis, koronare Herzkrankheit, Schlaganfall, zerebrovaskuläre Erkrankungen, zerebraler Infarkt, Lungenembolie, Netzhautarterienverschluss, Thrombophilie, eingeschränkte Nierenfunktion, transitorische ischämische Attacke, vertebrobasiläre Insuffizienz, Antiphospholipid-Syndrom. Auffällig ist der Schwerpunkt auf thromboembolischen und kardiovaskulären Erkrankungen.
- **Wechselwirkungen / pharmakologische Ziele** (4 Einträge, ohne Schweregrad): GPER (GPER1), Estrogenrezeptor-α (ESR1), Estrogenrezeptor-β (ESR2) und Aldehydoxidase 1 (AOX1). Dabei handelt es sich um Zielstrukturen, nicht um klassische Arzneimittelwechselwirkungen.

Für Warnhinweise und Gegenanzeigen aus der Fachinformation bitte die Packungsbeilage bzw. Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich ausschließlich auf einen Modellwert (Evidenzstufe L5) ohne klinische Studien, Literatur oder plausiblen Mechanismus.

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) über BfArM bzw. EMA, da die Sicherheitsprüfung sonst nicht fortgeführt werden kann
- Vollständige Wirkmechanismus-Daten (MOA) aus DrugBank
- Präklinische Studien zur Plausibilität eines Effekts auf die Duodenalschleimhaut
- Systematische Literaturrecherche zu Raloxifen und Ulcus duodeni
- Klärung des regulatorischen Status

<!-- review:begin de-lic-20261106-raloxifene-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des regulatorischen Status, da alle Zulassungen in Deutschland aufgehoben sind“ Entfernt: Die angegebene Zahl oder der Status der Zulassungen stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-raloxifene-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „da alle Zulassungen in Deutschland aufgehoben sind“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Evista als Zitat ergänzt | Belegten Abschnitt ergänzt | [Evista — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/evista-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

