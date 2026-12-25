---
layout: default
title: Larotrectinib Sulfate
parent: Nur Modellvorhersage (L5)
nav_order: 304
evidence_level: L5
indication_count: 2
drugbank_id: DB14723
monitor_inn: "Larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
last_modified_at: 2026-12-25
description: "Larotrectinib Sulfate: vorhergesagte neue Indikation Multiple endokrine Neoplasie (multiple endocrine neoplasia) (Evidenzstufe L5). Ursprüngliche Indikation: Abdominal Neoplasms"
---

# Larotrectinib Sulfate
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **2** 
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

## Larotrectinib Sulfate: Multiple endokrine Neoplasie (multiple endocrine neoplasia)
{: .text-alpha }

## Zusammenfassung

Larotrectinib-Sulfat ist ein selektiver Inhibitor der TRK-Kinasen (NTRK1/2/3). Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **multipler endokriner Neoplasie (multiple endocrine neoplasia)** voraus. Dafür liegen **1 klinische Studie** (breit angelegte Basket-Studie, nicht spezifisch) und **2 Publikationen** (ein Review und eine präklinische/mechanistische Arbeit) vor; keine davon untersucht die Erkrankung direkt mit Larotrectinib.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Abdominal Neoplasms |
| Vorhergesagte neue Indikation | Multiple endokrine Neoplasie (multiple endocrine neoplasia) |
| TxGNN-Vorhersagewert | 0.9924 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Larotrectinib Sulfate (inoffizielle Übersetzung): „Larotrectinib ist ein Inhibitor der Tropomyosin-Rezeptor-Kinasen (TRK) TRKA, TRKB und TRKC. In einem breiten Panel von Assays mit gereinigten Enzymen hemmte Larotrectinib TRKA, TRKB und TRKC mit IC 50-Werten zwischen 5-11 nM. Eine weitere Kinase, TNK2, wurde bei einer etwa 100-fach höheren Konzentration gehemmt.“ Englischer Originalwortlaut: "Larotrectinib is an inhibitor of the tropomyosin receptor kinases (TRK), TRKA, TRKB, and TRKC. In a broad panel of purified enzyme assays, larotrectinib inhibited TRKA, TRKB, and TRKC with IC 50 values between 5-11 nM. One other kinase TNK2 was inhibited at approximately 100-fold higher concentration." ([DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd), Fassung vom 2026-05-22; abgerufen am 2026-12-21). Bekannt ist, dass Larotrectinib ein selektiver Pan-TRK-Inhibitor ist, der gegen NTRK1, NTRK2 und NTRK3 wirkt. Seine Wirksamkeit ist bei Tumoren mit NTRK-Genfusion belegt.

Die multiple endokrine Neoplasie Typ 2 (MEN2) wird dagegen durch aktivierende RET-Keimbahnmutationen getrieben, nicht durch NTRK-Fusionen. Es gibt daher keine direkte Überlappung der Zielstrukturen. Die Verbindung ist indirekt: TRK und RET sind beides Rezeptor-Tyrosinkinasen, die über die Signalwege MAPK und PI3K wirken, und die Literatur zum Schilddrüsenkarzinom diskutiert Kinase-Inhibitor-Strategien für beide Ziele. Der hohe Vorhersagewert spiegelt wahrscheinlich die Nähe im Netzwerk von Kinase-Signalwegen und Schilddrüsenkrebs wider, nicht eine nachgewiesene TRK-Abhängigkeit bei MEN.

Larotrectinib wäre allenfalls bei der kleinen Untergruppe von Tumoren mit NTRK-Fusion zu erwarten. Mechanistisch passender sind RET-selektive Inhibitoren. Die Arbeit von 2024 zu Resistenzmechanismen gegen selektive RET-Hemmung deutet an, dass Umgehungssignale über andere Kinasen laufen könnten; das ist lediglich hypothesengenerierend.

---

## Klinische Evidenz

| Studiennummer | Phase | Status | Teilnehmerzahl | Zentrale Aussagen |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | Aktiv, nicht rekrutierend | 6452 | NCI-MATCH: genetisch gesteuerte Behandlung bei fortgeschrittenen, therapierefraktären soliden Tumoren, Lymphomen oder multiplen Myelomen. Nicht spezifisch für MEN; ein Larotrectinib-Arm bei MEN-Patienten ist aus den Daten nicht belegt. Einarmiges Basket-Design, Ergebnisse möglicherweise unvollständig. |

---

## Literaturevidenz

| PMID | Jahr | Typ | Fachzeitschrift | Zentrale Aussagen |
|-----|------|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Review | Endocrine Reviews | Zielgerichtete Therapie des fortgeschrittenen Schilddrüsenkarzinoms: Kinase-Inhibitoren, darunter multikinasehemmende und mutationsspezifische Zulassungen. |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | Präklinische/mechanistische Studie | NPJ Precision Oncology | Resistenzmechanismen gegen selektive RET-Hemmung (Selpercatinib) bei einem Patienten mit medullärem Schilddrüsenkarzinom; Umgehung über andere Onkogene. |

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/004919 | Vitrakvi | larotrectinib sulfate | Abdominal Neoplasms | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

## Cytotoxizität

| Punkt | Inhalt |
|------|------|
| Klassifikation | Zielgerichtete Therapie (selektiver TRK-Kinase-Inhibitor), kein konventionelles Zytostatikum |
| Myelosuppressionsrisiko | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Emetogenität | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Überwachungsparameter | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |
| Handhabungsschutz | Bitte Warnhinweise und Vorsichtsmaßnahmen der Fachinformation beachten |

---

<!-- review:begin de-lsmpc-20261225-larotrectinib_sulfate-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Vitrakvi übernommen (EMA-Produktnummer EMEA/H/C/004919), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> VITRAKVI als Monotherapie wird zur Behandlung von erwachsenen und pädiatrischen Patienten mit soliden Tumoren mit einer neurotrophen Tyrosin-Rezeptor-Kinase (NTRK)-Genfusion angewendet,
> - bei denen eine lokal fortgeschrittene oder metastasierte Erkrankung vorliegt oder eine Erkrankung, bei der eine chirurgische Resektion wahrscheinlich zu schwerer Morbidität führt, und

Quelle: [Vitrakvi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/vitrakvi-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004919; Fachinformation aktualisiert am 04/08/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-larotrectinib_sulfate-1 -->

## Sicherheitsaspekte

Bitte entnehmen Sie die Sicherheitsinformationen der Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Keine der zitierten Studien untersucht die multiple endokrine Neoplasie direkt mit Larotrectinib. Die mechanistische Verbindung ist indirekt, da MEN2 durch RET und nicht durch NTRK getrieben wird. Die Vorhersage bleibt daher eine Forschungsfrage.

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Prüfung, ob in NCI-MATCH Patienten mit MEN und NTRK-Fusion eingeschlossen wurden und welche Ergebnisse vorliegen
- Nachweis einer NTRK-Fusion als Voraussetzung für jede denkbare Anwendung
- Vergleich mit RET-selektiven Inhibitoren als mechanistisch passender Wirkstoffklasse
- Auswertung der Fachinformation zu Warnhinweisen und Gegenanzeigen
- Daten zum Wirkmechanismus (MOA) ergänzen

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-21 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-21 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Vitrakvi als Zitat ergänzt | Belegten Abschnitt ergänzt | [Vitrakvi — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/vitrakvi-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

