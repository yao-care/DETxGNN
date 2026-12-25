---
layout: default
title: Rasagiline
parent: Nur Modellvorhersage (L5)
nav_order: 383
drugbank_id: DB01367
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
description: "Rasagiline: vorhergesagte neue Indikation PLA2G6-assoziierte Neurodegeneration (Evidenzstufe L5). Ursprüngliche Indikation: Parkinson-Krankheit"
monitor_inn: "RASAGILINE"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis"]
---

# Rasagiline
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **6** 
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

## Rasagilin: PLA2G6-assoziierte Neurodegeneration
{: .text-alpha }

## Zusammenfassung

Rasagilin ist ein irreversibler MAO-B-Hemmer und wurde ursprünglich zur Behandlung der **Parkinson-Krankheit** zugelassen. Das TxGNN-Modell sagt voraus, dass der Wirkstoff bei der **PLA2G6-assoziierten Neurodegeneration** wirksam sein könnte (Score 0,9971). Für diese Vorhersage liegen jedoch **keine klinischen Studien und keine Publikationen** vor; sie beruht ausschließlich auf einer Modellberechnung.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Parkinson-Krankheit |
| Vorhergesagte neue Indikation | PLA2G6-assoziierte Neurodegeneration |
| TxGNN-Vorhersagewert | 0,9971 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 3 von 3) |
| Anzahl der Zulassungen | 3 (gültig: 3) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Rasagiline (inoffizielle Übersetzung): „AZILECT ist ein selektiver, irreversibler MAO-B-Hemmer, der zur Behandlung des idiopathischen Parkinson-Syndroms angezeigt ist. Die Ergebnisse einer klinischen Studie, die die Wirkungen von AZILECT auf den Blutdruck bei Gabe zusammen mit steigenden Dosen Tyramin untersuchen sollte, zeigen, dass die funktionelle Selektivität unvollständig sein kann, wenn gesunde Probanden unter der empfohlenen Dosierung von AZILECT große Mengen Tyramin aufnehmen. […] In Ex-vivo-Tierstudien an Hirn-, Leber- und Darmgewebe erwies sich Rasagilin als potenter, irreversibler, selektiver Hemmer der Monoaminoxidase Typ B (MAO-B).“ Englischer Originalwortlaut: "AZILECT is a selective, irreversible MAO-B inhibitor indicated for the treatment of idiopathic Parkinson’s disease. The results of a clinical trial designed to examine the effects of AZILECT on blood pressure when it is administered with increasing doses of tyramine indicates the functional selectivity can be incomplete when healthy subjects ingest large amounts of tyramine while receiving recommended doses of AZILECT. […] In ex vivo animal studies in brain, liver, and intestinal tissues, rasagiline was shown to be a potent, irreversible monoamine oxidase type B (MAO-B) selective inhibitor." ([DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60), Fassung vom 2020-06-30; abgerufen am 2026-11-19). Bekannt ist, dass Rasagilin ein irreversibler MAO-B-Hemmer ist, dessen Wirksamkeit bei der Parkinson-Krankheit belegt ist. Mechanistisch könnte er daher auch bei verwandten neurodegenerativen Erkrankungen relevant sein.

Die PLA2G6-assoziierte Neurodegeneration (einschließlich infantiler neuroaxonaler Dystrophie und PLA2G6-bedingtem Dystonie-Parkinsonismus) geht mit Alpha-Synuklein-Pathologie und dem Verlust dopaminerger Neuronen einher. Dies liegt konzeptionell nahe am Anwendungsgebiet Parkinson. Der hohe TxGNN-Score stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Krankheiten gelernt hat, nicht biologische Evidenz.

Einschränkend gilt: Frühe Verlaufsformen betreffen eine weit über das dopaminerge System hinausgehende Neurodegeneration. Eine rein symptomatische MAO-B-Hemmung dürfte den Krankheitsverlauf daher kaum verändern. Die Verbindung ist eine rein rechnerische Vorhersage.

**Weitere vorhergesagte Indikationen (alle L5, Hold):**

| Rang | Indikation | Score | Einschätzung |
|---|---|---|---|
| 2 | Rasmussen-Enzephalitis | 0,9956 | Immunvermittelte Erkrankung, kein plausibler Mechanismus über MAO-B-Hemmung |
| 3 | Myelitis | 0,9932 | Zu heterogen; nur spekulative neuroprotektive Hypothese aus präklinischen Modellen |
| 4 | Juveniler Parkinsonismus (Typ Hunt) | 0,9925 | Biologisch plausibel, aber wahrscheinlich nur eine Umbenennung der Ursprungsindikation; genetisch heterogen, keine pädiatrischen Daten |
| 5 | Transaldolase-Mangel | 0,9919 | Kaum mechanistische Überschneidung; vermutlich vom Modell gelernte Ähnlichkeit zwischen verwandten Krankheiten, keine biologische Evidenz |
| 6 | Polymikrogyrie, perisylvisch, mit Kleinhirnhypoplasie und Arthrogryposis | 0,9901 | Kein erkennbarer Mechanismus |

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
| EMEA/H/C/000574 | Azilect | rasagiline | Parkinson Disease | Gültig |
| EMEA/H/C/003957 | Rasagiline ratiopharm | rasagiline | Parkinson Disease | Gültig |
| EMEA/H/C/004064 | Rasagiline Viatris (previously Rasagiline Mylan) | rasagiline tartrate | Parkinson Disease | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-rasagiline-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Alle drei Zulassungen sind gültig; das Arzneimittel ist in Deutschland im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-rasagiline-1 -->

---

<!-- review:begin de-lsmpc-20261225-rasagiline-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Azilect übernommen (EMA-Produktnummer EMEA/H/C/000574), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> AZILECT wird angewendet bei Erwachsenen zur Behandlung der idiopathischen Parkinson-Krankheit als Monotherapie (ohne Levodopa) oder als Zusatztherapie (mit Levodopa) bei Patienten mit End-of-dose- Fluktuationen.

Quelle: [Azilect — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/azilect-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000574; Fachinformation aktualisiert am 08/04/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-rasagiline-1 -->

## Sicherheitsaspekte

- **Kontraindikationen laut Wissensgraph (PrimeKG, kein Beipackzettel-Text):** Hypertonie, Multisystematrophie, posturales orthostatisches Tachykardiesyndrom, orthostatische Hypotonie, medikamenteninduzierte Dyskinesie, Epilepsie, bipolare Störung, schwere affektive Störung, Lebererkrankung, Gallenblasenerkrankung, Melanom, Phäochromozytom, Dünndarm- und Zwölffingerdarmkrebs, Herzkrebs, Nebennierenkrebs, sympathisches Paragangliom.
- **Arzneimittelwechselwirkungen** (100 Einträge, Auswahl):
  - **Schwerwiegend (Major):** Bupropion, Morphin
  - **Moderat:** Epinephrin, Chlorpropamid, Cimetidin, Diethylpropion, Difenoxin, Diphenoxylat, Dronabinol, Obeticholsäure, Phentermin, Glimepirid sowie verschiedene Insuline (Aspart, Degludec, Detemir, Glargin, Glulisin, Humaninsulin)

Hinweise und Gegenanzeigen aus der Fachinformation liegen nicht vor; bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf einem Modell (Evidenzgrad L5) ohne klinische Studien oder Literatur. Zudem fehlen die Sicherheitsdaten aus der Fachinformation.

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Fachinformation (Warnhinweise, Gegenanzeigen) beschaffen und auswerten, da dies die Sicherheitsprüfung derzeit blockiert
- Detaillierte Daten zum Wirkmechanismus ergänzen (z. B. über DrugBank)
- Präklinische und klinische Evidenz zu PLA2G6-assoziierter Neurodegeneration recherchieren
- Klären, ob die Marktverfügbarkeit in Deutschland gegeben ist
- Für den juvenilen Parkinsonismus: Abgrenzung zur bestehenden Indikation sowie pädiatrische Sicherheits- und Dosierungsdaten prüfen

<!-- review:begin de-lic-20261201s-rasagiline-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Klären, ob die Marktverfügbarkeit in Deutschland gegeben ist (alle drei Zulassungen gültig)“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-rasagiline-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Klären, ob Marktverfügbarkeit … (alle drei gültig)“ → ohne Klammer | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Azilect als Zitat ergänzt | Belegten Abschnitt ergänzt | [Azilect — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/azilect-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

