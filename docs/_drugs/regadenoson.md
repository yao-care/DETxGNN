---
layout: default
title: Regadenoson
parent: Nur Modellvorhersage (L5)
nav_order: 387
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Regadenoson: vorhergesagte neue Indikation Anaphylaxie (Evidenzstufe L5). Ursprüngliche Indikation: Myokardperfusionsbildgebung"
monitor_inn: "REGADENOSON"
predicted_indications: ["anaphylaxis", "food-dependent exercise-induced anaphylaxis", "esotropia", "pseudoallergy"]
---

# Regadenoson
{: .fs-9 }

Evidenzniveau: **L5** | Vorhergesagte Indikationen: **4** 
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

## Regadenoson: Von der Myokardperfusionsbildgebung zur Anaphylaxie
{: .text-alpha }

## Zusammenfassung

Regadenoson ist ein selektiver A2A-Adenosinrezeptor-Agonist und wird als diagnostisches Mittel für die Myokardperfusionsbildgebung (MPI) eingesetzt.
Das TxGNN-Modell sagt voraus, dass es bei **Anaphylaxie** wirksam sein könnte.
Für diese Richtung liegen derzeit **keine klinischen Studien** und **keine Publikationen** vor, die Vorhersage beruht allein auf dem Modell.

---

## Schnellübersicht

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Myokardperfusionsbildgebung |
| Vorhergesagte neue Indikation | Anaphylaxie |
| TxGNN-Vorhersagewert | 0,9985 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 1 von 1) |
| Anzahl der Zulassungen | 1 (gültig: 1) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut dem Abschnitt „Mechanism of Action“ der von der US-amerikanischen FDA genehmigten Fachinformation (Prescribing Information) für Regadenoson (inoffizielle Übersetzung): „Regadenoson ist ein Agonist mit niedriger Affinität (K i ≈ 1,3 µM) für den A 2A -Adenosinrezeptor, mit einer mindestens 10-fach geringeren Affinität für den A 1 -Adenosinrezeptor (K i > 16,5 µM) und einer schwachen, wenn überhaupt vorhandenen, Affinität für die A 2B - und A 3 -Adenosinrezeptoren. Die Aktivierung des A 2A -Adenosinrezeptors durch Regadenoson bewirkt eine koronare Vasodilatation und erhöht den koronaren Blutfluss (CBF).“ Englischer Originalwortlaut: "Regadenoson is a low affinity agonist (K i ≈ 1.3 µM) for the A 2A adenosine receptor, with at least 10-fold lower affinity for the A 1 adenosine receptor (K i > 16.5 µM), and weak, if any, affinity for the A 2B and A 3 adenosine receptors. Activation of the A 2A adenosine receptor by regadenoson produces coronary vasodilation and increases coronary blood flow (CBF)." ([DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16), Fassung vom 2018-12-21; abgerufen am 2026-11-19). Nach allgemeinem pharmakologischem Wissen ist Regadenoson ein selektiver Agonist des A2A-Adenosinrezeptors. Die Pharmakologiedaten zeigen zudem Bindung an die Rezeptoren A1, A2B und A3.

Ein theoretischer Zusammenhang mit der Anaphylaxie ergibt sich daraus, dass die A2A-Aktivierung auf Mastzellen und anderen Immunzellen die Freisetzung von Entzündungsmediatoren dämpfen kann. Die Adenosin-Signalwege sind jedoch komplex: A2B- und A3-Rezeptoren können die Mastzell-Degranulation sogar fördern. Außerdem tragen Regadenoson-Produkte selbst Warnhinweise zu Überempfindlichkeit und Anaphylaxie als Nebenwirkung. Der hohe Vorhersagewert könnte daher eher das Nebenwirkungsprofil als einen therapeutischen Effekt widerspiegeln.

Regadenoson ist zudem eine kurz wirksame Einzeldosis-Diagnostik und eignet sich wenig zur Vorbeugung episodischer, auslöserabhängiger Ereignisse. Der Zusammenhang zur ursprünglichen Indikation (Bildgebung) ist rein pharmakologisch-hypothetisch.

**Weitere vorhergesagte Indikationen** (alle L5, ohne Studien oder Literatur, Empfehlung jeweils Hold):

| Rang | Erkrankung | TxGNN-Wert | Einschätzung |
|------|------|------|------|
| 2 | Nahrungsabhängige belastungsinduzierte Anaphylaxie | 0,9974 | Gleiche theoretische A2A-Mastzell-Hypothese. Der Wert ist vermutlich durch die Ähnlichkeit zum übergeordneten Begriff Anaphylaxie erhöht. |
| 3 | Esotropie | 0,9912 | Kein plausibler Mechanismus erkennbar. Der Score stammt vom TxGNN-Modell (Deep Learning) und kann vom Modell gelernte Ähnlichkeiten zwischen verwandten Erkrankungen widerspiegeln, nicht biologische Evidenz. |
| 4 | Pseudoallergie | 0,9912 | Spekulativ, da die Richtung der Wirkung auf Mastzellen unsicher ist. |

---

## Evidenz aus klinischen Studien

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Evidenz aus der Literatur

Derzeit liegt keine zugehörige Literatur vor.

---

## Informationen zum Markt in Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/001176 | Rapiscan | regadenoson | Myocardial Perfusion Imaging | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

<!-- review:begin de-lic-20261201s-regadenoson-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Diese Zulassung ist gültig. Derzeit ist in den Daten 1 von 1 Zulassung gültig.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-regadenoson-1 -->

---

<!-- review:begin de-lsmpc-20261225-regadenoson-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Rapiscan übernommen (EMA-Produktnummer EMEA/H/C/001176), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Dieses Arzneimittel darf nur zu diagnostischen Zwecken angewendet werden.
> Rapiscan ist ein selektiver koronarer Vasodilatator und wird als pharmakologischer Stressauslöser bei erwachsenen Patienten angewendet für:
> • Myokardperfusionsaufnahmen (myocardial perfusion imaging, MPI) bei nicht ausreichend körperlich belastbaren Patienten.
> • die Messung der fraktionellen Flussreserve (fractional flow reserve, FFR) der Stenose einer Koronararterie bei Durchführung einer invasiven Koronarangiographie, wenn wiederholte FFR-Messungen nicht zu erwarten sind (siehe Abschnitte 4.2 und 5.1).

Quelle: [Rapiscan — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/rapiscan-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/001176; Fachinformation aktualisiert am 17/12/2025; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-regadenoson-1 -->

## Sicherheitshinweise

- **Kontraindikationen laut Wissensgraph** (aus Arzneimittel-Krankheits-Beziehungen des TxGNN-Wissensgraphen, nicht aus Packungsbeilagen): Dazu zählen unter anderem
  - Atemwegserkrankungen: Asthma (einschließlich allergisches und intrinsisches Asthma), COPD, Bronchialerkrankungen;
  - Erregungsleitungsstörungen: AV-Block, Sick-Sinus-Syndrom;
  - Herzklappen und Perikard: Aortenstenose, Mitralklappenstenose, Perikarditis, Perikarderguss;
  - Gefäß- und Durchblutungsstörungen: koronare Herzkrankheit, Karotisstenose, transitorische ischämische Attacke, vertebrobasiläre Insuffizienz;
  - Blutdruck: Hypertonie, Hypotonie;
  - Weitere: Epilepsie, Erkrankungen des autonomen Nervensystems, Horner-Syndrom.
- **Wechselwirkungen** (10 Einträge, davon 6 mit Schweregrad „mäßig"): Coffein, Dipyridamol, Dyphyllin, Theophyllin, Aminophyllin und Oxtriphyllin. Methylxanthine wie Coffein und Theophyllin sind Adenosinrezeptor-Antagonisten und können die Wirkung von Regadenoson abschwächen. Dipyridamol kann die Adenosinwirkung verstärken. Weitere Einträge betreffen die Bindung an die Adenosinrezeptoren A1, A2A, A2B und A3.
- Für Anaphylaxie und Überempfindlichkeit als Nebenwirkung des Arzneimittels liegen Hinweise vor (siehe oben). Weitere Angaben zu Warnhinweisen und Kontraindikationen aus der Packungsbeilage sind nicht verfügbar. Bitte die Fachinformation heranziehen.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersagen beruhen ausschließlich auf dem Modell (L5), ohne klinische Studien oder Publikationen. Der Wirkmechanismus ist bei Anaphylaxie widersprüchlich (A2A schützend, A2B/A3 fördernd), und das Arzneimittel selbst kann Anaphylaxie auslösen. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen.

<!-- review:begin de-lic-20261201s-regadenoson-2 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Zudem ist das Arzneimittel in Deutschland derzeit mit einer gültigen Zulassung im Handel.“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-regadenoson-2 -->

**Für ein Weiterkommen ist Folgendes erforderlich:**
- Daten zum Wirkmechanismus (MOA) aus DrugBank
- Warnhinweise und Kontraindikationen aus der Packungsbeilage von BfArM bzw. EMA (blockierend für die Sicherheitsprüfung)
- Prüfung, ob die Vorhersage lediglich das Nebenwirkungsprofil abbildet
- Präklinische Daten zur Wirkung von A2A-Agonisten auf Mastzellen und in Anaphylaxie-Modellen
- Klärung der Eignung von Darreichungsweg und Einzeldosis-Anwendung für die vorgeschlagene Indikation
- Klärung des Zulassungsstatus und der Verfügbarkeit in Deutschland

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der US-Fachinformation ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt | [DailyMed: Lexiscan (regadenoson) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=057289f4-2e18-4c1e-bed4-6c1858e2ef16) |
| 2026-12-01 | „Zulassung(en) gültig, im Handel“ → entfernt (Status steht in der Tabelle) | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-01 | „… im Handel; N von N Zulassung(en) gültig“ → Verweis auf Kurzübersicht und Tabelle | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Rapiscan als Zitat ergänzt | Belegten Abschnitt ergänzt | [Rapiscan — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/rapiscan-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

