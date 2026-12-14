# Erratum to RESULT_v2.md and FREEZE_v2.1.md

RESULT_v2.md and FREEZE_v2.1.md are kept byte-identical to the versions written on 2026-12-14, because they are
part of the pre-registration record. This erratum applies to both. Where they conflict, RESULT_v2_R1.md and this
file supersede them.

## Withdrawn

1. **All C3 binomial p-values.** That means "p 4e-39" (setting 5 / 0 / 60) and "p 2e-73" (setting 4 / 2 / 40).
   They appear in RESULT_v2.md (controls table) and FREEZE_v2.1.md (gates table and fallback section).
   - The test treats Hough segments as independent.
   - They are not independent: one cloud band or one line yields several overlapping segments, and whole nights
     move together. One night (03-03) gives 191 of the 406 hits.
   - The p-values are invalid and should not be quoted.
   - The night-level bootstrap 95% interval for the enrichment at 5 / 0 / 60 is 0.55 to 3.92 (RESULT_v2_R1.md).
2. **"Passed both gates", "C3 pass" and "the detector passed both gates".** These are withdrawn in substance.
   - At the fallback setting the enrichment is 2.016 against a threshold of 2.0.
   - That setting was selected on the same comparison nights it was gated on.
   - The enrichment rests on two nights (03-03 and 03-15). Without them it is 0.73.
   - Weighting the null by each night's swath footprint lowers it to 1.62.
   - Moved corridor sets (every airport shifted by up to 6°) reach a median of 1.67, and 8 of 24 exceed 2.
     The real corridors rank 6 of 25 (RESPONSE_R2.md, items 6 and 7).
   - So the control cannot separate air routes from cloud bands aligned with them.
   - The positive control **failed in substance**. The setting 5 / 0 / 60 was chosen by the letter of the
     pre-registered rule, and that choice stands as a record, nothing more.

## Unchanged

The target-night numbers are unchanged:
- MODIS S 1.65, rank 10 of 18, p = 0.56 at 5 / 0 / 60;
- S 5.49, rank 9 of 18, p = 0.50 at 4 / 2 / 40;
- VIIRS reported only.

So is the conclusion: an ordinary night, no excess of route-compatible segments. The S statistic cannot see a
single contrail; see README.md.
