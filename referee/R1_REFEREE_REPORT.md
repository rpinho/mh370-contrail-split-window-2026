# Referee report: "Split-window contrail search, MH370 final turn, 2014-03-07 (RESULT_v2)"

Independent, blind referee. I read FREEZE.md, FREEZE_v2.md, FREEZE_v2.1.md, RESULT.md, RESULT_v2.md, overpasses.md, all of code/v2, and out_v2 (json, jsonl, logs, sha256, TARGET_OPEN). I did my own work under `_referee_audit/`: radiometry checks, a re-run of the detector on the local MODIS granules, a recomputation of the statistics, and a web search for prior art.

## 1. Executive assessment

The arithmetic is honest and reproducible. The target-night numbers match out_v2 exactly. My own run of the shipped code on the 2014-03-07 and 2014-03-14 MODIS granules reproduced the stored values: the Z-map clear areas, the segment counts (identical segments on 03-14) and S = 1.6532. The author discloses their deviations and the prior viewing of the target night. VIIRS is not over-claimed.

The scientific framing is weaker than the text suggests, for four reasons.

1. **The test statistic cannot see a single contrail.**
   - The pre-registered "signal" needs S above the comparison maximum (48.1 per 1e5 km²). One 120 km line adds about 0.06 per 1e5 km² per segment (1 segment in 1.69 M km²). The comparison median is 1.7, and 14 of 20 nights have at least one route-compatible segment in Z.
   - A real MH370 contrail would therefore be one of the ~28 clutter segments and could never trigger "signal".
   - The plant recall of 79% measures whether a line is detected. It does not measure whether it would be told apart from clutter. "MODIS null" is correctly "no excess of segments relative to other nights". It is not "no contrail of 3 K or more in Z".
2. **The C3 air-route "pass" is carried by two nights and is knife-edge.**
   - Enrichment is 2.016 against a threshold of 2. Two nights (03-03 and 03-15) supply 299 of the 406 hits. Without them, enrichment is 0.73 (107/3167) and p ≈ 1.
   - Per-night enrichment ranges from 0.0 to 7.8. A night-level bootstrap gives a 95% interval of 0.53 to 3.9.
   - The binomial p of 4e-39 treats clustered Hough segments as independent, so it is meaningless.
   - These two nights are also the two S maxima, which the author attributes to cloud-edge texture. The air-route control is therefore not demonstrated, and the "single setting that passed both gates" is a chance outcome of a threshold at the noise level.
3. **The pre-registration chain cannot be verified from the package.**
   - All file mtimes were reset to the copy time.
   - The sha256 file does not match the shipped code (split.py, stage2.py and stage3.py differ; run_stage1.sh is not listed) and contains a hash of RESULT_v2.md, a file written after the "freeze".
   - There is no external timestamp, and TARGET_OPEN is 3 seconds after the freeze.
4. **Prior art is under-cited.** Earlier MH370 contrail claims exist (Meteosat-7 / Vasquez 2014; Electro-L / Prostyakov and Ulich). The novelty claim must be bounded.

The target conclusion "ordinary night" is robust. At the originally frozen setting (4/2/40) the target ranks 9 of 18 (p = 0.5). The conclusion is also uninformative about the hypothesis, for reason 1.

## 2. Detailed audit

### (a) Pre-registration integrity

Order as documented: FREEZE_v2 (2026-12-13), grid on comparison nights, FREEZE_v2.1 (2026-12-14T13:36:41Z), TARGET_OPEN (13:36:44Z), RESULT_v2.

What I could verify:
- The sha256 of FREEZE_v2.md (467750…) and FREEZE_v2.1.md (c9ef…) match the shipped files.
- The grid jsonl and eval json files contain no 2014-03-07 nights (60 rows each).
- The stage-1 and grid logs mention no target granule. Target logs are separate and later.
- `split.py` refuses the target day unless TARGET_OPEN exists. The code supports the claim that the target was not processed beforehand.
- The target Z-map statistics are reproduced exactly by the shipped code.

What I could not verify, or found inconsistent:
- **Timestamps.** Every file has the identical mtime (08:43:20, which is my copy time). Nothing in the package independently orders the events. The repository holds no commits for these files. FREEZE_v2.1's own timestamp is self-asserted.
- **Hash mismatch.** `out_v2/FREEZE_v2.1.sha256` is said to hold hashes "of both freezes and the code at freeze time". The current files differ from it:

  | File | Hash in sha file | Current |
  |---|---|---|
  | split.py | 2f1f42… | a82d8d… |
  | stage2.py | 1307f9… | 93f902… |
  | stage3.py | b14a47… | d773e3… |
  | run_stage1.sh | not listed | exists |
  | corridors.py | matches | matches |

  The same file also contains a hash of RESULT_v2.md (67191097…, which matches the current file). That file was written after the target was opened, so the "freeze" hash file was written or edited after the result. It cannot be a freeze-time record. The code may have been edited non-functionally after the freeze, or the sha file may have been regenerated. Either way the claim "hashes of the code at freeze time" is not true as shipped.
- **3 s gap.** The freeze and the target opening are 3 seconds apart. That is consistent with a scripted step, but it means the freeze was never reviewed before opening. The grid chose the setting mechanically, so this is acceptable, but it should be stated.
- **Prior exposure.** The target night was seen in 11 µm, the 92.8°E lines were seen, and MTSAT BTD was run. This is honestly disclosed. Only 1 km BTD is blind. The analyst's priors about where the "lines" are existed before the freeze, and the grid was chosen without the target, so that is acceptable.

**Is picking the single passing setting out of 60 fair?** Mechanically, yes. The fallback rule was written in advance and exactly one cell passed. Substantively, no, it is a forking-paths problem for these reasons:
- The unique cell passes the recall gate at 0.794 (threshold 0.70) and the C3 gate at 2.016 (threshold 2.0). The grid shows a trade-off frontier. Settings with enrichment above 2 have recall of at most 0.64 (Z_C ≥ 1) or 0.35 (Z_C ≥ 2), and many settings with recall above 0.7 have enrichment between 1.3 and 1.8. The winner sits on the knife-edge of both gates.
- The gate was evaluated and the winner selected on the same comparison data (winner's curse). The enrichment of 2.016 is an upward-biased estimate of a quantity whose night-level interval is 0.5 to 3.9.
- The gate rule has no uncertainty term (clustered data).
- A robustness check: at the original frozen setting (4/2/40), which fails both gates, the target ranks 9 of 18 with p = 0.50 (computed from eval_modis_zd4_zc2_ml40.json plus my own target run, S = 5.49). The conclusion does not depend on the selected cell. The write-up should present this robustness rather than leaning on the "unique passing cell".

**V2-D1 and V2-D2.**
- V2-D1 is legitimate (see b). The FREEZE_v2 wavenumbers (931.7 and 834.5 cm⁻¹) are wrong for bands 31 and 32. 931.7 cm⁻¹ is 10.73 µm, which is VIIRS M15-like.
- V2-D2 is legitimate in sign. A planted BTD of −0.4 ΔT cannot be a thin-ice signature, and the same FREEZE paragraph says BTD +1.2 K at 3 K. The text "BT12 depressed by 0.6 ΔT" was ambiguous. Another reading, 0.6 ΔT *more* than BT11, would give BTD of +0.6 ΔT.
- Both were found on comparison nights before the target was opened. Tuning the plant sign until recall became non-trivial is a degree of freedom, but it is disclosed and physically motivated. Acceptable.
- Plant seeds are not in the repository. I could not reproduce their exact batch (my seed 777 gave different plants).

### (b) Radiometry

I recomputed Planck BT from the 2014-03-07 granules.
- **MODIS.** I read the offsets and scales from the HDF attributes and `band_names`. The code uses (DN − offset) × scale, which is correct. Band 31 and 32 index lookup by `band_names` is correct. Constants (C1 = 1.191042e8, C2 = 1.4387752e4) are the standard values. Fill (>32767) and L ≤ 0 are masked.
- **Cost of V2-D1** (band-centre 11.03/12.02 µm and no tcs/tci, against 10.73/11.98 µm as an alternative):
  - BT31 changes by about 0.75 K on a granule mean (292.6 vs 291.9).
  - BTD changes by +0.56 ± 0.12 K, with a temperature-dependent slope of 0.026 K per K.
  - The difference is a near-constant offset plus a tiny gradient, which the 15 km median high-pass removes. The effect on the 250 K cold mask is under 1 K. The statement in the freeze is right.
- tcs/tci for MODIS are not used, and the official effective wavenumbers of bands 31 and 32 are not used. This matters at the level of about 0.1 K. It is irrelevant to the high-passed detection but means the absolute BT and BTD values quoted are not calibrated to MODIS-standard values.
- **VIIRS.** The LUT-based BT is the official route. Planck at the band centre differs by −0.06 K (M15) and +0.70 K (M16). Using the LUT is correct. The fill handling is correct (>65527 and BT ≤ 0).
- **Pixel size.** `PKM` is the nominal 1.0 and 0.75 km. At view zenith 40 to 60° (24% of the Z pixels in each MODIS granule) the real footprint is 2 to 4 times larger. The kernel sizes in km are therefore wrong off-nadir. Also, the plants (see c) are built in pixel space.

### (c) Detector and controls

- **Plant model.** The BT11 drop with BTD +0.4 ΔT (BT12 −1.4 ΔT) is within the usual range for thin small-particle ice (Mannstein-type contrail tests use BTD positive, ΔBT11 around −0.5 to −3 K). A 2 km FWHM Gaussian is fine for young lines, and 3 K is reasonable for tropical warm-ocean background (T_bg − T_c about 70 K, emissivity of about 0.05 gives 3 K). Problems:
  - The plants are built at the nominal pixel size at every position and are placed in swath space. Off-nadir they are not physical. Recall is overstated for the 24% of the zone at VZA 40 to 60°.
  - Recall is quoted at the pooled 5 plant nights, chosen as clearest. It varies strongly by night: my 03-14 batch (seed 777) gave 100% at 3 K and 76% at 2 K at 5/0/60, against pooled 79% and 47%. The target is clear, but local clutter (the anvil regions) lowers recall there.
  - A contrail at 19:05 would be 40+ minutes old (the 18:25 aircraft position at the earliest, or an aircraft further along). Its width would be 5 to 10 km and its peak ΔT much less than 2 K. The plant model is for young lines. The null therefore covers only fairly strong ΔT lines. The 1 K recall is 2%.
- **Recall computation.** Correct: 40 points along the plant, a segment within 5 km and 15° in bearing, at least 50% coverage. It matches the stored recall (516/650, 0.794). No false-positive correction. Recall is not conditioned on the "unexplained segment" discrimination that the signal criterion needs.
- **Air-route test.** The "fixed-box expected share" p0 = 0.279 × 30/180 assumes uniformly distributed bearings over the box. I computed a bearing-conditional null (the area fraction of the box where a segment with the observed bearing would be near a corridor and within 15° of it):
  - Expected k is 183 rather than 201, so enrichment 2.21. The bias from the fixed-box null is therefore mild, and the swath-weighting point matters less than the author fears.
  - The larger problem is clustering (see below). The "p = 4e-39" is not usable.
  - Hits by night: 03-03 191/527, 03-15 108/637, 03-02 28/179, 02-28 17/192, 03-12 16/281, 03-19 12/499, 03-05 7/755, 03-10 5/591. Enrichment excluding 03-03 and 03-15: 0.73 (p = 1). Excluding 03-03 only: 1.22; excluding 03-15 only: 1.73.
  - These two nights are the S maxima that the author attributes to cloud-edge texture. If so, enrichment there is a coincidence of orientation (jet-stream-aligned cirrus bands can also be NW-SE), not a detection of aircraft.
- **Reproduction.** I ran `split.py zmap` and `stage2.py eval` on 2014-03-14 (3 granules) and on the target (2 granules). Zone-clear areas match the log values (1,500,163 and 199,050 km² for 03-14; 905,927 and 787,712 for the target). The 03-14 segment lists are identical to the stored `_segs`. For the target, zone/compatible counts (36/28) and S match. I ran a plant batch (50 lines, seed 777) at 3 K and 2 K on 03-14 1915 and got recall 1.00 and 0.76 at 5/0/60. That is consistent with, and higher than, the pooled values. The code does what it says.

### (d) Target statistic

- Recomputed from stage3_modis.json: S = 28 / 1,693,639.5 km² × 1e5 = 1.653. There are 17 comparison nights with S, 9 of them with S ≥ 1.653 (median 1.707). The rank is 10 of 18 and the empirical p = (1 + 9)/(1 + 17) = 0.556. Both are correct. There are no ties with S = target.
- **Handling of S = None.** Nights with less than 1e4 km² of clear Z (02-25, 03-06, 03-13) are dropped and noted. That is sensible. Three of the remaining 17 nights have S = 0, and the S distribution is heavy-tailed (0 to 48). A one-sided empirical p at this n has a floor of 1/18, so the test has little resolution anyway.
- The comparison nights use different granules and swath positions (e.g. 18:35, 19:40, 19:55 against the target's 19:05/19:10). The claim "comparison nights at the same overpass times" is only roughly true. Zone coverage and VZA differ, and the S per clear area is not normalized for swath geometry.
- **"Clear" is generous.** It means BT11 ≥ 250 K after a 3 km dilation, so only deep cold cloud is masked. Warm low cloud and thin cirrus count as clear. At 19:10 about 13% of the zone has BT11 < 285 K and the median BTD is 1.75 K, against 1.06 K at 19:05. The statement "nearly all of Z was clear" holds for 19:05 (98% of pixels ≥ 285 K) but is looser for 19:10.
- The S statistic is the wrong object for a single contrail (see the executive assessment).

### (e) Interpretation

- **MODIS null.** It is correctly bounded in the text for sensitivity (3 K and 2 K recall), cloud, timing and ice-supersaturation, and it says a null does not exclude the aircraft being in Z. That part is honest. What is understated is point 1 of the executive assessment: nothing in the pre-registered design could flag a lone line against the ~28 compatible segments per night.
- **Timing.** One MODIS pass of two granules, about 40 to 45 minutes after the 18:22 fix, is a single snapshot. VIIRS (~18:54) and MTSAT, NOAA-19 (19:09 to 19:17) are not used.
- **VIIRS "no claim".** Honest, and the C3 failure is stated. The report mentions the swath-weighting artifact as a possible cause. My bearing-conditional check shows swath-weighting is not the likely cause for MODIS; for VIIRS I could not check (no local comparison data). VIIRS also failed with bow-tie and striping artifacts as possible causes, which the text does not consider. The VIIRS segment list includes about 7 near-N-S segments at lon 89.96 to 90.05°E, lat 0.1 to 0.6°N. That is suspiciously a coordinate-edge or granule-edge artifact and should be inspected. The VIIRS segment list also holds a cluster of about 18 segments at 2.0 to 3.1°N, 95.7 to 97.2°E that RESULT_v2 does not discuss. The text says "two groups" for the target segments.
- **Cluster description.**
  - The MODIS group at 6.6 to 8.1°N, 90.2 to 91.3°E sits inside a N-S oriented cirrus/convective-outflow band (BT11 down to about 220 K at 19:05, streaked in BTD high-pass). The group at 1.8 to 2.6°N, 91.4 to 92.1°E is in a region of cold anvils and clutter at 19:10. The 96 to 97°E, 2 to 3°N area (VIIRS) is also convective in MODIS 19:10 (BT11 min 190 K). "Cloud-edge fans" is supported.
  - Errors in the text: the bearings "107° to 38°" for the 1.8 to 2.6°N group come from VIIRS. MODIS has 10 to 38° and 164°. The MODIS list also has three 69 to 80 km segments at 8.9 to 9.6°N, 90.1 to 90.4°E (bearing 160 to 164°) that the description omits, and one 138 km segment at bearing 170° at 6.77 to 7.99°N (inside the cirrus band). The longest, most "contrail-like" segment is exactly the geometry named worth escalating (N-S, 0 to 10°N, 88 to 97°E). It is correctly dismissed on the cirrus context and timing, but the text should say so explicitly.
  - **1,050 km/h.** From (6.8°N, 97.7°E) at 18:22 to 90.8°E at 7°N is about 770 km; over 43 minutes that is about 1,060 km/h. The arithmetic is correct and the point holds as an upper bound on reachability. It is not a statement about the final turn, and the radar fix is military and approximate. Wind drift of a 40 minute old contrail (about 100 km) does not change it. The timing argument would be stronger with the contrail age and advection discussed.
- **Overstated or understated.** "Ordinary night" is fine. "Null" at "79% recall" is overstated as a limit on a contrail (a). "Passed both gates" is overstated (C3 depends on two nights).

### (f) Prior art

Standard web search shows:
- A 2014-03-24 report (The Aviationist) of a possible MH370 contrail in Meteosat-7 imagery, analysed by Tim Vasquez, with caveats about cirrus edges and noise.
- Dr Bobby Ulich's 2015 "Addendum 4: contrails", crediting Kirill Prostyakov and Ulich with contrail identification in Electro-L imagery from 8 March 2014.
- Independent Group (Godfrey, Iannello, Ulich and others) work on flight-path and drift, not contrail searches that I found.
- I found no published MODIS or VIIRS split-window MH370 search, and no peer-reviewed contrail work. I did not find Chinese/Thai/Malaysian image claims that apply to contrails (those were debris-image claims).

It is fair to call a pre-registered 1 km LEO split-window search new in that respect. It is not fair to imply the contrail idea is new. The text should cite the Meteosat-7 and Electro-L efforts and say how this search differs (LEO, 1 km, pre-registered, and a null). My search was standard-depth and could miss gray literature, so the claim should be hedged ("to our knowledge").

### (g) Numbers in RESULT_v2.md against out_v2/*.json

I checked all of these and they agree.

| Quantity | RESULT_v2 | out_v2 |
|---|---|---|
| MODIS S / rank / p | 1.65, 10 of 18, 0.56 | 1.6532, 10, 0.5556 |
| median / max | 1.71 / 48.1 | 1.7067 / 48.14 |
| MODIS target counts | 381/36/28 | 381/36/28 |
| MODIS clear Z | 1.69 M of 1.78 M | 1,693,640 of 1,775,645 |
| VIIRS S / counts | 4.75; 2926/108/75; 1.58 M | 4.746; 2926/108/75; 1,580,226 |
| VIIRS median / max | 8.45 / 131 | 8.453 / 131.09 |
| fallback recall | 0.02/0.47/0.79/0.96 | 12, 306, 516, 624 of 650 |
| fallback C3 | 2.02 (406/4331) | 2.016, 406/4331 |
| frozen MODIS recall / C3 | 0.02/0.09/0.34/0.81; 1.89 (930/10575) | 0.015/0.092/0.335/0.812; 1.891 |
| VIIRS recall / C3 | 0.02/0.20/0.46/0.80; 0.74 (794/23091) | 0.024/0.196/0.458/0.798; 0.7395 |
| nights with a compatible segment in Z | MODIS 14 of 20, VIIRS 12 of 19 | verified (14, 12) |
| grid counts | MODIS 20 / 22 / 1; VIIRS 23 / 0, best 1.15 | verified |
| plant denominators | 650 and 450 | verified |

Small items:
- "p 2e-73" is 1.6e-73, which rounds to 2e-73 and is fine.
- Segment-group descriptions have the errors noted in (e).
- FREEZE_v2.1's "17 nights have enough clear Z" is right.

## 3. Required fixes

**FATAL**

F1. **The pre-registered signal statistic has no power for the stated hypothesis.** One line adds about 0.06 to S against a comparison maximum of 48.1, so "S above the maximum" cannot flag one contrail. Either (i) replace "MODIS null" with "no excess segment count relative to comparison nights; not sensitive to a single contrail", or (ii) add a planted-in-target test (plant a 120 km line in the target granules or in the comparison nights, and report the probability that it ranks among the top-k longest, brightest unexplained segments). Without this, the null as written misleads. The release must not claim that recall of 0.79 at 3 K bounds a contrail.

F2. **The C3 "gate passed" claim must be corrected.** Report the per-night enrichment, the result without 03-03 and 03-15 (0.73, p ≈ 1), and a night-level bootstrap interval (0.5 to 3.9). Do not quote p = 4e-39. State that the sole passing setting is selected at a knife-edge (2.016 against 2.0) on the same data it was gated on, and that the air-route control did not demonstrate enrichment on 16 of 18 nights. Present the null as robust to the setting, using the 4/2/40 rank of 9 of 18.

**NON-FATAL**

N1. Fix the provenance of the freeze: either replace `FREEZE_v2.1.sha256` with a record of the actual freeze-time files, or explain why the code hashes differ and why a RESULT_v2.md hash is in a freeze file. Add an external timestamp (a signed git commit or an OSF-style registration) and the original mtimes. Note the 3 s gap and say that the target opening was scripted.

N2. State that the C3 box null assumed uniform bearings. My bearing-conditional null gives 2.21 (expected 183 against 201 hits), so the swath-weighting concern raised in the text for VIIRS is probably not the cause. Investigate the VIIRS failure properly (bow-tie, striping and the 90.0°E edge segments).

N3. Make pixel size physical: use the per-pixel footprint (MODIS 1 to ~4 km at VZA 60°) for the kernel and the plants, or restrict to VZA ≤ 40° and re-report recall. Report recall per night and per VZA bin.

N4. Tighten "clear". Use a cloud mask (e.g. MYD35) or a warmer cutoff, and report the clear fraction both ways. State the 19:10 granule's higher cloudiness (13% of the zone below 285 K).

N5. Correct the cluster text. List the MODIS group at 8.9 to 9.6°N, the 138 km segment at bearing 170°, and the VIIRS clusters at 95.7 to 97.2°E, 2 to 3°N and at 90.0°E. Fix the "107° to 38°" bearings, and say which sensor each description refers to.

N6. Publish the plant seeds and the job lists (`jobs_*.txt`), and state the ambiguity of the original "0.6 ΔT" wording. Add the recall sensitivity to the alternative reading (BTD +0.6 ΔT).

N7. Prior art: cite Vasquez / Meteosat-7 (2014) and Prostyakov and Ulich / Electro-L (2015), and hedge the novelty claim ("to our knowledge, first pre-registered LEO split-window search").

N8. Add the sensitivity statement that realistic contrails 40 minutes old are wider and weaker than the 2 km, 3 K plants, and that recall at 1 K is 2%. Use MTSAT and NOAA-19 as additional looks, or say they were not used.

VERDICT: REVISE
