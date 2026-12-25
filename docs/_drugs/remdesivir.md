---
layout: default
title: Remdesivir
parent: Nur Modellvorhersage (L5)
nav_order: 392
evidence_level: L5
indication_count: 6
last_modified_at: 2026-12-25
monitor_inn: "REMDESIVIR"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
description: "Remdesivir: vorhergesagte neue Indikation Multiple endocrine neoplasia (Evidenzstufe L5). Ursprüngliche Indikation: COVID-19 virus infection"
---

# Remdesivir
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

## Remdesivir: Multiple endocrine neoplasia
{: .text-alpha }

## Zusammenfassung

Remdesivir ist ein antivirales Nukleotid-Analogon, das ursprünglich zur Behandlung von COVID-19 eingesetzt wurde. Das TxGNN-Modell sagt voraus, dass es bei einer **HIV-Infektionskrankheit** wirksam sein könnte. Dafür liegen jedoch nur **1 klinische Studie** (eine Pharmakokinetik-Studie bei gesunden Probanden) und **keine Literatur mit direktem HIV-Bezug** vor. Die Evidenz ist daher sehr schwach.

*Hinweis zur Auswahl:* Die Vorhersage mit dem höchsten TxGNN-Score (Rang 1, multiple endokrine Neoplasie, 0,9950) hat weder Studien noch Literatur und keinen erkennbaren Wirkmechanismus. Dieser Bericht konzentriert sich deshalb auf die am besten belegte Vorhersage (Rang 2, HIV). Die übrigen Vorhersagen sind am Ende aufgeführt.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | COVID-19 virus infection |
| Vorhergesagte neue Indikation | Multiple endocrine neoplasia |
| TxGNN-Vorhersagewert | 0.9950 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut den Abschnitten „Mechanism of Action“ und „Microbiology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Remdesivir (inoffizielle Übersetzung): „Remdesivir ist ein antivirales Arzneimittel mit Aktivität gegen das Schwere-akute-Atemwegssyndrom-Coronavirus 2 (SARS-CoV-2). […] Remdesivir ist ein Inhibitor der RNA-abhängigen RNA-Polymerase (RdRp) von SARS-CoV-2, die für die Virusreplikation essenziell ist. Remdesivir ist ein Adenosinnukleotid-Prodrug, das sich in Zellen verteilt, wo es je nach Zelltyp durch Carboxylesterase 1 und/oder Cathepsin A zu einem Nukleosidmonophosphat-Zwischenprodukt metabolisiert wird.“ Englischer Originalwortlaut: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), Fassung vom 2026-07-29; abgerufen am 2026-11-19). Bekannt ist: Remdesivir ist ein Nukleotid-Analogon-Prodrug, das die virale RNA-abhängige RNA-Polymerase hemmt. Seine Wirksamkeit bei COVID-19 ist belegt, und mechanistisch lässt sich ein breites antivirales Prinzip auf andere RNA-Viren übertragen.

Die Plausibilität bei HIV ist jedoch nur lose. HIV ist zwar ein RNA-Virus, repliziert sich aber über die reverse Transkriptase und die Integration von proviraler DNA. Remdesivir ist kein etabliertes Anti-HIV-Mittel. Der Wert stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht aber biologische Evidenz.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT04385719](https://clinicaltrials.gov/study/NCT04385719) | Phase 2 | Abgeschlossen | 24 | Offene, randomisierte Einmalgabe-Studie (i.v.) bei gesunden Probanden in Uganda zum Einfluss fixer Kombinationen aus Tenofovir/Lamivudin bzw. Atazanavir/Ritonavir auf die Pharmakokinetik von Remdesivir. Es handelt sich um eine Wechselwirkungs-/PK-Studie, nicht um eine Wirksamkeitsstudie bei HIV. |

---

## Literaturevidenz

Die abgerufene Literatur betrifft überwiegend COVID-19 und liefert für HIV nur indirekte Hinweise.

| PMID | Jahr | Typ | Fachzeitschrift | Kernaussagen |
|------|-----|------|------|---------|
| [33264556](https://pubmed.ncbi.nlm.nih.gov/33264556/) | 2021 | RCT | N Engl J Med | Zwischenergebnisse der WHO-Solidarity-Studie zu umgewidmeten Virostatika (u. a. Remdesivir) bei COVID-19 |
| [38675889](https://pubmed.ncbi.nlm.nih.gov/38675889/) | 2024 | RCT | Viruses | Keine Remdesivir-Resistenz in den Phase-3-SIMPLE-Studien bei COVID-19 |
| [35817072](https://pubmed.ncbi.nlm.nih.gov/35817072/) | 2022 | RCT | Lancet Respir Med | Tixagevimab-Cilgavimab bei hospitalisierten COVID-19-Patienten, die Remdesivir erhielten |
| [34696838](https://pubmed.ncbi.nlm.nih.gov/34696838/) | 2021 | Übersichtsarbeit | The Enzymes | Hemmmechanismen der viralen RNA-Replikation durch Nukleotid-Analoga, im Vergleich zu HIV-Reverse-Transkriptase und HCV-RdRp |
| [34859557](https://pubmed.ncbi.nlm.nih.gov/34859557/) | 2022 | Beobachtungsstudie | HIV Medicine | Hohe Häufigkeit potenzieller Wechselwirkungen zwischen antiretroviraler Therapie und COVID-19-Medikamenten bei HIV-positiven Patienten |
| [35229634](https://pubmed.ncbi.nlm.nih.gov/35229634/) | 2022 | Präklinisch | mBio | Cobicistat wirkt in vitro synergistisch mit Remdesivir gegen SARS-CoV-2 und senkt Viruslast im Hamstermodell |
| [33002954](https://pubmed.ncbi.nlm.nih.gov/33002954/) | 2020 | Übersichtsarbeit | Curr Opin HIV AIDS | Überblick über umgewidmete Arzneimittel gegen SARS-CoV-2 |
| [32587649](https://pubmed.ncbi.nlm.nih.gov/32587649/) | 2020 | Übersichtsarbeit | J Clin Med Res | Medizinisches Management von COVID-19, einschließlich Notfallzulassung von Remdesivir |
| [36097825](https://pubmed.ncbi.nlm.nih.gov/36097825/) | 2023 | Kohortenstudie | Clin Infect Dis | Subgenomische RNA zur Überwachung des Ansprechens auf Remdesivir bei COVID-19 |
| [41136410](https://pubmed.ncbi.nlm.nih.gov/41136410/) | 2025 | Übersichtsarbeit | Nat Rev Dis Primers | Überblick über die akute SARS-CoV-2-Infektion |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005622 | Veklury | remdesivir | COVID-19 virus infection | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-remdesivir-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Veklury übernommen (EMA-Produktnummer EMEA/H/C/005622), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Veklury wird angewendet zur Behandlung der Coronavirus-Krankheit 2019 (COVID-19) bei Erwachsenen und pädiatrischen Patienten (im Alter von mindestens 4 Wochen und mit einem Körpergewicht von mindestens 3 kg):
> • mit einer Pneumonie, die eine zusätzliche Sauerstoffzufuhr erfordert (Low- oder High-Flow Sauerstofftherapie oder eine andere nicht-invasive Beatmung zu Therapiebeginn)
> • die keine zusätzliche Sauerstoffzufuhr benötigen und ein erhöhtes Risiko haben, einen schweren COVID-19-Verlauf zu entwickeln.

Quelle: [Veklury — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/veklury-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005622; Fachinformation aktualisiert am 01/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-remdesivir-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Für die Abfrage liegen 100 Einträge vor, die gelisteten sind alle als **mäßig** eingestuft (Quelle: DDInter). Beispiele:

- Antibiotika: Doxycyclin, Minocyclin, Tetracyclin, Clarithromycin, Levofloxacin, Vancomycin, Kanamycin, Neomycin
- Antimykotika: Amphotericin B (einschließlich Lipidkomplex)
- Antidiabetika: Acarbose, Pioglitazon
- Weitere: Bupropion, Naltrexon, Mesalazin, Balsalazid, Olsalazin, Chenodesoxycholsäure, Oxandrolon, Oxymetholon

Zu Warnhinweisen und Gegenanzeigen liegen keine Daten vor. Bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Der hohe TxGNN-Wert wird durch keine direkte klinische Evidenz gestützt. Die einzige verknüpfte Studie ist eine PK-Studie bei Gesunden, die Literatur betrifft COVID-19, und Remdesivir ist kein etablierter Wirkstoff gegen HIV. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-remdesivir-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel derzeit im Verkehr (1 von 1 Zulassung gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-remdesivir-1 -->

**Für ein Weiterkommen erforderlich:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank
- Warnhinweise und Gegenanzeigen aus der Fachinformation (derzeit blockierende Datenlücke für das Sicherheits-Screening)
- Präklinische In-vitro-Daten zur Aktivität gegen HIV
- Klärung des aktuellen Zulassungsstatus in Deutschland

---

## Übrige Vorhersagen (alle: Hold)

| Rang | Vorhergesagte Indikation | TxGNN-Wert | Evidenzstufe | Einschätzung |
|------|------|------|------|------|
| 1 | Multiple endokrine Neoplasie | 0,9950 | L5 | Kein erkennbarer Mechanismus (erbliches Tumorsyndrom); keine Studien oder Literatur |
| 3 | Infektion mit Simian-Immundefizienz-Virus | 0,9907 | L5 | Wahrscheinlich Übertragung aus der HIV-Assoziation; tierische Infektion, allenfalls präklinisches Modell |
| 4 | Felines erworbenes Immundefizienzsyndrom | 0,9907 | L5 | Veterinärindikation, außerhalb des humanmedizinischen Repurposing-Rahmens |
| 5 | Neuroentwicklungsstörung mit ataktischem Gang, fehlender Sprache und verminderter kortikaler weißer Substanz | 0,9903 | L5 | Kein plausibler Mechanismus; seltene genetische Erkrankung |
| 6 | Homozygote familiäre Hypercholesterinämie | 0,9903 | L5 | Kein plausibler Mechanismus (Defekte des LDL-Rezeptor-Wegs); keine Evidenz |

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Veklury als Zitat ergänzt | Belegten Abschnitt ergänzt | [Veklury — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/veklury-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

