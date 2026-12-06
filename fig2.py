"""Figure 2 for march2021-duststorm-repro: MODIS AOD, 13-16 March 2021.

Input: MCD19A2CMG v6.1 daily HDF files, one per day, downloaded from
NASA Earthdata Search (NOT AppEEARS -- verified 2026-12-01 that
AppEEARS does not list MCD19A2CMG at all). The files live in
D:\\DustStorm\\item\\data (path updated 2026-12-02) and are renamed
aod_0313.hdf ... aod_0320.hdf (2021-03-15 = aod_0315.hdf). This
script uses the 03-13..03-16 files; Figure 3 reuses 03-17..03-20.
Output: fig2_aod.png, saved into the same data folder.

Polish (2026-12-02): coastlines overlaid from Natural Earth 110m
(ne_110m_coastline.geojson, must sit in the same data folder) and
the colorbar layout fixed so it no longer covers the 03-16 title.

Layer: AOD_055 (daily averaged AOD, 550 nm green band). This is the
CMG product's own SDS name -- NOT Optical_Depth_055, which belongs
to the 1 km MCD19A2 product. Values are int16, scale factor 0.001,
fill value -28672. Grid is global 0.05 deg: 3600 rows (lat 90 to -90)
x 7200 cols (lon -180 to 180). The crop below takes lon 70-140,
lat 20-60 -- the same box as Figure 1.
"""

import json
import os

import numpy as np
import matplotlib.pyplot as plt
from pyhdf.SD import SD, SDC

DATA_DIR = r"D:\DustStorm\item\data"

FILES = {
    "2021-03-13": "aod_0313.hdf",
    "2021-03-14": "aod_0314.hdf",
    "2021-03-15": "aod_0315.hdf",
    "2021-03-16": "aod_0316.hdf",
}

# CMG grid indices for lon 70-140, lat 20-60 (checked 2026-12-01)
ROW0, ROW1 = 600, 1400   # lat 60 -> 20
COL0, COL1 = 5000, 6400  # lon 70 -> 140


def draw_coast(ax):
    path = os.path.join(DATA_DIR, "ne_110m_coastline.geojson")
    with open(path, encoding="utf-8") as f:
        gj = json.load(f)
    for feat in gj["features"]:
        geom = feat["geometry"]
        if geom is None:
            continue
        if geom["type"] == "LineString":
            lines = [geom["coordinates"]]
        elif geom["type"] == "MultiLineString":
            lines = geom["coordinates"]
        else:
            continue
        for line in lines:
            xs = [p[0] for p in line]
            ys = [p[1] for p in line]
            ax.plot(xs, ys, color="black", lw=0.5)


fig, axes = plt.subplots(2, 2, figsize=(11, 8), sharex=True, sharey=True,
                         constrained_layout=True)

for ax, (date, fname) in zip(axes.flat, FILES.items()):
    path = os.path.join(DATA_DIR, fname)
    sd = SD(path, SDC.READ)
    raw = sd.select("AOD_055").get().astype(float)
    sd.end()
    assert raw.shape == (3600, 7200), f"{fname}: unexpected shape {raw.shape}"
    aod = raw[ROW0:ROW1, COL0:COL1]
    aod[aod == -28672] = np.nan  # fill value
    aod = aod * 0.001            # scale factor
    aod[aod < 0] = np.nan
    im = ax.imshow(aod, extent=[70, 140, 20, 60], origin="upper",
                   vmin=0, vmax=3, cmap="YlOrRd")
    draw_coast(ax)
    ax.set_xlim(70, 140)
    ax.set_ylim(20, 60)
    ax.set_title(date)
    ax.set_xlabel("Longitude")
    ax.set_ylabel("Latitude")

fig.colorbar(im, ax=axes, label="AOD (0.55 µm)", shrink=0.85, pad=0.02)
out = os.path.join(DATA_DIR, "fig2_aod.png")
plt.savefig(out, dpi=200)
print(f"saved {out}")
