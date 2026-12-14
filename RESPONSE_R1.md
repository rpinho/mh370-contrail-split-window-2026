# RESPONSE_R1: point-by-point reply to referee R1 (REVISE)

Revision: RESULT_v2_R1.md. RESULT_v2.md and FREEZE_v2.1.md are unchanged and read-only. Every new analysis is
post hoc (it was added after the target was opened) and is labelled that way. New code is in code/v2/r1_*.py
and run_r1.sh, and new outputs are in out_v2_r1/. I thank the referee for an audit that reran the code and
recomputed the statistics, and found them reproducible.

## Executive points 1-4

1. **Test statistic.** Agreed. This is fixed under F1.
2. **C3.** Agreed. This is fixed under F2.
3. **Provenance.** Partly a copy artifact, partly my error. Explained under N1.
4. **Prior art.** Agreed, with one correction that matters, given under N7: the 2015 Ulich/Prostyakov claim
   includes a final-turn contrail in Suomi NPP VIIRS at 18:55 UTC on the target night, inside our zone. It is
   not only Electro-L.

## FATAL

**F1. The signal statistic has no power for one contrail.** Accepted, both parts.

(i) **Verdict reworded.** It now reads: "no excess of route-compatible segments relative to comparison nights;
not by itself sensitive to a single contrail". RESULT_v2_R1 no longer claims that 0.79 recall bounds a
contrail. It says recall measures detection, not discrimination.

(ii) **Planted-in-target test (post hoc).** One 120 km line at a time was planted in Z, at a random allowed
position and route-compatible bearing:
- 120 plants per ΔT on the target granules (19:05 and 19:10);
- 269 plants per ΔT on the 17 comparison nights with clear Z.

The score is length × mean Z_D along the segment (Z_D is BTD contrast in robust z units). At 5 / 0 / 60:

| | detected | top-1 | top-3 | top-5 | mean ΔS | S above comparison max |
|---|---|---|---|---|---|---|
| target 3 K | 0.90 | 0.60 | 0.73 | 0.75 | 0.15 | 0 / 120 |
| target 2 K | 0.60 | 0.39 | 0.48 | 0.48 | 0.09 | 0 / 120 |
| comparison 3 K | 0.67 | 0.43 | 0.49 | 0.52 | 0.14 | 6 / 269 |
| comparison 2 K | 0.47 | 0.20 | 0.26 | 0.28 | 0.08 | 12 / 269 |

At 4 / 2 / 40, the target figures are 0.53 / 0.48 / 0.48 / 0.49 (3 K) and 0.44 / 0.33 / 0.40 / 0.40 (2 K).

What S does: it barely moves. One line adds 0.09-0.15 against a comparison range of 0-48, confirming the
referee's estimate.

What the single-line view adds:
- The target's real top compatible segment (score 1052; 138 km at 170°, inside a cirrus band) ranks 8 of 21
  among the nights' own top segments.
- A planted 3 K line beats it in 60% of target trials.
- 5 of 20 comparison nights have a real top segment above the median 3 K plant score.

So a strong lone line is a 1-in-4 event on ordinary nights, and the target has none that stands out. Nothing
here can attribute a line to MH370. The section is in RESULT_v2_R1 under "Planted single line in the turn zone".

**F2. The C3 "pass".** Accepted.
- **Per-night enrichment** is tabled. It ranges from 0 to 7.79 (03-03); only 3 of 20 nights are above 2.
- **Without 03-03 and 03-15:** 0.73. Without 03-03 only, 1.22; without 03-15 only, 1.73.
- **Night-level bootstrap 95% interval** (10,000 resamples): 0.55 to 3.92, with 46% of resamples above 2.
- **The segment-level binomial p is invalid,** because Hough segments are clustered within features and
  correlated within nights. The 4e-39 and the 2e-73 are withdrawn.
- **The text now states plainly:**
  - the single passing setting sits at 2.016 against the 2.0 threshold;
  - it was selected on the data it was gated on;
  - C3 therefore does not demonstrate route enrichment.
- **The null holds at the original frozen 4 / 2 / 40:** S 5.49, rank 9 of 18, p = 0.50. That setting reproduces
  the referee's S exactly.

## NON-FATAL

**N1. Provenance.** See out_v2_r1/PROVENANCE.md.
- **The three code mismatches** come from the referee's copy, where `split.py`, `stage2.py` and `stage3.py`
  were edited to relative paths for the copy, and `cp` reset the mtimes. In the lane, all three still match
  the freeze-time hashes, and all code mtimes predate the freeze (13:36:41Z).
- **run_stage1.sh is missing from the sha file** because its glob was `*.py`. Its hash and mtime (12:01:39Z) are
  now listed.
- **The RESULT_v2.md line was my error.** I appended its hash to the sha file at 13:42:35Z, after the result.
  The file's birth time (13:36:44Z) shows that the first six lines were the freeze record. The file was left as
  it is, and the note says which line is which.
- **The 3 s gap:** freeze, hashing and target opening were one scripted step. The fallback picked the setting
  mechanically, and no one reviewed the freeze before opening.
- **No external timestamp exists.** No posting was allowed in this lane, so a signed commit or public hash is
  left to the coordinator.

**N2. Bearing null.** RESULT_v2_R1 now says that the pre-registered null assumes uniform bearings over the
box.
- My bearing-conditional null gives 2.22 at 5 / 0 / 60 (1.73 at 4 / 2 / 40). The referee got 2.21.
- So the form of the null is not what decides the gate; the two nights are.
- I have dropped the suggestion that swath weighting explains the VIIRS failure. The VIIRS failure is listed as
  uninvestigated (bow-tie, striping, the 90.0°E segments).

**N3. Physical pixel size.** Not redone. Given as a limitation. What I did add:
- Recall by view zenith at 3 K is 0.77 / 0.79 / 0.83 and at 2 K is 0.54 / 0.45 / 0.40, for 0-20° / 20-40° /
  40-60°.
- Recall by night at 3 K ranges from 0.52 to 0.99.

The text says that off-nadir plants are optimistic.

**N4. Cloud mask.** Not redone. Given as a limitation, including the cloudier 19:10 granule (about 13% of its
zone below 285 K, per the referee).

**N5. Cluster text.** Corrected, with the sensor named for each group:
- MODIS: groups A (6.5-8.2°N, 15 segments, including the 138 km / 170° segment), B (8.8-9.7°N, 3 segments,
  previously omitted) and C.
- VIIRS: groups C (the "107-38°" fan was VIIRS), D (95.6-97.3°E, previously omitted), E (including 6 near-N-S
  segments at 89.96-90.05°E, flagged as a probable artifact) and F.
- The 138 km segment is named as matching the escalation geometry and is dismissed explicitly. The context is
  the cirrus band: in my own check, 54% of pixels in the group box are below 285 K, with BT11 down to 222 K.
  Timing (about 1,060 km/h) is stated as a reachability bound.

**N6. Seeds and BTD ratio.**
- C1 seeds are the 5th column of out_v2/jobs_modis.txt and out_v2/jobs_viirs.txt. All R1 jobs and seeds are in
  out_v2_r1/jobs_r1.txt.
- The text states the ambiguity of "0.6 ΔT".
- Recall under BTD +0.6 ΔT (same plants, BT12 −1.6 ΔT) at 5 / 0 / 60 is 0.16 / 0.73 / 0.94 / 0.97 at 1 / 2 / 3 / 5 K,
  against 0.02 / 0.47 / 0.79 / 0.96 at +0.4 ΔT.

**N7. Prior art.** I checked the sources on the web before citing them.
- **Vasquez (Weather Graphics, 18 March 2014, updated 19 March; reported by The Aviationist, 24 March 2014).**
  Meteosat-7 visible, about 00:50 UTC on 8 March, a 39 km feature near 46°S 87°E. He called it inconclusive.
- **Ulich, "Addendum #4 – MH370 Contrail Data and a New Route Fit" (16 April 2015), with contrails identified
  by Prostyakov and Ulich.**
  - Electro-L visible imagery is used for the southern Indian Ocean.
  - A final-turn contrail arc near 7°N 95°E is claimed in Suomi NPP VIIRS at 18:55 UTC. The caption gives
    Band I4 at 375 m.
- The novelty claim is now "to our knowledge, the first pre-registered LEO split-window search". The text says
  explicitly that night LEO infrared imagery of the turn was examined before.
- **Post hoc check of the claimed location.** The box 5.5-8.5°N, 93.5-96.5°E is fully clear in MODIS 19:05.
  The BTD there is uniform: 99.9th percentile of Z_D 2.6, no segments of any bearing. Planted 2-3 K lines in
  that box were detected 9 of 9 times.
- This is reported as an observation at a different band, resolution and time (10-15 min later), not as a test
  of his feature.

**N8. Sensitivity and other looks.**
- The caveat is added: a contrail 25-45 min old is wider and weaker than the 2 km, 2-3 K plants, and recall at
  1 K is 2%.
- MTSAT-2 was used only in v1 (planted recall 0 of 80) and not in v2. NOAA-19 and Metop AVHRR, and the VIIRS
  I-bands, were not used.

## What did not change

- The pre-registered numbers and the target result: MODIS S 1.65, rank 10 of 18, p 0.56; VIIRS underpowered.
- The verdict's direction ("ordinary night").

What changed is what the verdict is allowed to mean. It now claims nothing about a single contrail and does not
claim a working air-route control.
