# Regeln: Abgleich der 20 offenen Ereignisse mit Gammablitzen und Gravitationswellen

Festgelegt am 31.12.2026, bevor die Listen mit Zeit und Ort der Ereignisse verglichen wurden.

## Worum es geht
Verschmelzen zwei Neutronensterne, gibt es zuerst Gravitationswellen und oft einen kurzen Gammablitz.
Das Leuchten (Kilonova) erreicht sein Maximum etwa einen Tag später. Passt ein Alarm in Zeit und Ort?

## Ereignisse
Die 20 offenen aus open_events.csv (ohne J0312-1030, J1153+4327, J2103-3926).
Der Positionsfehler (höchstens 32 Bogensekunden) ist gegen die Alarm-Orte unwichtig; bei Orten genauer als 1 Bogenminute zählt ein Umkreis von 35 Bogensekunden dazu.

## Zeitfenster
Alarm von 5 Tagen vor bis 0,5 Tage nach dem TESS-Maximum. Beim langsameren Ereignis J1919+4131: 10 Tage vor bis 0,5 Tage nach.

## Ortskriterium
- Fermi-GBM mit Himmelskarte: Ort im 90-Prozent-Gebiet der Karte.
- Fermi-GBM ohne Karte, Swift: Abstand höchstens 90-Prozent-Radius plus 35 Bogensekunden. Hat Fermi nur einen Radius (68 Prozent): 1,42 mal dieser Radius, 3,7 Grad Systematik quadratisch dazu; bei Fehler 0 (Ort eines anderen Satelliten) 0,1 Grad.
- Gravitationswellen: Ort im 90-Prozent-Gebiet der letzten Karte auf GraceDB.
- Andere Satelliten (GCN-Meldungen, auch Einstein Probe): Ort aus der Meldung, von Hand gelesen, mit dem dort genannten Fehler.

## Was als Treffer zählt (Hauptliste)
1. Kurzer Gammablitz: T90 minus Fehler höchstens 2 s (Swift: T90 höchstens 2 s).
2. Gravitationswellen-Alarm mit Neutronenstern: signifikant, nicht zurückgezogen, BNS + NSBH mindestens 0,5; Entfernung am Ort minus 2 Sigma höchstens 150 Megaparsec. Kataloge (GWOSC): kleinere Masse unter 3 Sonnenmassen.
3. Jeder Gammablitz oder Röntgenblitz, dessen Ort auf 1 Grad oder besser bekannt ist.

## Nebenliste (kein Treffer, nur gezählt)
Lange Gammablitze mit grobem Ort, Alarme von zwei Schwarzen Löchern, schwache (nicht signifikante) Alarme mit Neutronenstern. Für sie erwartet man kein solches Licht oder sehr viele Zufallstreffer.

## Zufall
Dieselbe Prüfung mit verschobenen Zeiten (alle 10 Tage, mindestens 20 Tage vom echten Zeitpunkt, bei Gravitationswellen nur in derselben Messkampagne). Der Mittelwert ist die erwartete Zahl von Zufallstreffern je Ereignis; die Summe gilt für alle 20.

## Urteil je Ereignis
- **auffällig:** Treffer der Hauptliste, und die Zufallswahrscheinlichkeit seiner Art, summiert über alle 20 Ereignisse, ist höchstens 1 Prozent.
- **kann Zufall sein:** Treffer, aber diese Wahrscheinlichkeit ist größer.
- **kein Treffer:** sonst.

Kein Urteil ändert den Stand "offen". Ein Treffer bestätigt nichts, er wäre ein Grund, genauer hinzusehen.
Kein Treffer widerlegt nichts: Gammablitze sind gebündelt und zeigen meist an uns vorbei, und die Detektoren messen nicht immer.
Deshalb wird je Ereignis genannt, welchen Teil des Fensters Fermi den Ort sehen konnte und welchen Teil mindestens zwei Gravitationswellen-Detektoren gemessen haben.

## Kontrollen
- GRB 170817A (GW170817), GRB 211211A, GRB 230307A mit bekanntem Ort und angenommenem Maximum einen Tag später müssen gefunden werden.
- Fermi-Karten: Bei 207 Blitzen, deren Ort Swift genau kennt, liegen 94 Prozent im 90-Prozent-Gebiet.
- Gravitationswellen: aus jeder Karte gezogene Zufallsorte müssen zu 85 bis 95 Prozent im 90-Prozent-Gebiet liegen.

## Was vor dem Festlegen schon bekannt war
- Eine Formatprobe am 17.4.2019 zeigte nebenbei, dass Fermi an diesem Tag keinen Blitz gemeldet hat.
- Beim Prüfen der Datei waren die Namen (und damit die Tage) der 16 Alarme mit Neutronenstern zu sehen. Das Zeitfenster wurde danach festgelegt, aber nach dem Verlauf von AT 2017gfo und nicht nach dieser Liste.
- Die Regel "T90 minus Fehler" stammt von der Kontrolle GRB 170817A (T90 = 2,05 s).
