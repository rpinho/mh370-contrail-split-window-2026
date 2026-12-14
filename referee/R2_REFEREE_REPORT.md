# Referee report, round 2: MH370 split-window contrail search (MODIS-Aqua / VIIRS-SNPP), 2014-03-07

## 1. Executive assessment

The revised claim is much narrower and mostly honest. The claim is "no excess of route-compatible segments vs comparison nights; the statistic cannot see one contrail; the air-route control is not demonstrated; VIIRS no claim". I could reproduce the central numbers. I re-ran the frozen detector on the 2014-03-07 MODIS granules and got 18 + 10 = 28 compatible segments in Z. That gives S = 1.653 at 5/0/60. At 4/2/40 I got 74 + 19 = 93, which gives S = 5.49. Rank 10 of 18, p = 0.556 and rank 9, p = 0.50 follow from out_v2 arithmetic. On a 2014-03-14 plant batch (granule 19:10) I recovered 45/50 (3 K) and 31/50 (2 K) at the fallback setting, and 17/50 and 6/50 at the frozen one. These match the authors' night-level recalls.

Remaining weaknesses:
1. The pre-registration chain rests on self-reported mtimes. There is no external timestamp. The fallback was applied to an analysis whose plant model had been changed after seeing results (V2-D2).
2. The "gates passed" language is still in the pre-registered text (RESULT_v2). C3 passes at 2.016 vs 2.0 on an invalid p-value, and rests on two nights. R1 says this, but the C3 design is also conceptually weak (see (c)).
3. The post-hoc planted-in-target test is useful and correctly labelled. Its "1 night in 4" false-alarm figure is selective: at 2 K it is 9 of 20.
4. Bounding of the null is adequate in R1 but still leans on optimistic plants (nominal pixel off-nadir, peak amplitude below nominal ΔT).
5. Prior art is cited but incompletely. Ulich et al. also published contrail-based final-turn claims in the 2019 Godfrey/Iannello/Ulich work.

The conclusion "ordinary night, no single-line attribution possible" is supported. Nothing in the target data argues the other way. The release would not mislead if the fixes below are made. Remaining fixes are wording and documentation; none changes the numbers.

## 2. Detailed audit

### (a) Pre-registration integrity
- **Order.**
  - Timestamps in this copy (EST) convert to UTC and agree with PROVENANCE.md and check_in_lane.txt.
  - FREEZE_v2.md is 2026-12-13 18:38Z.
  - The comparison-grid logs and jsonl end at 13:36Z on 12-14.
  - FREEZE_v2.1.md is 13:36:41Z.
  - TARGET_OPEN is 13:36:44Z.
  - Target Z maps were produced at 13:37-13:40Z.
  - RESULT_v2 is 13:42Z.
  - The lane hash check passes for FREEZE_v2, FREEZE_v2.1, corridors, split, stage2, stage3 and RESULT_v2.
- **Code gate.** `split.py` refuses the target day without TARGET_OPEN. `stage2.evaluate(target=False)` skips target files. The job lists contain no 03-07 entries. Grid rows and stage-1 logs contain no target night. I found no step touching target split-window pixels before TARGET_OPEN.
- **Weak points.**
  - The raw target granules (MYD021KM, VNP02MOD) were downloaded 2026-12-13 ~18:45Z, about 7 minutes after FREEZE_v2 and 19 hours before FREEZE_v2.1. Files existing on disk is not the same as having read them, and the code gate argues for "not read". But the statement "no 2014-03-07 split-window file has been read" is not independently verifiable. I did not find evidence against it.
  - `split.py` was edited at 12:13Z (V2-D2) and `stage2.py` twice during the grid. All these changes happened on comparison nights after FREEZE_v2. They are disclosed.
  - The target was opened 3 s after the freeze by one script, with no review. That is consistent with a mechanical rule, but it means no one checked.
  - There is no external timestamp. The sha file's 7th line (RESULT_v2) was appended later. Disclosed and harmless, but it blurs the freeze record.
  - The target night had already been seen in 11 µm and coarse BTD (disclosed in FREEZE_v2).
- **Forking paths.**
  - Choosing the unique setting out of 60 that passes both gates is an allowed use of the fallback as written.
  - It is fragile, though. The pass depends on (i) a plant convention changed after seeing a 0.02 recall (V2-D2); (ii) a C3 enrichment of 2.016 vs 2.0; (iii) an invalid binomial p, which is immaterial only because the enrichment condition is the binding one.
  - The BTD +0.6 ΔT reading shifts 3 K recall at 5/0/60 from 0.79 to 0.94 and at 4/2/40 only 0.34 to 0.35. The authors did not rerun the grid under that reading, so the identity of the passing cell is not shown to be robust.
  - The consequence for the target result is small. The target is ordinary at both settings, with rank 10 and rank 9 of 18. The forking-paths issue bears on the "gates passed" language, not on the null.
- **V2-D1 and V2-D2.** Legitimate and disclosed. V2-D2 was found on comparison nights and fixes an internal contradiction in FREEZE_v2 (the gate text says BTD +1.2 K at 3 K). Wording should avoid implying they were harmless a priori: V2-D2 changed recall at 3 K from 0.02 to 0.34 or 0.79.

### (b) Radiometry
- **MODIS.** I read scales and offsets from EV_1KM_Emissive (band_names order 20..36; B31 scale 6.508e-4, offset 2035.93; B32 scale 5.710e-4, offset 2119.08). The formula L = (DN − offset) × scale is correct, and DN > 32767 is correctly treated as bad. The Planck inversion matches code. Monochromatic 11.03/12.02 µm gives BT31 = 293.13 K, BT32 = 292.40 K and BTD = 0.63 K on a clear strip of the target granule.
  - Switching to effective wavenumbers near 907.7/832.1 cm⁻¹ (my recollection of the MCST values, without tcs/tci) changes BT31 by about −0.01 to −0.04 K, BT32 by −0.004 to −0.014 K, and BTD by about −0.01 to −0.02 K. The BTD error trends with BT at about 1e-3 per K, so after a 15 km high-pass its effect on the detector is negligible. V2-D1 is immaterial to the result.
  - I did not verify tcs/tci values. The stated FREEZE_v2 wavenumbers (931.7/834.5) were indeed inconsistent with bands 31/32, so correcting them was right.
- **VIIRS.** Uses M15/M16 LUTs (uint16, 65536 entries). The fill threshold (>65527) is plausible. The LUT agrees with a monochromatic Planck inversion within 0.07 K at M15. At M16 the difference is −0.67 K because the nominal wavelength differs. That is not an error, because the LUT already contains the band-response correction. The BTD offset is removed by the high-pass. No problem found.

### (c) Detector and controls
- **Plant model.** BT11 −ΔT, BT12 −1.4ΔT (BTD +0.4ΔT) is physically sensible for thin young ice over warm ocean: absorption at 12 µm exceeds that at 11 µm. The ratio is conservative relative to the literature, where BTD/ΔT11 is often 0.3 to 1. Caveats:
  - The profile is `dT·(2/fw)·exp(...)` with fw = hypot(2, pkm) = 2.24 km, so the centreline peak is 0.89 ΔT. It is sampled at pixel centres, so the realised peak is lower still. "Peak ΔT 3 K" is really about 2.5-2.7 K. Not stated.
  - Plants use nominal 1 km pixels at all view angles. Off-nadir they are narrower in ground terms. The authors flag this (N3 not done).
  - The lines are straight, 120 km and young. Real turn contrails could be longer, curved and wider by 25-45 min. The authors note this too.
  - A 1 K drop is detected 2% of the time, so ordinary persistent contrails (about 1 K at night) are invisible to this method. This matters for the null: "no detectable contrail" says little about contrails at all.
- **Recall computation.** Reproduced with their functions (my own code reused `split.plant`, `stage2.recovered`). The rule is correct and the coincidence floor is about 2% at 1 K. This is not fully independent of their code, which I disclose. Reproduced: 3 K 45/50 (0.9), 2 K 31/50 (0.62) at 5/0/60 on 03-14 19:10. This is consistent with recall by night (0.85 for 03-14, 3 K). The pooled 0.79 hides a range 0.52 to 0.99.
- **Air-route control.**
  - It is a poor positive control by design.
    - It counts any segment whose midpoint is within 50 km of a great circle and within 15° of its bearing, against a uniform-bearing null.
    - NW-SE cirrus bands, the subtropical jet and cloud-edge texture all run along the same direction as the Gulf/Europe routes, so enrichment of about 2 may be meteorological, not aeronautical.
    - There is no ground truth: no ADS-B or flight tracks.
  - R1 shows two nights (03-03 and 03-15, also the two S maxima) carry it. Without them 0.73. Night-level bootstrap 0.55 to 3.92. I agree the control is not demonstrated.
  - "Fixed-box expected share, not swath-weighted" means p0 = 0.279 × 30/180 with the corridor area fraction taken over the full box, not over the footprint. R1 shows the bearing-conditional null gives 2.22 (I did not recompute it), so the null's form is not the issue. It is, though, still not footprint-weighted, so the claim "null form does not matter" is shown only for bearing, not for swath placement.
- **Pass/fail.** The C3 gate "passed" only by the letter. Release text must say the positive control failed in substance (R1 does).

### (d) Target statistic
- Recomputed from out_v2/stage3_modis.json: S = 28 / 1.69364e6 × 1e5 = 1.6532. The comparison median is 1.7067 and the maximum 48.14, with 17 nights holding S. Rank = 1 + #(S_c > S_t) = 10. p = (1 + #(S_c ≥ S_t)) / (1 + 17) = 10/18 = 0.556. The formula is the standard one-sided Monte Carlo p, and it is correct.
- My own run gives 18 compatible segments (19:05) and 10 (19:10) at 5/0/60, so 28, and 74 + 19 = 93 at 4/2/40 (S = 93 / 1.6936e6 × 1e5 = 5.49), matching the authors.
- S = None nights (MODIS 02-25, 03-06, 03-13) have < 10⁴ km² of clear Z. In several cases this is a swath-coverage problem, not cloud. Excluding them is reasonable and disclosed, and the rank is quoted over 18.
- The comparison set is only 17 nights, so the p resolution is 1/18.
- S is also a pooled count: a segment-count statistic sensitive to cloud-edge texture, not to one line. The authors now say so.

### (e) Interpretation
- **MODIS null bounded.** R1 is adequate: sensitivity 0.79 (3 K) and 0.47 (2 K), 2% at 1 K; contrail age 25-45 min; no ice-supersaturation information; cloud mask is only BT11 ≥ 250 K (warm cloud and thin cirrus counted as clear); view-angle optimism.
- **Understatement and overstatement.**
  - The "1 night in 4" false-alarm rate is for the 3 K median score. At 2 K it is 9 of 20 (topscore.json), which is not mentioned.
  - "S cannot flag one line" is correct (0/120 at the target).
  - "P(top-1) 60%" is relative to the clutter distribution on that night, which is partly cirrus. It is a post-hoc, target-specific figure, correctly labelled.
  - Recall of 0.79 at 3 K on the full-granule plants vs 0.90 in Z of the target: different populations, both disclosed.
- **VIIRS "no claim".** Honest. The segment count of 2926 total, with a 6-segment artifact cluster at 89.96-90.05°E, indicates clutter or a geolocation/granule-edge artifact. The authors say not investigated.
- **Cluster description.**
  - Counts match stage3_modis.json: 28 compatible segments, with the A/B/C groups in R1.
  - The 1,050-1,060 km/h reachability bound uses the 18:22 fix (6.83°N, 97.72°E, from public timelines) to 90.8°E: about 760 km in 43 min, about 1,060 km/h. The arithmetic is right. This is a bound on a radar fix with unstated uncertainty, and a 777 can cruise near 900-950 km/h, so the argument is sound only as stated: excluded, not impossible. The claim that "cloud-edge fans" dominate is supported for C and D by their description and the convective cold anvils in MODIS 19:10. For group A (the top 138 km, 170° segment) the support is its location inside a cirrus band (54% below 285 K).

### (f) Prior art
- Novelty claim "first pre-registered LEO split-window search" is defensible. It is not new to search for MH370 contrails.
- Prior art found:
  - Vasquez (2014), Meteosat-7 visible.
  - Ulich/Prostyakov addendum #4, claiming VIIRS night LWIR contrail evidence for the final turn (the pdf on Metabunk; Ulich's text says the third turn at about 18:33 UTC). I could not open the original, so I did not verify the I4 band wording and the 18:55 time. The authors say they did.
  - Later contrail-assisted path work associated with Godfrey, Iannello and Ulich (2019 reporting). I did not find a MODIS split-window analysis of the turn by the Independent Group. Any 2014 Chinese/Thai imagery claims (satellite "debris" images) are about debris, not contrails.
- Required: cite the later Godfrey/Iannello/Ulich contrail-based work, and avoid "to our knowledge" unless a more systematic literature check was done. Note that the claimed Ulich feature was in a mid-IR band, which the BTD detector is not designed to see. The authors do say this.

### (g) Number consistency
- I checked RESULT_v2.md and RESULT_v2_R1.md against out_v2/*.json, grid and out_v2_r1/*.json. They agree on the following:
  - S 1.653, 5.49; rank 10 and 9 of 18; p 0.556 and 0.50.
  - Comparison median 1.7067, max 48.14.
  - C3 k/n 406/4331, enrichment 2.016, p 3.9e-39.
  - Recall 12/650, 306/650, 516/650, 624/650.
  - The per-night C3 table, without-two-nights 0.727, bootstrap [0.55, 3.92], 0.458 above 2, 3 nights above 2.
  - F1 target 3 K: 0.90 / 0.60 / 0.733 / 0.75, ΔS 0.152.
  - topscore: 1052, ranks 8 of 21 and 5 of 20, median plant 1367.6.
  - ulich_box: 1.0 clear, p999 2.61, VIIRS 0.946 clear and 1.31.
- Minor issues:
  - "1,050 km/h" (RESULT_v2) vs "1,060" (R1) vs 1,063 from my arithmetic.
  - RESULT_v2 gave a "107° to 38°" fan for both sensors. R1 corrects it.
  - R1 says the Ulich box is "covered completely" in MODIS 19:05. The box has 90,125 pixels, 0% with view zenith > 60° (8.6-38.3°). That is fine.
  - "9 of 9 plants detected in the Ulich box": I did not rerun this.
  - The pre-registered RESULT_v2 still contains the invalid p = 4e-39. R1 withdraws it. It is best to attach an erratum to RESULT_v2 itself, not only in the superseding file.

### (h) Round-1 fixes
- **Power for a single contrail (FATAL in R1).** Handled. The headline says S is insensitive. The recall figures are labelled as detection only. The planted-in-Z test is post hoc and correctly labelled. Its design is sound: clutter includes the same night's non-plant segments, and plants are placed in Z with compatible bearings. Weaknesses are the optimistic plant model and the selective false-alarm figure (above).
- **Air-route control (FATAL in R1).** Handled in the text: it is declared not demonstrated and the p-values withdrawn. It remains a conceptual weakness.
- The release would not mislead provided the fixes below are applied.

## 3. Required fixes

**FATAL.** None remaining for the stated verdict, which already says "no excess, no evidence for or against a single contrail". If the release repeats the phrase "both gates passed" or quotes p = 4e-39 anywhere without the erratum, it becomes misleading. Treat that as a precondition, not a fix.

**NON-FATAL**
1. Put an erratum/header in RESULT_v2.md itself (or in the release index) withdrawing the C3 p-value and "gates pass", because RESULT_v2 is read-only and the superseding file may be read separately.
2. State in the release that the target granules were downloaded after FREEZE_v2 and before FREEZE_v2.1, and that "unread" rests on the code gate and the author's word. Obtain an external timestamp (signed commit, public hash) before release.
3. State the plant peak amplitude honestly: realised peak is about 0.89 ΔT or less, so "3 K" lines are about 2.5-2.7 K.
4. Rerun the grid, or at least C1/C3 for the nearest cells, under the BTD +0.6 ΔT reading to show whether the unique passing cell survives. Otherwise state that it does not.
5. Report the 2 K false-alarm rate (9 of 20) beside the 3 K one (5 of 20), and say the "median score" is over detected plants.
6. Replace C3 by a ground-truth control (ADS-B tracks, or a comparison with a randomly rotated corridor set on the same granules), or drop it. As built it cannot separate aircraft from NW-SE cirrus alignment.
7. Add a footprint-weighted C3 null, or say that swath placement was not tested.
8. Make "S cannot see one contrail" the first line of the abstract and note that 1 K contrails (the typical persistent case) are invisible (2% recall).
9. Extend prior art: Godfrey/Iannello/Ulich contrail-based path work, and say that the original Ulich document was not examined by this review.
10. Harmonise the speed figure (1,050 vs 1,060 km/h) and say it assumes the 18:22 radar fix, whose accuracy is limited.
11. Do the physical-pixel (N3) and MYD35/VIIRS cloud-mask (N4) checks, or keep them as stated limitations in the release.
12. Disclose that my reproduction reused the authors' plant and recovery functions, and give a seed-independent check if possible.

VERDICT: REVISE
