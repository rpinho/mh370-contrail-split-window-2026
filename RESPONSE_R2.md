# RESPONSE_R2: reply to referee round 2

R2 found no fatal items. All new analysis here is post hoc. It does not change the pre-registered numbers or the
verdict. New code: `code/v2/r2_plant.py`, `r2_summary.py`, `r2_c3.py` and `run_r2.sh`. Outputs are in `out_v2_r2/`.

**1. Erratum for RESULT_v2.** Done. ERRATUM_RESULT_v2.md withdraws all C3 binomial p-values (4e-39 and 2e-73) and
"both gates passed". README.md opens with a header pointing to it. RESULT_v2.md and FREEZE_v2.1.md stay
byte-identical as part of the record.

**2. When the target was downloaded.** The target granules were downloaded on 2026-12-13 at 18:45:14-18:45:57
UTC (file mtimes). That is 7 minutes after FREEZE_v2 (18:38:36 UTC) and about 19 hours before FREEZE_v2.1
(2026-12-14 13:36:41 UTC). They sat on disk through the grid tuning.
- "Not read before FREEZE_v2.1" rests on two things: the code gate (`split.py` refuses the target day without
  `out_v2/TARGET_OPEN`; `stage2.py` skips it) and the author's word. It cannot be independently verified.
- There is no external timestamp from before the result. The public repository commit will be a post-hoc
  timestamp of this release, not a pre-registration.

**3. Plant amplitude.** A plant's centreline peak is 2/FWHM × ΔT = 0.894 ΔT, with FWHM = hypot(2 km, 1 km
pixel). Sampled at pixel centres, the realised peak is 0.78-0.89 ΔT, mean 0.85 ΔT. So the "3 K" plants are about
2.3-2.7 K at the pixel level and the "2 K" plants about 1.6-1.8 K. Recall should be read against those values.

**4. Does the passing cell survive the other plant reading?** Yes. I re-ran C1 at 3 K with BTD +0.6 ΔT (BT12
−1.6 ΔT, same seeds and plants) for all 22 settings that pass C3. C3 does not depend on plants, so only those 22
settings could pass both gates.
- Only 5 / 0 / 60 reaches recall ≥ 0.70: 0.94 at +0.6 ΔT, against 0.79 at +0.4 ΔT.
- The next best are 4.5 / 1 / 60 and 5 / 1 / 60 at 0.67, then 4 / 1 / 60 at 0.65.
- The rule picks the same cell (out_v2_r2/r2_summary.json).
- V2-D2 itself was not harmless: it took 3 K recall at 5 / 0 / 60 from 0.02 (BTD falling) to 0.79.

**5. False-alarm rate at 2 K.** Added. The real top route-compatible segment of a comparison night out-scores
the median *detected* 3 K plant on 5 of 20 nights, and the median detected 2 K plant on 9 of 20 nights (setting
5 / 0 / 60; out_v2_r1/topscore.json). The medians are over detected plants only.

**6. A control that can tell routes from cloud alignment.** There are no anonymous 2014 flight tracks or ADS-B
data, so I used placebo corridors instead. I moved every airport by the same (Δlat, Δlon) in {−6, −3, 0, +3, +6}°,
giving 24 shifted corridor sets with near-identical bearings. Each was scored with its own bearing-conditional
box null (0.5° grid).
- At 5 / 0 / 60: the real corridors give 2.20 and rank **6 of 25**. The placebo median is 1.67, the maximum
  3.19, and 8 of 24 placebos exceed 2.
- At 4 / 2 / 40: real 1.72, rank 7 of 25, placebo median 1.57, maximum 2.42.
- So the real routes are not special. The enrichment is about NW-SE alignment (cirrus bands, jet-aligned
  cloud), not aircraft.
- C3 as built cannot work as a positive control. It is kept in the record and labelled failed.

**7. Footprint-weighted null.** Done. For each night the null uses only the 0.25° cells of the C3 box covered by
that night's MODIS swaths (view zenith ≤ 60°), with the bearing-conditional corridor share.
- Enrichment at 5 / 0 / 60 falls from 2.22 (box) to **1.62** (footprint).
- At 4 / 2 / 40 it falls from 1.73 to 1.37.
- Swath placement does matter. With it accounted for, neither setting is near the C3 threshold of 2. I computed
  this for these two settings only.

**8. Abstract.** README.md now opens with: the S statistic cannot see one contrail, and 1 K contrails (the
usual persistent case at night) are invisible to this detector (2% recall).

**9. Prior art.** Each source was checked on the web, December 2026.
- **Godfrey, Iannello and Ulich (2019).** A systematic flight-path study that analysed 1,372 candidate paths and
  pointed to the 7th arc near 34.4°S (reported by AirlineRatings, 2 July 2019).
- **Iannello, Ulich, Godfrey and Banks.** "MH370 Search Area Recommendation" (2020; web version on
  mh370.radiantphysics.com, 1 February 2020).
- In the parts of these I could read, I found no use of contrail imagery. I cite them as path work, not as
  contrail work.
- **Kristensen,** "How to find MH370?" (arXiv:1811.09315, v1 2018, v4 2024). This one does use "several
  contrails" as supporting evidence.
- **Ulich's Addendum #4 (16 April 2015).** The referee could not open it. I read the PDF (the copy attached to
  a Metabunk thread of 17 April 2015). Its final-turn slide is captioned "18:55 UTC Suomi NPP VIIRS Band I4"
  and its text calls that long-wave IR. I4 is nominally a 3.7 µm band, so the band is ambiguous in the source
  itself.
- Our split-window detector cannot see an I4-only feature.
- The novelty wording is now hedged further: "We found no earlier pre-registered split-window search for this
  turn in a standard web search. This is not a systematic review."

**10. Speed figure.** Harmonised to about 1,060 km/h. That is about 760 km from the 18:22 UTC radar fix (about
6.8°N, 97.7°E) to about 90.8°E at 7°N in 43 minutes.
- It assumes the 18:22 military radar fix, whose accuracy is limited and unstated.
- A 777 cruises at about 900-950 km/h true airspeed, so with fix error and wind the bound says "unlikely",
  not "impossible".

**11. Physical pixel size and cloud mask.** Not done. These stay as limitations in README.md. I have only the
recall by view zenith (R1).

**12. Independence of the reproduction.** Disclosed: R2's recall reproduction reused our `split.plant` and
recovery functions. As a seed-independent check, I re-ran all 13 C1 granules with new seeds (original + 500000)
at BTD +0.4 ΔT.
- 3 K recall at 5 / 0 / 60 is 523/650 = 0.80 (original seeds 0.79); 2 K is 306/650 = 0.47 (0.47).
- At 4 / 2 / 40: 0.34 (0.34) and 0.08 (0.09).
- This is still our code. An independent implementation has not been done.

## Other R2 remarks

- **The target was opened 3 s after the freeze, by one script, unreviewed.** Stated in out_v2_r1/PROVENANCE.md and
  README.md.
- **The sha file's 7th line.** Disclosed in PROVENANCE.md. The file is unchanged.
- **The comparison set is small** (17 nights, p resolution 1/18). Stated in README.md.
