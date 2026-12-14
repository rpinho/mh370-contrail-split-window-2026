# Contrail scout: result (2026-12-13)

Protocol: `FREEZE.md` (frozen before the target scene was analysed). Code: `code/`. Outputs: `out/`.
Overpass table: `overpasses.md` (made by `code/overpass.py`).

## 1. Anonymous data access, 2014-03-07 18:00 to 2014-03-08 01:00 UTC, 15°S-15°N, 85-105°E

Checked 2026-12-13 with plain `curl`. No sign-in, no token, nothing ordered.

| Source | What | URL | Anonymous? | Format, values | Resolution | Coverage of the window |
|---|---|---|---|---|---|---|
| NASA GIBS (WMS/WMTS) | Aqua MODIS band 31 (11.0 µm) night | `https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi`, layer `MODIS_Aqua_Brightness_Temp_Band31_Night` | **Yes** | Rendered PNG, but every colour maps one-to-one to a 0.63 K bin (255 bins, 180-340 K) in the published colormap `colormaps/v1.3/MODIS_Brightness_Temp_Band31.xml`; inversion matched 100% of pixels. Single band only, no band 32, so no split-window BTD | 1 km grid | Granules 19:05, 19:10, 19:15 UTC cover the whole box (swath about 83-108°E at the equator) |
| NASA GIBS | SNPP VIIRS I5 (11.45 µm) night | same, layer `VIIRS_SNPP_Brightness_Temp_BandI5_Night` | **Yes** | Same kind of palette PNG, 0.63 K bins; no M15/M16, no BTD | 375 m native, 250 m grid | Granules 18:48, 18:54, 19:00 UTC cover the whole box |
| NASA GIBS | Aqua MODIS cloud-top temperature, night | layer `MODIS_Aqua_Cloud_Top_Temp_Night` | Yes | Palette PNG | 2 km | as Aqua |
| NASA CMR | Granule metadata (times, footprints) for MYD021KM, MYD03, VNP02IMG, GPM 1C MHS, GHRSST L2P | `https://cmr.earthdata.nasa.gov/search/granules.json` | **Yes** | JSON | n/a | gives exact Aqua and SNPP pass times |
| LAADS DAAC | MODIS L1B MYD021KM + MYD03 (bands 31 and 32), VIIRS VNP02MOD/VNP03MOD (M15, M16) | `https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/61/MYD021KM/2014/066/` | Listing yes; **file download no**: 303 to `/profiles/licenses/...`; the Earthdata Cloud copy 302s to `urs.earthdata.nasa.gov/oauth/authorize`; OPeNDAP 302s to `/oauth/login` | HDF4 / NetCDF4, calibrated radiances | 1 km (MODIS), 750 m (VIIRS M) | Same passes as GIBS, with both split-window bands |
| CEReS Chiba | **MTSAT-2 gridded V2.0**, IR1 10.8 µm, IR2 12.0 µm, IR3 6.75, IR4 3.7 | `ftp://mtsat.cr.chiba-u.ac.jp/pub/MTSAT-2/gridded_V2.0/201403/` (also native HRIT in `.../MTSAT-2/HRIT/201403/07/`) | **Yes** (anonymous FTP) | 10-bit counts, count-to-K table in every file header: real values, split window | 0.04° grid; native 4 km at the sub-point (145°E), about 7-9 km E-W footprint over 95°E (view zenith 55-60°) | Full disk at x:32 (box scanned about x:40-x:48 UTC), north half at x:01 (box north of about 2°S scanned about x:09-x:13) and some x:14. In the window: 18:32, 19:01, 19:32, 20:01, ... |
| CEReS Chiba | Himawari-8/9 gridded | `ftp://hmwr829gr.cr.chiba-u.ac.jp/gridded/FD/` | Yes | | | Starts 2015-07: not applicable |
| AWS `noaa-cdr-patmosx-radiances-and-clouds-pds` | PATMOS-x v06 (AVHRR, per satellite and node, daily) incl. 11 and 12 µm BT | `https://noaa-cdr-patmosx-radiances-and-clouds-pds.s3.amazonaws.com/data/2014/` | **Yes** | NetCDF4, real values, about 480-570 MB per file | 0.1° (about 11 km), sampled from GAC | NOAA-18/19 night passes present. Too coarse for a contrail |
| AWS `noaa-jpss` | SNPP VIIRS: only the Day-Night Band SDR (reprocessed V2) for 2014; no M15/M16/I5 | `https://noaa-jpss.s3.amazonaws.com/SNPP/VIIRS/` | Yes | HDF5 | 750 m | DNB is visible light; the moon (about 6 days old) had set by 01:30 local, so no contrail contrast. Not useful |
| PO.DAAC GHRSST L2P | AVHRR NOAA-18/19, Metop, VIIRS SST | `archive.podaac.earthdata.nasa.gov/podaac-ops-cumulus-public/...` | Mixed: some granules in the public bucket, others in `-protected` (Earthdata) | NetCDF, SST only | 1-4 km | Cloudy pixels (contrails included) are masked. Not useful |
| NOAA CLASS | AVHRR GAC/LAC/HRPT L1b, VIIRS SDR, DMSP | `https://www.class.noaa.gov/` | Home page loads anonymously; orders go through a CLASS user account (not tried, by rule) | L1b | GAC 4 km, LAC/FRAC 1.1 km | NOAA-19 19:09-19:17, NOAA-18 20:41-20:50 |
| EUMETSAT Data Store | Meteosat-7 IODC MVIRI (57.5°E) | `https://data.eumetsat.int` | Not verified (no MVIRI collection found in what I could read; downloads use an EUMETSAT account) | | 5 km IR, **one** IR window channel (10.5-12.5 µm), no split window | Half-hourly. Not worth a sign-in for this |
| MOSDAC (ISRO) | INSAT-3D imager TIR1/TIR2 (split window), Kalpana-1 VHRR (one TIR, 8 km) | `https://www.mosdac.gov.in` | Registration required (documented; not tried) | HDF5 | INSAT-3D 4 km | Half-hourly; 82°E is closer to the region than MTSAT-2 |
| JAXA P-Tree | Himawari-8/9 | | Registration; data start 2015 | | | Not applicable |
| NCEI GridSat-B1 | Merged geostationary IR window | (path tried returned 404; not pursued) | | | 0.07°, 3-hourly, window only | Too coarse |
| DMSP OLS (NCEI/EOG) | thermal 10.5-12.6 µm | not checked | | | 2.7 km fine | F16 22:15, F17 23:11 (outside the turn window) |

## 2. Overpasses over the box (computed)

TLEs: Jonathan McDowell's archive (`https://www.planet4589.org/space/elements/`), anonymous. Its last element sets for
Aqua, SNPP, NOAA-15/18/19 and Metop-A/B are from 2013-04-22 (319 days early), so plain SGP4 is minutes off
(Aqua was 33 min off). I re-anchored the along-track phase: Aqua and SNPP to their CMR granule edges (check: the
model's longitude at the anchor time is within 0.5° of the granule footprint), NOAA-18/19 and Metop-A/B to the GPM 1C MHS
orbit start times in CMR (orbit start = southernmost point). NOAA-15 has no anchor (times uncertain by tens of
minutes). DMSP TLEs were current (8-22 days old).

See `overpasses.md`. In the turn window (18:22-19:41):

| Sensor | Time over the box (UTC) | Subsatellite longitude near the equator | Source of time |
|---|---|---|---|
| MTSAT-2 (geo) | 18:40-18:48 (18:32 full disk); 19:09-19:13 (19:01 north half); 19:40-19:48 (19:32 full disk) | 145°E (view zenith 55-60°) | file headers (per-line MJD) |
| SNPP VIIRS | 18:52-19:01 (CMR granules 18:48-19:06) | 97.4°E | CMR + TLE |
| Aqua MODIS | 19:07-19:15 (CMR granules 19:05-19:20) | 96.5°E | CMR + TLE |
| NOAA-19 AVHRR | 19:09-19:17 | 97.8°E | TLE re-anchored to GPM 1C |
| NOAA-18 AVHRR | 20:41-20:50 | 107.0°E (east edge) | TLE re-anchored |
| Metop-A, Metop-B | none in 17:30-01:30 (09:30 descending orbit; night passes about 15 UTC) | | TLE re-anchored |
| NOAA-15 | about 21:57-22:06 | 104.7°E | TLE not anchored |
| DMSP F16 / F17 / F18 | 22:15 / 23:11 / 00:30 | 99.1 / 100.6 / 110.2°E | fresh TLE |

So three 11 µm snapshots fall inside the turn window over the region: VIIRS about 18:56, MODIS about 19:11,
NOAA-19 about 19:13, plus MTSAT-2 at about 18:44, 19:11 and 19:44.

## 3. Frozen search (FREEZE.md): ran, and it is **uninformative**

Anonymous data with real values at ≤ 4 km existed (GIBS 11 µm palettes at 1 km, invertible to 0.63 K bins), so
the frozen search ran on: A1 Aqua MODIS band 31 (≈19:08 UTC), A2 SNPP VIIRS I5 (≈18:53 UTC), B MTSAT-2
split window (18:44, 19:11, 19:44 UTC). Per-night tables: `out/summary_modis.md`, `out/summary_viirs1k.md`;
segments per night: `out/scene_*.json`; planted-control results: `out/plant_*.json`.

| Control | A1 MODIS B31 (1 km) | A2 VIIRS I5 (run at 1 km, see D1) | B MTSAT-2 BTD (0.04°) | Gate |
|---|---|---|---|---|
| C1 recall of planted 120 km contrails | 1 K: 0/200; 2 K: 0/150; **3 K: 2/200 (1%)**; 5 K: 75/200 (38%) | 1 K: 0/100 (the other contrasts were killed, see D2) | 0.5-3 K: 0/80 in all (few plants placed, see D3) | needs ≥ 70% at 3 K: **FAIL** in all three |
| C2 target night vs 20 control nights (S = MH370-compatible segments in the turn zone per 10⁵ km²) | target 4.54; controls median 0.73, max 8.15; rank 3 of 21 | target 0.65; controls median 0.26, max 1.74; rank 5 of 20 | 18:44: 0.19, 19:11: 0.32, 19:44: 0.26 (no control nights run) | needs target > control max: **no** |
| C3 air-route enrichment (segments in ±50 km great-circle corridors and within 15° of their bearing) | 209 of 9,505 vs 4.6% expected: enrichment 0.47, p = 1 | 44 of 2,751: enrichment 0.34, p = 1 | not run | needs > 2 with p < 0.01: **FAIL** |

Reading: the detector does not find planted contrails of realistic contrast (1-3 K) in these scenes, and its
detections are not concentrated on the busy night air routes, so they are not contrails. They sit on cloud
edges and on the NW-SE cloud-street and SST texture that is common in this region at night. Segment counts
swing from 3 to 1,644 per night with cloud amount. The target night's relatively high MODIS S (rank 3 of 21)
is the same texture and means nothing, because C1 and C3 failed. **By the frozen rules, the result is
uninformative. It neither finds nor excludes an MH370 contrail.**

Why it fails (diagnosis, after the fact): a single 11 µm band cannot tell thin ice cloud from warm-water
texture and low cloud. The split-window difference BTD(11-12 µm) can, because thin ice cloud has BTD of
1-3 K while SST texture and low cloud do not. The 0.63 K palette bins also eat most of a 1-3 K
signal once it is diluted over a 1 km pixel. MTSAT-2 has the split window, but its footprint over 95°E is
about 7-9 km, so a 2 km contrail is diluted about 4x.

### Deviations (logged, not hidden)

- D1. VIIRS at its frozen 0.005° grid was killed by the OS (SIGTERM, about 690 MB) on this loaded machine,
  three times. It ran instead at 0.01° (2x2 mean of the 0.005° palette values), as layer `viirs1k`.
- D2. Many runs were killed at random by the same OS limit. `code/run_all.sh` retries each step up to three
  times. Still missing: VIIRS scene 2014-03-03, VIIRS plants at 2, 3 and 5 K, and MODIS plant batch 0 at 2 K.
  The MODIS result does not depend on these (recall at 3 K is 1% over 200 plants).
- D3. MTSAT-2: the background window was set to 60 km (15 km is under 4 pixels), before B was run.
  A bug in plant placement (clear test on the pseudo-temperature) let only 3-7 plants per batch through
  (20 per contrast). None was recovered. No MTSAT control nights were run. Treat B as a sketch.
- D4. The detector code was changed between the first target run and the controls, to process row blocks
  (for memory) and to use overlap-add convolution. The target night gave identical numbers before and after
  (684 segments, 109 in zone, 70 compatible).

### Exploratory look (not part of the frozen test; no claim)

`out/explore_chip_2-9N_90-96E.png` and `out/explore_chip_5-11N_93-99.5E.png` put the VIIRS (≈18:53) and
MODIS (≈19:08) 11 µm anomaly side by side.
- The most line-like cold features in the turn zone are wavy, roughly N-S lines near 92.7-92.9°E, 5-6.5°N.
  They are the same shape and length in both images, so nothing was laid between 18:53 and 19:08. They also
  cannot be MH370's: from the 18:22 fix (6.8°N 97.7°E) to 92.8°E is about 550 km, which would need about
  1,060 km/h ground speed to get there by 18:53. A 777 cruises at about 900 km/h true airspeed, and the
  upper winds there are light easterlies.
- Along the pre-turn NW leg, the scene is full of NW-SE streaks (cloud streets / SST texture) that share the
  airway bearing. At this quantisation, a contrail along N571 could not be picked out of them.

## 4. What one free sign-in would unlock (the author's decision; nothing was signed into)

**NASA Earthdata Login (free)** would unlock LAADS DAAC L1B with both split-window bands at full precision.
This is the decisive upgrade: it gives a BTD-based detector (Mannstein-type) on real radiances, with the
same planted, control-night and air-route controls.
Exact files for the target night (collection 6.1, or the 007 NetCDF equivalents also listed in CMR):

| File | Size |
|---|---|
| `MYD021KM.A2014066.1905.061.2018052084154.hdf` | 61 MB |
| `MYD021KM.A2014066.1910.061.2018052084159.hdf` | 66 MB |
| `MYD021KM.A2014066.1915.061.2018052084200.hdf` | 65 MB |
| `MYD03.A2014066.1905.061.2018051175154.hdf` | 32 MB |
| `MYD03.A2014066.1910.061.2018051175747.hdf` | 26 MB |
| `MYD03.A2014066.1915.061.2018051175559.hdf` | 26 MB |
| `VNP02MOD.A2014066.1848.002.2021021045338.nc` | 62 MB |
| `VNP02MOD.A2014066.1854.002.2021021045509.nc` | 64 MB |
| `VNP02MOD.A2014066.1900.002.2021021045359.nc` | 66 MB |
| `VNP03MOD.A2014066.1848.002.2021021011104.nc` | 53 MB |
| `VNP03MOD.A2014066.1854.002.2021021011458.nc` | 44 MB |
| `VNP03MOD.A2014066.1900.002.2021021011405.nc` | 40 MB |

Base URLs: `https://ladsweb.modaps.eosdis.nasa.gov/archive/allData/61/MYD021KM/2014/066/` (and `MYD03`),
`.../allData/5200/VNP02MOD/2014/066/` (and `VNP03MOD`). Total about 600 MB for the target night. The same six
granules per night for the 20 control nights come to about 12 GB.
Two snapshots 15 minutes apart (VIIRS 18:53, MODIS 19:08) also allow a growth test: a contrail being laid
during the window gets longer, in the flight direction, between the two images.

Second choices:
- **MOSDAC registration (ISRO)** for INSAT-3D imager TIR1/TIR2 (4 km, split window, from 82°E, so view zenith
  about 15-25° over the turn zone instead of 55-60°), half-hourly at about 18:30, 19:00 and 19:30. This is
  the best geostationary time series for watching a line grow.
- **NOAA CLASS account** for NOAA-19 AVHRR at 19:09-19:17 (GAC 4 km certainly archived; LAC/HRPT only if a
  station recorded it). It adds a third look at about the MODIS time. Lower priority.

Attribution, even with L1B: overnight traffic from Kuala Lumpur and Singapore to the Gulf and Europe uses the
same NW-SE corridor, and there is no anonymous source of 2014 flight tracks. Only a southbound line in
0-10°N, 88-97°E that grows between 18:53 and 19:08 would be worth taking further.
