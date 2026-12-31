# ATLAS-Bildsuche für die offenen Ereignisse aus tess-69-sector-kilonova-search-null

Zweiter Teil des Bodenabgleichs. Der ZTF-Teil ist abgeschlossen und bleibt unverändert.

Alle Dateien liegen in `~/skydex_atlas`, neben den Ordnern `SN2018fpm` und `SN2019xdf` mit den ATLAS-Bildern.

1. `python3 search_atlas.py` prüft die beiden Kontrollen (rund eine Minute, lädt nichts).
2. `python3 freeze_atlas.py` friert die Regeln ein. Das geht nur, wenn beide Kontrollen gefunden werden und noch keine Daten eines Ereignisses da sind.
3. `python3 query_atlas_images.py` fragt Messungen und Bilder der elf Ereignisse ab. Vor dem Einfrieren ist das gesperrt.
4. `python3 search_atlas.py` wertet alles aus.

Regeln und Schwellen stehen in `prereg.json`. `evaluate.py`, `search_images.py` und `query_ztf_images.py` sind dieselben wie im ZTF-Teil; aus `query_ztf_images.py` wird nichts geladen.
`python3 test_atlas.py` testet die Skripte ohne Netz.
