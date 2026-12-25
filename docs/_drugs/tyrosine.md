---
layout: default
title: Tyrosine
parent: Nur Modellvorhersage (L5)
nav_order: 487
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tyrosine: vorhergesagte neue Indikation Cauda-equina-Syndrom (Evidenzstufe L5). Zentrale EU-Zulassungen (EMA): 1 (gültig: 1)"
monitor_inn: "tyrosine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "angle-closure glaucoma", "hyperthyroidism", "postural orthostatic tachycardia syndrome", "hyperthyroxinemia", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "traumatic glaucoma", "aqueous misdirection", "neovascular glaucoma"]
---

# Tyrosine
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

## Tyrosin: Von der Ahornsirupkrankheit zum Cauda-equina-Syndrom
{: .text-alpha }

## Zusammenfassung in einem Satz

Tyrosin ist eine Aminosäure, die in Europa als Maapliv für die Behandlung der Ahornsirupkrankheit (Maple Syrup Urine Disease) zugelassen wurde. Das TxGNN-Modell (Deep Learning) sagt für den ranghöchsten Kandidaten, das **Cauda-equina-Syndrom**, eine mögliche Wirksamkeit voraus. Dafür liegen **keine klinischen Studien** und **keine Publikationen** vor; der Score stammt vom TxGNN-Modell (Deep Learning) und kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen gelernt hat, nicht biologische Evidenz.

<!-- review:begin de-lic-20261201y-tyrosine-3 -->

> **Prüfhinweis (2026-12-01)**: Die hier genannte ursprüngliche Indikation ist das Anwendungsgebiet eines Mehrkomponentenpräparats (Maapliv), in dem Tyrosine nur ein Bestandteil ist, und keine zugelassene Indikation des Wirkstoffs selbst (siehe Kurzübersicht). Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201y-tyrosine-3 -->

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | In den lokalen Daten nicht erfasst |
| Vorhergesagte neue Indikation | Cauda-equina-Syndrom |
| TxGNN-Vorhersagewert | 0,9977 |
| Evidenzniveau | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

<!-- review:begin de-lic-20261201y-tyrosine-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Ursprüngliche Indikation / Ahornsirupkrankheit (Maple Syrup Urine Disease)“ Der bisherige Text war das Anwendungsgebiet eines Mehrkomponentenpräparats (Maapliv), in dem Tyrosine nur ein Bestandteil ist; in den lokalen Daten gibt es kein eigenes Präparat dieses Wirkstoffs mit Indikationstext. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201y-tyrosine-1 -->

---

## Warum ist diese Vorhersage plausibel?

Zum Wirkmechanismus liegen in den für diesen Bericht zusammengestellten Daten derzeit keine detaillierten Angaben vor. Bekannt ist, dass Tyrosin eine Aminosäure und Vorstufe der Katecholamine (Dopamin, Noradrenalin) sowie der Schilddrüsenhormone ist.

Für das Cauda-equina-Syndrom, eine kompressive Schädigung der lumbosakralen Nervenwurzeln, die meist strukturell und chirurgisch behandelt wird, ist **kein nachvollziehbarer mechanistischer Zusammenhang** erkennbar. Der hohe TxGNN-Wert ist eine rein graphbasierte Vorhersage. Eine Ähnlichkeit zur ursprünglichen Indikation (Stoffwechselerkrankung) wurde bisher nicht bewertet.

Auch die übrigen Kandidaten sind schwach begründet:

| Rang | Vorhergesagte Indikation | Score | Evidenzniveau | Einschätzung |
|---|---|---|---|---|
| 2 | Neurogene Blase (veraltete Bezeichnung) | 0,9955 | L5 | Katecholamine beeinflussen theoretisch den Blasentonus, kein direkter Beleg; die Krankheitsbezeichnung ist veraltet, die Zuordnung unzuverlässig |
| 3 | Engwinkelglaukom | 0,9954 | L5 | Nur assoziative Literatur (z. B. veränderte Plasma-Aminosäuren), kein therapeutischer Effekt belegt |
| 4 | Hyperthyreose | 0,9951 | L5 | Tyrosin ist Substrat der Hormonsynthese, die Erkrankung beruht aber auf Hormonüberschuss; Supplementierung wäre eher kontraproduktiv |
| 5 | Posturales orthostatisches Tachykardiesyndrom (POTS) | 0,9946 | L5 | Nur ein Fallbericht zu einem Tyrosinhydroxylase-Hemmer (wirkt entgegengesetzt zu Tyrosin) |
| 6 | Hyperthyroxinämie | 0,9946 | L5 | Kein therapeutischer Ansatz für eine Supplementierung |
| 7 | Schilddrüsenhormonresistenz (THRB-Mutation) | 0,9940 | L5 | Rezeptordefekt; mehr Vorstufe korrigiert diesen nicht |
| 8 | Traumatisches Glaukom | 0,9935 | L5 | Keine tyrosinspezifischen Befunde |
| 9 | Aqueous Misdirection | 0,9935 | L5 | Anatomische Störung, kein Mechanismus erkennbar |
| 10 | Neovaskuläres Glaukom | 0,9932 | L5 | VEGF-getrieben, kein Bezug zu Tyrosin |

---

## Klinische Studienevidenz

Für das Cauda-equina-Syndrom sind derzeit keine zugehörigen klinischen Studien registriert.

Zur Einordnung: Bei den weiteren Kandidaten findet sich nur eine Studie, bei der Hyperthyreose:

| Studiennummer | Phase | Status | Teilnehmerzahl | Kernaussagen |
|---------|------|------|------|---------|
| [NCT06264544](https://clinicaltrials.gov/study/NCT06264544) | Nicht zutreffend | Noch nicht rekrutierend | 150 | Randomisierte, doppelblinde, placebokontrollierte Studie zu einem Zink-, Selen- und L-Tyrosin-Präparat zur Prävention einer Thyreotoxikose bei Personen mit SEPP1-Polymorphismus. Tyrosin ist nicht die allein getestete Intervention, daher kein direkter Beleg. |

---

## Literaturevidenz

Für das Cauda-equina-Syndrom liegt derzeit keine zugehörige Literatur vor.

Zur Einordnung die relevantesten Treffer bei weiteren Kandidaten (alle ohne direkten Beleg für Tyrosin):

<!-- review:begin de-lic-20261106-tyrosine-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Diese Zulassung (Inhaber: Recordati Rare Diseases) ist erloschen; eine gültige Zulassung besteht derzeit nicht.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-tyrosine-1 -->

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [39063020](https://pubmed.ncbi.nlm.nih.gov/39063020/) | 2024 | Fallbericht | Int J Mol Sci | Stressbedingtes chronisches Erschöpfungssyndrom, Ansprechen auf Alpha-Methyl-p-Tyrosin (Tyrosinhydroxylase-Hemmer); nicht POTS-spezifisch, wirkt entgegengesetzt zu Tyrosin |
| [42812246](https://pubmed.ncbi.nlm.nih.gov/42812246/) | 2026 | Kohortenstudie | Front Med | Veränderungen der Plasma-Aminosäuren bei frühem primärem Engwinkelglaukom, assoziativ; kein therapeutischer Effekt von Tyrosin gezeigt |
| [36848916](https://pubmed.ncbi.nlm.nih.gov/36848916/) | 2023 | Review | Lancet Diabetes Endocrinol | Übersicht zu Ursachen, Diagnostik und Therapie der Hyperthyreose |
| [10579356](https://pubmed.ncbi.nlm.nih.gov/10579356/) | 1999 | Präklinisch | Endocrinology | Neue Mutationen im Schilddrüsenhormonrezeptor beta bei Hormonresistenz; ohne Tyrosin-Intervention |
| [35087972](https://pubmed.ncbi.nlm.nih.gov/35087972/) | 2021 | Review | Rom J Ophthalmol | Übersicht zu Ätiopathogenese und Therapie des neovaskulären Glaukoms |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/005557 | Maapliv | glycine,L-alanine,L-arginine,L-aspartic acid,L-cysteine hydrochloride monohydrate,L-histi… | Maple Syrup Urine Disease | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-tyrosine-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Maapliv übernommen (EMA-Produktnummer EMEA/H/C/005557), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Maapliv wird ab Geburt angewendet bei Patienten mit Ahornsirupkrankheit (MSUD) im Falle einer Episode akuter Dekompensation, falls orale und enterale Präparate ohne verzweigtkettige Aminosäuren (BCAA-freie Formeln) nicht in Frage kommen.

Quelle: [Maapliv — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/maapliv-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005557; Fachinformation aktualisiert am 30/09/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-tyrosine-1 -->

## Sicherheitsaspekte

Für Sicherheitsinformationen beachten Sie bitte die Fachinformation. Eine Wechselwirkungsabfrage ergab keine Treffer.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Das Cauda-equina-Syndrom beruht allein auf einer Graphvorhersage (L5) ohne Studien, Literatur oder erkennbaren mechanistischen Zusammenhang. Auch für die übrigen neun Kandidaten fehlt tragfähige Evidenz; bei POTS (L4) stützt sich die Einstufung nur auf einen Fallbericht mit einem gegenläufig wirkenden Wirkstoff.

**Für ein Weiterverfolgen sind folgende Schritte nötig:**
- Beschaffung und Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da die Sicherheitsprüfung sonst nicht fortgesetzt werden kann
- Ergänzung der Wirkmechanismus-Daten (MOA), z. B. über DrugBank
- Prüfung, ob ein biologisch plausibler Mechanismus für eine der Indikationen (z. B. neurogene Blase mit aktueller Krankheitsdefinition) besteht, bevor Studien geplant werden
- Bewertung der Ähnlichkeit zur ursprünglichen Indikation und der Anwendungswege (derzeit ausstehend)

<!-- review:begin de-lic-20261106-tyrosine-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Klärung des erloschenen Zulassungsstatus in Deutschland / Prüfung, ob ein biologisch plausibler Mechanismus für eine der Indikationen (z.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-tyrosine-2 -->

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Diese Zulassung (Inhaber: Recordati Rare Diseases) ist erloschen; eine gültige Zulassung besteht derzeit nicht“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Klärung des erloschenen Zulassungsstatus in Deutschland“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | Ursprüngliche Indikation: «Ahornsirupkrankheit (Maple Syrup Urine D» → «In den lokalen Daten nicht erfasst» | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | description: «Ahornsirupkrankheit (Maple Syrup Urine D» → «In den lokalen Daten nicht erfasst» | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | note: Tyrosin ist eine Aminosäure, die in Euro | Hinweis ergänzt | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Maapliv als Zitat ergänzt | Belegten Abschnitt ergänzt | [Maapliv — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/maapliv-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

