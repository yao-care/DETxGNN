---
layout: default
title: Crizotinib
parent: Nur Modellvorhersage (L5)
nav_order: 124
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Crizotinib: vorhergesagte neue Indikation Gingivale Fibromatose (Evidenzstufe L5). Ursprüngliche Indikation: Nicht-kleinzelliges Lungenkarzinom"
monitor_inn: "CRIZOTINIB"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Crizotinib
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

## Crizotinib: Gingivale Fibromatose
{: .text-alpha }

## Zusammenfassung

Crizotinib ist ein Kinase-Inhibitor, der ursprünglich zur Behandlung des nicht-kleinzelligen Lungenkarzinoms (NSCLC) zugelassen wurde. Das TxGNN-Modell sagt voraus, dass er bei **gingivaler Fibromatose** wirksam sein könnte (Score 0,9981). Für diese Vorhersage liegen jedoch **keine klinischen Studien und keine Publikationen** vor; sie beruht ausschließlich auf der Modellvorhersage.

Hinweis: Die Vorhersage mit dem höchsten Score ist zugleich die am schlechtesten belegte. Unter den weiteren Kandidaten hat „Lungen-Keimzelltumor" (Rang 6) die relativ beste Datenlage (2 Studien, Evidenzstufe L3). Dieser Kandidat wird am Ende des Berichts kurz erwähnt.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Nicht-kleinzelliges Lungenkarzinom |
| Vorhergesagte neue Indikation | Gingivale Fibromatose |
| TxGNN-Vorhersagescore | 0,9981 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Crizotinib (inoffizielle Übersetzung): „Crizotinib ist ein Inhibitor von Rezeptor-Tyrosinkinasen, einschließlich ALK, Hepatozyten-Wachstumsfaktor-Rezeptor (HGFR, c-Met), ROS1 (c-ros) und Recepteur d'Origine Nantais (RON). Translokationen können das ALK-Gen betreffen und zur Expression onkogener Fusionsproteine führen.“ Englischer Originalwortlaut: "Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins." ([DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7), Fassung vom 2026-10-29; abgerufen am 2026-11-19). Aus den Informationen zu den Kandidaten ist bekannt, dass Crizotinib die Rezeptor-Tyrosinkinasen ALK, ROS1 und MET hemmt. Seine Wirksamkeit beim ALK- bzw. ROS1-positiven NSCLC ist belegt.

Für die gingivale Fibromatose ist **kein mechanistischer Zusammenhang** dokumentiert. Es gibt keinen bekannten Signalweg, der diese Zielstrukturen mit der hereditären gingivalen Fibromatose verbindet. Der sehr hohe Score ist daher mit Vorsicht zu interpretieren und kann ein Artefakt des TxGNN-Modells (Deep Learning) sein. Auch die Ähnlichkeit zur ursprünglichen Indikation wurde bislang nicht bewertet.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002489 | Xalkori | crizotinib | Carcinoma, Non-Small-Cell Lung | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-crizotinib-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Xalkori übernommen (EMA-Produktnummer EMEA/H/C/002489), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> XALKORI als Monotherapie wird angewendet bei:
> - Erwachsenen zur Erstlinienbehandlung des Anaplastische- Lymphom-Kinase (ALK)-positiven, fortgeschrittenen nicht-kleinzelligen Lungenkarzinoms (non-small cell lung cancer, NSCLC)
> - Erwachsenen zur Behandlung des vorbehandelten Anaplastische- Lymphom-Kinase (ALK)
> -positiven, fortgeschrittenen nicht-kleinzelligen Lungenkarzinoms (non-small cell lung cancer, NSCLC)
> - Erwachsenen zur Behandlung des ROS1-positiven, fortgeschrittenen nicht-kleinzelligen Lungenkarzinoms (non-small cell lung cancer, NSCLC)
> - Kindern und Jugendlichen (im Alter von ≥ 1 bis &lt; 18 Jahren) zur Behandlung des rezidivierten oder refraktären systemischen Anaplastische- Lymphom-Kinase (ALK)-positiven anaplastischen großzelligen Lymphoms (anaplastic large cell lymphoma, ALCL)

Quelle: [Xalkori — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/xalkori-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002489; Fachinformation aktualisiert am 26/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-crizotinib-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Klassifikation | Zielgerichtete Therapie (Tyrosinkinase-Inhibitor, ALK/ROS1/MET) |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenität | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte Fachinformation beachten; aus den Daten ergeben sich Hinweise auf Leber- und Herzüberwachung (siehe Sicherheit) |
| Handhabungsschutz | Bitte Fachinformation beachten |

---

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Es wurden 100 Wechselwirkungen erfasst. Davon sind in der Auswahl als **schwerwiegend (Major)** eingestuft:
- Clarithromycin
- Cisaprid
- Dolasetron
- Eliglustat
- Granisetron

Als **mäßig (Moderate)** eingestuft sind u. a. Famotidin, Metformin, Loperamid, Bupropion, Aprepitant, Dexamethason, Bisacodyl und Budesonid.

**Sicherheitssignale aus der Literatur:** In den abgerufenen Publikationen werden Fälle von tödlichem fulminantem Leberversagen sowie multiplen kardialen Toxizitäten (Bradykardie, QT-Verlängerung, Kammerflimmern, Perikarditis) unter Crizotinib beschrieben. Dies sind Einzelfallberichte, sie sind bei jeder Umwidmung aber zu berücksichtigen.

Weitere Sicherheitsinformationen (Warnhinweise, Kontraindikationen) entnehmen Sie bitte der Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Der Vorhersage fehlen klinische Studien, Literatur und ein plausibler Wirkmechanismus; sie beruht allein auf dem Modellscore. Die Fachinformation mit Sicherheitsangaben konnte nicht ausgewertet werden.

<!-- review:begin de-lic-20261106-crizotinib-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Zudem ist die einzige deutsche Zulassung aufgehoben, und die Fachinformation mit Sicherheitsangaben konnte nicht ausgewertet werden.“ Entfernt: Die Aussage widersprach den Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-crizotinib-1 -->

**Für ein Weiterkommen sind folgende Schritte erforderlich:**
- Fachinformation des BfArM beschaffen und auswerten (Warnhinweise, Kontraindikationen); dies ist eine blockierende Datenlücke für das Sicherheits-Screening
- Wirkmechanismus (MOA) aus DrugBank ergänzen
- Pathophysiologische Prüfung, ob ALK/ROS1/MET bei gingivaler Fibromatose eine Rolle spielen
- Klärung des Zulassungs- bzw. Verfügbarkeitsstatus in Deutschland

**Hinweis zu den übrigen Kandidaten:** Der Kandidat „Lungen-Keimzelltumor" (Score 0,9973) erreicht Evidenzstufe L3 und die Einstufung „Research Question". Belegt sind zwei biomarkergesteuerte Basket-Studien (NCT01121588, Phase 1b, abgebrochen; NCT02465060, NCI-MATCH, Phase 2), die jedoch nicht spezifisch für diese Indikation sind. Die meisten übrigen Kandidaten sind entweder reine Vorhersagen (L5) oder stützen sich auf Literatur zum NSCLC, also zur bereits bestehenden Indikation.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem ist die einzige deutsche Zulassung aufgehoben, und d“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Xalkori als Zitat ergänzt | Belegten Abschnitt ergänzt | [Xalkori — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/xalkori-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

