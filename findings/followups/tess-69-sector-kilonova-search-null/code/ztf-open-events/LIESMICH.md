# Skydex-Follow-up: Bodenabgleich der 23 offenen TESS-Ereignisse (Entwurf 3)

Follow-up zu `tess-69-sector-kilonova-search-null`. Alle Schwellen stehen in `prereg.json`.
Noch nicht eingefroren (`frozen_on` ist `null`). Zuerst wird nur die ZTF-Bildsuche eingefroren. Punktmessungen und ATLAS bekommen später eigene Regeln und ein eigenes Datum (`frozen_on_points_and_atlas`). Solange ein Datum fehlt, fragen die Skripte dort keine Ereignisse ab.

**Neu gegenüber Entwurf 2:** Die gelisteten Orte liegen im Median 10 Bogensekunden daneben, höchstens 32 (gemessen an 37 bekannten Objekten). Deshalb entscheidet jetzt eine Suche in den Differenzbildern im Umkreis von 35 Bogensekunden. Eine Messung nur am gelisteten Punkt widerlegt kein Ereignis mehr.

## Stand

- Getestet mit künstlichen Lichtkurven, künstlichen Bildern und nachgestellten Antworten: `python3 test_followup.py` und `python3 test_images.py`.
- An echten ZTF-Bildern beider Kontrollen erprobt. Teile ohne Messung (Aufnahme und Referenzbild überlappen dort nicht) sind in den Bildern mit einem festen Wert gefüllt; `search_images.py` entfernt sie und nennt, welcher Anteil der Fläche brauchbare Daten hat.
- **ATLAS-Bilder fehlen noch.** Das Format ist nicht dokumentiert. J0944-3602, J1303-4222, J2103-3926 und J2152-8035 sieht nur ATLAS; sie bleiben bis dahin offen.

## Reihenfolge

1. Python 3.10 oder neuer, dann `python3 -m pip install requests numpy astropy`.
2. `python3 make_targets.py`
3. Nur die Kontrollen: `python3 query_ztf_images.py positive`, dann `python3 search_images.py`. Ein ZTF-Zugang ist dafür nicht nötig. SN2018fpm liegt für ZTF zu weit südlich, SN2019xdf dort am Chiprand ohne Vergleichsbild; beide sind nur Kontrollen für ATLAS. SN2022npv und SN2024jgr sind nur Kontrollen für ZTF (Liste Ludan, dort jeweils der Eintrag mit dem größten Positionsfehler). Der Lauf lässt sich mit Ctrl-C anhalten und mit demselben Befehl fortsetzen; geladene Bilder bleiben erhalten. Hat ein Referenzbild mit Aufnahmen im Suchfenster weniger als 10 ruhige Aufnahmen, holt das Skript ältere dazu (bis zu 365 Tage vor dem Abfragefenster, die jüngsten zuerst, bis 20 da sind). Ausgewählt wird nur nach Datum. Kommen gar keine Bilder an, zeigt `python3 test_connection.py`, ob es am Archiv oder an der eigenen Leitung liegt. Das Skript stellt immer nur eine Anfrage auf einmal. Bilder, die nicht kommen, fragt es am Ende noch einmal an. Nach 6 Zeitüberschreitungen in Folge prüft es mit einem schon geladenen Bild, ob das Archiv überhaupt liefert. Nur dann zählen diese Fehlversuche als Hänger des Bildes. Lehnt das Archiv ab, wartet es immer länger und hört nach der sechsten Ablehnung in Folge auf. Jeder Fehlversuch steht mit Zeit und Grund in `data/ztf_images/<Name>/attempts.csv`. `search_images.py` nennt zu jedem Urteil die Zahlen dahinter (Basislinie, Aufnahmen im Such- und Kernfenster, erwartete Helligkeit in Sigma).
   Eine Aufnahme zählt als nicht verfügbar, wenn sie mindestens 3-mal in eine Zeitüberschreitung lief, an 2 Tagen (UTC) und über mindestens 12 Stunden. Fehlt eine Aufnahme im Suchfenster, lautet das Urteil nie `refuted`. Alle Lücken stehen in `area_unavailable.csv`.
   Ein Fund zählt nur, wenn das Licht die Form eines Sterns hat (`shape` mindestens 0,7). Schlecht abgezogene Sterne hinterlassen helle und dunkle Flecken und stehen in `area_sources.csv` als `remains of a star`.
4. `area_verdicts.csv` ansehen. SN2020cxd, SN2022npv und SN2024jgr müssen `confirmed` sein, höchstens 2 Bogensekunden neben dem veröffentlichten Ort.
5. Optional die Punktmessungen der Kontrollen am veröffentlichten Ort: `python3 query_atlas.py positive`, dann `python3 evaluate.py`.
6. `prereg.json` prüfen, dann `python3 freeze.py`. Das setzt `frozen_on`, schreibt Prüfsummen nach `FROZEN.txt` und legt die Dateien für den Commit im eigenen Fork in den Ordner `freeze`. Danach nichts mehr ändern.
7. Erst dann die Ereignisse: `python3 query_ztf_images.py event`, dann `python3 search_images.py`. Steht dort `STOP`, die Urteile noch nicht lesen.

## Regeln der Flächensuche

- Jeder Ort eines Rasters (0,5 Bogensekunden) bekommt eine eigene Lichtkurve. Basislinie, Fehler und Zeitfenster sind wie unten.
- **confirmed:** Licht an einem Ort, der sonst ruhig ist.
- **variable source in the area:** Licht nur an Orten, die auch in den verschobenen Zeitfenstern aufleuchten.
- **unclear, inspect:** Eine helle Nacht im Kernfenster, die diese Regeln nicht erfüllt.
- **refuted:** Mindestens 95 % der Fläche sind ausgeschlossen. Ein Ort gilt als ausgeschlossen, wenn das erwartete Licht dort mit 8 Sigma auffallen müsste, aber weniger als 5 Sigma gemessen sind.
- Vier versetzte Felder je Ziel werden genauso durchsucht. Höchstens 2 davon dürfen insgesamt `confirmed` sein.

## Regeln der Punktmessung (nur berichtet)

- **Basislinie:** Je Vergleichsbild wird der Median der ruhigen Zeit abgezogen (bis Tag -5 und ab Tag +20, mindestens 10 Aufnahmen). Die Fehler werden auf die dort gemessene Streuung vergrößert. Neue ATLAS-Vergleichsbilder beginnen eigene Abschnitte.
- **confirmed:** Eine Nacht mit mindestens zwei Aufnahmen über 5 Sigma, oder zwei Einzelaufnahmen über 5 Sigma in verschiedenen Nächten oder Filtern. In den verschobenen Zeitfenstern darf höchstens eine Nacht auffallen.
- **unclear, inspect:** Helles Licht, das diese Regeln nicht erfüllt, oder eine helle Aufnahme im Kernfenster, die ein Filter entfernt hat.
- **dark at the listed point:** Eine Nacht im Kernfenster ist tief genug, und ihr gemessener Fluss plus 2 Sigma liegt unter dem erwarteten Licht. Das gilt nur für den gelisteten Punkt.
- **Positivkontrollen:** Das Licht muss gegenüber der Zeit vor der Explosion ansteigen (`quiet_until_days`).
- **Versetzte Positionen:** Höchstens 2 dürfen „confirmed“ sein. Zusätzlich wird in jede ein künstliches Aufleuchten eingesetzt; höchstens 5 % der prüfbaren dürfen dann noch „refuted“ sein.

## Vor dem Einfrieren zu entscheiden

- Diese Zahlen sind Vorschläge und nicht an echten Daten geeicht: `single_groups_confirm_min`, `refute_flux_sigma`, `refute_min_snr`, `baseline`, `offset_max_confirmed`, `injection_max_refuted_fraction`, `quiet_until_days` und alles unter `area_search`.
- SN2020cxd: Der eingetragene Höhepunkt (MJD 58896,4) liegt um die veröffentlichte Explosionszeit (MJD 58897,0 ± 1,5). Bitte prüfen.

## Zugangsdaten

Passwörter stehen in keiner Datei. Die ZTF-Bilder brauchen keine. ATLAS: Umgebungsvariable `ATLAS_TOKEN` oder Eingabe im Terminal.
ZTF-Punktmessungen (`query_ztf.py`, freiwillig): `ZTF_EMAIL`, `ZTF_USERPASS`, `ZTF_HTTP_USER`, `ZTF_HTTP_PASS` (die letzten beiden nennt die Dokumentation des Dienstes).

## Dateien

- `open_events.csv`: unveränderte Kopie aus dem Skydex-Repository (Stand 29.12.2026).
- `prereg.json`: Schwellen, Positivkontrollen und vorab ausgeschlossene Ereignisse.
- `targets.csv`: erzeugte Zielliste.
- `area_verdicts.csv`, `area_sources.csv`: Ergebnisse der Flächensuche.
- `verdicts.csv`, `controls.csv`, `nights.csv`, `quality.csv`: Ergebnisse von `evaluate.py`.
