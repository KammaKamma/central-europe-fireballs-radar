# Radar archives

Original weather radar volume scans (ODIM HDF5) around fireball events, one ZIP per event, sorted by month. The weather services delete these scans after a few days.

- **Sources:** Deutscher Wetterdienst (opendata.dwd.de) and Czech Hydrometeorological Institute (opendata.chmi.cz; stations `brd`, `ska`)
- **Licence:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Files are unchanged, only repackaged
- **Structure:** `EVENT/STATION/PRODUCT/FILE`. `vol_z` reflectivity, `vol_u` unfiltered reflectivity, `vol_v` radial velocity, `vol_rhohv` correlation coefficient
- **Before 23 December 2026** the German reflectivity is the filtered product, which removes most weak echoes

What each event is, and whether it could have dropped a stone, is listed in [`data/watcher_events.csv`](../main/data/watcher_events.csv) on the main branch.
To download a single archive, open it here and choose *Download raw file*. To clone only the tables: `git clone --single-branch https://github.com/KammaKamma/central-europe-fireballs-radar`.
