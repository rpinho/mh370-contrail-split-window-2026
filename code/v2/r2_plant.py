"""R2 revision (post hoc). C1 batches re-run with a chosen BT12 factor and seed, evaluated at a list of grid cells.

  r2_plant.py <day> <hhmm> <dT> <seed> <f12> <cellset>
     cellset 'c3pass': the 22 settings that pass C3 in out_v2/grid_modis.jsonl, plus 5/0/60 and 4/2/40
     cellset 'two'   : only 5/0/60 and 4/2/40
  Placement is split.plant's (same rng, same clear mask) and painting is r1_plant.paint, so with the
  original seed and f12 = 1.4 the plants are identical to the stored C1 batch.
  Output: out_v2_r2/cells/<day>_<hhmm>_p<dT>_s<seed>_f<f12>.json  {cell: [recovered bool per plant]}
"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split as SP
import r1_plant as R1

OUT = os.path.join(SP.ROOT, 'out_v2_r2')


def cells(which):
    cs = [(5.0, 0.0, 60.0), (4.0, 2.0, 40.0)]
    if which == 'c3pass':
        for l in open(os.path.join(SP.OUT, 'grid_modis.jsonl')):
            r = json.loads(l)
            if r['gateC3'] and (r['zd'], r['zc'], r['minlen']) not in cs:
                cs.append((r['zd'], r['zc'], r['minlen']))
    return cs


def main():
    day, hhmm, dT, seed, f12, which = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
    fn = os.path.join(OUT, 'cells', '%s_%s_p%g_s%d_f%g.json' % (day, hhmm, dT, seed, f12))
    if os.path.exists(fn):
        return
    bt11, bt12, lat, lon, vz = SP.load('modis', day, hhmm)
    c0 = R1.clear0_of(bt11, bt12, vz)
    b11, b12 = bt11.copy(), bt12.copy()
    pls = SP.plant(b11, b12, c0, 1.0, dT, 50, seed); del b11, b12
    R1.paint(bt11, bt12, pls, dT, f12)
    ZD, ZC, clear = SP.zmaps(bt11, bt12, vz, 1.0); del bt11, bt12
    res = {}
    for zd, zc, ml in cells(which):
        segs = R1.hough(ZD, ZC, clear, zd, zc, ml)
        rec = []
        for pl in pls:
            cov = np.zeros(40, bool)
            for (y1, x1), (y2, x2) in segs:
                cov |= R1.plant_cover(pl, (y1, x1, y2, x2))
            rec.append(bool(cov.mean() >= 0.5))
        res['%g/%g/%g' % (zd, zc, ml)] = rec
    os.makedirs(os.path.dirname(fn), exist_ok=True)
    json.dump(dict(day=day, hhmm=hhmm, dT=dT, seed=seed, f12=f12, plants=[list(p) for p in pls], recovered=res), open(fn + '.tmp', 'w'))
    os.replace(fn + '.tmp', fn); print(os.path.basename(fn), 'ok', flush=True)


if __name__ == '__main__':
    main()
