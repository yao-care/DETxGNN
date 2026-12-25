---
layout: default
title: Ambrisentan
parent: Nur Modellvorhersage (L5)
nav_order: 28
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
description: "Ambrisentan: vorhergesagte neue Indikation Pulmonale arteriovenöse Malformation (Evidenzstufe L5). Ursprüngliche Indikation: Pulmonale Hypertonie (PAH)"
monitor_inn: "AMBRISENTAN"
predicted_indications: ["pulmonary arteriovenous malformation (disease)", "malformation syndrome with odontal and/or periodontal component", "hypotrichosis simplex of the scalp", "hypertrichosis (disease)", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Ambrisentan
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **5** 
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

## Ambrisentan: Pulmonale arteriovenöse Malformation
{: .text-alpha }

> Hinweis zur Auswahl: Die Prognoseliste enthält als Rang 1 die pulmonale arteriovenöse Malformation (nur Modellvorhersage, Evidenzlevel L4, Empfehlung Hold). Dieser Bericht bewertet stattdessen die Indikation mit der stärksten Datenlage, die PAH bei Bindegewebserkrankung (Rang 5), und stellt die übrigen Vorhersagen im Überblick dar.

## Zusammenfassung

Ambrisentan ist ein selektiver Endothelin-A-Rezeptorantagonist, der ursprünglich zur Behandlung der **pulmonalen Hypertonie** (pulmonale arterielle Hypertonie, PAH) zugelassen wurde.
Das TxGNN-Modell sagt eine Wirksamkeit bei **PAH bei Bindegewebserkrankung (CTD-PAH)** voraus, mit **2 klinischen Studien** und **19 Publikationen** als Evidenz.
Da es sich um einen Subtyp der PAH handelt, liegt weitgehend eine Anwendung innerhalb der Wirkstoffklasse und keine echte Neuausrichtung vor.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Pulmonale Hypertonie (PAH) |
| Vorhergesagte neue Indikation | PAH assoziiert mit Bindegewebserkrankung |
| TxGNN-Vorhersagewert | 0,9941 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Proceed with Guardrails |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Ambrisentan (inoffizielle Übersetzung): „Endothelin-1 (ET-1) ist ein potentes autokrines und parakrines Peptid. Zwei Rezeptorsubtypen, ET A und ET B, vermitteln die Wirkungen von ET-1 in der glatten Gefäßmuskulatur und im Endothel. […] Ambrisentan ist ein hochaffiner (K i =0,011 nM) ET A-Rezeptorantagonist mit hoher Selektivität für den ET A- gegenüber dem ET B-Rezeptor (>4000-fach).“ Englischer Originalwortlaut: "Endothelin-1 (ET-1) is a potent autocrine and paracrine peptide. Two receptor subtypes, ET A and ET B, mediate the effects of ET-1 in the vascular smooth muscle and endothelium. […] Ambrisentan is a high-affinity (K i =0.011 nM) ET A receptor antagonist with a high selectivity for the ET A versus ET B receptor (>4000-fold)." ([DailyMed: Letairis (ambrisentan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=725d4e73-6c83-477a-adc6-0ae4a133a844), Fassung vom 2026-06-22; abgerufen am 2026-11-19). Bekannt ist, dass Ambrisentan den Endothelin-A-Rezeptor blockiert. Endothelin-1 fördert Vasokonstriktion, Gefäßumbau, Fibrose und Entzündung.

Bei systemischer Sklerose und anderen Bindegewebserkrankungen ist Endothelin-1 an der Gefäßveränderung beteiligt. Die CTD-PAH teilt damit den Pathomechanismus der übrigen PAH-Formen, sodass eine ETA-Blockade mechanistisch gut nachvollziehbar ist. Die Literatur beschreibt Ambrisentan zudem als zugelassen für idiopathische, hereditäre und CTD-assoziierte PAH.

---

## Klinische Studienevidenz

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT02290613](https://clinicaltrials.gov/study/NCT02290613) | Phase 2 | Abgeschlossen | 38 | Randomisierte, doppelblinde, placebokontrollierte Proof-of-Concept-Studie zur Frühbehandlung der Borderline-PAH bei systemischer Sklerose |
| [NCT01042158](https://clinicaltrials.gov/study/NCT01042158) | Phase 4 | Abgeschlossen | 25 | Einarmige, offene 36-Wochen-Studie zu Ambrisentan plus Tadalafil bei PAH bei Sklerodermie (6-Minuten-Gehstrecke, NYHA-Klasse, Hämodynamik) |

---

## Literaturevidenz

| PMID | Jahr | Typ | Zeitschrift | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [38378970](https://pubmed.ncbi.nlm.nih.gov/38378970/) | 2024 | Systematischer Review/Metaanalyse | Intern Emerg Med | Metaanalyse von RCTs zur Behandlung der CTD-PAH, da Evidenz bisher meist aus Subgruppenanalysen stammt |
| [23906950](https://pubmed.ncbi.nlm.nih.gov/23906950/) | 2013 | Metaanalyse | BMJ Open | Metaanalyse klinischer Studien zur CTD-PAH; optimale Therapie noch nicht etabliert |
| [32161055](https://pubmed.ncbi.nlm.nih.gov/32161055/) | 2020 | Post-hoc-Analyse (AMBITION) | Ann Rheum Dis | Initiale Kombination Ambrisentan plus Tadalafil im Vergleich zur Monotherapie bei CTD-PAH |
| [27492539](https://pubmed.ncbi.nlm.nih.gov/27492539/) | 2016 | Subgruppenanalyse (ARIES-E) | Respir Med | 3-Jahres-Wirksamkeit und -Sicherheit von Ambrisentan bei CTD-PAH |
| [26360334](https://pubmed.ncbi.nlm.nih.gov/26360334/) | 2015 | Klinische Studie | Am J Respir Crit Care Med | Up-front-Kombination Ambrisentan plus Tadalafil bei Sklerodermie-assoziierter PAH |
| [28425346](https://pubmed.ncbi.nlm.nih.gov/28425346/) | 2017 | Review | Ther Adv Respir Dis | Überblick zu Ambrisentan: verbesserte Belastbarkeit und Hämodynamik bei akzeptablem Nebenwirkungsprofil |
| [27282418](https://pubmed.ncbi.nlm.nih.gov/27282418/) | 2017 | Beobachtungsregister | J Heart Lung Transplant | VOLT-Registerstudie zur Sicherheit von Ambrisentan, Schwerpunkt Transaminasenanstiege |
| [35412560](https://pubmed.ncbi.nlm.nih.gov/35412560/) | 2022 | Review | JAMA | Übersicht zu Diagnose und Behandlung der PAH |
| [37765060](https://pubmed.ncbi.nlm.nih.gov/37765060/) | 2023 | Review | Pharmaceuticals (Basel) | Neuere Fortschritte bei der Behandlung der CTD-PAH |
| [24787237](https://pubmed.ncbi.nlm.nih.gov/24787237/) | 2014 | Beobachtungsstudie (monozentrisch) | Ther Adv Respir Dis | Klinischer Einsatz und Verträglichkeit von Ambrisentan in einem Referenzzentrum |

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000839 | Volibris | ambrisentan | Hypertension, Pulmonary | Gültig |
| EMEA/H/C/004985 | Ambrisentan Viatris (previously Ambrisentan Mylan) | ambrisentan | Hypertension, Pulmonary | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-ambrisentan-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Ambrisentan Viatris (previously Ambrisentan Mylan) übernommen (EMA-Produktnummer EMEA/H/C/004985), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Ambrisentan Viatris ist zur Behandlung von erwachsenen Patienten mit pulmonal arterieller Hypertonie (PAH) der WHO-Funktionsklassen II und III indiziert, einschließlich der Anwendung in der Kombinationstherapie (siehe Abschnitt 5.1). Die Wirksamkeit wurde bei idiopathischer PAH (IPAH) und PAH assoziiert mit einer Bindegewebserkrankung nachgewiesen.

Quelle: [Ambrisentan Viatris (previously Ambrisentan Mylan) — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ambrisentan-viatris-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004985; Fachinformation aktualisiert am 03/09/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-ambrisentan-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen** (Wissensgraph-Kanten, kein Packungsbeilagentext): Herzinsuffizienz, Anämie, makrozytäre Anämie, pulmonale venookklusive Erkrankung.
- **Teratogenität**: Ambrisentan ist teratogen (Warnhinweis im Rahmen der Prognosebewertung); eine wirksame Kontrazeption ist zu beachten.
- **Arzneimittelwechselwirkungen**: 100 Wechselwirkungen gefunden. Auszug:
  - Moderat: Canagliflozin, Dapagliflozin, Empagliflozin, Ertugliflozin, Eliglustat, Naltrexon
  - Gering: Clarithromycin, Miconazol, Omeprazol
  - Weitere Einträge ohne Schweregradeinstufung (u. a. Simvastatin, Metformin, Prednison)

Weitere Informationen zu Warnhinweisen und Gegenanzeigen sind der Packungsbeilage zu entnehmen; diese lagen für den Bericht nicht vor.

---

## Überblick über die weiteren Vorhersagen

| Rang | Vorhergesagte Indikation | Score | Evidenzlevel | Empfehlung |
|---|---|---|---|---|
| 1 | Pulmonale arteriovenöse Malformation | 0,9941 | L5 | Hold (nur ein Fallbericht zu PAH bei HHT) |
| 7–10 | Malformationssyndrome, Hypotrichose, Hypertrichose, Dandy-Walker-Syndrom | 99,12–0,9919 | L5 | Hold (kein mechanistischer Zusammenhang) |

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
- Für CTD-PAH liegen zwei abgeschlossene, aber kleine Studien (Phase 2 mit n=38, Phase 4 mit n=25) sowie Metaanalysen und Post-hoc-Analysen größerer Studien vor. Eine Phase-3-RCT speziell für diese Untergruppe ist in den Daten nicht enthalten.

<!-- review:begin de-lic-20261106-ambrisentan-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Eine Phase-3-RCT speziell für diese Untergruppe ist in den Daten nicht enthalten. Die Zulassungen in Deutschland sind aufgehoben.“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-ambrisentan-1 -->

**Für das weitere Vorgehen sind erforderlich:**
- Prüfung der Packungsbeilage und Fachinformation (Warnhinweise, Gegenanzeigen), da diese Daten fehlen
- Mechanistische Detaildaten zum Wirkmechanismus (Abfrage z. B. über DrugBank)
- Klärung des Zulassungsstatus in Deutschland
- Überwachungs- und Schwangerschaftsverhütungskonzept (Teratogenität, Leberwerte, Anämie, Flüssigkeitsretention)
- Bestätigung der Wirksamkeit bei CTD-PAH durch größere kontrollierte Studien

<!-- review:begin de-lic-20261201s-ambrisentan-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Klärung des Zulassungsstatus in Deutschland (Präparat im Handel, 2 von 2 Zulassungen gültig)“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-ambrisentan-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die Zulassungen in Deutschland sind aufgehoben“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Letairis (ambrisentan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=725d4e73-6c83-477a-adc6-0ae4a133a844) |
| 2026-12-01 | „Klärung … (im Handel, 2 von 2 gültig)“ → ohne Klammer | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Ambrisentan Viatris (previously Ambrisentan Mylan) als Zitat ergänzt | Belegten Abschnitt ergänzt | [Ambrisentan Viatris (previously Ambrisentan Mylan) — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ambrisentan-viatris-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

