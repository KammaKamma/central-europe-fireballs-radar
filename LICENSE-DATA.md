# Data licence

The code in `scripts/` is under the MIT licence (`LICENSE`). Everything in `data/`, `events/`, `figures/` and the radar archives in the branch `radar-archives` is under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Please credit this repository and the original sources:

| Part | Original source | Terms |
|---|---|---|
| Meteor trajectories, brightness, mass (all tables, `events/`) | [Global Meteor Network](https://globalmeteornetwork.org/data/) | CC BY 4.0. GMN asks scientific users to cite Vida et al. (2020, 2021, MNRAS) |
| German radar archives (`asb`, `boo`, `drs`, `eis`, `ess`, `fbg`, `fld`, `isn`, `mem`, `neu`, `nhb`, `oft`, `pro`, `ros`, `tur`, `umd`) | [Deutscher Wetterdienst](https://opendata.dwd.de/) | CC BY 4.0. Files unchanged, repackaged per event |
| Czech radar archives (`brd`, `ska`) | [Czech Hydrometeorological Institute](https://opendata.chmi.cz/) | CC BY 4.0. Files unchanged, repackaged per event |
| Country borders in the figures | [Natural Earth](https://www.naturalearthdata.com/) | public domain |

**Changes made to the source data:** selection by region, unit conversion, rounding, and added model results (all `p_…` columns, `fall_class`, `largest_piece_…`, landing areas, radar search).

## Used, but not included

Wind soundings (University of Wyoming), seismic and infrasound waveforms (BGR, LMU Munich, Raspberry Shake) and air traffic (OpenSky Network) went into some calculations.
Their raw data are not redistributed here, either because the terms forbid it (OpenSky) or because no clear permission was found. Camera positions are left out to protect the station operators.
