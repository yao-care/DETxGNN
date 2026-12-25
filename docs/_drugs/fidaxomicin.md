---
layout: default
title: Fidaxomicin
parent: Nur Modellvorhersage (L5)
nav_order: 196
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Fidaxomicin: vorhergesagte neue Indikation Staphylococcal Scalded Skin Syndrome (Evidenzstufe L5). Ursprüngliche Indikation: Clostridien-Infektionen"
monitor_inn: "FIDAXOMICIN"
predicted_indications: ["staphylococcal scalded skin syndrome", "bullous impetigo", "inhalational botulism", "impetigo", "toxin-mediated infectious botulism", "vulvovaginal candidiasis", "hordeolum", "staphylococcus aureus pneumonia", "punctate epithelial keratoconjunctivitis"]
---

# Fidaxomicin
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

## Fidaxomicin: Von Clostridien-Infektionen zum Staphylococcal Scalded Skin Syndrome
{: .text-alpha }

## Zusammenfassung

Fidaxomicin wurde ursprünglich zur Behandlung von Clostridien-Infektionen (insbesondere C.-difficile-assoziierter Durchfallerkrankungen) zugelassen.
Das TxGNN-Modell sagt voraus, dass es bei **Staphylococcal Scalded Skin Syndrome (SSSS)** wirksam sein könnte.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Clostridien-Infektionen |
| Vorhergesagte neue Indikation | Staphylococcal Scalded Skin Syndrome |
| TxGNN-Vorhersagewert | 0,9971 |
| Evidenzlevel | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut den Abschnitten „Mechanism of Action“ und „Microbiology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Fidaxomicin (inoffizielle Übersetzung): „Fidaxomicin ist ein antibakterieller Wirkstoff. […] Fidaxomicin ist ein Fermentationsprodukt, das aus dem Actinomyceten Dactylosporangium aurantiacum gewonnen wird. Fidaxomicin ist ein antibakterieller Wirkstoff aus der Gruppe der Makrolide, der die RNA-Synthese durch Bindung an RNA-Polymerasen hemmt. Fidaxomicin wirkt in vitro bakterizid gegen C. difficile und zeigt gegenüber C. difficile einen postantibiotischen Effekt von 6–10 Stunden.“ Englischer Originalwortlaut: "Fidaxomicin is an antibacterial drug. […] Fidaxomicin is a fermentation product obtained from the Actinomycete Dactylosporangium aurantiacum. Fidaxomicin is a macrolide antibacterial drug that inhibits RNA synthesis by binding to RNA polymerases. Fidaxomicin is bactericidal against C. difficile in vitro, and demonstrates a post-antibiotic effect vs. C. difficile of 6-10 hrs." ([DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb), Fassung vom 2024-10-16; abgerufen am 2026-11-19). Fidaxomicin ist ein schmalspektrales makrozyklisches Antibiotikum, das die bakterielle RNA-Polymerase hemmt. Seine Wirkung bei Clostridien-Infektionen ist belegt. Es zeigt zudem eine gewisse In-vitro-Aktivität gegen *Staphylococcus aureus*, den Erreger, dessen Exfoliativtoxine das SSSS auslösen.

Der Zusammenhang ist jedoch schwach. SSSS ist eine systemische, toxinvermittelte Erkrankung. Fidaxomicin wird nach oraler Gabe kaum resorbiert und erreicht daher nur minimale systemische Konzentrationen. Es ist zudem nicht in der Lage, bereits zirkulierende Toxine zu neutralisieren. Die Vorhersage ist deshalb mechanistisch nur eingeschränkt nachvollziehbar und durch keine klinischen Daten gestützt.

Weitere Vorhersagen des Modells (jeweils ebenfalls nur Modellprognose, Evidenzlevel L5, Empfehlung Hold):

| Rang | Vorhergesagte Indikation | Score | Einschätzung |
|---|---|---|---|
| 2 | Bullöses Impetigo | 0,9970 | Lokale Infektion; keine topische Formulierung, wirksame Standardtherapien vorhanden |
| 3 | Inhalatives Botulismus | 0,9969 | Toxinvermittelt; Standard sind Antitoxin und Supportivtherapie |
| 4 | Impetigo | 0,9968 | Wirksame topische Alternativen (z. B. Mupirocin) |
| 5 | Toxinvermittelter infektiöser Botulismus | 0,9966 | Theoretisch darmlokale Wirkung, aber keine Evidenz |
| 6 | Vulvovaginale Candidiasis | 0,9965 | Pilzinfektion; keine bekannte antimykotische Wirkung |
| 7 | Hordeolum | 0,9964 | Keine ophthalmische Formulierung |
| 8 | Staphylococcus-aureus-Pneumonie | 0,9921 | Vernachlässigbare Lungengewebeexposition |
| 9 | Punktförmige epitheliale Keratokonjunktivitis | 0,9902 | Spekulativ; keine Augendaten |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Für die Hauptvorhersage (SSSS) liegen derzeit keine Publikationen vor.

Für die Vorhersage „Staphylococcus-aureus-Pneumonie" wurde lediglich eine allgemeine Übersichtsarbeit gefunden, die keinen direkten Beleg für diese Anwendung liefert:

<!-- review:begin de-lic-20261106-fidaxomicin-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Hinweis: Die Zulassung ist als erloschen/aufgehoben geführt (Inhaber: Tillotts Pharma GmbH).“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-fidaxomicin-1 -->

| PMID | Jahr | Typ | Journal | Kernaussagen |
|------|-----|------|------|---------|
| [31634096](https://pubmed.ncbi.nlm.nih.gov/31634096/) | 2019 | Review | Journal of Hospital Medicine | Zusammenfassung wichtiger Literatur der Krankenhausmedizin; nennt Vancomycin oder Fidaxomicin als Erstlinientherapie bei C.-difficile-Infektion |

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002087 | Dificlir | fidaxomicin | Clostridium Infections | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-fidaxomicin-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Dificlir übernommen (EMA-Produktnummer EMEA/H/C/002087), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> DIFICLIR Filmtabletten werden angewendet zur Behandlung von Clostridioides-difficile-Infektionen (CDI), auch bekannt unter der Bezeichnung Clostridioides-difficile-assoziierte Diarrhö (CDAD), bei Erwachsenen, Kindern und Jugendlichen mit einem Körpergewicht von mindestens 12,5 kg (siehe Abschnitt 4.2 und 5.1).
> Offizielle Leitlinien zum angemessenen Gebrauch von Antibiotika sollten berücksichtigt werden.

Quelle: [Dificlir — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dificlir-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/002087; Fachinformation aktualisiert am 30/09/2024; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-fidaxomicin-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen:** Insgesamt wurden 79 Wechselwirkungen identifiziert. Auszug aus den zusammengestellten Daten:

- **Schwerwiegend (Major):** Vibrio-cholerae-Lebendimpfstoff (CVD 103-HgR)
- **Moderat:** Alpelisib, Apalutamid, Binimetinib, Picosulfat
- **Gering (Minor):** u. a. Nifedipin, Amiodaron, Diltiazem, Verapamil, Spironolacton, Clarithromycin, Erythromycin, Ciclosporin

Für Warnhinweise und Gegenanzeigen bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf dem Modell (Evidenzlevel L5) ohne Studien oder Publikationen. Die geringe systemische Resorption von Fidaxomicin und die toxinvermittelte Natur des SSSS sprechen gegen eine sinnvolle Anwendung.

<!-- review:begin de-lic-20261106-fidaxomicin-2 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die geringe systemische Resorption von Fidaxomicin und die toxinvermittelte Natur des SSSS sprechen gegen eine sinnvolle Anwendung. Zudem ist die deutsche Zulassung erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-fidaxomicin-2 -->

**Für ein Weiterkommen wären erforderlich:**
- Daten zum Wirkmechanismus (MOA)
- Fachinformation mit Warnhinweisen und Gegenanzeigen (derzeit blockierende Datenlücke für die Sicherheitsprüfung)
- Präklinische Daten zur Aktivität gegen *S. aureus* und zu Exfoliativtoxin-vermittelten Effekten
- Prüfung von Applikationsweg und Formulierung (systemische bzw. topische Verfügbarkeit)
- Klärung des aktuellen Zulassungs- und Vermarktungsstatus in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Hinweis: Die Zulassung ist als erloschen/aufgehoben geführt (Inhaber: Tillotts Pharma GmbH)“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-06 | Entfernt: „Zudem ist die deutsche Zulassung erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Dificid (fidaxomicin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd966338-c820-4270-b704-09ef75fa3ceb) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Dificlir als Zitat ergänzt | Belegten Abschnitt ergänzt | [Dificlir — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/dificlir-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

