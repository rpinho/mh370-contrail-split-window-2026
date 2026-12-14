# Provenance of the v2 freeze (R1, N1)

Written 2026-12-14 from the lane copy (`mh370_scout_1213/contrail/`), not from the referee's copy. The times
below are filesystem mtimes and birth times (APFS, UTC) on the Mini. They are self-recorded, not an external
timestamp; see "Limits" at the end.

## Why the referee's hashes differed

The referee received a copy in which the coordinator had edited `split.py`, `stage2.py` and `stage3.py`
(absolute paths changed to relative ones so they would run in the copy), and `cp` reset every mtime. In the
lane, all three files still match the freeze-time hashes:

| file | sha256 (freeze-time record = lane now) | mtime UTC | birth UTC |
|---|---|---|---|
| FREEZE_v2.md | 467750c3adb0f27bf8c463691de36dde704eb1cb3fbf1d1dc2ecd17893642e72 | 2026-12-13T18:38:36Z | same |
| FREEZE_v2.1.md | c9ef02ffaff5d1d5c575349e928828857bcba281d54f88c8b58df91ed5e07a28 | 2026-12-14T13:36:41Z | same |
| code/v2/corridors.py | 312edd3b483f18dcdaad27f221d351f572f3aa435d884b7c11ac00467adc01a8 | 12:02:21Z | same |
| code/v2/split.py | 2f1f422e84f3d04959d60170184fba6f57f7b5a42609ddefb920aff65b1f7652 | 12:13:04Z | same |
| code/v2/stage2.py | 1307f973e36d272b6acd7f91d1f9853bfb608993780df1b971f6d1116838ae30 | 13:05:37Z | 12:35:40Z |
| code/v2/stage3.py | b14a47db4edfbc0fd07e374d4ee7c35d9dd3c71761c0c25d58aef8cb508f5ff7 | 13:09:29Z | same |
| code/v2/run_stage1.sh | 82f58b36a20842a23911af3628b17104d85c29c3266c1d083f0a9f0e1ec4890e (not in the sha file: its glob was `*.py`, an oversight) | 12:01:39Z | same |

All code mtimes predate the freeze (13:36:41Z). None of these files has changed since.

## Why RESULT_v2.md is in FREEZE_v2.1.sha256

The sha file was created at 13:36:44Z by the same command that wrote TARGET_OPEN, with the hashes of the two
freezes and `code/v2/*.py`. At 13:42:35Z, after writing RESULT_v2.md, I appended RESULT_v2.md's hash to the
same file (`>>`), so its mtime is 13:42:35Z while its birth time is 13:36:44Z. That was a mistake: it mixed a
post-result hash into a file named as a freeze record. The first six lines are the freeze-time record. The
seventh line (RESULT_v2.md) is a post-result record. I have not rewritten the file. This note supersedes the
description "hashes of both freezes and the code at freeze time" for that seventh line.

## Order of events (UTC, 2026-12-14 unless noted)

- 2026-12-13T18:38:36Z FREEZE_v2.md.
- 12:01:39Z jobs_modis.txt, jobs_viirs.txt and run_stage1.sh. The plant seeds are the 5th column of the job lists.
- 12:13:04Z split.py edited for V2-D2 (BT12 −1.4 ΔT). PLANT_FIX_TIME was touched at the same moment.
- 12:27:39Z to 13:02:06Z: MODIS grid (grid_modis.jsonl).
  - stage2.py was edited twice while the grid ran: a JSON bool cast after a crash at row 10, and a Z_D-subset
    argument so the VIIRS grid could run as 3 parallel processes.
  - Neither edit changes a statistic. The grid resumed and kept the 9 finished rows.
- 12:57:18Z to 13:36:06Z: VIIRS grid (grid_viirs.jsonl).
- 13:36:41Z FREEZE_v2.1.md written and made read-only.
- 13:36:44Z sha file and TARGET_OPEN.
  - The 3 s gap is because the freeze, hashing and target opening were one scripted step.
  - The fallback rule picked the setting mechanically (exactly one cell passed both gates), so there was nothing
    left to review. The freeze was not reviewed by anyone else before the target was opened.
- 13:37:01Z to 13:40:23Z: target Z maps (out_v2/z/*2014-03-07*). These are the first split-window target files read.
- 13:42:35Z RESULT_v2.md.

## Limits

- There is no external timestamp: no signed commit, no OSF registration, no public hash. The rules for this
  lane were no posting and no release, so I could not create one.
- Anyone who has to trust the order without trusting the Mini's clock has only the internal evidence:
  - the target day is refused in `split.py` without TARGET_OPEN;
  - no target night appears in the grid files or the stage-1 logs;
  - the grid was not re-run after the target was opened.
- The fix is a dated, signed commit or a public hash. That is the coordinator's call.
