"""FREEZE_v2 stage 2: thresholds + Hough + statistics on the stage-1 Z maps.
  stage2.py eval <sensor> <zd> <zc> <minlen_km> [--target]   -> json summary for one setting
  stage2.py grid <sensor>                                     -> fallback grid on comparison nights only
"""
import sys, os, glob, json, re, numpy as np
from scipy import ndimage
from scipy.stats import binomtest
from skimage.transform import probabilistic_hough_line
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split as SP
import corridors as SM   # v1 corridor geometry, unchanged

OUT = SP.OUT
PLANT_NIGHTS = ['2014-02-26', '2014-03-01', '2014-03-05', '2014-03-11', '2014-03-14']


def compatible(b):
    return (100 <= b <= 140) or b >= 160 or b <= 40


def geo_points(sensor, day, hhmm, pts):
    """lat/lon at integer pixel (row, col) points, read without loading whole arrays."""
    f, gf = SP.granule_files(sensor, day, hhmm)
    out = []
    if sensor == 'modis':
        from pyhdf.SD import SD
        g = SD(gf); la = g.select('Latitude'); lo = g.select('Longitude')
        for r, c in pts:
            out.append((float(la[r, c]), float(lo[r, c])))
        g.end()
    else:
        import netCDF4
        g = netCDF4.Dataset(gf); gd = g['geolocation_data']
        for r, c in pts:
            out.append((float(gd['latitude'][r, c]), float(gd['longitude'][r, c])))
        g.close()
    return out


def segments(z, zd, zc, minlen_km, pkm):
    shape = tuple(z['shape']); clear = np.unpackbits(z['clear'])[:shape[0] * shape[1]].reshape(shape).astype(bool)
    B = (z['ZD'] >= zd) & (z['ZC'] >= zc) & clear
    lab, n = ndimage.label(B)
    if n:
        sz = ndimage.sum(B, lab, np.arange(1, n + 1)); keep = np.zeros(n + 1, bool); keep[1:] = sz * pkm >= 10
        B = keep[lab]
    segs = probabilistic_hough_line(B, threshold=10, line_length=max(5, int(round(minlen_km / pkm))),
                                    line_gap=max(1, int(round(5.0 / pkm))), rng=0)
    return [((y1, x1), (y2, x2)) for (x1, y1), (x2, y2) in segs], shape


def recovered(pl, segs, pkm):
    y0, x0, th = pl; Lp = 120.0 / pkm
    ys = y0 + np.linspace(-Lp / 2, Lp / 2, 40) * np.cos(th); xs = x0 + np.linspace(-Lp / 2, Lp / 2, 40) * np.sin(th)
    ang_p = np.degrees(np.arctan2(np.cos(th), np.sin(th))) % 180   # angle of (dy, dx) direction
    hit = np.zeros(40, bool)
    for (y1, x1), (y2, x2) in segs:
        ang = np.degrees(np.arctan2(y2 - y1, x2 - x1)) % 180
        if min(abs(ang - ang_p), 180 - abs(ang - ang_p)) > 15:
            continue
        vy, vx = y2 - y1, x2 - x1; L2 = vy * vy + vx * vx
        if L2 == 0:
            continue
        t = np.clip(((ys - y1) * vy + (xs - x1) * vx) / L2, 0, 1)
        hit |= np.hypot(ys - (y1 + t * vy), xs - (x1 + t * vx)) * pkm <= 5.0
    return hit.mean() >= 0.5


def seg_geo(sensor, day, hhmm, segs):
    if not segs:
        return []
    pts = []
    for (y1, x1), (y2, x2) in segs:
        pts += [(y1, x1), (y2, x2)]
    ll = geo_points(sensor, day, hhmm, pts); out = []
    for i in range(len(segs)):
        (la1, lo1), (la2, lo2) = ll[2 * i], ll[2 * i + 1]
        cl = np.cos(np.radians((la1 + la2) / 2)); de, dn = (lo2 - lo1) * cl * 111.2, (la2 - la1) * 111.2
        out.append((la1, lo1, la2, lo2, float(np.degrees(np.arctan2(de, dn)) % 180), float(np.hypot(de, dn))))
    return out


def evaluate(sensor, zd, zc, minlen, target=False, with_c3=True):
    pkm = SP.PKM[sensor]; nights = {}; rec = {}; allsegs = []
    for fn in sorted(glob.glob('%s/z/%s_*.npz' % (OUT, sensor))):
        m = re.match(r'.*/%s_(\d{4}-\d\d-\d\d)_(\d{4})(?:_p([\d.]+))?\.npz$' % sensor, fn)
        day, hhmm, dT = m.group(1), m.group(2), m.group(3)
        if day == SP.TARGET and not target:
            continue
        z = np.load(fn)
        segs, shape = segments(z, zd, zc, minlen, pkm)
        if dT is not None:
            pls = z['plants']; k = sum(recovered(p, segs, pkm) for p in pls)
            a = rec.setdefault(float(dT), [0, 0]); a[0] += int(k); a[1] += len(pls)
            continue
        g = seg_geo(sensor, day, hhmm, segs)
        nt = nights.setdefault(day, dict(zone_clear_km2=0.0, zone_km2=0.0, n=0, zone=0, comp=0, segs=[]))
        nt['zone_clear_km2'] += float(z['zone_clear_km2']); nt['zone_km2'] += float(z['zone_km2'])
        for s in g:
            nt['n'] += 1
            la, lo = (s[0] + s[2]) / 2, (s[1] + s[3]) / 2
            if SP.ZONE[0] <= la <= SP.ZONE[1] and SP.ZONE[2] <= lo <= SP.ZONE[3]:
                nt['zone'] += 1
                if compatible(s[4]):
                    nt['comp'] += 1
            nt['segs'].append([round(v, 4) for v in s])
            if day != SP.TARGET and -15 <= la <= 15 and 85 <= lo <= 105:   # C3 uses the v1 box (area fraction 0.279)
                allsegs.append(s)
    for d, nt in nights.items():
        nt['S'] = nt['comp'] / nt['zone_clear_km2'] * 1e5 if nt['zone_clear_km2'] > 1e4 else None
    res = dict(sensor=sensor, zd=zd, zc=zc, minlen=minlen,
               recall={str(k): [v[0], v[1], v[0] / max(v[1], 1)] for k, v in sorted(rec.items())},
               nights={d: {k: v for k, v in nt.items() if k != 'segs'} for d, nt in nights.items()})
    if with_c3:
        n = len(allsegs); k = sum(SM.in_corridor(s) for s in allsegs)
        af = CORR_AF; p0 = af * 30 / 180
        res['C3'] = dict(n=n, k=k, p0=p0, enrich=(k / n / p0) if n else None,
                         p=binomtest(k, n, p0, alternative='greater').pvalue if n else None)
    res['_segs'] = {d: nt['segs'] for d, nt in nights.items()}
    return res


# corridor area fraction over the scene box, computed once (v1 value, same geometry and box)
CORR_AF = 0.279


def gates(res):
    r3 = res['recall'].get('3.0', [0, 0, 0])[2]
    c3 = res.get('C3') or {}
    ok3 = r3 >= 0.70
    okc3 = (c3.get('enrich') or 0) > 2 and (c3.get('p') if c3.get('p') is not None else 1) < 0.01
    return ok3, okc3


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'eval':
        sensor, zd, zc, ml = a[2], float(a[3]), float(a[4]), float(a[5]); tgt = '--target' in a
        res = evaluate(sensor, zd, zc, ml, target=tgt)
        tag = '%s_zd%g_zc%g_ml%g%s' % (sensor, zd, zc, ml, '_target' if tgt else '')
        json.dump(res, open('%s/eval_%s.json' % (OUT, tag), 'w'))
        ok3, okc3 = gates(res)
        S = [v['S'] for d, v in res['nights'].items() if d != SP.TARGET and v['S'] is not None]
        print(tag, 'recall', {k: round(v[2], 3) for k, v in res['recall'].items()}, 'C3', res['C3'],
              'gateC1', ok3, 'gateC3', okc3, 'median S', round(float(np.median(S)), 3) if S else None, flush=True)


def grid(sensor, zds=(3.0, 3.5, 4.0, 4.5, 5.0)):
    """Pre-registered fallback grid (FREEZE_v2): comparison nights only. Appends one json line per setting."""
    fn = '%s/grid_%s.jsonl' % (OUT, sensor)
    done = set()
    if os.path.exists(fn):
        for l in open(fn):
            r = json.loads(l); done.add((r['zd'], r['zc'], r['minlen']))
    for zd in zds:
        for zc in (0.0, 1.0, 2.0, 3.0):
            for ml in (30.0, 40.0, 60.0):
                if (zd, zc, ml) in done:
                    continue
                r = evaluate(sensor, zd, zc, ml, target=False); r.pop('_segs')
                S = [v['S'] for d, v in r['nights'].items() if v['S'] is not None]
                r['medianS'] = float(np.median(S)) if S else None
                g1, g3 = gates(r); r['gateC1'], r['gateC3'] = bool(g1), bool(g3)
                r['C3'] = {k: (float(v) if v is not None else None) for k, v in r['C3'].items()}
                with open(fn, 'a') as f:
                    f.write(json.dumps(r) + '\n')
                print(sensor, zd, zc, ml, 'r3=%.2f' % r['recall'].get('3.0', [0, 0, 0])[2],
                      'C3 enrich %.2f p %.2g' % (r['C3']['enrich'] or 0, r['C3']['p'] or 1), 'medS %.2f' % (r['medianS'] or -1), flush=True)


if __name__ == '__main__' and sys.argv[1] == 'grid':
    grid(sys.argv[2], tuple(float(x) for x in sys.argv[3].split(',')) if len(sys.argv) > 3 else (3.0, 3.5, 4.0, 4.5, 5.0))
