# Data sources

No satellite data are included in this repository. The analysis used 170 files (9.1 GB) from NASA's LAADS
DAAC: 12 target-night files (0.64 GB) and 158 comparison-night files (8.5 GB), for 2014-02-25 to 2014-03-19.
Only the main night pass over 86-104°E, 17:00-21:30 UTC, is included. `laads_files.tsv` lists every file with
its size and URL. `laads_manifest.json` is the same list in the format `code/fetch_laads.py` reads.

| product | collection | what | DOI |
|---|---|---|---|
| MYD021KM | 6.1 (061) | Aqua MODIS L1B 1 km radiances (bands 31, 32) | 10.5067/MODIS/MYD021KM.061 |
| MYD03 | 6.1 (061) | Aqua MODIS geolocation (latitude, longitude, sensor zenith) | 10.5067/MODIS/MYD03.061 |
| VNP02MOD | 2 (002) | Suomi NPP VIIRS L1B M-band (M15, M16 with BT lookup tables) | 10.5067/VIIRS/VNP02MOD.002 |
| VNP03MOD | 2 (002) | Suomi NPP VIIRS M-band geolocation | 10.5067/VIIRS/VNP03MOD.002 |

Counts: MYD021KM and MYD03 have 40 comparison files and 3 target files each. VNP02MOD and VNP03MOD have 39
comparison files and 3 target files each. There was no main-pass VIIRS granule on 2014-03-04.

## How to fetch

Downloading from LAADS needs a free NASA Earthdata login and a user token. The data are NASA's: use them
under NASA's Earth science data policy and cite the DOIs above. Steps:

1. Create an Earthdata account and an app token at urs.earthdata.nasa.gov. Save the token to
   `~/.config/earthdata/token` with permissions 600.
2. Rebuild the list anonymously with `python3 -I code/fetch_laads.py manifest`, or copy
   `data/laads_manifest.json` to `dl/laads/manifest.json`.
3. Fetch with `python3 -I code/fetch_laads.py fetch targets` and `... fetch controls`. The token is read inside
   Python and sent only as a Bearer header. Downloads resume and their sizes are checked against the list.

Pre-registration note: in the original run, the target files were downloaded before FREEZE_v2.1 was written.
Anyone re-running the analysis blind should fetch the comparison nights first.

## Other sources (v1 only, RESULT.md)

- NASA GIBS WMS 11 µm imagery (MODIS and VIIRS brightness-temperature layers), read through the palette.
- MTSAT-2 gridded brightness temperatures from CEReS, Chiba University (0.04°).
- Stale 2013 TLEs from planet4589.org, used to predict overpasses.

None of these are redistributed here.
