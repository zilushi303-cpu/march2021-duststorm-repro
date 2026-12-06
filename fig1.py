import json
import os

import xarray as xr
import numpy as np
import matplotlib.pyplot as plt


def draw_coast(ax):
    with open(r"D:\DustStorm\item\data\ne_110m_coastline.geojson",
              encoding="utf-8") as f:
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
            ax.plot([p[0] for p in line], [p[1] for p in line],
                    color="black", lw=0.5)


# The .nc files are located automatically: the first folder below
# that actually contains era5_wind_0314.nc wins, so the script runs
# no matter which folder it is started from.
_CANDIDATES = [r"D:\DustStorm\item\data", r"D:\DustStorm\item\code",
               r"D:\DustStorm\item", r"D:\DustStorm"]
DATA_DIR = next((d for d in _CANDIDATES
                 if os.path.exists(os.path.join(d, "era5_wind_0314.nc"))),
                _CANDIDATES[0])

w14 = xr.open_dataset(os.path.join(DATA_DIR, "era5_wind_0314.nc"))
w15 = xr.open_dataset(os.path.join(DATA_DIR, "era5_wind_0315.nc"))
ms = xr.open_dataset(os.path.join(DATA_DIR, "era5_mslp.nc"))

cases = [(w14, 0, "2021-03-14 00 UTC"), (w15, 1, "2021-03-15 00 UTC")]
fig, axes = plt.subplots(1, 2, figsize=(13, 5.5), sharey=True)

for ax, (w, ti, title) in zip(axes, cases):
    u = w["u"].isel(valid_time=0, pressure_level=0)
    v = w["v"].isel(valid_time=0, pressure_level=0)
    msl = ms["msl"].isel(valid_time=ti) / 100.0  # Pa -> hPa
    lon, lat = u.longitude.values, u.latitude.values

    cs = ax.contour(lon, lat, msl.values, levels=np.arange(980, 1050, 4),
                    colors="steelblue", linewidths=0.8)
    ax.clabel(cs, fontsize=7, fmt="%d")
    ax.quiver(lon[::12], lat[::12], u.values[::12, ::12], v.values[::12, ::12], scale=300)

    j, i = np.unravel_index(np.nanargmin(msl.values), msl.values.shape)
    ax.plot(lon[i], lat[j], "rx", ms=10, mew=2)
    ax.annotate(f"min {msl.values[j, i]:.0f} hPa", (lon[i], lat[j]),
                fontsize=8, color="red", xytext=(5, 5), textcoords="offset points")
    draw_coast(ax)
    ax.set_xlim(lon.min(), lon.max())
    ax.set_ylim(lat.min(), lat.max())
    ax.set_title(title)
    ax.set_xlabel("Longitude")
axes[0].set_ylabel("Latitude")

plt.tight_layout()
_out = os.path.join(DATA_DIR, "fig1_winds.png")
plt.savefig(_out, dpi=200)
print(f"saved {_out}")
