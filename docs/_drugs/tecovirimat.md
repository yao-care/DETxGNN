---
layout: default
title: Tecovirimat
parent: Nur Modellvorhersage (L5)
nav_order: 447
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tecovirimat: vorhergesagte neue Indikation Hordeolum (Gerstenkorn) (Evidenzstufe L5). Ursprüngliche Indikation: Pockeninfektionen, Kuhpocken, Affenpocken (Mpox), Vakzinia, Pocken"
monitor_inn: "TECOVIRIMAT"
predicted_indications: ["hordeolum", "vibrio infectious disease", "Klebsiella infectious disease", "noma", "coinfection", "arbovirus infection", "equine infectious anemia", "idiopathic recurrent and disabling cutaneous herpes", "Astroviridae infectious disease", "Arterivirus infectious disease"]
---

# Tecovirimat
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

## Tecovirimat: Von Pockeninfektionen zu Hordeolum
{: .text-alpha }

## Zusammenfassung

Tecovirimat ist ein antivirales Arzneimittel, das ursprünglich zur Behandlung von Pockeninfektionen (Orthopockenviren) eingesetzt wird, darunter Pocken, Affenpocken (Mpox), Kuhpocken und Vakziniainfektionen. Das TxGNN-Modell sagt eine mögliche Wirksamkeit bei **Hordeolum (Gerstenkorn)** voraus. Dafür liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor, und ein plausibler biologischer Zusammenhang ist nicht erkennbar.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Pockeninfektionen, Kuhpocken, Affenpocken (Mpox), Vakzinia, Pocken |
| Vorhergesagte neue Indikation | Hordeolum (Gerstenkorn) |
| TxGNN-Vorhersagewert | 0,9966 |
| Evidenzgrad | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage (nicht) plausibel?

Laut ChEMBL (EMBL-EBI) ist für Tecovirimat folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Hemmer der Hüllphospholipase OPG057“. Englischer Originalwortlaut: "Envelope phospholipase OPG057 inhibitor" ([ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073), CC BY-SA 3.0; abgerufen am 2026-11-19). Nach bekanntem Stand hemmt Tecovirimat das Hüllprotein VP37 (p37) von Orthopockenviren, das für die Umhüllung und Freisetzung der Viruspartikel erforderlich ist. Seine Wirksamkeit ist auf diese Virusgruppe ausgerichtet.

Ein Hordeolum ist dagegen in der Regel eine lokalisierte bakterielle Infektion einer Lidranddrüse, meist durch Staphylokokken. Bakterien besitzen kein VP37-Ziel. Der hohe TxGNN-Wert scheint daher ein rein graphbasiertes Ergebnis ohne biologische Stützung zu sein.

Auch die übrigen Vorhersagen mit den höchsten Rängen (Vibrio-, Klebsiella-Infektionen, Noma, Arbovirus-Infektionen, equine infektiöse Anämie, Herpes, Astrovirus- und Arterivirus-Infektionen) zeigen keinen mechanistischen Bezug und keine Evidenz. Die einzige Vorhersage mit Literatur ist „Koinfektion“ (Rang 5). Dabei handelt es sich aber um eine unspezifische Kategorie: Die Publikationen betreffen Mpox bei Koinfektion, vor allem mit HIV, also die bereits bestehende Indikation und keine neue.

---

## Klinische Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literatur

Für Hordeolum liegt derzeit keine zugehörige Literatur vor.

Zur Einordnung: Für die Vorhersage „Koinfektion“ (Rang 5) wurden 20 Publikationen gefunden, überwiegend Fallberichte und Übersichtsarbeiten zu Mpox bei Koinfektion, z. B. mit HIV, Syphilis oder Varizella-Zoster-Virus. Eine Auswahl:

| PMID | Jahr | Typ | Journal | Kernaussage |
|------|-----|------|------|---------|
| [37287302](https://pubmed.ncbi.nlm.nih.gov/37287302/) | 2023 | Review | Current Drug Metabolism | Stoffwechselwege der Mpox-Therapeutika bei Mono- und Koinfektion mit HIV oder SARS-CoV-2; relevant für Wechselwirkungen, kein Wirksamkeitsnachweis |
| [40681794](https://pubmed.ncbi.nlm.nih.gov/40681794/) | 2025 | Systematische Übersicht | Archives of Virology | Klinik, Diagnose und Management von Mpox/VZV-Koinfektionen |
| [37368464](https://pubmed.ncbi.nlm.nih.gov/37368464/) | 2023 | Review | Expert Opinion on Therapeutic Targets | Mögliche Therapieziele bei Mpox, u. a. Tecovirimat |
| [40573344](https://pubmed.ncbi.nlm.nih.gov/40573344/) | 2025 | Review | Viruses | Umfassende Übersicht zu Mpox 2022–2025: Komplikationen, Übertragung, Diagnose, Therapie |
| [40018986](https://pubmed.ncbi.nlm.nih.gov/40018986/) | 2025 | Review | Current Opinion in HIV and AIDS | Mpox bei Menschen mit HIV; schwerere Verläufe bei niedriger CD4-Zahl |
| [36653042](https://pubmed.ncbi.nlm.nih.gov/36653042/) | 2023 | Fallbericht | BMJ Case Reports | Mpox-assoziierte Proktitis mit Rektumperforation, Behandlung u. a. mit Tecovirimat |
| [37394761](https://pubmed.ncbi.nlm.nih.gov/37394761/) | 2023 | Fallbericht | Journal of Medical Virology | Schwere Weichteilinfektion bei Mpox/HIV, behandelt mit Vaccinia-Immunglobulin und intravenösem Tecovirimat |
| [39447209](https://pubmed.ncbi.nlm.nih.gov/39447209/) | 2024 | Fallbericht | Emerging Infectious Diseases | Disseminierte Mpox bei HIV/HBV-Koinfektion, günstiger Verlauf nach 90 Tagen Tecovirimat |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005248 | Tecovirimat SIGA | tecovirimat | Poxviridae Infections; Cowpox; Monkeypox; Vaccinia; Smallpox | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-tecovirimat-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Der Status dieser Zulassung ist gültig; aktuell besteht 1 gültige Zulassung von 1.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-tecovirimat-2 -->

---

<!-- review:begin de-lsmpc-20261225-tecovirimat-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Tecovirimat SIGA übernommen (EMA-Produktnummer EMEA/H/C/005248), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Tecovirimat SIGA ist zur Behandlung der folgenden Virusinfektionen bei Erwachsenen und Kindern mit einem Körpergewicht von mindestens 13 kg angezeigt:
> o Pocken o Kuhpocken

Quelle: [Tecovirimat SIGA — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/tecovirimat-siga-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005248; Fachinformation aktualisiert am 17/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-tecovirimat-1 -->

## Sicherheitsaspekte

Für die Sicherheit siehe bitte die Fachinformation. Zu Wechselwirkungen wurden in den zusammengestellten Daten keine Einträge gefunden.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Für Hordeolum gibt es weder klinische Studien noch Literatur, und es besteht kein plausibler Mechanismus: Tecovirimat wirkt spezifisch auf Orthopockenviren, während ein Hordeolum meist bakteriell bedingt ist. Der hohe TxGNN-Wert allein (Evidenzgrad L5) reicht nicht aus. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-tecovirimat-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „In Deutschland ist das Arzneimittel derzeit im Handel (1 gültige Zulassung von 1).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-tecovirimat-1 -->

**Um weiterzugehen, wird Folgendes benötigt:**
- Fachinformation des BfArM mit Warnhinweisen und Gegenanzeigen (derzeit blockierende Datenlücke für das Sicherheitsscreening)
- Daten zum Wirkmechanismus aus DrugBank
- Belastbare Hinweise auf antibakterielle oder entzündungshemmende Aktivität, z. B. präklinische In-vitro-Daten, bevor eine weitere Prüfung sinnvoll ist
- Prüfung der Darreichungsform und Applikationsroute, da für ein Hordeolum eine topische Anwendung zu erwarten wäre
- Falls Interesse an einer Weiterverfolgung besteht, wäre die Prüfung virologisch plausiblerer Indikationen (z. B. weitere Orthopockenvirus-Erkrankungen) sinnvoller als die Hordeolum-Vorhersage

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL1257073 (tecovirimat): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257073) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „Zulassung(en) gültig / im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Tecovirimat SIGA als Zitat ergänzt | Belegten Abschnitt ergänzt | [Tecovirimat SIGA — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/tecovirimat-siga-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

