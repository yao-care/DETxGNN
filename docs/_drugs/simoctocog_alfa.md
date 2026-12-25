---
layout: default
title: Simoctocog Alfa
parent: Nur Modellvorhersage (L5)
nav_order: 429
evidence_level: L5
indication_count: 9
last_modified_at: 2026-12-25
description: "Simoctocog Alfa: vorhergesagte neue Indikation Pseudo-von-Willebrand-Erkrankung (Evidenzstufe L5). Ursprüngliche Indikation: Hämophilie A"
monitor_inn: "SIMOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Simoctocog Alfa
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

## Simoctocog alfa: Von Hämophilie A zu Pseudo-von-Willebrand-Erkrankung
{: .text-alpha }

## Zusammenfassung

Simoctocog alfa ist ein rekombinanter humaner Faktor VIII (B-Domänen-deletiert, aus einer humanen Zelllinie), der ursprünglich zur Behandlung der Hämophilie A zugelassen wurde.
Das TxGNN-Modell sagt voraus, dass er bei der **Pseudo-von-Willebrand-Erkrankung** wirksam sein könnte (Score 1,0000).
Für diese Vorhersage liegen jedoch **keine klinischen Studien** und **keine Publikationen** vor; sie beruht ausschließlich auf einer Modellberechnung.

---

## Kurzüberblick

| Punkt | Inhalt |
|------|------|
| Ursprüngliche Indikation | Hämophilie A |
| Vorhergesagte neue Indikation | Pseudo-von-Willebrand-Erkrankung |
| TxGNN-Vorhersagewert | 1,0000 |
| Evidenzstufe | L5 |
| Marktstatus in Deutschland | Im Handel (gültige Zulassungen: 2 von 2) |
| Anzahl der Zulassungen | 2 (gültig: 2) |
| Empfohlene Entscheidung | Hold |

---

## Warum ist diese Vorhersage plausibel?

Laut ChEMBL (EMBL-EBI) ist für Simoctocog Alfa folgender Wirkmechanismus erfasst (inoffizielle Übersetzung): „Exogenes Gerinnungsfaktor-VIII-Protein“. Englischer Originalwortlaut: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319), CC BY-SA 3.0; abgerufen am 2026-11-19). Bekannt ist: Simoctocog alfa ersetzt als rekombinanter Faktor VIII den fehlenden Gerinnungsfaktor bei Hämophilie A. Seine Wirksamkeit bei dieser Erkrankung ist belegt.

Die Pseudo-von-Willebrand-Erkrankung (plättchentypische vWD) beruht dagegen auf einer Gain-of-Function-Veränderung des Plättchenrezeptors GPIb-alpha. Dadurch bindet dieser verstärkt an den von-Willebrand-Faktor (VWF), und hochmolekulare VWF-Multimere werden abgebaut. Der Defekt liegt in der Interaktion zwischen Plättchen und VWF, nicht in einem FVIII-Mangel. Der Zusammenhang ist daher nur spekulativ und indirekt: FVIII wird durch VWF stabilisiert, und die FVIII-Spiegel können sekundär erniedrigt sein.

Der hohe TxGNN-Wert stammt aus dem TxGNN-Modell (Deep Learning) und ist eine rein rechnerische Vorhersage. Er kann Ähnlichkeiten widerspiegeln, die das Modell zwischen verwandten Erkrankungen der Hämostase gelernt hat, und ist kein biologischer Beleg und keine nachgewiesene therapeutische Plausibilität.

### Weitere vorhergesagte Indikationen (Rang 2–10)

| Rang | Erkrankung | TxGNN-Score | Mechanistische Einschätzung | Empfehlung |
|---|---|---|---|---|
| 2 | Primäre Plättchen-Freisetzungsstörung | 1,0000 | FVIII korrigiert keine intrinsischen Defekte der Plättchensekretion | Hold |
| 3 | Glanzmann-Thrombasthenie | 1,0000 | Defekt von GPIIb/IIIa; Standard sind Plättchentransfusion oder rFVIIa; schwache Begründung | Hold |
| 4 | Scott-Syndrom | 0,9997 | Theoretischer Bezug über den Tenase-Komplex, limitierend ist jedoch die Membranoberfläche, nicht die FVIII-Menge | Hold |
| 5 | Erworbener Gerinnungsfaktormangel | 0,9995 | Mechanistisch am kohärentesten (z. B. erworbene Hämophilie A), aber Inhibitoren neutralisieren FVIII; Subtyp muss präzisiert werden | Forschungsfrage |
| 6 | Blutungsneigung durch Kollagenrezeptor-Defekt | 0,9992 | Plättchenadhäsion betroffen; FVIII wirkt nicht auf diesen Weg | Hold |
| 7 | Hämorrhagische Störung bei konstitutioneller Thrombozytopenie | 0,9992 | Ursache ist Plättchenmangel, kein FVIII-Mangel | Hold |
| 8 | Fetale/neonatale alloimmune Thrombozytopenie | 0,9984 | Immunvermittelte Plättchenzerstörung; FVIII ohne Angriffspunkt | Hold |
| 10 | Thrombotisch-thrombozytopenische Purpura (TTP) | 0,9972 | ADAMTS13-Mangel; FVIII-Gabe könnte das Thromboserisiko erhöhen; potenzielles Sicherheitsproblem | Hold |

---

## Klinische Evidenz

Derzeit sind keine zugehörigen klinischen Studien registriert.

---

## Literaturevidenz

Derzeit liegt keine zugehörige Literatur vor.

---

## Marktinformationen Deutschland

<!-- licenses:begin -->

| Zulassungsnummer | Produktname | Wirkstoff(e) | Therapeutisches Gebiet (EMA, englisch) | Status |
|------|------|------|------|------|
| EMEA/H/C/002813 | Nuwiq | simoctocog alfa | Hemophilia A | Gültig |
| EMEA/H/C/004459 | Vihuma | simoctocog alfa | Hemophilia A | Gültig |

Quelle: EMA – Medicines output (zentral zugelassene Humanarzneimittel); Produktname, Wirkstoffe und therapeutisches Gebiet im englischen Original. Nationale Zulassungen (BfArM) und Tierarzneimittel sind in diesen Daten nicht enthalten.

<!-- licenses:end -->

Zulassungsinhaber der erfassten Zulassungen laut EMA-Daten: Octapharma AB.

<!-- review:begin de-lic-20261201s-simoctocog_alfa-1 -->

> **Prüfkorrektur (2026-12-01)**: Ursprünglich stand hier: „Beide Zulassungen (Octapharma AB) sind gültig; das Präparat ist in Deutschland im Handel (2 gültige Zulassungen von 2).“ Feste Angaben zu Zahl oder Status der Zulassungen entfernt (Prüfung 2026-12-01), da sich diese Angaben mit den wöchentlich aktualisierten EMA-Daten ändern. Anzahl und Status der Zulassungen zeigen die Kurzübersicht und die Tabelle bei den Marktinformationen. Quelle: [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end de-lic-20261201s-simoctocog_alfa-1 -->

---

<!-- review:begin de-lsmpc-20261225-simoctocog_alfa-1 -->

## Zugelassene Anwendungsgebiete (EMA, deutsche Fachinformation)

Der folgende Text ist wörtlich aus Abschnitt 4.1 Anwendungsgebiete der deutschsprachigen Fachinformation (Zusammenfassung der Merkmale des Arzneimittels) von Vihuma übernommen (EMA-Produktnummer EMEA/H/C/004459), so wie sie von der European Medicines Agency (EPAR product information) veröffentlicht wurde. Es handelt sich um das zugelassene Anwendungsgebiet des Arzneimittels selbst — nicht um eine Vorhersage auf dieser Seite. Andere Präparate mit demselben Wirkstoff können ein anderes zugelassenes Anwendungsgebiet haben.

> Behandlung und Prophylaxe von Blutungen bei Patienten mit Hämophilie A (angeborener Faktor VIII- Mangel).
> Vihuma kann bei allen Altersgruppen angewendet werden.

Quelle: [Vihuma — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/vihuma-epar-product-information_de.pdf), Abschnitt 4.1 Anwendungsgebiete; EMA-Produktnummer EMEA/H/C/004459; Fachinformation aktualisiert am 21/03/2023; abgerufen am 2026-12-25.

<!-- review:end de-lsmpc-20261225-simoctocog_alfa-1 -->

## Sicherheitshinweise

Bitte die Fachinformation für Sicherheitsangaben heranziehen. Für diesen Bericht liegen keine Daten zu Warnhinweisen, Gegenanzeigen oder Wechselwirkungen vor.

Hinweis aus der mechanistischen Bewertung: Bei der TTP könnte eine Erhöhung der FVIII-Spiegel das prothrombotische Risiko theoretisch verstärken.

---

## Fazit und nächste Schritte

**Entscheidung: Hold**

**Begründung:**
Die Vorhersage beruht ausschließlich auf einem Modellwert (Evidenzstufe L5) ohne Studien oder Publikationen. Der Defekt der Pseudo-von-Willebrand-Erkrankung liegt in der Plättchen-VWF-Interaktion und nicht im FVIII-Mangel.

**Für ein Weiterkommen sind folgende Schritte nötig:**
- Auswertung der Fachinformation (Warnhinweise, Gegenanzeigen), da die Sicherheitsprüfung derzeit blockiert ist
- Daten zum Wirkmechanismus (z. B. aus DrugBank)
- Systematische Literaturrecherche und Prüfung von Studienregistern zur Pseudo-von-Willebrand-Erkrankung
- Präzisierung der Kandidaten „erworbener Gerinnungsfaktormangel" (Subtyp) und „Hämophilie A mit Gefäßanomalie" (On-Label-Subtyp oder neue Indikation)
- Klärung der Verfügbarkeit des Präparats

<!-- review:begin log -->

## Prüfprotokoll

Nachfolgend das Prüfprotokoll dieser Seite: Aussagen, die mit den amtlichen Zulassungsdaten (EMA-Daten zu zentral zugelassenen Arzneimitteln) abgeglichen wurden. Korrekturen beschränken sich auf grundlegende Sachangaben; Modellvorhersagen, Evidenzstufen und Schlussfolgerungen wurden nicht umgeschrieben. Die Aussage, dass keine Daten zum Wirkmechanismus vorliegen, wurde durch einen Auszug aus der angegebenen amtlichen Fachinformation bzw. Datenbank (mit inoffizieller Übersetzung) ersetzt.

| Prüfdatum | Punkt | Maßnahme | Quelle |
|------|------|------|------|
| 2026-11-19 | Aussage „keine Daten zum Wirkmechanismus“ durch Auszug aus der Datenbank ChEMBL ersetzt | Aussage, dass keine Daten zum Wirkmechanismus vorliegen, durch einen belegten Auszug ersetzt (überarbeitet am 2026-11-20; frühere Fassung im Protokoll erhalten) | [ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319) |
| 2026-12-01 | „Beide (Octapharma) gültig; im Handel (2 von 2)“ → Inhaber Octapharma AB | Korrigiert | [EMA – Medicines output (European public assessment reports)](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Abschnitt 4.1 Anwendungsgebiete der deutschen Fachinformation von Vihuma als Zitat ergänzt | Belegten Abschnitt ergänzt | [Vihuma — Fachinformation (EMA)](https://www.ema.europa.eu/de/documents/product-information/vihuma-epar-product-information_de.pdf) |

<!-- review:end log -->

## Haftungsausschluss

Diese Inhalte dienen ausschließlich Forschungszwecken und stellen keine medizinische Beratung dar.
Vor jeder klinischen Anwendung ist eine klinische Validierung erforderlich.

---

