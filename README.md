# Reproducing the 15 March 2021 Mega Dust Storm over Northern China

A small, public-data-only reproduction of the 15 March 2021 mega dust storm over northern China, using ERA5 circulation fields and MODIS aerosol optical depth.

## Question

Can the 15 March 2021 mega dust storm be reproduced from public data alone?

Specifically: can ERA5 pressure and wind fields show the Mongolian cyclone pattern behind the event, and can MODIS AOD show the dust plume moving from the Gobi towards northern China around 15 March 2021?

## Data

All data used in this project are public. No unpublished or third-party data are used.

- **ERA5 reanalysis** (Copernicus Climate Data Store, CDS): mean sea level pressure and 850 hPa wind fields, 13–17 March 2021.
- **MODIS MCD19A2CMG v6.1** (NASA LP DAAC): daily aerosol optical depth (AOD), 0.05° climate modelling grid, 13–20 March 2021. Download requires a free NASA Earthdata account.

## Figures

**Fig. 1** — ERA5 mean sea level pressure (contours, hPa) and 850 hPa wind vectors at 00 UTC on 14 and 15 March 2021. The Mongolian cyclone centre (red cross; minimum MSLP ≈ 985 hPa) moved eastward from about (111°E, 54°N) on 14 March to (119°E, 50°N) on 15 March, with a much tighter pressure gradient and strong winds over northern China on the 15th.
<img width="2600" height="1100" alt="fig1_winds" src="https://github.com/user-attachments/assets/2779706b-f2c7-4d7c-9e47-c949b6b19859" />
**Fig. 2** — MODIS MAIAC AOD at 0.55 µm (MCD19A2CMG v6.1), 13–16 March 2021. AOD stayed low on 13–14 March. On 15 March a saturated band (AOD ≥ 3) stretched from Inner Mongolia across northern China to the Beijing area; on 16 March the plume over northern China weakened while the Tarim Basin and Inner Mongolia source regions remained active. White areas are missing retrievals (cloud / fill values).
<img width="2200" height="1600" alt="fig2_aod" src="https://github.com/user-attachments/assets/e4b777da-b28a-4e64-91a7-8c12d40b3d4a" />
**Fig. 3** — Daily regional-mean AOD over northern China (100–125°E, 35–45°N), computed from the same MCD19A2CMG files for 13–20 March 2021. The regional mean stays at background level (0.44–0.46) on 13–14 March, peaks at 1.05 on 15 March, declines over 16–17 March with a secondary elevation on 18 March (0.90), and returns to background by 19–20 March — a one-day spike sitting exactly on the storm day.
<img width="1900" height="960" alt="fig3_aod_series" src="https://github.com/user-attachments/assets/78ff08e4-8e59-4b79-b615-60291574df7a" />

## How to reproduce

- Python packages: numpy, matplotlib, pyhdf (figures 2–3), xarray and netCDF4 (figure 1).
- Figure 1: ERA5 data (mean sea level pressure, u/v wind at 850 hPa) from the Copernicus Climate Data Store, 14–15 March 2021.
- Figures 2–3: MODIS MCD19A2CMG v6.1 daily files from NASA Earthdata Search, 13–20 March 2021, renamed aod_0313.hdf … aod_0320.hdf and placed in the data folder the scripts point to.
- Coastlines in figures 1–2: Natural Earth 110 m coastline (ne_110m_coastline.geojson), placed in the same data folder.

## What I found vs. the reference study

This reproduction captures the 15 March 2021 mega dust storm in the same sequence the reference study (Gui et al. 2022, *Atmospheric Chemistry and Physics* 22:7905–7932) describes.

- **Synoptic driver (Fig. 1).** A Mongolian cyclone deepens and moves east: its centre sits near (111°E, 54°N) on 14 March and near (119°E, 50°N) on 15 March, with minimum mean sea level pressure ≈ 985 hPa on both days. On the 15th the pressure gradient tightens sharply and strong winds cover northern China — the cyclone + cold-high setup the reference study identifies as the driver of the event.
- **Dust plume (Fig. 2).** MODIS MAIAC AOD stays low on 13–14 March. On 15 March a saturated band (AOD ≥ 3) stretches from Inner Mongolia across northern China to the Beijing area. On 16 March the plume over northern China weakens while the Tarim Basin and Inner Mongolia source regions remain active.
- **Timing (Fig. 3).** Regional-mean AOD over northern China (100–125°E, 35–45°N) sits at background level (≈ 0.44–0.46) on 13–14 March, peaks on 15 March (mean AOD ≈ 1.05), declines over 16–17 March with a secondary elevation on 18 March (≈ 0.90), and is back to background by 19–20 March — consistent with the one-day build-up the reference study reports: no dust transport visible on the 14th, a full plume on the 15th.
- **Comparison with the reference study.** The reference study reports a 15 March daily-mean PM10 peak of 7,058 µg/m³ and a dust plume lifted to 4–8 km, driven by the Mongolian cyclone with surface winds of 30–40 m/s. The reproduction reproduces the timing, the cyclone track and the plume geography with public data alone; PM10 was not reproduced because no public daily station series was used.

## Limitations

- MAIAC AOD retrievals can fail under the thickest dust, so the 15 March map may understate AOD where the plume is densest (white areas are missing retrievals).
- The cyclone's ERA5 minimum pressure (≈ 985 hPa) is a reanalysis value; model-based estimates differ (e.g. a CAMx simulation in Wang et al. 2022 gives ≈ 978 hPa), so the absolute minimum is not directly comparable across studies.
- No claim of new findings: this is a reproduction of an existing event with public data.
