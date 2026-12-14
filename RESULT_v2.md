# RESULT_v2: split-window contrail search, 2014-03-07 (MH370 final turn)

Written 2026-12-14, after FREEZE_v2.md (2026-12-13) and FREEZE_v2.1.md (frozen 2026-12-14T13:36:41Z). The target
was opened after that freeze, at 2026-12-14T13:36:44Z (out_v2/TARGET_OPEN). No other harness's contrail result
was read before this file was written.

## Verdict

**MODIS: null.** The detector passed both gates only after the pre-registered fallback. At that setting the
target night's S is 1.65 per 10⁵ km². That ranks 10th of 18, empirical p = 0.56. The comparison median is
1.71 and the maximum is 48.1, so the target night is an ordinary night. Its compatible segments in the zone
look like the comparison nights' segments.

**VIIRS: underpowered.** No setting in the grid passed the air-route control (best enrichment 1.15). The VIIRS
target S is reported with no claim: 4.75, rank 10 of 18, p = 0.56.

The growth test (VIIRS ≈18:53 to MODIS ≈19:08) cannot be run under the gates, because VIIRS failed. So no
"candidate" outcome was reachable, and none is claimed.

**What the null covers.** For a 120 km line on clear sky in the MODIS pass (about 19:05 to 19:10 UTC), the
detector recovers 79% of lines with a 3 K BT11 drop (BTD +1.2 K), 47% at 2 K and 2% at 1 K. Nearly all of the
turn zone Z (0-12°N, 88-99°E) was clear in the MODIS swath: 1.69 million km² of clear area summed over two
granules, out of a swath area in Z of 1.78 million km².

**What it does not cover:**
- contrails fainter than about 2 K;
- contrails that were not yet formed, or had already spread, at the overpass;
- anything under thick ice cloud;
- the aircraft's whereabouts if it made no persistent contrail. Ice-supersaturation at its altitude that night is unknown.

A null here does not say the aircraft was not in Z.

## Controls

| control | MODIS (frozen Z_D 4 / Z_C 2 / 40 km) | MODIS (fallback Z_D 5 / Z_C 0 / 60 km, used) | VIIRS (frozen 4 / 2 / 40, reported) |
|---|---|---|---|
| C1 recall at 1 / 2 / 3 / 5 K | 0.02 / 0.09 / 0.34 / 0.81 | 0.02 / 0.47 / **0.79** / 0.96 | 0.02 / 0.20 / 0.46 / 0.80 |
| C1 gate (≥ 0.70 at 3 K) | fail | **pass** | fail |
| C3 air-route enrichment (k/n) | 1.89 (930/10575) | **2.02** (406/4331) | 0.74 (794/23091) |
| C3 binomial p | 2e-73 | 4e-39 | 1.0 |
| C3 gate (> 2, p < 0.01) | fail | **pass** | fail |
| comparison-night S median / max | 2.52 / – | 1.71 / 48.1 (03-15) | 8.45 / 131 (03-15) |
| comparison nights with ≥ 1 compatible segment in Z | – | 14 of 20 | 12 of 19 |

Plant counts are 650 per contrast for MODIS (13 granules × 50) and 450 per contrast for VIIRS (9
granules × 50), on the 5 named nights.

**Fallback grid.** 60 settings per sensor, comparison nights only. Full rows are in out_v2/grid_modis.jsonl and
out_v2/grid_viirs.jsonl.
- MODIS: 20 settings pass C1, 22 pass C3, and exactly one passes both (5.0 / 0 / 60). That one was frozen.
- VIIRS: 23 settings pass C1 and none passes C3.
- There is a trade-off in both sensors. Requiring the cold signal (Z_C ≥ 2-3) raises air-route enrichment but
  kills recall of the planted lines. Dropping it gives recall but lets in BTD texture that is not aligned with
  the routes.

**False-alarm baseline.** On 14 of 20 comparison nights the MODIS detector finds at least one route-compatible
segment in Z. So "a compatible line exists in the zone" is not evidence on its own, which is why the frozen
test is S ranked against the comparison nights. S varies over two orders of magnitude between nights
(0 to 48), driven by cloud-edge texture on a few nights (03-03, 03-15).

## Target night, per sensor

| | MODIS (5 / 0 / 60) | VIIRS (4 / 2 / 40) |
|---|---|---|
| granules | 19:05, 19:10 (19:15 has no Z coverage) | 18:48 (small), 18:54 (19:00 has no Z coverage) |
| clear Z area | 1.69 M km² | 1.58 M km² |
| segments (all / in Z / compatible in Z) | 381 / 36 / 28 | 2926 / 108 / 75 |
| S per 10⁵ km² | **1.65** | 4.75 |
| rank among comparison nights with S | 10 of 18 | 10 of 18 |
| empirical p (1 + #≥) / (1 + n) | **0.56** | 0.56 |
| above comparison max | no (max 48.1) | no (max 131) |

The target's compatible segments fall in two groups. Neither is a single long line.
- **About 1.8-2.6°N, 91.4-92.1°E** (seen by both sensors). This is a fan of short segments with bearings
  spread from 107° to 38°, typical of a cloud edge, not a contrail.
- **About 6.6-8.1°N, 90.2-91.3°E** (MODIS only). Again a fan, with bearings 6-38° and 160-170°.

Both groups sit well west of the 18:22 radar fix (6.8°N, 97.7°E). Reaching 90.8°E at 7°N by 19:05 needs about
1,050 km/h ground speed, the same timing problem that excluded the v1 92.8°E lines. Neither group is the
"southbound, growing line in 0-10°N, 88-97°E" that FREEZE_v2 named as worth escalating. They are listed for
completeness, not as findings.

## Deviations and disclosures

- **Prior viewing (from FREEZE_v2).** The target night had already been viewed in single-band 11 µm (v1 GIBS)
  and in exploratory chips (the 92.8°E lines), and MTSAT BTD had been run, all before FREEZE_v2. No
  split-window MODIS or VIIRS target data was read before FREEZE_v2.1.
- **V2-D1.** MODIS BT uses band-centre wavelengths 11.03 and 12.02 µm, without tcs/tci. The FREEZE_v2
  wavenumbers were wrong for bands 31/32. The constant BTD offset is removed by the high-pass.
- **V2-D2.** FREEZE_v2's plant text contradicted itself: "BT12 −0.6 ΔT" next to "BTD rises by 0.4 ΔT".
  - The first plant batch followed the 0.6 and gave a MODIS recall of 0.02 at 3 K.
  - I changed the plants to BT12 −1.4 ΔT. That matches the stated BTD effect, the gate's "BTD +1.2 K" and the
    physics of thin ice.
  - All planted maps were redone. The old maps are in out_v2/z_superseded_plant_sign_bug/.
  - This was found and fixed on comparison nights, before the target was opened.
- **C3 null (unchanged from v1).** The expected corridor fraction uses the corridor area over the fixed box
  −15..15°N, 85..105°E, not over each swath's actual footprint. VIIRS and Aqua pass over different longitudes
  at these hours, so the VIIRS enrichment of about 0.7-1.15 may partly reflect that. I did not change the
  null after seeing it. A footprint-weighted C3 is the obvious next check if VIIRS is to be rescued.
- **Comparison nights.** VIIRS has 19 comparison nights because 03-04 has no main-pass VIIRS granule in the
  manifest. Nights with less than 10⁴ km² of clear Z get no S: MODIS 02-25, 03-06, 03-13; VIIRS 02-26, 03-14.
  Ranks are over the nights that have S.
- **Memory.** VIIRS stage 1 peaked at about 0.9 GB per process, over the 0.5 GB target, so VIIRS jobs ran one
  at a time. MODIS peaked at about 0.44 GB. Everything ran nice'd on the Mini, with at most 3 compute processes.

## Files

- Protocol: FREEZE_v2.md, FREEZE_v2.1.md (read-only), out_v2/FREEZE_v2.1.sha256 (hashes of both freezes and the code at freeze time), out_v2/TARGET_OPEN.
- Code: code/v2/split.py (stage 1 Z maps and plants), code/v2/stage2.py (thresholds, Hough, C1/C3, grid),
  code/v2/stage3.py (target rank), code/v2/corridors.py (v1 corridor geometry), code/v2/run_stage1.sh.
- Outputs:
  - out_v2/z/*.npz (Z maps);
  - out_v2/grid_modis.jsonl and out_v2/grid_viirs.jsonl;
  - out_v2/eval_*.json;
  - out_v2/stage3_modis.json and out_v2/stage3_viirs.json (per-night S and the target's compatible segments);
  - logs out_v2/*.log.
