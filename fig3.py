"""Figure 3 for march2021-duststorm-repro: regional-mean MODIS AOD
time series over northern China, 13-20 March 2021.

Input: the same MCD19A2CMG v6.1 daily HDF files as Figure 2
(aod_0313.hdf ... aod_0320.hdf in D:\\DustStorm\\item\\data).
For each day, AOD_055 is cropped to northern China
(lon 100-125 E, lat 35-45 N) and averaged over valid pixels
(fill value -28672 and negatives excluded, scale factor 0.001).
Output: fig3_aod_series.png in the same data folder, with the
15 March peak marked.

Polish (2026-12-06): headroom above the peak so the red label no
longer touches the title, thicker line, top/right spines removed.
Second polish (2026-12-06): light fill under the curve and a small
value label on every point. Third polish (2026-12-06): the fill is
now a multi-stop gradient running green -> sand -> orange ->
deep rust, with the line and the peak label in matching rust.
Numbers are unchanged -- the series still peaks at 1.05 on 03-15.
"""

import os

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.patches import Polygon
from pyhdf.SD import SD, SDC

DATA_DIR = r"D:\DustStorm\item\data"

FILES = {
    "2021-03-13": "aod_0313.hdf",
    "2021-03-14": "aod_0314.hdf",
    "2021-03-15": "aod_0315.hdf",
    "2021-03-16": "aod_0316.hdf",
    "2021-03-17": "aod_0317.hdf",
    "2021-03-18": "aod_0318.hdf",
    "2021-03-19": "aod_0319.hdf",
    "2021-03-20": "aod_0320.hdf",
}

# CMG grid indices for lon 100-125, lat 35-45
ROW0, ROW1 = 900, 1100    # lat 45 -> 35
COL0, COL1 = 5600, 6100   # lon 100 -> 125

dates, means = [], []
for date, fname in FILES.items():
    path = os.path.join(DATA_DIR, fname)
    sd = SD(path, SDC.READ)
    raw = sd.select("AOD_055").get().astype(float)
    sd.end()
    aod = raw[ROW0:ROW1, COL0:COL1]
    aod[aod == -28672] = np.nan  # fill value
    aod = aod * 0.001            # scale factor
    aod[aod < 0] = np.nan
    dates.append(date)
    means.append(np.nanmean(aod))
    print(date, round(float(np.nanmean(aod)), 3))

peak = int(np.argmax(means))
fig, ax = plt.subplots(figsize=(9.5, 4.8))
ax.plot(dates, means, marker="o", markersize=6, linewidth=2.2,
        color="#b34a1f", markerfacecolor="white", markeredgewidth=1.6,
        zorder=3)
# vertical gradient fill under the curve: green at the bottom
# (clean air / vegetation) through sand and orange to deep rust
# at the line (an imshow gradient clipped to the curve's area)
_n = 256
_cmap = mcolors.LinearSegmentedColormap.from_list(
    "dust", ["#7fb069", "#d9b44a", "#e07b39", "#a63d1e"])
_rgba = _cmap(np.linspace(0, 1, _n)).reshape(_n, 1, 4)
_rgba[..., 3] = np.linspace(0.45, 0.9, _n).reshape(-1, 1)
_im = ax.imshow(_rgba, aspect="auto", origin="lower", zorder=1,
                extent=[-0.5, len(dates) - 0.5, 0.35, max(means)])
_clip = Polygon([(i, m) for i, m in enumerate(means)]
                + [(len(dates) - 1, 0.35), (0, 0.35)],
                closed=True, transform=ax.transData)
_im.set_clip_path(_clip)
for i, (d, m) in enumerate(zip(dates, means)):
    if i == peak:
        continue
    ax.annotate(f"{m:.2f}", (d, m), textcoords="offset points",
                xytext=(0, 9), ha="center", fontsize=9,
                color="#555555")
ax.plot(dates[peak], means[peak], marker="o", markersize=12,
        color="#9c2b0f", markeredgecolor="white", markeredgewidth=1.2,
        zorder=5)
ax.annotate(f"{dates[peak]}: {means[peak]:.2f}",
            (dates[peak], means[peak]),
            textcoords="offset points", xytext=(0, 15),
            ha="center", color="#9c2b0f", fontsize=12, fontweight="bold")
ax.set_ylim(0.35, max(means) * 1.22)
ax.set_ylabel("Regional mean AOD (0.55 µm)")
ax.set_title("Mean MODIS AOD over northern China (100–125°E, 35–45°N)",
             pad=12)
ax.tick_params(axis="x", rotation=30)
ax.grid(alpha=0.25)
ax.set_axisbelow(True)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
fig.tight_layout()
out = os.path.join(DATA_DIR, "fig3_aod_series.png")
fig.savefig(out, dpi=200)
print(f"saved {out}")
