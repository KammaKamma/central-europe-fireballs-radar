# Feuerbälle und Wetterradar über Mitteleuropa

[English](README.md) · **Deutsch**

Welche Meteore könnten einen Stein abgeworfen haben, wo läge er, und hat das Wetterradar ihn fallen sehen? Diese Sammlung enthält 57.097 eingestufte Meteore, davon 429 Feuerbälle, dazu berechnete Fallgebiete und Radaraufnahmen, die gesichert wurden, bevor die Wetterdienste sie löschen.

> **Alle Angaben zu Landeorten sind Modellrechnungen. An keinem dieser Orte wurde bisher ein Meteorit gefunden.**

![Karte der Endpunkte](figures/overview_map.png)

## Inhalt

| Datei | Inhalt |
|---|---|
| [`data/fireballs.csv`](data/fireballs.csv) | 429 Feuerbälle (Helligkeit −4 oder heller) mit Einstufung |
| [`data/possible_falls.csv`](data/possible_falls.csv) | 57 Meteore mit mindestens 10 % Chance, dass 1 g oder mehr gelandet ist |
| [`data/meteors_classified.csv.gz`](data/meteors_classified.csv.gz) | alle 57.097 Meteore, August 2019 bis Dezember 2026 |
| [`data/deep_fireballs_europe.csv`](data/deep_fireballs_europe.csv) | 168 auffällig tiefe, langsame Meteore in Europa |
| [`data/predicted_fall_areas_europe.csv`](data/predicted_fall_areas_europe.csv) | simulierte Fallgebiete für 10 davon |
| [`data/watcher_events.csv`](data/watcher_events.csv) | 59 Auslösungen des Radar-Wächters |
| [`data/radar_search_results.csv`](data/radar_search_results.csv) | Radarsuche entlang der berechneten Fallbahnen |
| [`data/allsky7_deep_fireballs.csv`](data/allsky7_deep_fireballs.csv) | 18 tief endende Feuerbälle über und um Bayern, neu berechnet aus dem AllSky7-Archiv |
| [`data/allsky7_landing_areas.csv`](data/allsky7_landing_areas.csv) | berechnete Landegebiete für 5 davon |
| [`events/`](events) | Einzelergebnis und Fallgebiet je Ereignis (GeoJSON, GitHub zeigt es als Karte) |
| [Branch `radar-archives`](../../tree/radar-archives) | originale Radardaten (DWD, CHMI), ein Archiv je Ereignis |

Alle Spalten sind in [`data/README.md`](data/README.md) erklärt (englisch).

## Einstufung

| Klasse | Chance, dass mindestens 1 g den Boden erreicht hat | Meteore |
|---|---|---|
| A | ab 30 % | 20 |
| B | 10 bis 30 % | 37 |
| C | 1 bis 10 % | 49 |
| D | unter 1 % | 56.991 |

![Endhöhe und Tempo](figures/height_speed.png)

## Tiefe Feuerbälle aus dem AllSky7-Archiv

Das Global Meteor Network verliert helle Feuerbälle oft mehrere Kilometer zu früh, weil sie die Kameras übersteuern. Deshalb wurden zusätzlich 390.033 Ereignisse aus dem öffentlichen Archiv von [AllSky7](https://www.allsky7.net/) durchsucht (Januar 2022 bis Dezember 2026). Die tiefen Feuerbälle über und um Bayern wurden aus den Blickrichtungen aller Kameras neu berechnet.

Drei ragen heraus. Sie bremsten stark ab und endeten sehr tief, kleine Steine haben deshalb wahrscheinlich den Boden erreicht:

| Zeit (UTC) | Region | Kameraorte | Endhöhe | Größtes Stück (Modell, 10 bis 90 %) |
|---|---|---|---|---|
| 09.11.2024 23:09 | Unterfranken | 4 | 30,6 km | 17 bis 109 g |
| 23.03.2026 02:48 | Unterfranken | 10 | 36,1 km | 13 bis 77 g |
| 09.03.2026 02:53 | Oberfranken | 9 | 35,6 km | 4 bis 33 g |

**Massen und Chancen sind Modellwerte. Sie sind für diese Datenquelle nicht an geborgenen Meteoriten geeicht, und ein Fund ist nicht bekannt.** Berechnete Landegebiete für diese drei und zwei schwächere Fälle stehen in [`data/allsky7_landing_areas.csv`](data/allsky7_landing_areas.csv). Wer dort suchen will, fragt bitte vorher die Grundeigentümer.

## Bisherige Radarergebnisse

Ein fallender Stein leuchtet nicht mehr, kann aber Minuten später einen Radarstrahl kreuzen. Der Wächter berechnet, wo die Stücke zu jeder Sekunde wären, und prüft genau diese Radarzellen. Zur Kontrolle zählt er dasselbe Muster an 67 gedrehten Stellen, an denen nichts gefallen ist.

| Ereignis (UTC) | Chance ≥ 1 g | Geprüfte Zellen | Echos auf der Bahn / Kontrolle im Mittel | Ergebnis |
|---|---|---|---|---|
| [2026-12-19 20:27](events/20261219202758_i29Qo) | 2 % | 967 | 35 / 18,6 | nichts Auffälliges |
| [2026-12-27 18:34](events/20261227183414_RcBTv) | 5 % | 5159 | 11 / 98,3 | nichts Auffälliges |
| [2026-12-28 22:47](events/20261228224749_zBvY7) | 40 % | 392 | 0 / 0,6 | nichts Auffälliges |
| [2026-12-30 04:59](events/20261230045934_fFYht) | 4 % | 0 | 0 / 0,0 | kein Strahl kreuzte die Fallbahn |

**Bisher wurde kein fallender Meteorit nachgewiesen.** Das ist zu erwarten: Ein einzelner 10-g-Stein liefert in diesen Entfernungen ein Echo von etwa −11 bis −14 dBZ, meist zu schwach. Eine realistische Chance haben erst Stücke ab etwa 30 g.

![Radaraufnahmen über den Fallgebieten](figures/radar_examples.png)

## Wie es funktioniert

1. **Flugbahnen** stammen vom [Global Meteor Network](https://globalmeteornetwork.org/). Für die AllSky7-Tabelle wird eine gerade Bahn an die erste und letzte Blickrichtung jeder Kamera angepasst, der Restfehler beträgt 0,04 bis 0,2°.
2. **Leuchtflug:** Viele simulierte Körper mit unterschiedlicher Masse, Material und Festigkeit fliegen die gemessene Bahn. Wer besser zur Beobachtung passt, zählt mehr.
3. **Dunkelflug:** Was übrig bleibt, fällt durch den gemessenen Wind (Wettermodell, Radiosonden) zum Boden.
4. **Radar:** Die Aufnahmen des deutschen und des tschechischen Wetterdienstes werden innerhalb von rund zwei Tagen gesichert und entlang der Fallbahn abgesucht.

## Wie verlässlich ist das?

- **Das Schnellmodell ist optimistisch.** `p_land_1g` nutzt vor allem die Endhöhe. Zwei Ereignisse wurden mit Abbremsung und Helligkeit nachgerechnet: Eines sank von 55 auf rund 33 %, das andere von 35 auf 2 %. Wo vorhanden, gilt `p_land_1g_refined`.
- **Vergleich mit echten Fällen:** Jeder von 8 geborgenen Fällen wurde einmal aus der Eichung herausgelassen. Das Modell stufte alle 8 als gelandet ein, das größte Stück lag bei 7 von 8 im vorhergesagten 10-bis-90-%-Bereich. Die Eingabewerte zweier alter Fälle (Příbram, Lost City) ließen sich nicht an den Originalarbeiten prüfen. Bei Ribbeck 2024 lag die berechnete Mitte der Stücke von 100 g bis 1 kg etwa 400 m neben dem 400-g-Fund.
- **Große Feuerbälle fehlen.** Sie übersteuern die Kameras. Keiner der 8 geprüften geborgenen Fälle von 2020 bis 2026 steht in den GMN-Daten für diese Region.
- **Grenzen von AllSky7:** Blickrichtungen enthält das Archiv erst seit etwa November 2024, frühere Jahre ließen sich nur grob prüfen. Der bekannte Fall von Koblenz (8. März 2026) taucht als tiefe Bahn auf, seine Masse lässt sich aus diesen Daten aber nicht nachrechnen. Ein gewöhnlicher Meteor, der in 46 km Höhe endete, erhielt trotzdem 42 % Chance auf ein 10-g-Stück. Werte unter 50 % sind deshalb schwach.
- **Ungleiche Abdeckung:** Das Gebiet um Bayern (46,7 bis 51,2° N, 8,1 bis 14,6° O) reicht von 2019 bis 2026, das übrige Deutschland mit Nachbarn umfasst nur Dezember 2026.
- **Radararchive vor dem 23. Dezember 2026** enthalten das gefilterte DWD-Produkt, in dem die meisten schwachen Echos fehlen. Für kleine Steine taugen sie kaum. Spätere enthalten das weniger gefilterte Produkt.
- **Doppelte:** Das Netzwerk veröffentlicht manchmal zwei Lösungen für einen Meteor. Beide sind enthalten.
- **Zurückgehalten:** Kandidaten in oder nahe Deutschland mit mindestens 30 % Chance stehen erst nach genauer Prüfung hier. Ausgenommen sind die 5 bayerischen AllSky7-Fälle mit Landegebiet. 27 weitere AllSky7-Fälle fehlen.

## Selbst suchen?

Erst die Eigentümer fragen, keine bestellten Felder betreten, Schutzgebiete achten. Wem ein Meteorit gehört, ist je nach Land und Region verschieden geregelt.

## Aktualisierung

Neue Ereignisse und Radararchive kommen Stück für Stück dazu, siehe [CHANGELOG](CHANGELOG.md).

## Lizenz und Quellen

Daten: CC BY 4.0, außer den beiden Tabellen `data/allsky7_…`, die nur nicht kommerziell genutzt werden dürfen (CC BY-NC 4.0). Code: MIT. Die Messungen stammen vom Global Meteor Network, vom AllSky7 Fireball Network und seinen Kamerabesitzern, vom Deutschen Wetterdienst und vom Tschechischen Hydrometeorologischen Institut, siehe [LICENSE-DATA](LICENSE-DATA.md). Rechnungen und Texte entstanden mit Hilfe von KI (Claude).

Für die hier veröffentlichten Ergebnisse wurde kein trainiertes KI-Modell verwendet, sie stammen aus physikalischer Simulation. Ändert sich das, wird das Modell hier genannt.
