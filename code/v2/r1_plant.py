"""R1 revision (post hoc, after the target was opened): planted-line tests for the referee's F1 and N3/N6.

  r1_plant.py inz  <day> <hhmm> <dT> <seed> [nplants=6]
      Plant up to nplants single 120 km lines INSIDE the turn zone Z, with a route-compatible bearing
      (mod 180 in 100-140 or >=160 or <=40), >=80% on clear pixels, midpoints >=250 km apart (so each acts
      as a lone line: the line filter is 41 km, the median 15 km). Run the frozen detector at the two settings
      (5/0/60 used, 4/2/40 original). Writes out_v2_r1/inz/<day>_<hhmm>_p<dT>_s<seed>.json with every segment
      (geo, bearing, length, score, compatible-in-Z flag, matched plant) and every plant (detected or not).
  r1_plant.py base <day> <hhmm>
      Same segment list (with scores) from the stored unplanted Z map: out_v2_r1/base/<day>_<hhmm>.json.
  r1_plant.py ratio <day> <hhmm> <dT> <seed> <f12>
      Re-run a C1 batch with the identical plants (same seed, same placement code) but BT12 depressed by
      f12*dT (1.6 = BTD +0.6 dT, the alternative reading of FREEZE_v2). Recall at both settings and per plant
      view zenith: out_v2_r1/ratio/<day>_<hhmm>_p<dT>_f<f12>.json.
  r1_plant.py vza <day> <hhmm> <dT>
      Per-plant recovery and view zenith for the stored C1 batch (BT12 1.4 dT): out_v2_r1/ratio/..._f1.4.json.

Score of a segment = length_km x mean Z_D sampled along it (Z_D is the line-filtered, high-passed BTD in
robust z units, so the score is "length x BTD contrast").
"""
import sys, os, json, numpy as np
from scipy import ndimage
from skimage.transform import probabilistic_hough_line
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split as SP

OUT = SP.ROOT + '/out_v2_r1'
SETTINGS = {'5/0/60': (5.0, 0.0, 60.0), '4/2/40': (4.0, 2.0, 40.0)}
PKM = 1.0


def compatible(b):
    return (100 <= b <= 140) or b >= 160 or b <= 40


def inZ(la, lo):
    return SP.ZONE[0] <= la <= SP.ZONE[1] and SP.ZONE[2] <= lo <= SP.ZONE[3]


def bearing(la1, lo1, la2, lo2):
    cl = np.cos(np.radians((la1 + la2) / 2)); de, dn = (lo2 - lo1) * cl * 111.2, (la2 - la1) * 111.2
    return float(np.degrees(np.arctan2(de, dn)) % 180), float(np.hypot(de, dn))


def hough(ZD, ZC, clear, zd, zc, ml):
    B = (ZD >= zd) & (ZC >= zc) & clear
    lab, n = ndimage.label(B)
    if n:
        sz = ndimage.sum(B, lab, np.arange(1, n + 1)); keep = np.zeros(n + 1, bool); keep[1:] = sz * PKM >= 10
        B = keep[lab]
    segs = probabilistic_hough_line(B, threshold=10, line_length=max(5, int(round(ml / PKM))),
                                    line_gap=max(1, int(round(5.0 / PKM))), rng=0)
    return [((y1, x1), (y2, x2)) for (x1, y1), (x2, y2) in segs]


def describe(segs, ZD, lat, lon):
    out = []
    for (y1, x1), (y2, x2) in segs:
        la1, lo1, la2, lo2 = float(lat[y1, x1]), float(lon[y1, x1]), float(lat[y2, x2]), float(lon[y2, x2])
        b, L = bearing(la1, lo1, la2, lo2)
        n = max(2, int(np.hypot(y2 - y1, x2 - x1)) + 1)
        ys = np.linspace(y1, y2, n).round().astype(int); xs = np.linspace(x1, x2, n).round().astype(int)
        zmean = float(np.nanmean(ZD[ys, xs].astype(np.float32)))
        mla, mlo = (la1 + la2) / 2, (lo1 + lo2) / 2
        out.append(dict(px=[int(y1), int(x1), int(y2), int(x2)], ll=[round(la1, 4), round(lo1, 4), round(la2, 4), round(lo2, 4)],
                        bearing=round(b, 1), len_km=round(L, 1), zd_mean=round(zmean, 2), score=round(L * zmean, 1),
                        compat_inZ=bool(inZ(mla, mlo) and compatible(b)), plant=None))
    return out


def plant_cover(pl, seg):
    """fraction of the plant's 40 sample points within 5 km of the segment, if within 15 deg; else 0"""
    y0, x0, th = pl; Lp = 120.0 / PKM
    ys = y0 + np.linspace(-Lp / 2, Lp / 2, 40) * np.cos(th); xs = x0 + np.linspace(-Lp / 2, Lp / 2, 40) * np.sin(th)
    ang_p = np.degrees(np.arctan2(np.cos(th), np.sin(th))) % 180
    y1, x1, y2, x2 = seg
    ang = np.degrees(np.arctan2(y2 - y1, x2 - x1)) % 180
    if min(abs(ang - ang_p), 180 - abs(ang - ang_p)) > 15:
        return np.zeros(40, bool)
    vy, vx = y2 - y1, x2 - x1; L2 = vy * vy + vx * vx
    if L2 == 0:
        return np.zeros(40, bool)
    t = np.clip(((ys - y1) * vy + (xs - x1) * vx) / L2, 0, 1)
    return np.hypot(ys - (y1 + t * vy), xs - (x1 + t * vx)) * PKM <= 5.0


def paint(bt11, bt12, pls, dT, f12):
    H, W = bt11.shape; Lp = 120.0 / PKM; fw = np.hypot(2.0, PKM)
    for y0, x0, th in pls:   # identical to split.plant's painting, with the BT12 factor as a parameter
        hw = int(Lp / 2 + 3 * fw / PKM) + 2
        r0, r1 = max(0, int(y0) - hw), min(H, int(y0) + hw); c0, c1 = max(0, int(x0) - hw), min(W, int(x0) + hw)
        yy, xx = np.mgrid[r0:r1, c0:c1]; dy, dx = yy - y0, xx - x0
        al = dy * np.cos(th) + dx * np.sin(th); ac = -dy * np.sin(th) + dx * np.cos(th)
        prof = dT * (2.0 / fw) * np.exp(-4 * np.log(2) * (ac * PKM) ** 2 / fw ** 2); prof[np.abs(al) > Lp / 2] = 0
        bt11[r0:r1, c0:c1] -= prof.astype(np.float32); bt12[r0:r1, c0:c1] -= f12 * prof.astype(np.float32)


def clear0_of(bt11, bt12, vz):
    nod = ~np.isfinite(bt11) | ~np.isfinite(bt12) | ~np.isfinite(vz) | (vz > 60)
    cold = np.zeros_like(nod); cold[~nod] = bt11[~nod] < 250.0
    return ~(nod | ndimage.binary_dilation(cold, iterations=3))


def place_inz(clear, lat, lon, n, seed):
    rng = np.random.default_rng(seed); H, W = clear.shape; Lp = 120.0 / PKM
    inz = (lat >= SP.ZONE[0]) & (lat <= SP.ZONE[1]) & (lon >= SP.ZONE[2]) & (lon <= SP.ZONE[3]) & clear
    cand = np.flatnonzero(inz)
    pls, meta = [], []
    if cand.size == 0:
        return pls, meta
    for _ in range(4000):
        if len(pls) >= n:
            break
        k = cand[rng.integers(cand.size)]; y0, x0 = k // W + rng.uniform(-.5, .5), k % W + rng.uniform(-.5, .5)
        th = rng.uniform(0, np.pi)
        ys = y0 + np.linspace(-Lp / 2, Lp / 2, 50) * np.cos(th); xs = x0 + np.linspace(-Lp / 2, Lp / 2, 50) * np.sin(th)
        if ys.min() < 0 or xs.min() < 0 or ys.max() >= H - 1 or xs.max() >= W - 1:
            continue
        if clear[ys.astype(int), xs.astype(int)].mean() < 0.8:
            continue
        la1, lo1 = float(lat[int(ys[0]), int(xs[0])]), float(lon[int(ys[0]), int(xs[0])])
        la2, lo2 = float(lat[int(ys[-1]), int(xs[-1])]), float(lon[int(ys[-1]), int(xs[-1])])
        if not np.all(np.isfinite([la1, lo1, la2, lo2])):
            continue
        b, _ = bearing(la1, lo1, la2, lo2); mla, mlo = float(lat[int(y0), int(x0)]), float(lon[int(y0), int(x0)])
        if not (compatible(b) and inZ(mla, mlo)):
            continue
        if any(np.hypot((mla - m['lat']) * 111.2, (mlo - m['lon']) * 111.2 * np.cos(np.radians(mla))) < 250 for m in meta):
            continue
        pls.append((float(y0), float(x0), float(th))); meta.append(dict(lat=round(mla, 4), lon=round(mlo, 4), bearing=round(b, 1)))
    return pls, meta


def run_settings(ZD, ZC, clear, lat, lon, pls):
    res = {}
    for name, (zd, zc, ml) in SETTINGS.items():
        segs = describe(hough(ZD, ZC, clear, zd, zc, ml), ZD, lat, lon)
        plants = []
        for i, pl in enumerate(pls):
            cov = np.zeros(40, bool); best = None
            for j, s in enumerate(segs):
                c = plant_cover(pl, s['px'])
                if c.any():
                    cov |= c
                    if c.mean() >= 0.25 and s['plant'] is None:
                        s['plant'] = i
            m = [s for s in segs if s['plant'] == i]
            mc = [s for s in m if s['compat_inZ']]
            plants.append(dict(detected=bool(cov.mean() >= 0.5), coverage=round(float(cov.mean()), 3),
                               n_matched=len(m), n_matched_compat_inZ=len(mc),
                               best_score=max([s['score'] for s in mc], default=None)))
        res[name] = dict(segments=segs, plants=plants)
    return res


def main():
    a = sys.argv; mode = a[1]
    if mode == 'base':
        day, hhmm = a[2], a[3]; fn = '%s/base/%s_%s.json' % (OUT, day, hhmm)
        if os.path.exists(fn):
            return
        z = np.load('%s/z/modis_%s_%s.npz' % (SP.OUT, day, hhmm))
        shape = tuple(z['shape']); clear = np.unpackbits(z['clear'])[:shape[0] * shape[1]].reshape(shape).astype(bool)
        from pyhdf.SD import SD
        g = SD(SP.granule_files('modis', day, hhmm)[1]); lat = g.select('Latitude')[:]; lon = g.select('Longitude')[:]; g.end()
        res = run_settings(z['ZD'], z['ZC'], clear, lat, lon, [])
        out = dict(day=day, hhmm=hhmm, zone_clear_km2=float(z['zone_clear_km2']),
                   settings={k: dict(segments=v['segments']) for k, v in res.items()})
    elif mode == 'inz':
        day, hhmm, dT, seed = a[2], a[3], float(a[4]), int(a[5]); n = int(a[6]) if len(a) > 6 else 6
        fn = '%s/inz/%s_%s_p%g_s%d.json' % (OUT, day, hhmm, dT, seed)
        if os.path.exists(fn):
            return
        bt11, bt12, lat, lon, vz = SP.load('modis', day, hhmm)
        pls, meta = place_inz(clear0_of(bt11, bt12, vz), lat, lon, n, seed)
        paint(bt11, bt12, pls, dT, 1.4)
        ZD, ZC, clear = SP.zmaps(bt11, bt12, vz, PKM); del bt11, bt12
        res = run_settings(ZD, ZC, clear, lat, lon, pls)
        for name in res:
            for p, m in zip(res[name]['plants'], meta):
                p.update(m)
        out = dict(day=day, hhmm=hhmm, dT=dT, seed=seed, f12=1.4, plants=[list(p) for p in pls], settings=res)
    elif mode in ('ratio', 'vza'):
        day, hhmm, dT = a[2], a[3], float(a[4])
        if mode == 'ratio':
            seed, f12 = int(a[5]), float(a[6])
        else:
            f12 = 1.4
        fn = '%s/ratio/%s_%s_p%g_f%g.json' % (OUT, day, hhmm, dT, f12)
        if os.path.exists(fn):
            return
        from pyhdf.SD import SD
        if mode == 'ratio':
            bt11, bt12, lat, lon, vz = SP.load('modis', day, hhmm)
            # same placement as split.plant (same rng, same clear mask), then paint with f12
            c0 = clear0_of(bt11, bt12, vz)
            b11 = bt11.copy(); b12 = bt12.copy()
            pls = SP.plant(b11, b12, c0, PKM, dT, 50, seed); del b11, b12
            paint(bt11, bt12, pls, dT, f12)
            ZD, ZC, clear = SP.zmaps(bt11, bt12, vz, PKM); del bt11, bt12
        else:
            z = np.load('%s/z/modis_%s_%s_p%g.npz' % (SP.OUT, day, hhmm, dT))
            shape = tuple(z['shape']); clear = np.unpackbits(z['clear'])[:shape[0] * shape[1]].reshape(shape).astype(bool)
            ZD, ZC, pls = z['ZD'], z['ZC'], [tuple(p) for p in z['plants']]
            g = SD(SP.granule_files('modis', day, hhmm)[1]); lat = g.select('Latitude')[:]
            lon = g.select('Longitude')[:]; vz = g.select('SensorZenith')[:].astype(np.float32) * 0.01; g.end()
        res = {}
        for name, (zd, zc, ml) in SETTINGS.items():
            segs = hough(ZD, ZC, clear, zd, zc, ml)
            rec = []
            for pl in pls:
                cov = np.zeros(40, bool)
                for (y1, x1), (y2, x2) in segs:
                    cov |= plant_cover(pl, (y1, x1, y2, x2))
                rec.append(bool(cov.mean() >= 0.5))
            res[name] = rec
        vzp = [float(vz[int(p[0]), int(p[1])]) for p in pls]
        out = dict(day=day, hhmm=hhmm, dT=dT, f12=f12, vza=vzp, recovered=res, plants=[list(p) for p in pls])
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    json.dump(out, open(fn + '.tmp', 'w')); os.replace(fn + '.tmp', fn)
    print(os.path.basename(fn), 'ok', flush=True)


if __name__ == '__main__':
    main()
