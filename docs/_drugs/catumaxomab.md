---
layout: default
title: Catumaxomab
parent: Nur Modellvorhersage (L5)
nav_order: 104
evidence_level: L5
indication_count: 3
last_modified_at: 2026-12-25
description: "Catumaxomab: vorhergesagte neue Indikation Schwere nicht-proliferative diabetische Retinopathie (Evidenzstufe L5). Ursprüngliche Indikation: Aszites"
monitor_inn: "CATUMAXOMAB"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "drug-induced osteoporosis", "diabetic retinopathy"]
---

# Catumaxomab
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **3** 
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

## Catumaxomab: Schwere nichtproliferative diabetische Retinopathie
{: .text-alpha }

## Zusammenfassung in einem Satz

Catumaxomab ist ein trifunktionaler bispezifischer Antikörper (anti-EpCAM x anti-CD3), der ursprünglich zur Behandlung von malignem Aszites eingesetzt wurde.
Das TxGNN-Modell sagt voraus, dass er bei **schwerer nicht-proliferativer diabetischer Retinopathie** wirksam sein könnte,
jedoch liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor, die diese Vorhersage stützen.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Aszites |
| Vorhergesagte neue Indikation | Schwere nicht-proliferative diabetische Retinopathie |
| TxGNN-Vorhersagewert | 0,9964 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Catumaxomab folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Quervernetzer des T-Zell-Oberflächenglykoproteins CD3; Quervernetzer des epithelialen Zelladhäsionsmoleküls“. Englischer Originalwortlaut: "T cell surface glycoprotein CD3 cross-linking agent; Epithelial cell adhesion molecule cross-linking agent" ([ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist, dass Catumaxomab ein trifunktionaler bispezifischer Antikörper ist, der T-Zellen (über CD3E) und Fc-Rezeptor-tragende Zellen zu EpCAM-exprimierenden Zellen rekrutiert. Seine Wirksamkeit bei malignem Aszites bei EpCAM-positiven Tumoren beruht auf dieser Immunumlenkung.

Ein plausibler biologischer Zusammenhang zur diabetischen Retinopathie ist nicht erkennbar. Deren Pathophysiologie (VEGF-getriebene Gefäßpermeabilität, Perizytenverlust, retinale Ischämie, Entzündung) hat keine erkennbare Verbindung zu einer EpCAM-gerichteten T-Zell-Aktivierung. Der hohe TxGNN-Wert scheint auf einer graphbasierten Nähe im Wissensnetz zu beruhen, nicht auf einer pharmakologischen Begründung. Zudem wäre eine Immunaktivierung mit einem zur Zytokinfreisetzung neigenden Wirkstoff in einem Netzhautkontext sicherheitskritisch.

Weitere vorhergesagte Indikationen sind **medikamenteninduzierte Osteoporose** (Score 0,9958) und **diabetische Retinopathie** (Score 0,9947). Auch hierfür gibt es weder Studien noch Literatur und keinen erkennbaren Mechanismus. Eine T-Zell-Aktivierung mit Zytokinfreisetzung (z. B. TNF-alpha, IL-6) könnte den Knochenabbau theoretisch eher verstärken. Die Vorhersage zur diabetischen Retinopathie ist weitgehend redundant zur spezifischeren Vorhersage der schweren nicht-proliferativen Form.

---

## Evidenz aus klinischen Studien

Derzeit sind keine relevanten klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine relevante Literatur vor.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005697 | Korjuny | catumaxomab | Ascites | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Hinweis: Die EMA-Zulassung für maligne Aszites bei EpCAM-positiven Tumoren wurde 2017 auf Antrag des Zulassungsinhabers aus kommerziellen Gründen zurückgezogen und Anfang 2025 erneut erteilt.

<!-- review:begin de-lic-20261106-catumaxomab-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Diese Zulassung ist als erloschen/zurückgezogen geführt. Hinweis: Die EMA-Zulassung für maligne Aszites bei EpCAM-positiven Tumoren wurde 2017 auf Antrag des Zulassungsinhabers aus kommerziellen Gründen zurückgezogen und Anfang 2025 erneut erteilt.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-catumaxomab-2 -->

---

<!-- review:begin de-lsmpc-20261225-catumaxomab-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Korjuny übernommen (EMA-Produktnummer EMEA/H/C/005697), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Korjuny wird angewendet zur intraperitonealen Behandlung des malignen Aszites bei Erwachsenen mit EpCAM(epitheliales Zelladhäsionsmolekül)-positiven Karzinomen, für die keine weitere systemische Krebstherapie infrage kommt.

Quelle: [Korjuny — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/korjuny-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005697; Fachinformation aktualisiert am 06/05/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-catumaxomab-1 -->

## Zytotoxizität

| Punkt | Inhalt |
|------|------|
| Zytotoxizitätsklassifikation | Immuntherapie (bispezifischer Antikörper, T-Zell-Engager) |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |
| Emetogenität | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |
| Überwachungsparameter | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |
| Schutzmaßnahmen beim Umgang | Bitte Warnhinweise und Vorsichtsmaßnahmen in der Fachinformation beachten |

---

## Sicherheitsaspekte

- **Arzneimittelinteraktionen**: Dokumentiert ist lediglich die pharmakologische Zielstruktur CD3E (CD3-epsilon) als primäres molekulares Target; klinisch relevante Wechselwirkungen mit anderen Arzneimitteln sind nicht angegeben.
- Eine Immunaktivierung mit Neigung zur Zytokinfreisetzung wäre bei einer Anwendung am Auge oder systemisch bei Netzhauterkrankungen besonders kritisch zu bewerten.

Für weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf einem Modellwert (Evidenzniveau L5) ohne klinische Studien, Literatur oder plausiblen biologischen Mechanismus.

<!-- review:begin de-lic-20261031-catumaxomab-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Die Vorhersage beruht ausschließlich auf einem Modellwert (Evidenzniveau L5) ohne klinische Studien, Literatur oder plausiblen biologischen Mechanismus. Zudem ist die Zulassung in Deutschland derzeit nur als erloschen geführt, und das Sicherheitsprofil spricht gegen eine Anwendung bei Netzhauterkrankungen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-catumaxomab-1 -->

**Für ein Weiterkommen sind folgende Schritte erforderlich:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da ohne diese kein Sicherheitsscreening möglich ist
- Vollständige Wirkmechanismus-Daten (MOA), z. B. aus DrugBank
- Präklinische Belege für einen biologischen Zusammenhang mit diabetischer Retinopathie
- Prüfung des aktuellen Zulassungsstatus in Deutschland nach der EMA-Wiederzulassung 2025

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Zudem ist die Zulassung in Deutschland derzeit nur als erloschen geführt, und das Sicherheitsprofil spricht gegen eine Anwendung bei Netzhau“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Diese Zulassung ist als erloschen/zurückgezogen geführt“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL2108581 (catumaxomab): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108581) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Korjuny als Zitat ergänzt | Belegten Abschnitt ergänzt | [Korjuny — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/korjuny-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

