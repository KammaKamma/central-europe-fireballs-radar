# Fireballs and weather radar over Central Europe

**English** · [Deutsch](README.de.md)

Which meteors could have dropped a stone, where would it lie, and did the weather radar see it fall? This repository collects 57,097 classified meteors, 429 of them fireballs, together with calculated landing areas and the radar scans that were saved before the weather services deleted them.

> **Everything here about landing sites is a model prediction. No meteorite has been found at any of these places.**

![Map of meteor end points](figures/overview_map.png)

## What is inside

| File | Content |
|---|---|
| [`data/fireballs.csv`](data/fireballs.csv) | 429 fireballs (magnitude −4 or brighter), each with a fall class |
| [`data/possible_falls.csv`](data/possible_falls.csv) | 57 meteors with at least a 10 % chance that 1 g or more landed |
| [`data/meteors_classified.csv.gz`](data/meteors_classified.csv.gz) | all 57,097 meteors, August 2019 to December 2026 |
| [`data/deep_fireballs_europe.csv`](data/deep_fireballs_europe.csv) | 168 unusually deep, slow meteors across Europe |
| [`data/predicted_fall_areas_europe.csv`](data/predicted_fall_areas_europe.csv) | simulated landing areas for 10 of them |
| [`data/watcher_events.csv`](data/watcher_events.csv) | 59 events that triggered the radar watcher |
| [`data/radar_search_results.csv`](data/radar_search_results.csv) | radar search along the calculated fall paths |
| [`data/allsky7_deep_fireballs.csv`](data/allsky7_deep_fireballs.csv) | 18 deep fireballs over and around Bavaria, recalculated from the AllSky7 archive |
| [`data/allsky7_landing_areas.csv`](data/allsky7_landing_areas.csv) | calculated landing areas for 5 of them |
| [`events/`](events) | detailed result and landing area (GeoJSON, shown as a map on GitHub) per event |
| [Branch `radar-archives`](../../tree/radar-archives) | original radar volume scans (DWD, CHMI) as one archive per event |

All columns are explained in [`data/README.md`](data/README.md).

## Fall classes

| Class | Chance that at least 1 g reached the ground | Meteors |
|---|---|---|
| A | 30 % or more | 20 |
| B | 10 to 30 % | 37 |
| C | 1 to 10 % | 49 |
| D | below 1 % | 56,991 |

![End height against speed](figures/height_speed.png)

## Deep fireballs from the AllSky7 archive

The Global Meteor Network often loses bright fireballs several kilometres too early, because they saturate the cameras. So 390,033 events of the public [AllSky7](https://www.allsky7.net/) archive (January 2022 to December 2026) were searched as well, and the deep ones over and around Bavaria were recalculated from the viewing directions of all cameras.

Three stand out. They slowed down strongly and ended very low, so small stones probably reached the ground:

| Time (UTC) | Region | Camera sites | End height | Largest piece (model, 10 to 90 %) |
|---|---|---|---|---|
| 2024-11-09 23:09 | Lower Franconia | 4 | 30.6 km | 17 to 109 g |
| 2026-03-23 02:48 | Lower Franconia | 10 | 36.1 km | 13 to 77 g |
| 2026-03-09 02:53 | Upper Franconia | 9 | 35.6 km | 4 to 33 g |

**The masses and chances are model values. They have not been calibrated on recovered meteorites for this data source, and no find is known.** Calculated landing areas for these three and two weaker cases are in [`data/allsky7_landing_areas.csv`](data/allsky7_landing_areas.csv). If you want to search there, ask the landowner first.

## Radar results so far

A falling stone is invisible to the eye once it stops glowing, but it can cross a radar beam a few minutes later. For each event the watcher calculates where the pieces would be at every second and checks exactly those radar cells. As a control, the same pattern is counted at 67 rotated positions where nothing fell.

| Event (UTC) | Chance ≥ 1 g | Cells checked | Echoes on path / control average | Result |
|---|---|---|---|---|
| [2026-12-19 20:27](events/20261219202758_i29Qo) | 2 % | 967 | 35 / 18.6 | nothing conspicuous |
| [2026-12-27 18:34](events/20261227183414_RcBTv) | 5 % | 5159 | 11 / 98.3 | nothing conspicuous |
| [2026-12-28 22:47](events/20261228224749_zBvY7) | 40 % | 392 | 0 / 0.6 | nothing conspicuous |
| [2026-12-30 04:59](events/20261230045934_fFYht) | 4 % | 0 | 0 / 0.0 | beam never crossed the fall path |

**No falling meteorite has been detected so far.** That is expected: a single 10 g stone gives an echo of about −11 to −14 dBZ at these distances, which is usually too weak. Only pieces from roughly 30 g upwards have a realistic chance.

![Radar scans over the landing areas](figures/radar_examples.png)

## How it works

1. **Trajectories** come from the [Global Meteor Network](https://globalmeteornetwork.org/). For the AllSky7 table one straight path is fitted to the first and last viewing direction of every camera; the remaining error is 0.04 to 0.2°.
2. **Luminous flight:** many simulated bodies with different mass, material and strength fly the measured path. Those that match the observation count more.
3. **Dark flight:** the survivors fall through the measured wind (weather model, radiosondes) to the ground.
4. **Radar:** scans of the German and Czech weather services are saved within about two days and searched along the fall path.

## How far to trust it

- **The fast model is optimistic.** `p_land_1g` uses mainly the end height. Two events were recalculated with deceleration and brightness: one dropped from 55 to about 33 %, the other from 35 to 2 %. Where available, use `p_land_1g_refined`.
- **Check against real falls:** when each of 8 recovered falls was left out of the calibration in turn, the model rated all 8 as landed, and the largest piece was within the predicted 10 to 90 % range for 7 of them. Input values for two old falls (Příbram, Lost City) could not be checked against the original papers. For Ribbeck 2024 the predicted centre of the 100 g to 1 kg pieces was about 400 m from the 400 g find.
- **Large fireballs are missing.** They saturate the cameras. None of the 8 recovered falls from 2020 to 2026 that were checked is in the GMN sample for this region.
- **AllSky7 limits:** the archive contains viewing directions only since about November 2024. Earlier years could be checked only roughly. The known fall of Koblenz (8 March 2026) shows up as a deep path, but its mass cannot be reproduced from these data. One ordinary meteor that ended at 46 km still got a 42 % chance for a 10 g piece, so treat values below 50 % as weak.
- **Coverage is uneven.** The box around Bavaria (46.7 to 51.2° N, 8.1 to 14.6° E) covers 2019 to 2026, the rest of Germany and its neighbours only December 2026.
- **Radar archives before 23 December 2026** contain DWD's filtered product, which removes most weak echoes. They are useful for weather and clutter, hardly for small stones. Later ones contain the less filtered product.
- **Duplicates:** the network sometimes publishes two solutions for one meteor. Both are kept.
- **Held back:** candidates in or near Germany with a chance of 30 % or more are not listed until they have been checked in detail. Exceptions are the 5 Bavarian AllSky7 events with landing areas. 27 further AllSky7 events are left out.

## Going out to look?

Ask the landowner first, stay off crops and respect nature reserves. Rules on ownership of meteorites differ by country and region.

## Updates

New watcher events and radar archives are added step by step, see [CHANGELOG](CHANGELOG.md).

## Licence and credit

Data: CC BY 4.0, except the two `data/allsky7_…` tables, which are for non-commercial use only (CC BY-NC 4.0). Code: MIT. The measurements belong to the Global Meteor Network, the AllSky7 Fireball Network and its camera owners, Deutscher Wetterdienst and the Czech Hydrometeorological Institute, see [LICENSE-DATA](LICENSE-DATA.md). Calculations and texts were made with the help of AI (Claude).

No trained machine-learning model was used for the results published here; they come from physical simulation. If that changes, the model will be named here.
