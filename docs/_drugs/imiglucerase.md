---
layout: default
title: Imiglucerase
parent: Nur Modellvorhersage (L5)
nav_order: 234
evidence_level: L5
indication_count: 5
last_modified_at: 2026-12-25
monitor_inn: "IMIGLUCERASE"
predicted_indications: ["Hurler syndrome", "Scheie syndrome", "benign neoplasm of adrenal gland", "autosomal ichthyosis syndrome with fatal disease course", "cholesteryl ester storage disease"]
description: "Imiglucerase: vorhergesagte neue Indikation Hurler-Syndrom (Hurler syndrome) (Evidenzstufe L5). Ursprüngliche Indikation: Gaucher Disease"
---

# Imiglucerase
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

## Imiglucerase: Hurler-Syndrom (Hurler syndrome)
{: .text-alpha }

## Zusammenfassung

Imiglucerase ist eine rekombinante Glucocerebrosidase (Enzymersatztherapie), die ursprünglich zur Behandlung des Morbus Gaucher eingesetzt wurde.
Das TxGNN-Modell sagt voraus, dass sie bei **Hurler-Syndrom (MPS I)** wirksam sein könnte.
Dafür liegen **keine klinischen Studien** und nur **eine Übersichtsarbeit** zur Enzymersatztherapie bei lysosomalen Speicherkrankheiten vor, die lediglich indirekte Hinweise auf Klassenebene liefert.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Gaucher Disease |
| Vorhergesagte neue Indikation | Hurler-Syndrom (Hurler syndrome) |
| TxGNN-Vorhersagewert | 0.9952 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Zur Wirkungsweise liegen in den für diesen Bericht zusammengestellten Daten keine detaillierten Angaben vor. Bekannt ist: Imiglucerase ist eine rekombinante Glucocerebrosidase (Beta-Glucosidase), die Glucosylceramid hydrolysiert und beim Morbus Gaucher die Substratspeicherung in Makrophagen verringert.

Das Hurler-Syndrom (MPS I) beruht auf einem Mangel an alpha-L-Iduronidase, wodurch sich Glykosaminoglykane (Dermatan- und Heparansulfat) anreichern. Beide Erkrankungen sind lysosomale Speicherkrankheiten, die grundsätzlich mit Enzymersatz behandelt werden. Die Enzyme und Substrate unterscheiden sich jedoch, sodass Imiglucerase keine direkte katalytische Wirkung auf das MPS-I-Substrat hat.

Die Verbindung besteht daher nur auf Klassenebene (Konzept der Enzymersatztherapie). Der hohe TxGNN-Wert dürfte vor allem auf gemeinsamen Netzwerkmerkmalen lysosomaler Erkrankungen beruhen. Für MPS I ist mit Laronidase bereits eine gezielte Enzymersatztherapie zugelassen.

Weitere Vorhersagen im Überblick (alle Hold):
- **Scheie-Syndrom** (0.9929, L4): abgeschwächte Form von MPS I, gleiche Einschränkung wie oben.
- **Gutartige Neubildung der Nebenniere** (0.9928, L5): kein erkennbarer mechanistischer Zusammenhang.
- **Autosomale Ichthyose mit tödlichem Verlauf** (0.9924, L5): plausibler, aber nicht belegter Bezug zur Ceramid-Barriere; Imiglucerase überwindet die Blut-Hirn-Schranke nur begrenzt.
- **Cholesterinester-Speicherkrankheit** (0.9912, L5): Imiglucerase spaltet keine Cholesterinester; spezifische Therapie ist Sebelipase alfa.

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [21211680](https://pubmed.ncbi.nlm.nih.gov/21211680/) | 2010 | Review | La Revue de médecine interne | Übersicht zur Enzymersatztherapie lysosomaler Speicherkrankheiten, von Alglucerase zu rekombinanter Imiglucerase bei Morbus Gaucher; nur indirekter Klassenbezug, keine Daten zu MPS I |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000157 | Cerezyme | imiglucerase | Gaucher Disease | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-imiglucerase-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Cerezyme übernommen (EMA-Produktnummer EMEA/H/C/000157), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Cerezyme (Imiglucerase) ist für die langfristige Enzymsubstitutionstherapie bei Patienten mit bestätigter Diagnose der nicht neuronopathischen (Typ 1) oder der chronisch neuronopathischen (Typ 3) Gaucher-Krankheit mit klinisch signifikanten nicht neurologischen Manifestationen der Krankheit bestimmt.
> Die nicht neurologischen Manifestationen der Gaucher-Krankheit umfassen eines oder mehrere der folgenden Symptome:
> • Anämie nach Ausschluss anderer Ursachen, z. B. Eisenmangel
> • Thrombozytopenie
> • Knochenerkrankung nach Ausschluss anderer Ursachen, z. B. Vitamin-D-Mangel
> • Hepatomegalie oder Splenomegalie

Quelle: [Cerezyme — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cerezyme-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000157; Fachinformation aktualisiert am 16/12/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-imiglucerase-1 -->

## Sicherheitsaspekte

- **Arzneimittelwechselwirkungen**: Miglustat (Schweregrad: mittel; Quelle: DDInter).

Für weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) ist die Fachinformation heranzuziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage stützt sich allein auf ein Modellergebnis und eine allgemeine Übersichtsarbeit. Es gibt keine klinischen Studien, und Imiglucerase besitzt keine katalytische Aktivität gegenüber dem MPS-I-Substrat. Mit Laronidase existiert zudem eine spezifische zugelassene Therapie.

<!-- review:begin de-lic-20261106-imiglucerase-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Mit Laronidase existiert zudem eine spezifische zugelassene Therapie. Die Zulassung in Deutschland ist erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-imiglucerase-1 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Fachinformation mit Warnhinweisen und Gegenanzeigen (derzeit blockierende Datenlücke für die Sicherheitsprüfung)
- Detaillierte Daten zum Wirkmechanismus (z. B. aus DrugBank)
- Präklinische Belege, dass Imiglucerase Glykosaminoglykane abbauen oder MPS-I-Phänotypen beeinflussen kann
- Klärung des Zulassungs- und Verfügbarkeitsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Die Zulassung in Deutschland ist erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Cerezyme als Zitat ergänzt | Belegten Abschnitt ergänzt | [Cerezyme — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/cerezyme-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

