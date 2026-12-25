---
layout: default
title: Imiquimod
parent: Nur Modellvorhersage (L5)
nav_order: 236
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Imiquimod: vorhergesagte neue Indikation Prämalignes Neoplasma (pre-malignant neoplasm) (Evidenzstufe L5). Ursprüngliche Indikation: Condylomata acuminata, Keratose, aktinische Keratose…"
monitor_inn: "IMIQUIMOD"
predicted_indications: ["pre-malignant neoplasm", "benign neoplasm of buccal mucosa", "cervical neuroblastoma", "odontogenic cyst", "benign neoplasm of tongue", "nasopharyngeal teratoma", "cystic neoplasm", "inner ear neoplasm", "neoplasm of major salivary gland", "schwannoma of jugular foramen"]
---

# Imiquimod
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

## Imiquimod: Von aktinischer Keratose zu Prämalignes Neoplasma
{: .text-alpha }

## Zusammenfassung

Imiquimod ist ein topisch angewendeter Immunmodulator, der ursprünglich zur Behandlung von Feigwarzen (Condylomata acuminata), aktinischer Keratose und Basalzellkarzinom zugelassen war.
Das TxGNN-Modell sagt voraus, dass er bei **prämalignen Neoplasien** wirksam sein könnte.
Dafür liegen derzeit **2 klinische Studien** (beide klein bzw. vorzeitig beendet) und **9 Publikationen** vor, darunter zwei Cochrane-Reviews.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Condylomata acuminata, Keratose, aktinische Keratose, Basalzellkarzinom |
| Vorhergesagte neue Indikation | Prämalignes Neoplasma (pre-malignant neoplasm) |
| TxGNN-Vorhersagewert | 0,9992 |
| Evidenzniveau | L5 (laut Bewertung der Datenzusammenstellung; siehe Hinweis unten) |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Proceed with Guardrails |

**Hinweis zur Evidenzstufe:** Die Datenzusammenstellung ordnet L1 zu. Strikt nach den Regeln (≥2 abgeschlossene Phase-3-RCTs) ist L1 jedoch nicht erfüllt: Es gibt nur eine abgeschlossene, einarmige Phase-3-Studie (n = 20) und eine vorzeitig abgebrochene Phase-3-RCT (n = 9). Die Evidenz ist daher konservativ eher als L3 (Reviews, Fallberichte) einzustufen.

---

## Warum ist diese Vorhersage plausibel?

Imiquimod ist ein Agonist des Toll-like-Rezeptors 7 (TLR7). Er löst lokal eine angeborene und adaptive Immunantwort gegen Tumorzellen aus (u. a. Interferon-alpha, TNF-alpha, IL-12). Laut ChEMBL (EMBL-EBI) ist für Imiquimod folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Toll-like-Rezeptor-7-Agonist“. Englischer Originalwortlaut: "Toll-like receptor 7 agonist" ([ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282), CC BY-SA 3.0; abgerufen am 2026-12-01).

Die aktinische Keratose, eine der ursprünglichen Indikationen, ist selbst eine prämaligne Hautläsion. Es ist daher naheliegend, dass dieselbe immunvermittelte Abräumung auch bei intraepithelialen Neoplasien von Zervix, Vulva, Anus und Penis wirkt. Diese sind häufig HPV-assoziiert, und Imiquimod ist bereits bei HPV-bedingten Läsionen (Feigwarzen) etabliert.

---

## Evidenz aus klinischen Studien

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT00175643](https://clinicaltrials.gov/study/NCT00175643) | Phase 3 | Abgeschlossen | 20 | Offene Studie zu Imiquimod 5 % Creme (3×/Woche, 1–2 Zyklen) bei aktinischen Keratosen im Kopfbereich; untersucht die Wirkdauer. Klein und überlappt mit der bestehenden Indikation. |
| [NCT02329171](https://clinicaltrials.gov/study/NCT02329171) | Phase 3 | Abgebrochen | 9 | Randomisierte Studie zu topischem Imiquimod bei hochgradiger zervikaler intraepithelialer Neoplasie (CIN 2–3) als nicht-invasive Alternative zur Schlingenexzision. Wegen sehr geringer Teilnehmerzahl nicht aussagekräftig. |

---

## Literaturevidenz

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [23235673](https://pubmed.ncbi.nlm.nih.gov/23235673/) | 2012 | Systematischer Review (Cochrane) | Cochrane Database Syst Rev | Interventionen bei analer intraepithelialer Neoplasie, einer prämalignen HPV-assoziierten Läsion |
| [21491403](https://pubmed.ncbi.nlm.nih.gov/21491403/) | 2011 | Systematischer Review (Cochrane) | Cochrane Database Syst Rev | Medikamentöse Therapien bei hochgradiger vulvärer intraepithelialer Neoplasie |
| [26516853](https://pubmed.ncbi.nlm.nih.gov/26516853/) | 2015 | Review | Int J Mol Sci | Kombinationstherapien mit photodynamischer Therapie bei nicht-melanozytärem Hautkrebs |
| [15584683](https://pubmed.ncbi.nlm.nih.gov/15584683/) | 2004 | Review | Semin Cutan Med Surg | Topische Strategien (u. a. Imiquimod) bei nicht-melanozytärem Hautkrebs und Vorstufen |
| [20505896](https://pubmed.ncbi.nlm.nih.gov/20505896/) | 2010 | Review | Skin Therapy Lett | Aktuelles Management aktinischer Keratosen als prämaligne Läsionen |
| [30284955](https://pubmed.ncbi.nlm.nih.gov/30284955/) | 2019 | Fallbericht | Int J STD AIDS | Erfolgreiche Behandlung einer hochgradigen vulvären intraepithelialen Neoplasie mit Imiquimod 5 % bei einer Nierentransplantierten |
| [15601490](https://pubmed.ncbi.nlm.nih.gov/15601490/) | 2004 | Fallbericht | Int J STD AIDS | Bowenoide Papulose des Penis erfolgreich mit Imiquimod 5 % behandelt |
| [29500135](https://pubmed.ncbi.nlm.nih.gov/29500135/) | 2018 | Präklinisch | Urol Oncol | Pharmakokinetik von TLR7-Agonisten im Rattenmodell (Blasenkrebs-Forschung) |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000179 | Aldara | imiquimod | Condylomata Acuminata; Keratosis; Keratosis, Actinic; Carcinoma, Basal Cell | Gültig |
| EMEA/H/C/002387 | Zyclara | imiquimod | Keratosis; Keratosis, Actinic | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber der erfassten Zulassungen laut EMA-Daten: Viatris Healthcare Limited.

<!-- review:begin de-lic-20261201s-imiquimod-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Beide Zulassungen (Inhaber: Viatris Healthcare Limited) sind gültig; das Arzneimittel ist im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-imiquimod-1 -->

---

<!-- review:begin de-lsmpc-20261225-imiquimod-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Aldara übernommen (EMA-Produktnummer EMEA/H/C/000179), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Imiquimod-Creme ist bestimmt für die topische Behandlung von:
> • Äußerlichen Feigwarzen im Genital- und Perianalbereich (Condylomata acuminata) bei Erwachsenen
> • Kleinen superfiziellen Basalzellkarzinomen (sBCC) bei Erwachsenen
> • Klinisch typischen, nicht hyperkeratotischen, nicht hypertrophen aktinischen Keratosen (AKs) im Gesicht oder auf der Kopfhaut bei immunkompetenten Erwachsenen, wenn die Größe oder die Anzahl der Läsionen die Wirksamkeit und/oder die Akzeptanz einer Kryotherapie begrenzen und andere topische Behandlungsmöglichkeiten kontraindiziert oder weniger geeignet sind.

Quelle: [Aldara — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/aldara-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/000179; Fachinformation aktualisiert am 18/07/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-imiquimod-1 -->

## Sicherheitsaspekte

- **Kontraindikationen aus dem Wissensgraphen (keine Packungsbeilagen-Angaben):** Photoparoxysmale Reaktion, Lichtüberempfindlichkeit, Autoimmunerkrankungen, Graft-versus-Host-Erkrankung, Sonnenbrand.
- **Wechselwirkungen:** Es wurden 59 mögliche Wechselwirkungen erfasst, jeweils ohne Schweregradeinstufung. Beispiele: Warfarin, Clopidogrel, Acetylsalicylsäure, Prednison, Prednisolon, Budesonid, Simvastatin, Omeprazol, Morphin, Hydroxychloroquin.
- **Hinweise aus der Literatur:** Fallberichte beschreiben unter Imiquimod eine maligne Konversion oraler Papillomatose, einen Lichen planopilaris sowie ein Erythema multiforme.

Für Warnhinweise und Kontraindikationen siehe die Fachinformation.

---

## Fazit und nächste Schritte

**Entscheidung: Proceed with Guardrails**

**Begründung:**
Der Wirkmechanismus passt gut zu prämalignen Epithelläsionen, und es gibt Cochrane-Reviews sowie Fallberichte zu intraepithelialen Neoplasien. Die Studienlage ist jedoch dünn (eine kleine einarmige Studie, eine abgebrochene RCT mit 9 Teilnehmern).

<!-- review:begin de-lic-20261201s-imiquimod-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Die Studienlage ist jedoch dünn (eine kleine einarmige Studie, eine abgebrochene RCT mit 9 Teilnehmern); in Deutschland ist das Arzneimittel im Handel (2 von 2 Zulassungen gültig).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-imiquimod-2 -->

**Für das weitere Vorgehen erforderlich:**
- Auswertung der Fachinformation (Warnhinweise, Kontraindikationen), da diese Daten fehlen und die Sicherheitsprüfung bislang blockieren
- Detaillierte Mechanismusdaten aus der Arzneimitteldatenbank
- Adäquat gepowerte, randomisierte Studien zu CIN, VIN oder AIN
- Klärung des Zulassungsstatus und der verfügbaren Darreichungsformen
- Prüfung der Wechselwirkungen mit klinischer Schweregradeinstufung
- Sicherheitsüberwachung bei Photosensibilität, Autoimmunerkrankungen und Immunsuppression

**Weitere Vorhersagen (Kurzüberblick):** Für „benign neoplasm of buccal mucosa" und „odontogenic cyst" (Evidenz L3) besteht lediglich Forschungsbedarf. Die Indikationen „cervical neuroblastoma", „nasopharyngeal teratoma", „neoplasm of major salivary gland", „schwannoma of jugular foramen", „benign neoplasm of tongue", „cystic neoplasm" und „inner ear neoplasm" werden mangels Evidenz mit Hold bewertet.

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-12-01 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-12-01; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL1282 (imiquimod): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1282) |
| 2026-12-01 | „Beide Zulassungen (Viatris) gültig; im Handel“ → Inhaber Viatris Healthcare Limited | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Studienlage dünn …; im Handel (2 von 2 gültig)“ → nur Studienlage | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Aldara als Zitat ergänzt | Belegten Abschnitt ergänzt | [Aldara — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/aldara-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

