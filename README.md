# MH370 final turn: a split-window contrail search with an author-recorded design freeze, not externally registered (MODIS and VIIRS, 2014-03-07)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25210439.svg)](https://doi.org/10.5281/zenodo.25210439)

Latest version: [10.5281/zenodo.25210439](https://doi.org/10.5281/zenodo.25210439) · all versions: [10.5281/zenodo.25197868](https://doi.org/10.5281/zenodo.25197868)

## Corrections (v1.1, 2026-12-14)

An independent citation audit found two errors in the prior-art list. I checked the pages and fixed them:

- The figure of 1,372 candidate paths in Godfrey et al. (2019) was attributed to AirlineRatings (2 July 2019).
  AirlineRatings says "hundreds of flight paths". The 1,372 comes from Iannello's post "A Comprehensive Survey of Possible
  MH370 Paths" (30 June 2019), which is now cited for it. RESPONSE_R2.md keeps the old wording as part of the review
  record.
- The 2020 work by Iannello, Ulich, Godfrey and Banks was cited by its PDF's file name. It now carries the blog post's
  title, "Search Recommendation for MH370's Debris Field" (1 February 2020), with the PDF name in parentheses.
- After a blind review of these corrections: the study is now credited to "Godfrey et al. (as described in Iannello
  2019)", since the post credits "Richard Godfrey et al." and gives no full author list. "Pre-registered" in the title,
  CITATION.cff and README text now reads as an author-recorded design freeze, not externally registered: the freeze
  times are file times on the analysis machine (see "Design freeze and its limits"). The FREEZE files are unchanged.

No code, data or result changed.

> **Erratum.** The C3 air-route p-values (4e-39, 2e-73) and the phrase "both gates passed" in RESULT_v2.md and
> FREEZE_v2.1.md are withdrawn; see [ERRATUM_RESULT_v2.md](ERRATUM_RESULT_v2.md). Those two files are kept
> byte-identical as part of the design-freeze record.

## Abstract

The frozen statistic S (author-recorded design freeze, not externally registered) cannot see a single contrail, and contrails with a 1 K drop at 11 µm, the usual
persistent case at night, are invisible to this detector (2% recall).

The search looked for a contrail from MH370's final major turn in night thermal infrared. The turn happened
between the last military radar fix at 18:22 UTC and the 19:41 UTC satellite handshake on 7 March 2014. The
data are the Aqua MODIS (19:05-19:10 UTC) and Suomi NPP VIIRS (18:48-18:54 UTC) passes over 0-12°N, 88-99°E.
The method is a split-window (11-12 µm brightness-temperature difference) line detector, frozen before the
target night was opened and compared against 20 other nights.

Verdict, as in [RESULT_v2_R1.md](RESULT_v2_R1.md):
- **MODIS (frozen design):** no excess of route-compatible segments on 2014-03-07 compared with the comparison
  nights. S = 1.65 per 10⁵ km², rank 10 of 18, empirical p = 0.56 (setting 5 / 0 / 60 km). At the original
  frozen setting 4 / 2 / 40 km: S 5.49, rank 9 of 18, p = 0.50. Either way it is an ordinary night.
- This statistic is not by itself sensitive to a single contrail.
- Nothing in these data separates an MH370 line from clutter. The verdict stays **no excess, and no evidence for
  or against a single contrail**.
- **VIIRS:** underpowered (no grid setting passed the air-route control). Its S of 4.75 (rank 10 of 18) is
  reported with no claim.
- **The air-route control (C3) does not demonstrate route enrichment.** The frozen gate was met by the
  letter of FREEZE_v2.1, but in substance the positive control failed.

## Status

- **Not peer-reviewed.**
- **Reviewed by a blind AI referee over two rounds.**
  - [Round 1](referee/R1_REFEREE_REPORT.md): REVISE, with 2 fatal items. Both were addressed in
    [RESULT_v2_R1.md](RESULT_v2_R1.md) and [RESPONSE_R1.md](RESPONSE_R1.md):
    - S cannot flag one contrail: the verdict was reworded and a planted single-line test was added.
    - The C3 pass rested on two nights and on an invalid p-value: C3 is now declared failed and the p-values
      withdrawn.
  - [Round 2](referee/R2_REFEREE_REPORT.md): no fatal items, 12 non-fatal ones. Replies are in
    [RESPONSE_R2.md](RESPONSE_R2.md).

| R2 item | what was done |
|---|---|
| 1. Erratum for RESULT_v2 | Done: ERRATUM_RESULT_v2.md and the header above |
| 2. Download timing, external timestamp | Stated below. There is no external timestamp before the result: the public repository commit is a post-hoc timestamp, not a pre-registration |
| 3. Plant peak amplitude | Stated: the realised peak is 0.78-0.89 ΔT, so "3 K" plants are about 2.3-2.7 K |
| 4. Passing cell under BTD +0.6 ΔT | Done: the same cell is the only one that passes (recall 0.94); the rule picks the same setting |
| 5. 2 K false-alarm rate | Done: 9 of 20 nights (3 K: 5 of 20) |
| 6. A control that can separate routes from cloud alignment | Placebo corridors done: the real routes rank 6 of 25 among shifted copies. There is no ADS-B ground truth |
| 7. Footprint-weighted C3 null | Done: enrichment 2.22 falls to 1.62 |
| 8. Abstract first line | Done |
| 9. Prior art | Done, with sources checked on the web (below) |
| 10. Speed figure | Harmonised to about 1,060 km/h, with the radar-fix caveat |
| 11. Physical pixel size, cloud mask | Not done; listed as limitations |
| 12. Independence of the reproduction | Disclosed. A new-seed check gives recall 0.80 / 0.47 at 3 / 2 K (original seeds 0.79 / 0.47) |

## What the numbers say

- **Plant sensitivity.** A planted 120 km young contrail (Gaussian, 2 km wide, BT12 dropping 1.4 times BT11) at
  setting 5 / 0 / 60 is recovered with recall 0.02 at 1 K, 0.47 at 2 K, 0.79 at 3 K and 0.96 at 5 K, from 650
  plants on 5 comparison nights.
  - Recall by night at 3 K ranges from 0.52 to 0.99.
  - Recall is detection only, not discrimination.
- **One line barely moves S** (post hoc). Planted in the turn zone of the target granules, one line adds about
  0.1-0.15 to S, while comparison-night S spans 0 to 48. A planted line never lifted the target's S above the
  comparison maximum (0 of 240).
- **Single-line view** (post hoc). A planted 3 K line in the target zone is detected 90% of the time and is the
  top-scoring route-compatible segment of the night 60% of the time (2 K: 60% and 39%).
  - The target's real top segment (138 km, bearing 170°) lies inside a cirrus band, and its score ranks 8 of 21
    among all nights' top segments.
  - Real top segments out-score the median detected 3 K plant on 5 of 20 comparison nights, and the median
    detected 2 K plant on 9 of 20.
- **C3, the air-route control, failed in substance.**
  - Enrichment 2.016 against a threshold of 2.0, selected on the same data.
  - 0.73 without the two nights (03-03, 03-15) that carry it.
  - Night-level bootstrap 95% interval 0.55 to 3.92.
  - 1.62 with a swath-footprint-weighted null.
  - Shifted placebo corridors reach a median of 1.67, and 8 of 24 exceed 2.

All figures are in out_v2/, out_v2_r1/ and out_v2_r2/ (JSON).

## Design freeze and its limits

- **Order** (UTC): FREEZE_v2.md on 2026-12-13 at 18:38. The target granules were downloaded on 2026-12-13 at
  18:45, after FREEZE_v2 and before FREEZE_v2.1. The comparison-night grid ran 12:27-13:36 on 12-14.
  FREEZE_v2.1.md was written at 13:36:41 and the target was opened at 13:36:44.
- **"Not read before FREEZE_v2.1"** rests on the code gate (`split.py` refuses the target day without
  `out_v2/TARGET_OPEN`) and on the author's word. It is not independently verifiable.
- **Unreviewed opening.** The freeze, hashing and target opening were one scripted step, 3 s apart, with no
  review between them.
- **Self-recorded times.** All times are file mtimes on the analysis machine. There is no external timestamp
  from before the result. The public commit of this repository is a post-hoc timestamp, not a pre-registration.
- **Prior viewing.** The target night had already been viewed in single-band 11 µm imagery and coarse MTSAT
  BTD before FREEZE_v2 (v1, RESULT.md). This is disclosed in FREEZE_v2.md.
- **Two deviations,** found on comparison nights after FREEZE_v2:
  - V2-D1: MODIS band-centre wavelengths.
  - V2-D2: the plant BTD sign. It changed 3 K recall from 0.02 to 0.79 and was not harmless a priori.
- Details are in [out_v2_r1/PROVENANCE.md](out_v2_r1/PROVENANCE.md).

## Limitations

- **Plants are built at the nominal 1 km pixel** at every view angle (no physical footprint). Off-nadir they are
  optimistic.
- **"Clear" means only BT11 ≥ 250 K** after a 3 km dilation. There is no MYD35 or VIIRS cloud mask, so warm low
  cloud and thin cirrus count as clear.
- **Plants are young straight lines,** 2 km wide. A contrail 25-45 minutes old would be wider and weaker, and
  recall at 1 K is 2%. There is no information on ice supersaturation at flight level that night.
- **One MODIS snapshot.** MTSAT-2 was used only in v1. NOAA-19 and Metop AVHRR, and the VIIRS 375 m I-bands, were
  not used.
- **The VIIRS failure was not investigated.** Possible causes include bow-tie, striping, and 6 near-N-S segments
  at 90.0°E.
- **The comparison set is small:** 17 nights with S, so the p-value resolution is 1/18.
- **Reachability is only a bound.** Reaching the strongest target segments (about 90.8°E, 7°N) from the 18:22 fix
  (about 6.8°N, 97.7°E) by 19:05 needs about 1,060 km/h. That assumes a military radar fix of limited accuracy,
  so it means "unlikely", not "impossible".

## Prior art

- **Vasquez (2014).** T. Vasquez, "Investigation of a possible 'southern arc' contrail from Malaysia Flight 370",
  Weather Graphics, 18 March 2014. Meteosat-7 visible, a 39 km feature near 46°S 87°E. He called it inconclusive.
- **Ulich (2015).** B. Ulich, "Addendum #4 – MH370 Contrail Data and a New Route Fit", 16 April 2015, with
  contrails identified by K. Prostyakov and B. Ulich.
  - It claims a final-turn contrail arc near 7°N 95°E in Suomi NPP VIIRS at 18:55 UTC. The caption says Band I4,
    375 m; the text calls it long-wave IR.
  - It uses Electro-L visible images for the southern Indian Ocean.
  - The referee did not examine the original document. I read a copy attached to a Metabunk thread of 17 April
    2015.
  - Post hoc, that location is clear sky in MODIS at 19:05 with no line of any bearing, and planted 2-3 K lines
    there were detected 9 of 9 times. This is a different band and time, not a test of his feature.
- **Godfrey et al. (as described in Iannello 2019).** "Blowin' in the Wind", a flight-path study of 1,372 candidate paths, as
  described in Iannello, "A Comprehensive Survey of Possible MH370 Paths", 30 June 2019
  (https://mh370.radiantphysics.com/2019/06/30/a-comprehensive-survey-of-possible-mh370-paths/). AirlineRatings
  reported the study on 2 July 2019 as examining "hundreds of flight paths". Also Iannello, "Search Recommendation for MH370's Debris Field", 1 February 2020
  (https://mh370.radiantphysics.com/2020/02/01/search-recommendation-for-mh370s-debris-field/), with the attached
  report by Iannello, Ulich, Godfrey and Banks ("2020-02-01 MH370 Search Area Recommendation"). In what I
  read, neither uses contrail imagery; they are cited as path work.
- **Kristensen,** "How to find MH370?" (arXiv:1811.09315). Cites "several contrails" as supporting evidence.
- We found no earlier split-window search with a design frozen in advance for this turn in a standard web search. This is not a
  systematic review.

## Repository

| path | content |
|---|---|
| FREEZE.md, RESULT.md, overpasses.md | v1: single-band 11 µm search (uninformative) and the overpass table |
| FREEZE_v2.md, FREEZE_v2.1.md | the v2 design freeze and its fallback freeze |
| RESULT_v2.md, ERRATUM_RESULT_v2.md | the frozen-design result, with its erratum |
| RESULT_v2_R1.md, RESPONSE_R1.md, RESPONSE_R2.md | the revisions after referee rounds 1 and 2 |
| referee/ | both referee reports |
| code/v2/ | detector (`split.py`, `stage2.py`, `stage3.py`) and post hoc checks (`r1_*`, `r2_*`) |
| code/fetch_laads.py | the LAADS download script (needs an Earthdata token) |
| out_v2/, out_v2_r1/, out_v2_r2/ | results as JSON and logs (no Z maps) |
| data/SOURCES.md | data products, DOIs, the file list and how to fetch |

**Re-running without the satellite data.** From the repository root, with Python 3 and numpy:

    python3 code/v2/stage3.py modis 5.0 0.0 60     # target rank from out_v2/eval_*_target.json
    python3 code/v2/r1_analyze.py                   # R1 numbers -> out_v2_r1/r1_numbers.json
    python3 code/v2/r1_topscore.py                  # single-line view -> out_v2_r1/topscore.json
    python3 code/v2/r2_summary.py                   # R2 items 3, 4, 12 -> out_v2_r2/r2_summary.json
    python3 code/v2/r2_c3.py analyze                # R2 items 6, 7 -> out_v2_r2/c3_r2.json (about 5 min)

The full pipeline (`run_stage1.sh`, `stage2.py`, `run_r1.sh`, `run_r2.sh`) needs the data in `dl/laads/` and
pyhdf, netCDF4 and scikit-image. It ran on one desktop machine with at most 3 processes.

**Changes made for this release:**
- The code uses relative paths. `code/v2/PATHS.diff` shows every change from the files hashed at the freeze;
  the logic is unchanged.
- `out_v2_r1/inz/*.json` keep only the segments the R1 scripts use.
- In FREEZE.md and RESULT.md (v1), a personal name was replaced by "the author".
- Logs had Python start-up warnings removed and local paths replaced by `<lane>` and `<python>`.
- v1 code and outputs are not included.

## Citation and licence

Cite as in [CITATION.cff](CITATION.cff). Text and code: CC BY 4.0 ([LICENSE](LICENSE)). The satellite data are
NASA's and are not redistributed here; see [data/SOURCES.md](data/SOURCES.md).
