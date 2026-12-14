# FREEZE_v2.1: fallback setting, frozen before any target granule is opened

Frozen: 2026-12-14T13:36:41Z (UTC). At this time no 2014-03-07 split-window file has been read: out_v2/z holds no target
Z map, and split.py refuses the target day until out_v2/TARGET_OPEN exists (it does not yet).

Everything in FREEZE_v2.md stands except the thresholds below, chosen by its pre-registered fallback on the
20 comparison nights only. Two deviations were found and fixed on comparison nights before this freeze.

## Deviations (comparison nights only, before the target)

- **V2-D1.** MODIS bands 31/32 are converted to BT with band-centre wavelengths 11.03 and 12.02 µm and no
  tcs/tci band corrections. FREEZE_v2 named wavenumbers that do not match bands 31/32. A near-constant
  offset of a few tenths of a K in BTD is removed by the 15 km median high-pass.
- **V2-D2.** FREEZE_v2 contradicts itself on the plants: "BT12 depressed by 0.6 ΔT" lowers BTD by 0.4 ΔT,
  but the same sentence and the gate ("BTD +1.2 K" at 3 K) say BTD rises by 0.4 ΔT. That is also the
  physical sign for thin ice (12 µm absorbs more). The first plant batch used 0.6 ΔT and gave a MODIS recall of
  0.02 at 3 K. I fixed the plants to BT12 −1.4 ΔT (BTD +0.4 ΔT) and redid all 52 MODIS and 20 VIIRS planted
  Z maps. The buggy maps are kept in out_v2/z_superseded_plant_sign_bug/.
- **C3 null, as in v1.** p0 = (corridor area fraction of the box −15..15°N, 85..105°E, 0.279) × 30/180.
  It ignores where each swath actually falls, so enrichment can be biased in either direction. It was not
  changed after seeing results.

## Gates at the FREEZE_v2 setting (Z_D 4.0, Z_C 2.0, minimum 40 km)

| sensor | recall 1 / 2 / 3 / 5 K | C3 enrichment (k/n), p | C1 | C3 |
|---|---|---|---|---|
| MODIS | 0.02 / 0.09 / 0.34 / 0.81 | 1.89 (930/10575), 2e-73 | fail | fail |
| VIIRS | 0.02 / 0.20 / 0.46 / 0.80 | 0.74 (794/23091), 1.0 | fail | fail |

## Fallback grid (60 settings per sensor, comparison nights only)

- **MODIS.** 20 settings pass C1 and 22 pass C3. Exactly one passes both: **Z_D 5.0, Z_C 0, minimum
  length 60 km**.
  - Recall at 1 / 2 / 3 / 5 K: 0.02 / 0.47 / 0.79 / 0.96 (n = 650 plants each).
  - C3 enrichment 2.02 (406/4331), p 4e-39.
  - Comparison-night median S 1.71 and maximum 48.1 (03-15); 17 nights have enough clear Z.
  - False alarms: 14 of 20 comparison nights have at least one compatible segment in Z.
- **VIIRS.** 23 settings pass C1 and **none passes C3**: the best enrichment is 1.15. VIIRS is
  **underpowered** under FREEZE_v2. Its target S is reported at the FREEZE_v2 setting (4.0 / 2.0 / 40 km),
  with no claim.

## What is frozen for the target

- MODIS target granules (19:05, 19:10, 19:15) are run at Z_D 5.0, Z_C 0, minimum 60 km.
  - S is ranked against the 17 comparison nights that have S (the other 3 have no clear Z).
  - Empirical p = (1 + #{comparison S ≥ target S}) / (1 + n).
  - Signal condition (FREEZE_v2 C2): S above the comparison maximum (48.1) **and** a compatible segment in Z.
- VIIRS target granules: S at 4.0 / 2.0 / 40 km, reported only.
- Because VIIRS failed its gates, the VIIRS-to-MODIS growth test cannot be gated. The best outcome now
  available is a "MODIS-only excess, not a candidate". A null at MODIS has a sensitivity of recall 0.79 at
  3 K and 0.47 at 2 K, for 120 km lines on clear sky.
