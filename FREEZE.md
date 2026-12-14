# FREEZE: night thermal-IR contrail search for the MH370 final major turn

Frozen 2026-12-13, before any search-region pixels of the target night were analysed.
(Only a 2°x2° test tile at 0-2°N 95-97°E was fetched, to check that the WMS colours invert exactly to the
published colormap. It was not inspected for features.)

## Question

Between the last military radar fix (18:22 UTC, about 6.8°N 97.7°E, heading NW) and the 19:41 handshake,
the aircraft turned south. Is there a linear cold feature (a contrail) in night 11 µm imagery taken
about 18:50 to 19:20 UTC that marks the pre-turn NW leg, the turn, or the southbound leg?

## Data (anonymous only)

Primary (1 km and better, quantised values, single window band, no split-window difference):
- **A1. Aqua MODIS band 31 (11.0 µm), night**: NASA GIBS layer `MODIS_Aqua_Brightness_Temp_Band31_Night`,
  TIME=2014-03-07, WMS `https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi`, EPSG:4326, 0.01° pixels.
  Source granules (from CMR): MYD021KM 19:05, 19:10, 19:15 UTC.
- **A2. Suomi-NPP VIIRS I5 (11.45 µm), night**: GIBS layer `VIIRS_SNPP_Brightness_Temp_BandI5_Night`,
  same date, 0.005° pixels. Source granules: VNP02IMG 18:48, 18:54, 19:00 UTC.
- Values: each RGB colour maps one-to-one to a 0.6-0.7 K bin of the GIBS colormaps
  `MODIS_Brightness_Temp_Band31.xml` and `VIIRS_Brightness_Temp_BandI5.xml` (v1.3); the bin centre is used.
  Pixels whose colour is not in the colormap are treated as no data.

Secondary (real 10-bit counts, split window, coarse):
- **B. MTSAT-2 IR1 (10.8 µm) and IR2 (12.0 µm)**, CEReS Chiba gridded V2.0, 0.04° grid, anonymous FTP
  `ftp://mtsat.cr.chiba-u.ac.jp/pub/MTSAT-2/gridded_V2.0/201403/`. Scans 201403071832 (full disk),
  201403071901 (north half), 201403071932 (full disk). Calibration from the count-to-K table in each
  file's own header. View zenith over 95°E is about 55-60°, so the footprint is about 7-9 km E-W.
  B is run with the same detector and its own planted controls. It is expected to have little power
  for young contrails and is reported for completeness.

## Region and zones

- Scene: 15°S-15°N, 85°E-105°E.
- **Turn zone Z** (where the trace would have to be): 0°N-12°N, 88°E-99°E.
- Candidate bearings: pre-turn leg 280-320° (NW along the Malacca-Andaman airways), post-turn leg
  160-220° (south to SSW). A segment counts as "MH370-compatible" if it lies in Z and its bearing is within
  either range. (A line has no direction in an image, so the bearings are taken modulo 180°:
  100-140° and 160-220° ≡ 340-40°.)

## Detector (fixed)

For each scene (BT field T in K, pixel size p km):
1. Mask: no-data; any pixel with T < 265 K (thick or high cloud, where a contrail cannot be seen against the
   background), dilated by 3 km. Land is not masked (coastlines are a known source of linear false alarms;
   they are the same on every night, so C2 absorbs them).
2. Background: median filter over a (15 km)² window, filled masked pixels with the local median.
   Anomaly A = background − T (positive = colder than surroundings).
3. Oriented line filter: 12 orientations (every 15°); kernel = a line of length 41 km and width 1 pixel,
   with two parallel side bands at ±4 km of the same length, weights (+1 centre, −0.5 each side), zero mean.
   R = max over orientations. Z-score: Z = R / (1.4826 × MAD of R over the clear pixels of the scene).
4. Binary map: Z ≥ 4.5, masked pixels removed, small blobs (< 10 km of pixels) removed.
5. Probabilistic Hough (skimage `probabilistic_hough_line`, fixed seed 0): threshold 10, minimum line
   length 60 km, maximum gap 6 km. Output segments with endpoints and bearing.
6. Statistic S = number of segments in zone Z with an MH370-compatible bearing, per 10⁵ km² of clear
   area in Z. Also reported: all segments in the scene.

Pixel-scaled parameters: lengths in km are converted with p (A1: 1.11 km per 0.01°, A2: 0.555 km,
B: 4.45 km; B uses min line length 60 km = 14 px, line kernel 41 km = 9 px, side bands ±9 km).

## Controls (fixed before running)

- **C1. Planted synthetic contrails (recall).** In the real 2014-03-07 scene, 200 straight contrails at random
  positions, random bearings, length 120 km, Gaussian cross-section FWHM 2 km (convolved to the pixel
  size), peak 11 µm depression ΔT = 1, 2, 3, 5 K (A1, A2) and BTD-equivalent depression for B of
  0.5, 1, 2, 3 K in IR1 with IR2 depressed by 60% of that. Planted only where at least 80% of the line
  is clear. After planting, the scene is requantised to the 0.6 K bins (A1, A2). A plant is recovered if a
  detected segment lies within 5 km of the plant's centre line over ≥ 50% of its length and within 15°
  of its bearing. Realistic contrast: young persistent contrails at night over warm ocean are typically
  1-5 K colder than the background at 11 µm at 1 km (optical depth 0.1-0.5).
  **Power gate:** if recall at 3 K is below 70%, a null in that dataset is called uninformative.
- **C2. False alarms on other nights.** The same detector on the same layer and region for 20 control
  nights: 2014-02-25 to 2014-03-06 and 2014-03-10 to 2014-03-19 (03-08 and 03-09 skipped because of
  search-flight traffic). The target night's S is ranked against the 20; a "signal" requires S above
  the control maximum.
- **C3. Known air-route positive control.** Great-circle corridors (±50 km) for busy night routes through
  the scene: Kuala Lumpur (2.75N 101.71E) and Singapore (1.36N 103.99E) to Dubai (25.25N 55.36E),
  Doha (25.27N 51.61E), Jeddah (21.68N 39.16E), London (51.47N 0.45W), Frankfurt (50.03N 8.57E),
  Colombo (7.18N 79.88E); Jakarta (6.13S 106.66E) to Jeddah and Dubai; Perth (31.94S 115.97E) to
  Dubai and Colombo. Over all nights (target + controls), the fraction of detected segments that lie
  inside a corridor and within 15° of its bearing is compared with the fraction expected from the
  corridor area and a uniform bearing (enrichment). Enrichment > 2 with p < 0.01 (binomial) means the
  detector sees real contrails; if not, a null is uninformative.

## Attribution problem (stated in advance)

The pre-turn leg follows airways N571 / P628 region traffic; overnight Europe/Gulf-bound departures from
Kuala Lumpur and Singapore fly the same corridors between about 17:00 and 20:00 UTC, so a NW-SE contrail
in that corridor cannot be attributed to MH370 from imagery alone. A southbound line in 0-10°N, 88-97°E
is less expected (Perth-Gulf routes cross further south and west), so only a southbound feature would be
worth escalating, and then only to the L1B and flight-track check (needs a sign-in, the author's decision).
Without 2014 flight tracks (no anonymous source), any detection stays a candidate, not a finding.

## Outcomes

- Controls pass, and S(target) > max S(controls) with a compatible feature: report a candidate, with the
  image chip, and say exactly what would confirm it (MODIS L1B bands 31/32 BTD, flight tracks).
- Controls pass and nothing is found: a null with the recall from C1 as its sensitivity, and the clear-sky
  fraction in Z (a cloudy Z means the test could not see).
- Controls fail: uninformative; say which control failed.

No parameter above may change after the target scene is processed. Any change is logged in RESULT.md as a
deviation with its reason.
