---
layout: default
title: Varenicline
parent: Nur Modellvorhersage (L5)
nav_order: 492
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Varenicline: vorhergesagte neue Indikation Migräne (migraine disorder) (Evidenzstufe L5). Ursprüngliche Indikation: Tabakentwöhnung"
monitor_inn: "VARENICLINE"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "diffuse alopecia areata", "alopecia", "open-angle glaucoma", "primary hereditary glaucoma", "headache disorder", "pulmonary hypertension"]
---

# Varenicline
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

## Vareniclin: Von Tabakentwöhnung zu Migräne
{: .text-alpha }

## Zusammenfassung in einem Satz

Vareniclin ist ein Wirkstoff zur Raucherentwöhnung (Tabakentwöhnung). Das TxGNN-Modell sagt voraus, dass er bei **Migräne** wirksam sein könnte. Diese Vorhersage beruht jedoch ausschließlich auf einem Graphenmodell: Es liegen **0 klinische Studien** und **keine Publikation mit Wirksamkeitsdaten bei Migräne** vor. Die einzige verknüpfte Publikation ist ein Fallbericht zu einem Herzstillstand.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Tabakentwöhnung |
| Vorhergesagte neue Indikation | Migräne (migraine disorder) |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel (oder nicht)?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Varenicline (inoffizielle Übersetzung): „Vareniclin bindet mit hoher Affinität und Selektivität an neuronale nikotinerge α4β2-Acetylcholinrezeptoren. Es wird angenommen, dass die Wirksamkeit von CHANTIX bei der Raucherentwöhnung auf die Aktivität von Vareniclin am α4β2-Subtyp des Nikotinrezeptors zurückzuführen ist, wo seine Bindung eine agonistische Aktivität bewirkt und gleichzeitig die Bindung von Nikotin an diese Rezeptoren verhindert.“ Englischer Originalwortlaut: "Varenicline binds with high affinity and selectivity at α4β2 neuronal nicotinic acetylcholine receptors. The efficacy of CHANTIX in smoking cessation is believed to be the result of varenicline's activity at α4β2 sub-type of the nicotinic receptor where its binding produces agonist activity, while simultaneously preventing nicotine binding to these receptors." ([DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696), Fassung vom 2026-01-23; abgerufen am 2026-11-19). Bekannt ist, dass Vareniclin ein partieller Agonist am α4β2- und ein voller Agonist am α7-nikotinischen Acetylcholinrezeptor ist. Seine Wirkung bei der Tabakentwöhnung ist belegt. Mechanistisch ist denkbar, dass nikotinerge cholinerge Signalwege an trigeminovaskulären Mechanismen und an der kortikalen Streudepolarisation (Cortical Spreading Depression) beteiligt sind. Dies ist jedoch nicht belegt.

Der hohe Score (0,999) spiegelt vermutlich die Graphentopologie wider und kein unabhängiges klinisches Signal. Kopfschmerz und Migräne sind zudem bekannte Nebenwirkungen von Vareniclin; das Sicherheitssignal weist also in die **entgegengesetzte Richtung** der vorhergesagten Wirkung. Der Bericht über einen durch Vareniclin ausgelösten Kopfschmerz beim Baden (PMID 23175211) unterstreicht dies.

Weitere Vorhersagen mit geringerer Plausibilität (alle L5, Hold, ohne Studien): Migräne mit Hirnstammaura, mehrere Haarausfallerkrankungen (kongenitale Hypotrichose mit Milien, Hypotrichosis simplex der Kopfhaut, diffuse Alopecia areata, Alopezie), Offenwinkelglaukom, primäres hereditäres Glaukom, Kopfschmerzerkrankungen und pulmonale Hypertonie. Für diese gibt es keine belastbaren Hinweise auf einen Nutzen.

---

## Evidenz aus klinischen Studien

Derzeit sind keine klinischen Studien zu Vareniclin bei Migräne registriert.

---

## Evidenz aus der Literatur

Für Migräne ist nur eine Publikation verknüpft, die keinen Bezug zur Wirksamkeit hat:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [19585710](https://pubmed.ncbi.nlm.nih.gov/19585710/) | 2009 | Fallbericht | Therapie | Herzstillstand unter Vareniclin; Sicherheitsereignis, ohne Bezug zur Migräne-Wirksamkeit |

Für das verwandte Thema „Kopfschmerzerkrankung" sind 13 Arbeiten verknüpft. Sie behandeln Vareniclin in der Tabak-, Vaping- und Rauchlos-Tabak-Entwöhnung sowie Sicherheitsübersichten. Kopfschmerz erscheint dort als häufige Nebenwirkung, nicht als Behandlungsziel. Beispiele:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [27116918](https://pubmed.ncbi.nlm.nih.gov/27116918/) | 2016 | RCT | Lancet | EAGLES: neuropsychiatrische Sicherheit und Wirksamkeit von Vareniclin, Bupropion und Nikotinpflaster bei Rauchern mit und ohne psychiatrische Erkrankungen |
| [41991082](https://pubmed.ncbi.nlm.nih.gov/41991082/) | 2026 | Systematische Übersicht/Metaanalyse | J Subst Use Addict Treat | Vareniclin zur E-Zigaretten-Entwöhnung |
| [21134997](https://pubmed.ncbi.nlm.nih.gov/21134997/) | 2010 | RCT | BMJ | Vareniclin zur Entwöhnung von rauchlosem Tabak |
| [24911368](https://pubmed.ncbi.nlm.nih.gov/24911368/) | 2014 | RCT | Clin Pharmacol Ther | Erneute Behandlung mit Vareniclin bei Rauchern |
| [27223809](https://pubmed.ncbi.nlm.nih.gov/27223809/) | 2017 | Gepoolte RCT-Analyse | J Diabetes Investig | Vareniclin bei Rauchern mit Diabetes |
| [24393456](https://pubmed.ncbi.nlm.nih.gov/24393456/) | 2014 | RCT | Int J Neuropsychopharmacol | Vareniclin und subjektive Methamphetamin-Effekte |
| [41189154](https://pubmed.ncbi.nlm.nih.gov/41189154/) | 2025 | Pharmakovigilanz-Analyse | Medicine | Postmarketing-Sicherheit von Tyrvaya (nasales Vareniclin) |
| [23175211](https://pubmed.ncbi.nlm.nih.gov/23175211/) | 2012 | Fallbericht | Arq Neuropsiquiatr | Durch Vareniclin ausgelöster Kopfschmerz beim Baden |

Keine dieser Arbeiten belegt eine Wirksamkeit bei Migräne oder einer anderen Kopfschmerzerkrankung.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000699 | Champix | varenicline | Tobacco Use Cessation | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-varenicline-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Champix übernommen (EMA-Produktnummer EMEA/H/C/000699), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> CHAMPIX ist zur Raucherentwöhnung bei Erwachsenen angezeigt.

Quelle: [Champix — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/champix-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000699; Fachinformation aktualisiert am 11/09/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-varenicline-1 -->

## Sicherheitsaspekte

- **Wechselwirkungen**: Die Abfrage ergab 100 Einträge. Die meisten sind nicht klassifiziert (Stufe „unbekannt"). Cimetidin ist als geringfügig (Minor) eingestuft. Weitere genannte Wirkstoffe sind u. a. Metformin, Omeprazol, Pantoprazol, Lansoprazol, Morphin, Simvastatin, Prednison, Doxycyclin, Phentermin, Epinephrin und Glimepirid.
- **Kontraindikationen laut Wissensgraph** (keine Packungsbeilagen-Angaben): Angststörung, neurotische Störung, dysthyme Störung, bipolare Störung, schwere affektive Störung, Substanzmissbrauch/-abhängigkeit, akutes Koronarsyndrom, periphere Gefäßerkrankung, intermittierendes Hinken, periphere arterielle Verschlusskrankheit und Schizophrenie.

Für Warnhinweise und Gegenanzeigen laut Fachinformation siehe bitte die Packungsbeilage; diese Angaben liegen den Daten nicht vor.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
- Die Vorhersage stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz. Es gibt keine Studien und keine Wirksamkeitsdaten bei Migräne, und Kopfschmerz ist eine bekannte Nebenwirkung von Vareniclin. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-varenicline-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel im Handel, 1 von 1 Zulassung ist gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-varenicline-1 -->

**Für ein Weiterkommen erforderlich:**
- Präklinische Daten oder Mechanismusstudien zur Rolle nikotinerger Rezeptoren bei Migräne
- Detaillierte Daten zum Wirkmechanismus (MOA)
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen) vom BfArM
- Prüfung des Kopfschmerz-Sicherheitssignals sowie der kardiovaskulären und neuropsychiatrischen Risiken
- Klärung des Zulassungsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Chantix (varenicline tartrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f0ff4f27-5185-4881-a749-c6b7a0ca5696) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Champix als Zitat ergänzt | Belegten Abschnitt ergänzt | [Champix — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/champix-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

