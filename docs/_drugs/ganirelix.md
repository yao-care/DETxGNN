---
layout: default
title: Ganirelix
parent: Nur Modellvorhersage (L5)
nav_order: 206
evidence_level: L5
indication_count: 10
drugbank_id: DB06785
last_modified_at: 2026-12-25
description: "Ganirelix: vorhergesagte neue Indikation Hypertrichose (Evidenzstufe L5). Ursprüngliche Indikation: Assistierte Reproduktionstechniken"
monitor_inn: "GANIRELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial male-limited precocious puberty", "persistent fetal circulation syndrome", "aromatase excess syndrome", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Ganirelix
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

## Ganirelix: Von assistierter Reproduktion zu Hypertrichose
{: .text-alpha }

## Zusammenfassung

Ganirelix ist ein GnRH-Rezeptor-Antagonist, der ursprünglich in der assistierten Reproduktion eingesetzt wird, um bei der ovariellen Stimulation einen vorzeitigen Eisprung zu verhindern (Ovulationsinduktion, weibliche Infertilität).
Das TxGNN-Modell sagt als höchstbewertete neue Indikation **Hypertrichose** voraus.
Dafür liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor; die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Assistierte Reproduktionstechniken; Ovulationsinduktion; weibliche Infertilität |
| Vorhergesagte neue Indikation | Hypertrichose |
| TxGNN-Vorhersagewert | 0,9998 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Clinical Pharmacology“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Ganirelix (inoffizielle Übersetzung): „Die pulsatile Freisetzung von GnRH stimuliert die Synthese und Sekretion des luteinisierenden Hormons (LH) und des follikelstimulierenden Hormons (FSH). Die Frequenz der LH-Pulse in der mittleren und späten Follikelphase beträgt etwa 1 Puls pro Stunde. […] Ganirelixacetat wirkt durch kompetitive Blockade der GnRH-Rezeptoren auf den gonadotropen Zellen der Hypophyse und des nachgeschalteten Signaltransduktionswegs.“ Englischer Originalwortlaut: "The pulsatile release of GnRH stimulates the synthesis and secretion of luteinizing hormone (LH) and follicle-stimulating hormone (FSH). The frequency of LH pulses in the mid and late follicular phase is approximately 1 pulse per hour. […] Ganirelix acetate acts by competitively blocking the GnRH receptors on the pituitary gonadotroph and subsequent transduction pathway." ([DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1), Fassung vom 2026-10-16; abgerufen am 2026-11-19). Aus der Pharmakologie ist bekannt: Ganirelix ist ein Peptid-Antagonist am GnRH-Rezeptor (GNRHR). Er unterdrückt LH und FSH und damit die nachgeschaltete Bildung von Sexualsteroiden. In der Reproduktionsmedizin wird dies genutzt, um einen vorzeitigen LH-Anstieg zu verhindern.

Der Zusammenhang zur vorhergesagten Indikation ist **schwach**. Hypertrichose ist im Gegensatz zum Hirsutismus in der Regel nicht androgengetrieben. Ein Nutzen durch Unterdrückung der Hypophysen-Gonaden-Achse ist daher mechanistisch kaum zu begründen. Der hohe Wert stammt vom TxGNN-Modell (Deep Learning) und spiegelt vermutlich eher vom Modell gelernte Ähnlichkeiten zwischen verwandten Erkrankungen (haarbezogene Phänotypen) wider als biologische Evidenz oder Pharmakologie.

Auch die weiteren Top-10-Vorhersagen sind überwiegend nicht plausibel (z. B. Ambras-Syndrom, Dandy-Walker-Syndrom, Haarschaftanomalien, persistierender fetaler Kreislauf). Mechanistisch nachvollziehbar, aber unbelegt sind nur wenige Kandidaten, die als Forschungsfragen gelten:

- **Zentrale Pubertas praecox:** Die Hemmung der GnRH-Achse ist kohärent. Standard sind jedoch GnRH-Agonisten; Ganirelix hat eine kurze Halbwertszeit, wird täglich injiziert, und es gibt keine pädiatrischen Daten.
- **Familiäre männlich-limitierte Pubertas praecox:** Ursache sind aktivierende LHCGR-Mutationen, unabhängig von GnRH. Ein Effekt wäre allenfalls bei sekundärer zentraler Aktivierung zu erwarten.
- **Aromatase-Exzess-Syndrom:** Ursache ist eine periphere Aromataseaktivität; Aromatasehemmer sind die direkte Therapie. Eine Rolle von Ganirelix ist spekulativ.

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/000274 | Orgalutran | ganirelix | Reproductive Techniques, Assisted; Ovulation Induction; Infertility, Female | Gültig |
| EMEA/H/C/005641 | Ganirelix Gedeon Richter | ganirelix acetate | Reproductive Techniques, Assisted; Ovulation Induction; Infertility, Female | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

---

<!-- review:begin de-lsmpc-20261225-ganirelix-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Ganirelix Gedeon Richter übernommen (EMA-Produktnummer EMEA/H/C/005641), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Ganirelix Gedeon Richter wird angewendet zur Vermeidung eines vorzeitigen LH (Luteinisierendes Hormon)-Anstieges bei Frauen, die sich einer kontrollierten ovariellen Hyperstimulation (COH) im Rahmen einer assistierten Reproduktionstechnik (ART) unterziehen.
> In klinischen Studien wurde Ganirelix mit rekombinantem humanem follikelstimulierendem Hormon (FSH) oder Corifollitropin alfa, dem langwirkenden Follikelstimulans, verwendet.

Quelle: [Ganirelix Gedeon Richter — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ganirelix-gedeon-richter-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/005641; Fachinformation aktualisiert am 11/11/2026; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-ganirelix-1 -->

## Sicherheitsaspekte

**Arzneimittelwechselwirkungen** (mittlerer Schweregrad laut DDInter):
- Gonadorelin
- Choriongonadotropin (human)
- Menotropin
- Triptorelin
- Follitropin
- Urofollitropin

Für weitere Sicherheitsinformationen (Warnhinweise, Gegenanzeigen) ist die Fachinformation heranzuziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage für Hypertrichose beruht ausschließlich auf einem Modellwert (L5) ohne Studien oder Literatur, und der mechanistische Zusammenhang ist schwach.

<!-- review:begin de-lic-20261106-ganirelix-1 -->

> **Prüfkorrektur (2026-11-06)**: Ursprünglich stand hier: „Die Vorhersage für Hypertrichose beruht ausschließlich auf einem Modellwert (L5) ohne Studien oder Literatur, und der mechanistische Zusammenhang ist schwach. Zudem sind beide deutschen Zulassungen erloschen.“ Entfernt: Die Aussage, die Zulassungen seien erloschen, widerrufen oder ungültig, stimmte nicht mit den Zulassungsdaten überein (EMA-Daten zu zentral zugelassenen Arzneimitteln, Stand 2026-11-06). Die aktuelle Zahl und der Status der Zulassungen stehen in der Schnellübersicht und in der Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261106-ganirelix-1 -->

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da die Sicherheitsdaten derzeit lückenhaft sind und eine Sicherheitsprüfung blockieren
- Ergänzung detaillierter Wirkmechanismus-Daten (z. B. aus DrugBank)
- Fachliche Prüfung, ob die mechanistisch plausibleren Kandidaten (insbesondere zentrale Pubertas praecox) als Forschungsfrage weiterverfolgt werden sollen, inklusive Klärung pädiatrischer Daten und Applikationsform
- Klärung der Zulassungs- und Verfügbarkeitssituation in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-06 | Entfernt: „Zudem sind beide deutschen Zulassungen erloschen“ | Korrigiert (überarbeitet am 2026-11-24; frühere Fassung im Protokoll erhalten) | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Fyremadel (ganirelix acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f0908b5-3551-47fd-95f7-3669b0dff7f1) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Ganirelix Gedeon Richter als Zitat ergänzt | Belegten Abschnitt ergänzt | [Ganirelix Gedeon Richter — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/ganirelix-gedeon-richter-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

