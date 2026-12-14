"""R2 revision (post hoc): two more looks at the air-route control C3 (MODIS, comparison nights).

  r2_c3.py footprint   needs the MYD03 geolocation files: writes out_v2_r2/footprint.json, the 0.25 deg cells of
                       the C3 box (15S-15N, 85-105E) covered by each night's swaths (view zenith <= 60 deg).
  r2_c3.py analyze     needs only JSON (out_v2/eval_*.json, out_v2/granules.json, out_v2_r2/footprint.json):
                       writes out_v2_r2/c3_r2.json with
     (a) a footprint-weighted, bearing-conditional null: for each night, the expected hits use only the box
         cells that night's swaths covered;
     (b) displaced-corridor placebos: every airport moved by the same (dlat, dlon) in {-6,-3,0,3,6} deg (24
         shifts), keeping the corridor bearings roughly the same. If the real corridors are no more enriched
         than displaced ones, the enrichment is about bearing alignment (cirrus, jet), not about air routes.
"""
import sys, os, json, glob, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corridors as CO

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
O, R2 = os.path.join(ROOT, 'out_v2'), os.path.join(ROOT, 'out_v2_r2')
TARGET = '2014-03-07'
D = 0.25
LATS = np.arange(-15 + D / 2, 15, D); LONS = np.arange(85 + D / 2, 105, D)


def footprint():
    import split as SP
    from pyhdf.SD import SD
    G = json.load(open(os.path.join(O, 'granules.json')))
    cov = {}
    for s, d, h, grp in G:
        if s != 'modis' or d == TARGET:
            continue
        g = SD(SP.granule_files('modis', d, h)[1])
        la = g.select('Latitude')[::5, ::5]; lo = g.select('Longitude')[::5, ::5]; vz = g.select('SensorZenith')[::5, ::5] * 0.01; g.end()
        m = (vz <= 60) & (la >= -15) & (la < 15) & (lo >= 85) & (lo < 105)
        i = ((la[m] + 15) / D).astype(int); j = ((lo[m] - 85) / D).astype(int)
        cov.setdefault(d, set()).update(zip(i.tolist(), j.tolist()))
    os.makedirs(R2, exist_ok=True)
    json.dump({d: sorted(v) for d, v in cov.items()}, open(os.path.join(R2, 'footprint.json'), 'w'))
    print('footprint nights', len(cov))


def cell_bearings(ap, step=1):
    """list over box cells (every `step`): (i, j, weight, [corridor bearings covering the cell])"""
    out = []
    for i in range(0, LATS.size, step):
        la = LATS[i]; w = np.cos(np.radians(la))
        for j in range(0, LONS.size, step):
            lo = LONS[j]; bs = []
            for a, b in CO.PAIRS:
                xt, ia, brg = CO.gc_info((la, lo), ap[a], ap[b])
                if xt <= 50 and ia:
                    bs.append(brg)
            out.append((i, j, w, bs))
    return out


def pbear(cells, keep=None):
    """p(bearing) for bearings 0..179: area share of (kept) cells with a corridor within 15 deg"""
    cs = [c for c in cells if keep is None or (c[0], c[1]) in keep]
    W = sum(c[2] for c in cs); pb = np.zeros(180)
    for b in range(180):
        pb[b] = sum(c[2] for c in cs if any(min(abs(x - b), 180 - abs(x - b)) <= 15 for x in c[3])) / W
    return pb


def in_corr(s, ap):
    mid = ((s[0] + s[2]) / 2, (s[1] + s[3]) / 2)
    for a, b in CO.PAIRS:
        xt, ia, brg = CO.gc_info(mid, ap[a], ap[b])
        if xt <= 50 and ia and min(abs(brg - s[4]), 180 - abs(brg - s[4])) <= 15:
            return True
    return False


def analyze():
    out = {}
    fp = {d: set(map(tuple, v)) for d, v in json.load(open(os.path.join(R2, 'footprint.json'))).items()}
    for setting, fn in (('5/0/60', 'eval_modis_zd5_zc0_ml60_target.json'), ('4/2/40', 'eval_modis_zd4_zc2_ml40.json')):
        segs = {d: [s for s in v if -15 <= (s[0] + s[2]) / 2 <= 15 and 85 <= (s[1] + s[3]) / 2 <= 105]
                for d, v in json.load(open(os.path.join(O, fn)))['_segs'].items() if d != TARGET}
        cells = cell_bearings(CO.AP)
        pb_box = pbear(cells)
        k = {d: sum(CO.in_corridor(s) for s in v) for d, v in segs.items()}
        K = sum(k.values())
        e_box = sum(pb_box[int(round(s[4])) % 180] for v in segs.values() for s in v)
        e_fp = 0.0
        for d, v in segs.items():
            if v:
                pb = pbear(cells, fp.get(d))
                e_fp += sum(pb[int(round(s[4])) % 180] for s in v)
        o = dict(k=K, n=sum(len(v) for v in segs.values()), enrich_bearing_box=K / e_box, enrich_bearing_footprint=K / e_fp)
        # displaced-corridor placebos (bearing-conditional box null, coarse 0.5 deg grid for speed)
        pl = {}
        for dla in (-6, -3, 0, 3, 6):
            for dlo in (-6, -3, 0, 3, 6):
                ap = {a: (v[0] + dla, v[1] + dlo) for a, v in CO.AP.items()}
                pbs = pbear(cell_bearings(ap, step=2))
                kk = sum(in_corr(s, ap) for v in segs.values() for s in v)
                ee = sum(pbs[int(round(s[4])) % 180] for v in segs.values() for s in v)
                pl['%+d,%+d' % (dla, dlo)] = dict(k=kk, enrich=(kk / ee) if ee > 0 else None)
        real = pl['+0,+0']['enrich']; others = [v['enrich'] for kx, v in pl.items() if kx != '+0,+0' and v['enrich'] is not None]
        o['placebo'] = pl
        o['placebo_summary'] = dict(real=real, n=len(others), median=float(np.median(others)), max=float(np.max(others)),
                                    rank_of_real='%d of %d' % (1 + sum(x > real for x in others), 1 + len(others)),
                                    n_placebos_above_2=int(sum(x > 2 for x in others)))
        out[setting] = o
        print(setting, {a: b for a, b in o.items() if a != 'placebo'}, flush=True)
    json.dump(out, open(os.path.join(R2, 'c3_r2.json'), 'w'), indent=1)


if __name__ == '__main__':
    {'footprint': footprint, 'analyze': analyze}[sys.argv[1]]()
