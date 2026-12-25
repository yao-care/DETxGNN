---
layout: default
title: Romiplostim
parent: Nur Modellvorhersage (L5)
nav_order: 410
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Romiplostim: vorhergesagte neue Indikation Primäre Freisetzungsstörung der Thrombozyten (Evidenzstufe L5). Ursprüngliche Indikation: Idiopathische thrombozytopenische Purpura"
monitor_inn: "ROMIPLOSTIM"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
---

# Romiplostim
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

## Romiplostim: Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung

Romiplostim (Handelsname Nplate) wurde ursprünglich zur Behandlung der idiopathischen thrombozytopenischen Purpura (ITP) zugelassen. Das TxGNN-Modell sagt voraus, dass es bei der **primären Freisetzungsstörung der Thrombozyten** wirksam sein könnte. Für diese Vorhersage liegen **keine klinischen Studien** und **nur 1 Publikation** vor, die zudem die ITP und nicht die vorhergesagte Indikation betrifft. Die Vorhersage beruht daher im Wesentlichen auf einer Modellrechnung.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Idiopathische thrombozytopenische Purpura |
| Vorhergesagte neue Indikation | Primäre Freisetzungsstörung der Thrombozyten |
| TxGNN-Vorhersagewert | 0,9999 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Romiplostim (inoffizielle Übersetzung): „Nplate steigert die Thrombozytenproduktion durch Bindung an den TPO-Rezeptor und dessen Aktivierung, ein Mechanismus, der dem des endogenen TPO entspricht.“ Englischer Originalwortlaut: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), Fassung vom 2026-06-23; abgerufen am 2026-11-19). Aus der Pharmakologiedatenbank ist jedoch bekannt, dass Romiplostim ein Peptid ist, das den Thrombopoietin-Rezeptor (MPL) aktiviert und dadurch die Thrombozytenproduktion steigert. Seine Wirksamkeit bei ITP ist belegt.

Bei der vorhergesagten Indikation ist die mechanistische Verbindung jedoch **schwach**. Primäre Freisetzungsstörungen sind qualitative Funktionsdefekte der Thrombozyten (gestörte Granulafreisetzung). Eine Erhöhung der Thrombozytenzahl behebt diesen Defekt nicht. Die einzige gefundene Publikation (PMID 25682608) befasst sich mit ITP und zeigt, dass Autoantikörper die Bildung von Proplättchen hemmen. Sie stützt die ITP-Begründung, nicht die vorhergesagte Indikation. Der hohe Wert des TxGNN-Modells (Deep Learning) von 1.0000 kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, und ist kein biologischer Beleg.

Unter den weiteren Vorhersagen ist die **fetale und neonatale alloimmune Thrombozytopenie (FNAIT)** (Rang 4, Wert 0,9999, Evidenzstufe L4) mechanistisch am plausibelsten. Sie ist eine immunvermittelte Thrombozytopenie mit Nähe zur ITP, und thrombopoetische Substanzen wurden für die neonatale Anwendung diskutiert. Sie ist als Forschungsfrage einzustufen. Plazentagängigkeit, fetale Sicherheit und neonatale Dosierung sind ungeklärt. Außerdem kommen ein genotypabhängiges Ansprechen bei angeborenen Thrombozytopenien (Rang 6 und 9) als mögliche, aber unbewiesene Ansätze in Betracht.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Grundlagen-/Mechanismusstudie | Haematologica | Antithrombozytäre Autoantikörper bei ITP hemmen die Proplättchenbildung der Megakaryozyten und beeinträchtigen die Thrombozytenproduktion in vitro. Betrifft ITP, nicht die vorhergesagte Indikation. |

Für die Vorhersage FNAIT liegen zusätzlich Übersichtsarbeiten und Fallberichte zu ITP vor (z. B. [31239245](https://pubmed.ncbi.nlm.nih.gov/31239245/), [20410910](https://pubmed.ncbi.nlm.nih.gov/20410910/), [34711622](https://pubmed.ncbi.nlm.nih.gov/34711622/)). Sie betreffen überwiegend pädiatrische oder schwangerschaftsbezogene ITP, nicht FNAIT selbst.

---

## Informationen zum deutschen Markt

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000942 | Nplate | romiplostim | Purpura, Thrombocytopenic, Idiopathic | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-romiplostim-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Nplate übernommen (EMA-Produktnummer EMEA/H/C/000942), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Erwachsene:
> Nplate ist für die Behandlung von erwachsenen Patienten mit primärer Immunthrombozytopenie (ITP) indiziert, die gegenüber anderen Therapien refraktär sind (z. B. Kortikosteroide, Immunglobuline;

Quelle: [Nplate — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/nplate-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000942; Fachinformation aktualisiert am 15/10/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-romiplostim-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen:** Es wurde eine Wechselwirkung mit Schweregrad **Major** gefunden: **Carfilzomib** (Quelle: DDInter).
- **Zielstruktur:** Romiplostim wirkt am Thrombopoietin-Rezeptor (MPL). Bei Erkrankungen mit hyperreaktiven Thrombozyten, etwa der Pseudo-von-Willebrand-Erkrankung, könnte eine Erhöhung der Thrombozytenzahl nachteilig sein.

Weitere Sicherheitsinformationen entnehmen Sie bitte der Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für die vorhergesagte Indikation gibt es weder klinische Studien noch direkt relevante Literatur (Evidenzstufe L5), und die mechanistische Verbindung ist schwach: Eine höhere Thrombozytenzahl behebt keinen qualitativen Funktionsdefekt. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-romiplostim-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem ist das Arzneimittel in Deutschland im Handel (1 von 1 Zulassung gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-romiplostim-1 -->

**Für ein Weiterkommen sind erforderlich:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank
- Warnhinweise und Gegenanzeigen aus der Fachinformation (BfArM), da diese Lücke eine Sicherheitsbewertung blockiert
- Prüfung der Vorhersage zu FNAIT als vorrangige Forschungsfrage, einschließlich Studien zu Plazentagängigkeit, fetaler Sicherheit und neonataler Dosierung
- Klärung des Zulassungsstatus in Deutschland

<!-- review:begin de-lic-20261106-romiplostim-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des Zulassungsstatus in Deutschland, da die einzige Zulassung erloschen ist“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-romiplostim-1 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „da die einzige Zulassung erloschen ist“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Nplate als Zitat ergänzt | Belegten Abschnitt ergänzt | [Nplate — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/nplate-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

