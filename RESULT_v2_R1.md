# RESULT_v2_R1: split-window contrail search, 2014-03-07 (MH370 final turn), revised after referee R1

This revises RESULT_v2.md, which stays unchanged and read-only. The pre-registered analysis (FREEZE_v2 and
FREEZE_v2.1) and its numbers are unchanged. Everything marked **post hoc** below was added after the target
night was opened, at the referee's request, and is not part of the pre-registered test. RESPONSE_R1.md answers
the referee point by point. Provenance: out_v2_r1/PROVENANCE.md.

## Verdict

**MODIS (pre-registered).** There is no excess of route-compatible segments on 2014-03-07 compared with the
comparison nights. The target S is 1.65 per 10⁵ km², rank 10 of 18, empirical p = 0.56, at the fallback setting
5 / 0 / 60 km. At the original frozen setting 4 / 2 / 40 km it is S 5.49, rank 9 of 18, p = 0.50. Either way it
is an ordinary night.

This statistic is **not by itself sensitive to a single contrail**. One detected 120 km line adds on average
0.09-0.15 to S. The comparison nights span 0-48, so S cannot flag one line (0 of 240 target plants lifted S
above the comparison maximum). The recall figures (0.79 at 3 K) say whether a line is detected. They do not
bound whether a contrail was there.

**MODIS, single-line view (post hoc).** I planted one 120 km line at a time inside the turn zone Z on the
target granules, with a random allowed position and route-compatible bearing:
- At 3 K, the line is detected in 90% of 120 trials and is the top-scoring compatible segment of the night in 60%.
- At 2 K, those figures are 60% and 39%.

The target's real top segment (138 km, bearing 170°, 6.8-8.0°N 90.6-90.8°E) lies in a cloudy cirrus band
(54% of pixels below 285 K, BT11 down to 222 K). Its score ranks 8 of 21 against the comparison nights' own top
segments. On 5 of 20 comparison nights the top real segment out-scores the median 3 K plant. So a lone line
as strong as a 3 K plant is a common event on ordinary nights, and the target's top segment is not unusual.

Nothing in these data separates an MH370 line from clutter. The verdict stays **no excess, and no evidence for
or against a single contrail**.

**VIIRS.** Underpowered (no grid setting passed C3). Its S of 4.75 (rank 10 of 18) is reported with no claim.

**The air-route control (C3) does not demonstrate route enrichment.**
- The one MODIS setting that "passed" sits on the threshold: 2.016 against 2.0.
- It was selected on the same data it was gated on.
- It is carried by two nights, 03-03 and 03-15. Without them the enrichment is 0.73.
- The night-level bootstrap 95% interval is 0.55 to 3.92.

The pre-registered gate was met by the letter of FREEZE_v2.1, but in substance the positive control failed.
The MODIS null therefore rests on the planted-line recall alone, not on a demonstrated ability to see real
aircraft lines.

## Planted single line in the turn zone (post hoc, F1)

Method (code/v2/r1_plant.py `inz`):
- Up to 6 lines per granule run, 120 km, Gaussian 2 km FWHM, ΔT = 2 or 3 K, BT12 −1.4 ΔT.
- Each line has its midpoint in Z, a route-compatible bearing (100-140° or 160-40° mod 180), at least 80% clear,
  and midpoints at least 250 km apart. Each line is far from the others relative to the 41 km filter and the
  15 km median, so each acts as a lone line.
- The frozen detector is run unchanged.
- **Score** of a segment = length (km) × mean Z_D along it. This is length × BTD contrast in robust z units.
- **Detected** = the C1 recovery rule (within 5 km and 15° over at least 50% of the line).
- **Rank** = the rank of the plant's best route-compatible segment in Z among all of that night's other
  compatible segments in Z (clutter). The clutter is the planted granule's non-plant segments plus the other
  granules' unplanted segments.
- **Data:** target 2014-03-07, granules 19:05 and 19:10, seeds 1-10, 120 plants per ΔT. Comparison: the 17
  nights with clear Z, every granule with more than 10⁵ km² of clear Z, seeds 1-2, 269 plants per ΔT.

| setting 5 / 0 / 60 (used) | P(detected) | P(top-1) | P(top-3) | P(top-5) | segments per plant | mean ΔS | P(S > comparison max) |
|---|---|---|---|---|---|---|---|
| target, 3 K | **0.90** | **0.60** | **0.73** | **0.75** | 2.6 | 0.15 | 0 / 120 |
| target, 2 K | 0.60 | 0.39 | 0.48 | 0.48 | 1.6 | 0.09 | 0 / 120 |
| comparison, 3 K | 0.67 | 0.43 | 0.49 | 0.52 | 1.7 | 0.14 | 6 / 269 |
| comparison, 2 K | 0.47 | 0.20 | 0.26 | 0.28 | 1.0 | 0.08 | 12 / 269 |

| setting 4 / 2 / 40 (frozen original) | P(detected) | P(top-1) | P(top-3) | P(top-5) | mean ΔS |
|---|---|---|---|---|---|
| target, 3 K | 0.53 | 0.48 | 0.48 | 0.49 | 0.10 |
| target, 2 K | 0.44 | 0.33 | 0.40 | 0.40 | 0.06 |
| comparison, 3 K | 0.37 | 0.23 | 0.25 | 0.27 | 0.09 |
| comparison, 2 K | 0.18 | 0.07 | 0.09 | 0.10 | 0.04 |

How to read this:
- **Lines in Z are often found and often rank first.** In the target's mostly clear Z, a 3 K line is found 9
  times in 10. When found it usually ranks first among compatible segments (median rank 1). The plant tends to
  break into 2-3 Hough pieces, which is why ΔS is larger than one segment's worth.
- **Ranking first is not a detection.** It means "the strongest compatible line of the night". A real line
  ranked first would still need to beat what ordinary nights produce. The real top segment exceeds the median
  3 K plant score (1368) on 5 of 20 comparison nights at 5 / 0 / 60, and on 5 of 20 at 4 / 2 / 40 (median
  1530). That is a 25% false-alarm rate for "a 3 K-strength line exists".
- **What the target's top segment shows.** Its score of 1052 would be beaten by a planted 3 K line in 60% of
  target trials and a 2 K line in 43%. So, had a 3 K lone line been in Z, it would more likely than not have
  been the night's strongest compatible segment. Being strongest would still not have set it apart from what 1
  in 4 ordinary nights shows.
- **S stays flat.** The mean ΔS of 0.15 is about 1/300 of the comparison spread. A planted line never moved the
  target S above the comparison maximum (0 of 120). On comparison nights it did so only on nights already near
  the maximum (6 and 12 of 269).

Numbers: out_v2_r1/r1_numbers.json (`F1_*`), out_v2_r1/topscore.json. Per-plant records: out_v2_r1/inz/*.json.
Seeds and jobs: out_v2_r1/jobs_r1.txt.

## Air-route control, re-examined (post hoc, F2 and N2)

Setting 5 / 0 / 60, C3 box 15°S-15°N, 85-105°E. Hits k and segments n by night, with enrichment against the
pre-registered uniform-bearing null p0 = 0.279 × 30/180 = 0.0465:

| night | k / n | enrichment |
|---|---|---|
| 02-26 | 6 / 155 | 0.83 |
| 02-28 | 17 / 192 | 1.90 |
| 03-01 | 14 / 302 | 1.00 |
| 03-02 | 28 / 179 | 3.36 |
| **03-03** | **191 / 527** | **7.79** |
| 03-04 | 0 / 11 | 0 |
| 03-05 | 7 / 755 | 0.20 |
| 03-06 | 0 / 15 | 0 |
| 03-10 | 5 / 591 | 0.18 |
| 03-11 | 0 / 10 | 0 |
| 03-12 | 16 / 281 | 1.22 |
| 03-13 | 0 / 9 | 0 |
| 03-14 | 2 / 99 | 0.43 |
| **03-15** | **108 / 637** | **3.65** |
| 03-16 | 0 / 3 | 0 |
| 03-17 | 0 / 56 | 0 |
| 03-18 | 0 / 10 | 0 |
| 03-19 | 12 / 499 | 0.52 |

02-25 and 02-27 have no segments in the box.

| | 5 / 0 / 60 | 4 / 2 / 40 |
|---|---|---|
| pooled, uniform-bearing null (pre-registered) | 2.02 | 1.89 |
| pooled, bearing-conditional null | 2.22 | 1.73 |
| without 03-03 and 03-15 | **0.73** (bearing-conditional 0.96) | 1.16 |
| without 03-03 only / 03-15 only | 1.22 / 1.73 | 1.50 / 1.66 |
| night-level bootstrap 95% interval (10,000 resamples of the 20 nights) | **0.55 to 3.92** | 0.85 to 3.02 |
| bootstrap share above 2 | 0.46 | 0.40 |
| nights with enrichment above 2 | 3 of 20 | 6 of 20 |

- **The segment-level binomial p is not valid.** Hough segments are not independent: one cirrus band or one
  contrail yields several overlapping segments, and whole nights move together (03-03 alone gives 191 hits). The
  p = 4e-39 in RESULT_v2 (and 2e-73 at 4 / 2 / 40) is withdrawn. The bootstrap interval is the honest
  uncertainty, and it includes 1.
- **Two nights carry the pass.** 03-03 and 03-15 are also the two S maxima, which RESULT_v2 attributes to
  cloud-edge texture. Their "enrichment" is most likely NW-SE-aligned cirrus bands lying along the corridors,
  not aircraft.
- **The null and the swath question (N2).** The pre-registered null assumes uniform bearings over the box. A
  bearing-conditional null gives 2.22 here. It uses, for each segment's bearing, the area share of the box
  where a corridor runs within 15° of it, computed on a 0.25° grid (code/v2/r1_analyze.py). The referee
  independently got 2.21. So the null's form is not what fails the gate. The concern raised in RESULT_v2 that
  swath placement biased the VIIRS enrichment was not investigated further. The VIIRS failure is unexplained
  (see Limitations).

## Robustness to the setting

At the original frozen setting (4 / 2 / 40, which fails both gates), the target S is 5.49 against a comparison
median of 2.52 and maximum of 103: rank 9 of 18, p = 0.50. At the fallback setting it is rank 10 of 18, p = 0.56.
The "ordinary night" conclusion does not depend on which cell of the grid was chosen.

## Sensitivity of the planted lines (N3, N6, N8)

C1 recall at 5 / 0 / 60, recovered / planted, MODIS, same plants (seeds in out_v2/jobs_modis.txt, column 5):

| BT12 depression | 1 K | 2 K | 3 K | 5 K |
|---|---|---|---|---|
| 1.4 ΔT (BTD +0.4 ΔT, used) | 12/650 (0.02) | 306/650 (0.47) | 516/650 (0.79) | 624/650 (0.96) |
| 1.6 ΔT (BTD +0.6 ΔT, alternative reading) | 104/650 (0.16) | 475/650 (0.73) | 611/650 (0.94) | 633/650 (0.97) |

At 4 / 2 / 40, recall is 0.02 / 0.09 / 0.34 / 0.81 (1.4 ΔT) and 0.03 / 0.12 / 0.35 / 0.82 (1.6 ΔT).

The FREEZE_v2 sentence "BT12 depressed by 0.6 ΔT (so BTD rises by 0.4 ΔT)" can be read two ways:
- BT12 drops by 0.6 ΔT, so BTD falls, which is unphysical for thin ice. This is the bug fixed as V2-D2.
- BT12 drops 0.6 ΔT *more* than BT11, so BTD rises by 0.6 ΔT.

I used the reading that matches the stated BTD effect and the gate's "+1.2 K". The alternative is shown above:
it would make the plants easier to detect.

**Recall by view zenith** at the plant centre, 5 / 0 / 60, 1.4 ΔT:

| view zenith | 0-20° | 20-40° | 40-60° |
|---|---|---|---|
| 3 K | 182/235 (0.77) | 192/243 (0.79) | 142/172 (0.83) |
| 2 K | 136/252 (0.54) | 98/219 (0.45) | 72/179 (0.40) |

The plants are built at the nominal 1 km pixel everywhere, so off-nadir they are narrower in ground terms than
a real contrail would appear. The 2 K drop-off at high view zenith is a warning that this is optimistic. N3's
physical-footprint rerun was not done (see Limitations).

**Recall by night** at 3 K (5 / 0 / 60): 02-26 149/150, 03-01 77/100, 03-05 111/150, 03-11 52/100, 03-14 127/150.
The pooled 0.79 hides a range from 0.52 to 0.99.

**What the plants represent (N8).** The plants are young lines: 2 km wide, with a 2-3 K BT11 drop. A contrail
seen at 19:05-19:10 from an aircraft at the turn (about 18:25-18:40) would be 25-45 minutes old. By then it is
typically wider (several km) and weaker in peak ΔT, and recall at 1 K is 2%. The null says nothing about faint
or spread contrails, nor about whether the air at flight level was ice-supersaturated that night (unknown).

**Other sensors.** MTSAT-2 (0.04° gridded CEReS data) was used only in v1, where its planted recall was 0 of
80. It was not used in v2. NOAA-19 and Metop AVHRR, and VIIRS I-bands (375 m), were not used.

## Prior art (N7) and the claimed turn contrail (post hoc)

The idea of finding MH370 by its contrail is not new.
- **Vasquez (2014).** T. Vasquez, "Investigation of a possible 'southern arc' contrail from Malaysia Flight 370",
  Weather Graphics, 18 March 2014 (updated 19 March; weathergraphics.com/malaysia/contrail.shtml; reported by
  The Aviationist, 24 March 2014).
  - Data: Meteosat-7 visible, about 00:50 UTC on 8 March.
  - Feature: about 39 km long, near 46.2-46.5°S, 87.3-87.5°E.
  - The author called it inconclusive.
- **Ulich (2015).** B. Ulich, "Addendum #4 – MH370 Contrail Data and a New Route Fit", 16 April 2015, with
  contrails identified by K. Prostyakov and B. Ulich (circulated as a PDF; copy attached to a Metabunk thread of
  17 April 2015).
  - Electro-L visible images (00:00-01:30 UTC, 8 March) for contrails in the southern Indian Ocean.
  - **A "final major turn" contrail arc near 7°N 95°E**, in Suomi NPP VIIRS night imagery at 18:55 UTC. The
    caption says Band I4 at 375 m. Note that I4 is nominally a 3.7 µm band, while the text calls it long-wave IR.
  - The claim is three turns between 18:22 and 18:37 UTC.

To our knowledge, this is the first **pre-registered** LEO split-window (11-12 µm BTD) search, with planted-line
and comparison-night controls. It is not the first look at night LEO infrared imagery of the turn.

**The claimed turn location (post hoc check).** The Ulich arc lies inside our zone Z, so I checked the box
5.5-8.5°N, 93.5-96.5°E in the frozen target Z maps (out_v2_r1/ulich_box.json):
- **MODIS 19:05** covers it completely.
  - All of it is clear: BT11 291-298 K, BTD median 1.06 K, 95th percentile 1.32 K.
  - The 99.9th percentile of Z_D is 2.6, and no pixel reaches Z_D 5.
  - No segment of any bearing falls within ±1.5° of 7°N 95°E at either setting.
  - Planted lines placed in this box (post hoc) were all detected, 9 of 9 at 2 K and at 3 K, and all
    out-scored the target's real top segment.
- **VIIRS M-band 18:54:** 95% clear, the 99.9th percentile of Z_D is 1.3, and there are no segments there.

So the 1 km split-window data, 10-15 minutes after the image Ulich used, show no linear BTD feature at that
location of the strength of a 2-3 K young contrail. This does **not** test his feature directly: it was in a
different band (I4, 375 m), could be fainter than 2 K, or could have spread by 19:05. It is a post hoc
observation, not a refutation.

## Cluster descriptions, corrected (N5)

Route-compatible segments in Z on the target night:

**MODIS** (5 / 0 / 60, granule 19:05; 28 segments):
- **A: 6.5-8.2°N, 90.0-91.4°E, 15 segments.**
  - Bearings 6-38° and 164-170°, lengths 60-138 km.
  - Includes the night's top segment: 138 km, bearing 170°, 6.77-7.99°N.
  - This is the geometry FREEZE_v2 named worth escalating (near N-S, 0-10°N, 88-97°E). It is dismissed on
    context: it lies inside a cirrus/convective band (54% of pixels below 285 K, BT11 down to 222 K, median
    BTD 2.0 K).
  - Timing: from the 18:22 fix (6.8°N, 97.7°E) to about 90.8°E by 19:05 is about 770 km in 43 min, about
    1,060 km/h. That bounds reachability given an approximate military fix. A 40-minute-old contrail drifting
    about 100 km with the wind does not change this.
- **B: 8.8-9.7°N, 90.0-90.5°E, 3 segments.** Bearings 160-165°, 69-80 km, at the northern edge of the same
  band. Omitted from RESULT_v2.
- **C: 1.7-3.1°N, 90.0-92.2°E, 10 segments.** Bearings 10-38° and one at 164°, 62-92 km, in a region the referee's audit found convective (cold anvils) at 19:10.

**VIIRS** (4 / 2 / 40, granules 18:48 and 18:54; 75 segments):
- **C: 1.7-2.7°N, 91.2-92.2°E, 33 segments.** Bearings 2-34°, 107-134° and 167-178°. RESULT_v2's "107° to 38°"
  was this VIIRS fan, wrongly given as the description of both sensors.
- **D: 1.9-3.2°N, 95.6-97.3°E, 18 segments.** Bearings 12-30°, 115-140° and 162-178°. Convective in MODIS 19:10.
  Omitted from RESULT_v2.
- **E: 0-0.8°N, 88.0-91.2°E, 17 segments.** This includes 6 near-N-S segments (bearings 0-4°, 41-48 km) at
  89.96-90.05°E. Their alignment with a round meridian suggests a geolocation or granule-edge artifact. Not
  investigated.
- **F: 3.1-4.6°N, 94.9-96.0°E, 4 segments**, plus scattered singles.

## Limitations not addressed in this revision

- **N3 not done.** Pixel size is not made physical: plants and kernels use the nominal pixel off-nadir. Only
  the recall split by view zenith is given above.
- **N4 not done.** "Clear" is only BT11 ≥ 250 K after a 3 km dilation: no MYD35 mask and no warmer cutoff.
  Warm low cloud and thin cirrus count as clear. The 19:10 granule is cloudier, with about 13% of its zone area
  below 285 K according to the referee's audit.
- **VIIRS failure not investigated.** That includes bow-tie, striping and the 90.0°E segments.
- **No external timestamp** for the freeze (out_v2_r1/PROVENANCE.md).

## Files (R1)

- Write-ups: RESULT_v2_R1.md, RESPONSE_R1.md, out_v2_r1/PROVENANCE.md.
- Code (new): code/v2/r1_plant.py, code/v2/r1_analyze.py, code/v2/r1_topscore.py, code/v2/r1_ulich_box.py,
  code/v2/run_r1.sh.
- Outputs:
  - out_v2_r1/r1_numbers.json, out_v2_r1/topscore.json, out_v2_r1/ulich_box.json;
  - out_v2_r1/inz/ (136 planted-in-Z runs), out_v2_r1/base/ (43 unplanted segment lists with scores);
  - out_v2_r1/ratio/ (52 runs at BTD +0.4 ΔT and 52 at +0.6 ΔT);
  - out_v2_r1/jobs_r1.txt (all R1 jobs and seeds), out_v2_r1/run_r1.log.
- C1 seeds: out_v2/jobs_modis.txt and out_v2/jobs_viirs.txt (5th column).
