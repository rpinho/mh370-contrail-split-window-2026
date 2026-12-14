# FREEZE v2: split-window (BT11 − BT12) contrail search, MODIS and VIIRS L1B

Frozen 2026-12-13, before any split-window data for any night has been downloaded or viewed.

## Disclosure: what of the target night has already been seen

- v1 (`FREEZE.md`, `RESULT.md`): the 2014-03-07 Aqua MODIS band 31 and SNPP VIIRS I5 11 µm palettes
  (GIBS) over the whole scene. A single-band line detector was run on them, and I looked at quicklooks of the
  scene and its segments.
- Exploratory chips (`out/explore_chip_*.png`): I looked at the VIIRS (≈18:53) and MODIS (≈19:08) 11 µm
  anomaly over 2-11°N, 90-99.5°E. I noted wavy N-S cold lines near 92.7-92.9°E, 5-6.5°N, the same in both
  images, and ruled them out as MH370 on timing (about 1,060 km/h needed from the 18:22 fix). I also noted
  NW-SE streak texture along the pre-turn leg.
- MTSAT-2 BT10.8 − BT12.0 at 0.04° for 18:44, 19:11 and 19:44 UTC went through the v1 detector. I looked
  at one IR1 quicklook (to check the georeferencing).
- So the target night is **not blind** in 11 µm or in coarse BTD. It is blind in 1 km BTD. The 92.8°E lines
  were seen before this freeze. Whatever v2 says about them is not an independent finding, and RESULT_v2
  must say so.

## Data

- MODIS: `MYD021KM` (C6.1) bands 31 (11.03 µm) and 32 (12.02 µm), radiance → brightness temperature with
  the Planck function at the band-effective wavenumbers (931.7 and 834.5 cm⁻¹, plus MODIS tcs/tci
  coefficients). Geolocation from `MYD03`. Kept in swath space at 1 km, with no resampling.
- VIIRS: `VNP02MOD` M15 (10.76 µm) and M16 (12.01 µm), BT from the files' own BT lookup tables;
  geolocation from `VNP03MOD`. 750 m swath space.
- Granules: the night pass that crosses 15°S-15°N, 85-105°E between 17:00 and 21:30 UTC (from CMR) on the
  target night (2014-03-07: MODIS 19:05/19:10/19:15, VIIRS 18:48/18:54/19:00) and on 20 comparison nights
  (2014-02-25 to 03-06 and 03-10 to 03-19). The list is in `dl/laads/manifest.json`.
- Only pixels with view zenith ≤ 60° are used (to limit bow-tie and pixel growth at the swath edge).

## Detector (fixed)

Per granule, in swath space with pixel size p (MODIS 1.0 km, VIIRS 0.75 km at nadir):
1. Mask: no data; BT11 < 250 K (thick ice cloud, where contrails are invisible), dilated by 3 km; and view
   zenith > 60°.
2. Fields: D = BTD = BT11 − BT12; C = −BT11. Each is high-passed by subtracting a 15 km median
   (masked pixels filled from the nearest clear pixel before filtering).
3. The v1 oriented line filter (12 orientations, line 41 km, 1-pixel centre, side bands at ±4 km, zero mean)
   on both high-passed fields. Z-scores use 1.4826 × MAD over clear pixels of the granule: Z_D, Z_C.
4. Candidate pixels: **Z_D ≥ 4.0 and Z_C ≥ 2.0** (an ice line is both high in BTD and cold), clear only. Blobs
   under 10 km of pixels are removed.
5. Probabilistic Hough (seed 0): threshold 10, minimum length 40 km, maximum gap 5 km. Segment ends go to
   lat/lon through the geolocation file.
6. Statistic S as in v1: segments with midpoint in the turn zone Z (0-12°N, 88-99°E) and a bearing (mod 180)
   in 100-140° or 160-40°, per 10⁵ km² of clear area in Z. All segments are kept for C3.

## Controls (fixed), run on the comparison nights before the target night is opened

- **C1 planted contrails.** 50 per granule on 5 comparison nights (02-26, 03-01, 03-05, 03-11, 03-14; chosen
  now for the most clear sky in the v1 GIBS runs). Straight, 120 km long, Gaussian cross-section with
  2 km FWHM (convolved with the pixel), random position and bearing, and at least 80% of the line on clear
  pixels. Peak BT11 depression ΔT = 1, 2, 3, 5 K, with BT12 depressed by 0.6 ΔT (so BTD rises by 0.4 ΔT).
  This is the usual ratio for optically thin ice at night over warm ocean. Recovery: a segment within 5 km of
  the plant over ≥ 50% of its length and within 15° of its bearing.
  **Gate: recall ≥ 70% at ΔT = 3 K (BTD +1.2 K), separately for MODIS and VIIRS.**
- **C2 comparison nights.** S on all 20 nights; the target night's rank. A signal needs S above the
  maximum of the 20 **and** a compatible segment in Z.
- **C3 air-route positive control.** The v1 corridors (±50 km great circles: Kuala Lumpur and Singapore to
  Dubai, Doha, Jeddah, London, Frankfurt and Colombo; Jakarta to Jeddah and Dubai; Perth to Dubai and
  Colombo), pooled over the 20 comparison nights. **Gate: enrichment > 2 with binomial p < 0.01.**
- **Pre-registered fallback, comparison nights only.** If C1 or C3 fails at the thresholds above, I may
  change only the thresholds in step 4 (Z_D, Z_C) and the minimum length in step 5. The tuning uses the
  comparison nights alone, and the grid is fixed now: Z_D ∈ {3.0, 3.5, 4.0, 4.5, 5.0}, Z_C ∈ {0, 1, 2, 3},
  minimum length ∈ {30, 40, 60} km. Choose the setting that passes both gates with the lowest
  comparison-night median S. That setting is written to FREEZE_v2.1.md with a timestamp **before** the
  target granules are opened. If no setting passes, the search is called underpowered and the target night
  is opened only to report S, with no claim.

## Outcomes

- Gates pass, target S > comparison maximum, and a compatible segment in Z that grows in the flight
  direction between VIIRS (≈18:53) and MODIS (≈19:08): a candidate, with image chips. It still needs flight
  tracks for attribution, and there is no anonymous 2014 source for them.
- Gates pass and nothing qualifies: a null, with C1 recall as its sensitivity and the clear fraction of Z
  as its coverage.
- Gates fail even after the fallback: underpowered; report it as such.

Attribution caveat (unchanged from v1): night departures from Kuala Lumpur and Singapore to the Gulf and Europe
share the NW-SE corridor. Only a southbound, growing line in 0-10°N, 88-97°E would be worth escalating.
