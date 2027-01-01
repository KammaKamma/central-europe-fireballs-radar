# Column guide

Times are UTC. Coordinates are WGS84 degrees. Empty cells mean "not available". `gmn_id` / `event` is the Global Meteor Network trajectory ID (`YYYYMMDDhhmmss_xxxxx`), so every row can be traced to its source.

## `meteors_classified.csv.gz`, `fireballs.csv`, `possible_falls.csv`

Same columns. `fireballs.csv` holds magnitude −4 or brighter, `possible_falls.csv` holds classes A and B.

| Column | Meaning |
|---|---|
| `shower` | meteor shower code (IAU) or `sporadic` |
| `abs_mag`, `is_fireball` | peak absolute magnitude (at 100 km); 1 if −4 or brighter |
| `v_init_kms`, `slope_deg`, `duration_s` | entry speed, angle above the horizon, duration |
| `lat/lon/h_begin…`, `lat/lon/h_end…` | begin and end of the luminous path. **The end point is not the landing point:** wind carries stones several kilometres |
| `h_end_sigma_km`, `convergence_deg`, `n_stations` | GMN error of the end height, intersection angle of the camera planes, number of cameras |
| `photometric_mass_g` | GMN mass from brightness. Too low when the camera saturates |
| `tisserand_j`, `q_au`, `a_au`, `incl_deg` | orbit before the encounter |
| `p_land_1g`, `_10g`, `_100g` | modelled chance (0 to 1) that a piece of at least this mass landed (fast model) |
| `p_stony` | modelled chance that the body was solid stone rather than fragile |
| `largest_piece_g_median` | modelled largest piece |
| `trajectory_quality` | `good`, `medium`, `poor` |
| `fall_class` | A: `p_land_1g` ≥ 0.30, B: 0.10 to 0.30, C: 0.01 to 0.10, D: below 0.01 |
| `p_land_1g_refined` | result of the detailed model where it was run. Prefer it over `p_land_1g` |
| `region` | which selection the row comes from |

## `watcher_events.csv`

Every event that triggered the radar watcher. `valid_record = 0`: the source row was garbled (impossible speed, height or brightness), so its values are left empty. `watcher_version` 1 only saved data, version 2 also calculates.
`trigger_rating` is the automatic rating at the time of the trigger. `radar_archive = 1`: the original scans are in the branch `radar-archives`.

## `radar_search_results.csv`, `radar_echo_candidates.csv`

| Column | Meaning |
|---|---|
| `cells_checked` | radar cells that a modelled piece crossed exactly while the beam pointed there |
| `echoes_on_path` | cells with a new echo (at least −10 dBZ and 6 dB above the scans before and after) |
| `echoes_control_mean` | average count for the same pattern rotated around the radar to 67 places where nothing fell |
| `score`, `score_control_max` | echoes weighted by how unusual they are in that scan; highest score among the control places |
| `p_chance` | share of control places that score at least as high. 0.03 or less counts as conspicuous |
| `expected_dbz_…` | rough echo expected from a single stone of that mass at the nearest beam |

The candidate table lists single echoes. **They are not detections of meteorites**, as none of the events was conspicuous overall.

## `acoustic_checks.csv`

Search for a sonic boom at seismic and infrasound stations: expected arrival window and strongest peak, in seconds after the fireball. No clear boom was found.

## `allsky7_deep_fireballs.csv`

Deep fireballs seen from at least 3 AllSky7 camera sites, with an own path fitted to all cameras. Non-commercial use only, see `LICENSE-DATA.md`.

| Column | Meaning |
|---|---|
| `utc` | start of the first recording used |
| `n_sites`, `fit_rms_deg`, `convergence_deg` | camera sites used, remaining error of the fit, largest intersection angle |
| `v_init_kms`, `h_begin_km`, `h_end_km`, `slope_deg`, `heading_deg`, `duration_s` | entry speed, heights, angle above the horizon, flight direction (from north over east), longest single recording |
| `lat_end`, `lon_end` | end of the luminous path, **not the landing point** |
| `p_land_…` | modelled chance that a piece of at least this mass landed. Capped at 0.99. Only valid within the model |
| `largest_piece_g_p10`, `_p50`, `_p90` | modelled largest piece if at least 1 g landed (empty if that chance is below 0.10) |
| `speed_misfit` | how badly the model matches the speeds seen by the cameras. Up to about 5 is good, above 10 the result is doubtful |
| `region` | given for the 5 events that also have a landing area |

## `allsky7_landing_areas.csv`

Simulated landing areas for 5 of these events, one row per piece size. Model predictions, not finds. Non-commercial use only.

| Column | Meaning |
|---|---|
| `pieces` | mass range of the simulated largest pieces |
| `lat_centre`, `lon_centre` | centre of the simulated landing points |
| `r80_km` | radius around the centre that holds 80 % of them |
| `area50_km2` | smallest area that holds 50 % of them |
| `p_land_1g`, `p_land_10g` | modelled chance that a piece of at least this mass landed at all |
| `wind` | wind sounding used (station number and time) |

## `deep_fireballs_europe.csv`, `predicted_fall_areas_europe.csv`

Meteors from 2020 to 2026 that ended below 40 km at less than 30 km/s. `pe_value` / `pe_type` is the criterion of Ceplecha & McCrosky (type I: compact stone). `recovered_fall` names a known meteorite fall.
For the best of them a separate simulator with fragmentation, wind and terrain (400 runs each) gives the centre and the radius holding 50 and 90 % of the pieces. `on_land = 0`: fell into the sea.
