---
layout: default
title: Susoctocog Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 439
evidence_level: L5
indication_count: 8
last_modified_at: 2026-12-25
description: "Susoctocog Alfa: vorhergesagte neue Indikation Primäre Thrombozyten-Freisetzungsstörung (Rang 1 des Modells… (Evidenzstufe L5). Ursprüngliche Indikation: Hämophilie A"
monitor_inn: "SUSOCTOCOG ALFA"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "Scott syndrome", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "congenital factor XIII deficiency", "adenosine deaminase deficiency"]
---

# Susoctocog Alfa
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **8** 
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

## Susoctocog alfa: Primäre Thrombozyten-Freisetzungsstörung
{: .text-alpha }

## Zusammenfassung in einem Satz

Susoctocog alfa ist ein rekombinanter Faktor VIII mit Schweine-Sequenz (B-Domäne deletiert) und wurde ursprünglich zur Behandlung der **Hämophilie A** zugelassen.
Das TxGNN-Modell sagt als bestplatzierte klinisch gestützte Indikation **Hämophilie** voraus (insbesondere die erworbene Hämophilie A). Dafür liegen **1 klinische Studie** und **19 Publikationen** vor, überwiegend Fallberichte, Reviews und Real-World-Daten.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hämophilie A |
| Vorhergesagte neue Indikation | Primäre Thrombozyten-Freisetzungsstörung (Rang 1 des Modells, ohne Evidenz); klinisch gestützt ist Rang 4: Hämophilie (erworbene Hämophilie A) |
| TxGNN-Vorhersagewert | 0,9994 (Rang 1) |
| Evidenzniveau | L5 (Rang 1); L3 (Hämophilie, Rang 4) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Proceed with Guardrails (für Hämophilie / erworbene Hämophilie A); Hold für alle übrigen Vorhersagen |

Hinweis: Die höchstbewertete Vorhersage (primäre Thrombozyten-Freisetzungsstörung) hat keinerlei Studien- oder Literaturgrundlage und ist mechanistisch nicht plausibel. Dieser Bericht konzentriert sich daher auf die Indikation **Hämophilie** (Rang 4), die als einzige substanziell belegt ist.

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Susoctocog Alfa folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Exogenes Gerinnungsfaktor-VIII-Protein“. Englischer Originalwortlaut: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL5315075 (susoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315075), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist: Susoctocog alfa ist ein rekombinanter Faktor VIII mit Schweine-Sequenz und deletierter B-Domäne. Er ersetzt den fehlenden Faktor VIII und kann mechanistisch auch bei Hämophilie-Formen angewendet werden, bei denen neutralisierende Antikörper gegen humanen FVIII vorliegen.

Bei der erworbenen Hämophilie A bilden Autoantikörper (Inhibitoren) gegen humanen Faktor VIII. Das Schweine-Protein wird von diesen Antikörpern nur eingeschränkt gebunden (geringe Kreuzreaktivität) und kann daher funktionelle FVIII-Aktivität liefern. Das ist die zentrale mechanistische Begründung für die Erweiterung von der angeborenen auf die erworbene Form. Ergänzend zeigen Laborbefunde, dass Schweine-FVIII die Thrombinbildung in Plasma von Patienten mit angeborener Hämophilie A und Inhibitoren korrigiert.

Die übrigen neun vorhergesagten Indikationen (z. B. Glanzmann-Thrombasthenie, Pseudo-von-Willebrand-Erkrankung, Scott-Syndrom, Faktor-XIII-Mangel) betreffen Thrombozytenfunktionsstörungen oder andere Defekte, die durch FVIII-Ersatz nicht korrigiert werden. Die hohen Scores sind vermutlich Netzwerkeffekte ohne biologische Grundlage.

---

## Klinische Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Ergebnisse |
|---------|------|------|------|---------|
| [NCT06461533](https://clinicaltrials.gov/study/NCT06461533) | N/A | Rekrutierend | 25 | Japanische Anwendungsbeobachtung (alle Fälle) zu Obizur bei Blutungsereignissen der erworbenen Hämophilie A; erfasst Nebenwirkungen und Wirksamkeit. Beobachtungsstudie ohne Kontrollarm. |

Hinweis: Die Literatur nennt zudem die japanische Phase-II/III-Studie NCT04580407, die in den hinterlegten Studiendaten nicht als eigener Eintrag geführt wird.

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Zentrale Ergebnisse |
|------|-----|------|------|---------|
| [39158833](https://pubmed.ncbi.nlm.nih.gov/39158833/) | 2024 | Offene Phase-II/III-Studie | Int J Hematol | Wirksamkeit und Sicherheit von rpFVIII bei japanischen Erwachsenen mit erworbener Hämophilie A und schweren Blutungen (Startdosis 200 E/kg) |
| [38317504](https://pubmed.ncbi.nlm.nih.gov/38317504/) | 2024 | Phase-3-Studie, einarmig | Haemophilia | rpFVIII bei angeborener Hämophilie A mit Inhibitoren bei Operationen |
| [37584309](https://pubmed.ncbi.nlm.nih.gov/37584309/) | 2023 | Real-World-Kohorte | Haemophilia | Nicht-interventionelle Sicherheitsstudie nach Zulassung zu Sicherheit und Wirksamkeit bei erworbener Hämophilie A |
| [32698943](https://pubmed.ncbi.nlm.nih.gov/32698943/) | 2020 | Kohorte | Blood Transfus | Italienische Multizenter-Erfahrung bei neun älteren Patienten mit erworbener Hämophilie A |
| [27098420](https://pubmed.ncbi.nlm.nih.gov/27098420/) | 2016 | Review | Drugs | Übersicht zu Susoctocog alfa; wirksam und gut verträglich in der multinationalen Phase-II/III-Studie (n = 28 auswertbar) |
| [37510704](https://pubmed.ncbi.nlm.nih.gov/37510704/) | 2023 | Fallserie/Review | J Clin Med | Operationen und Prophylaxe mit Susoctocog alfa bei erworbener Hämophilie |
| [40812597](https://pubmed.ncbi.nlm.nih.gov/40812597/) | 2025 | Pharmakokinetikstudie | J Thromb Haemost | Pharmakokinetische Strategien zur präzisen FVIII-Steuerung |
| [35765670](https://pubmed.ncbi.nlm.nih.gov/35765670/) | 2022 | In-vitro-Studie | Res Pract Thromb Haemost | rpFVIII korrigiert die Thrombinbildung in Plasma von Patienten mit angeborener Hämophilie A und Inhibitoren |
| [31448877](https://pubmed.ncbi.nlm.nih.gov/31448877/) | 2020 | Studiendaten | J Thromb Haemost | Kreuzreagierende Inhibitoren gegen rpFVIII bei erworbener Hämophilie A (GTH-AH 01/2010) |
| [41436689](https://pubmed.ncbi.nlm.nih.gov/41436689/) | 2025 | Fallbericht | CEN Case Rep | Erfolgreicher Hämodialysebeginn bei erworbener Hämophilie A unter Susoctocog alfa und Emicizumab |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002792 | Obizur | susoctocog alfa | Hemophilia A | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-susoctocog_alfa-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Obizur übernommen (EMA-Produktnummer EMEA/H/C/002792), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung von Blutungsepisoden bei Patienten mit erworbener Hämophilie, die durch Antikörper gegen den Faktor VIII verursacht wird.
> OBIZUR wird bei Erwachsenen angewendet.

Quelle: [Obizur — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/obizur-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002792; Fachinformation aktualisiert am 21/11/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-susoctocog_alfa-1 -->

## Sicherheitshinweise

Bitte die Packungsbeilage zu Sicherheitsinformationen heranziehen. Für diese Substanz liegen in den zusammengestellten Daten keine Warnhinweise, Gegenanzeigen oder Wechselwirkungsdaten vor. Ein Hinweis aus der Literatur: Kreuzreagierende Inhibitoren gegen Schweine-FVIII können auftreten, und die Überwachung sollte mit dem Einstufentest erfolgen (chromogene Tests können die Aktivität unterschätzen).

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails** (für Hämophilie bzw. erworbene Hämophilie A; **Hold** für alle übrigen vorhergesagten Indikationen)

**Begründung:**
- Für die erworbene Hämophilie A gibt es einen klaren mechanistischen Hintergrund und konsistente klinische Daten (Phase-II/III-Studie, Real-World-Daten, Fallserien), jedoch keine randomisierte Phase-3-Studie, daher Evidenzniveau L3.

<!-- review:begin de-lic-20261031-susoctocog_alfa-1 -->

> **Prüfkorrektur (2026-10-31)**: Ursprünglich stand hier: „Für die erworbene Hämophilie A gibt es einen klaren mechanistischen Hintergrund und konsistente klinische Daten (Phase-II/III-Studie, Real-World-Daten, Fallserien), jedoch keine randomisierte Phase-3-Studie, daher Evidenzniveau L3. Der Marktstatus „nur erloschene Zulassung" erfordert eine Klärung vor einer Empfehlung.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-10-31). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261031-susoctocog_alfa-1 -->

**Für das weitere Vorgehen erforderlich:**
- Klärung des Zulassungsstatus in Deutschland und der aktuellen Verfügbarkeit
- Auswertung der Packungsbeilage (Warnhinweise, Gegenanzeigen), da dieser Sicherheitsdatenpunkt derzeit blockierend fehlt
- Detaillierte Wirkmechanismus-Daten (MOA) aus DrugBank
- Prüfung des Inhibitor-Kreuzreaktivitätsrisikos und Überwachungskonzepts (Einstufentest)
- Die Vorhersagen mit Thrombozytendefekten (Rang 1–3, 6–8) sowie Faktor-XIII-Mangel und Adenosin-Desaminase-Mangel nicht weiterverfolgen, solange keine Evidenz vorliegt

<!-- review:begin de-lic-20261106-susoctocog_alfa-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des Zulassungsstatus in Deutschland (erloschene Zulassung) und der aktuellen Verfügbarkeit“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-susoctocog_alfa-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-10-31 | Entfernt: „Der Marktstatus „nur erloschene Zulassung" erfordert eine Klärung vor einer Empfehlung“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „(erloschene Zulassung)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL5315075 (susoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5315075) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Obizur als Zitat ergänzt | Belegten Abschnitt ergänzt | [Obizur — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/obizur-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

