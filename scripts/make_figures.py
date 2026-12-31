"""Rebuild the figures from the published data.

  pip install numpy pandas matplotlib h5py
  python scripts/make_figures.py BORDERS.geojson [RADAR_DIR]

BORDERS.geojson: Natural Earth ne_50m_admin_0_countries.geojson (public domain).
RADAR_DIR: folder with the unpacked radar archives from the branch radar-archives; without it the radar figure is skipped.
"""
import glob
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INK, SOFT, GRID, GREY = "#191919", "#666666", "#e4e4e4", "#c9c9c9"
BLUE, ORANGE = "#257de0", "#f47230"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT,
                     "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False, "figure.facecolor": "white", "savefig.facecolor": "white"})
META = {"Software": None}


def borders(ax, path, **kw):
    for f in json.load(open(path, encoding="utf-8"))["features"]:
        g = f["geometry"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            r = np.array(poly[0])
            ax.plot(r[:, 0], r[:, 1], **{"color": "#8a8a8a", "lw": .7, "zorder": 2, **kw})


def title(fig, text, sub):
    fig.text(.02, .975, text, fontsize=14, weight="bold", va="top")
    fig.text(.02, .935, sub, fontsize=9.5, color=SOFT, va="top")


def overview(m, geo):
    fig, ax = plt.subplots(figsize=(9, 9.6)); fig.subplots_adjust(.06, .07, .98, .885)
    ax.scatter(m.lon_end, m.lat_end, s=1.2, color=GREY, lw=0, zorder=1, rasterized=True, label=f"all classified meteors ({len(m):,})")
    f, a = m[m.is_fireball == 1], m[m.fall_class == "A"]
    ax.scatter(f.lon_end, f.lat_end, s=20, color=BLUE, edgecolor="white", lw=.5, zorder=3, label=f"fireballs, magnitude −4 or brighter ({len(f)})")
    ax.scatter(a.lon_end, a.lat_end, s=80, marker="D", color=ORANGE, edgecolor="white", lw=1, zorder=4, label=f"class A: P(≥1 g on the ground) ≥ 30 % ({len(a)})")
    borders(ax, geo); ax.set_xlim(5.3, 15.7); ax.set_ylim(46.5, 55.3); ax.set_aspect(1 / math.cos(math.radians(51)))
    ax.set_xlabel("longitude (°E)"); ax.set_ylabel("latitude (°N)")
    leg = ax.legend(loc="upper left", frameon=True, framealpha=.95, edgecolor=GRID, fontsize=9, markerscale=1)
    leg.legend_handles[0].set_sizes([14])
    title(fig, "Where the meteors ended", "End points of the luminous path. Dense box (Bavaria and neighbours): 2019 to 2026. Rest of the map: December 2026 only.")
    fig.savefig(ROOT / "figures/overview_map.png", dpi=150, metadata=META); plt.close(fig)


def height_speed(m):
    fig, ax = plt.subplots(figsize=(9, 5.8)); fig.subplots_adjust(.08, .11, .98, .86)
    ax.scatter(m.v_init_kms, m.h_end_km, s=1.5, color=GREY, lw=0, rasterized=True, label="class C and D: below 10 %")
    for c, col, mk, t in (("B", BLUE, "o", "class B: 10 to 30 %"), ("A", ORANGE, "D", "class A: 30 % or more")):
        q = m[m.fall_class == c]; ax.scatter(q.v_init_kms, q.h_end_km, s=38, color=col, marker=mk, edgecolor="white", lw=.8, label=f"{t} ({len(q)})", zorder=3)
    ax.set_xlim(10, 74); ax.set_ylim(28, 125); ax.grid(color=GRID, lw=.6); ax.set_axisbelow(True)
    ax.set_xlabel("speed at entry (km/s)"); ax.set_ylabel("end height (km)")
    leg = ax.legend(loc="lower right", frameon=True, framealpha=.95, edgecolor=GRID, fontsize=9); leg.legend_handles[0].set_sizes([14])
    title(fig, "Only slow, deep meteors can drop a stone", "Each dot is one meteor. The percentage is the modelled chance that at least 1 g reached the ground.")
    fig.savefig(ROOT / "figures/height_speed.png", dpi=150, metadata=META); plt.close(fig)


def sweep(path):
    """Lowest reflectivity sweep of an ODIM HDF5 file: lon, lat, dBZ (NaN = no echo)."""
    import h5py
    with h5py.File(path) as h:
        w = h["where"].attrs
        ds = min((h[n] for n in h if n.startswith("dataset")), key=lambda d: float(d["where"].attrs["elangle"]))
        q = ds["data1/what"].attrs; raw = ds["data1/data"][()]; v = raw * float(q["gain"]) + float(q["offset"])
        v[(raw == q["nodata"]) | (raw == q["undetect"])] = np.nan
        n, k = raw.shape; az = np.radians(np.asarray(ds["how"].attrs["startazA"], float)); az = np.r_[az, az[:1]]
        r = (float(ds["where"].attrs["rstart"]) + np.arange(k + 1) * float(ds["where"].attrs["rscale"])) * math.cos(math.radians(float(ds["where"].attrs["elangle"])))
        la0, lo0 = float(w["lat"]), float(w["lon"])
        return lo0 + np.outer(np.sin(az), r) / (111320 * math.cos(math.radians(la0))), la0 + np.outer(np.cos(az), r) / 111320, v, (lo0, la0)


def radar(events, folder, geo):
    fig, axs = plt.subplots(1, len(events), figsize=(6.4 * len(events), 6.6)); fig.subplots_adjust(.05, .09, .915, .83, wspace=.16)
    cmap = matplotlib.colors.LinearSegmentedColormap.from_list("b", ["#cce3fd", "#6aabf1", "#257de0", "#1757ac", "#0e3d7e"])
    for ax, (ev, st, name) in zip(axs, events):
        e = json.load(open(ROOT / f"events/{ev}/event.json")); t0 = datetime.fromisoformat(e["utc"]).timestamp() + 480
        def when(p):
            s = "".join(c for c in p.rsplit("-20", 1)[-1].split("-")[0] if c.isdigit())
            return datetime.strptime("20" + s[:12], "%Y%m%d%H%M%S").replace(tzinfo=timezone.utc).timestamp()
        files = glob.glob(f"{folder}/{ev}/{st}/sweep_vol_z/*"); best = min(files, key=lambda p: abs(when(p) - t0))
        lon, lat, v, _ = sweep(best)
        im = ax.pcolormesh(lon, lat, v, cmap=cmap, vmin=-20, vmax=40, rasterized=True, zorder=1)
        borders(ax, geo, color="#b0b0b0")
        tr = e["trajectory"]; ax.annotate("", (tr["lon_end"], tr["lat_end"]), (tr["lon_begin"], tr["lat_begin"]), arrowprops={"arrowstyle": "-|>", "color": INK, "lw": 1.6}, zorder=5)
        for f in json.load(open(ROOT / f"events/{ev}/landing_area.geojson"))["features"]:
            r = np.array(f["geometry"]["coordinates"][0]); ax.plot(r[:, 0], r[:, 1], color=ORANGE, lw=1.8, zorder=4)
        c = e["landing_area_if_any_piece_landed"]["50"]["centre"]; cx, cy = (c[1] + tr["lon_end"]) / 2, (c[0] + tr["lat_end"]) / 2
        ax.set_xlim(cx - .62, cx + .62); ax.set_ylim(cy - .39, cy + .39); ax.set_aspect(1 / math.cos(math.radians(cy)))
        ax.set_title(f"{e['utc'][:10]}, {e['utc'][11:16]} UTC, radar {name}\nP(≥1 g) {e['fall_model']['p_land']['>=1 g']:.0%}, scan {datetime.fromtimestamp(when(best), timezone.utc):%H:%M} UTC", loc="left", fontsize=10)
        ax.set_xlabel("longitude (°E)"); ax.set_ylabel("latitude (°N)")
    cb = fig.colorbar(im, cax=fig.add_axes([.935, .14, .012, .62])); cb.set_label("radar reflectivity (dBZ)"); cb.outline.set_visible(False)
    title(fig, "Weather radar over the predicted landing areas", "Arrow: luminous path. Orange: areas holding 50, 80 and 95 % of the modelled pieces, if any landed. No falling stone was detected in either case.")
    fig.savefig(ROOT / "figures/radar_examples.png", dpi=140, metadata=META); plt.close(fig)


if __name__ == "__main__":
    m = pd.read_csv(ROOT / "data/meteors_classified.csv.gz")
    overview(m, sys.argv[1]); height_speed(m)
    if len(sys.argv) > 2:
        radar([("20261228224749_zBvY7", "pro", "Prötzel"), ("20261227183414_RcBTv", "drs", "Dresden")], sys.argv[2], sys.argv[1])
