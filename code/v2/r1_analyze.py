"""R1 revision analysis (post hoc). Reads out_v2 (frozen outputs) and out_v2_r1 (r1_plant.py outputs).
Writes out_v2_r1/r1_numbers.json and prints a summary.
"""
import sys, os, json, glob, collections, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corridors as CO

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
O, R = ROOT + '/out_v2', ROOT + '/out_v2_r1'
TARGET = '2014-03-07'
P0 = 0.279 * 30 / 180
OUTN = {}


def inbox(s):
    la, lo = (s[0] + s[2]) / 2, (s[1] + s[3]) / 2
    return -15 <= la <= 15 and 85 <= lo <= 105


# ---------------- F2 / N2: air-route control ----------------
def c3(evalfile):
    e = json.load(open(evalfile)); per = {}
    for d, segs in e['_segs'].items():
        if d == TARGET:
            continue
        ss = [s for s in segs if inbox(s)]
        per[d] = [len(ss), sum(CO.in_corridor(s) for s in ss), [s[4] for s in ss]]
    return per


def bearing_null_table(d=0.25):
    """for each grid point of the C3 box: area weight and the list of corridor bearings that cover it"""
    pts = []
    for la in np.arange(-15 + d / 2, 15, d):
        w = np.cos(np.radians(la))
        for lo in np.arange(85 + d / 2, 105, d):
            bs = []
            for a, b in CO.PAIRS:
                xt, ia, brg = CO.gc_info((la, lo), CO.AP[a], CO.AP[b])
                if xt <= 50 and ia:
                    bs.append(brg)
            pts.append((w, bs))
    W = sum(w for w, _ in pts)
    grid = np.arange(0, 180, 1.0); pb = np.zeros(grid.size)
    for i, b in enumerate(grid):
        pb[i] = sum(w for w, bs in pts if any(min(abs(x - b), 180 - abs(x - b)) <= 15 for x in bs)) / W
    return grid, pb


def summarize_c3(per, pb, label):
    nights = sorted(per)
    n = np.array([per[d][0] for d in nights]); k = np.array([per[d][1] for d in nights])
    exp_b = np.array([sum(pb[int(round(b)) % 180] for b in per[d][2]) for d in nights])
    out = dict(per_night={d: dict(n=int(per[d][0]), k=int(per[d][1]),
                                  enrich=(per[d][1] / per[d][0] / P0) if per[d][0] else None) for d in nights})
    out['pooled_uniform'] = float(k.sum() / n.sum() / P0)
    out['pooled_bearing_conditional'] = float(k.sum() / exp_b.sum())
    sel = [i for i, d in enumerate(nights) if d not in ('2014-03-03', '2014-03-15')]
    out['without_0303_0315'] = float(k[sel].sum() / n[sel].sum() / P0)
    out['without_0303_0315_bearing_conditional'] = float(k[sel].sum() / exp_b[sel].sum())
    for d in ('2014-03-03', '2014-03-15'):
        s2 = [i for i, x in enumerate(nights) if x != d]
        out['without_' + d] = float(k[s2].sum() / n[s2].sum() / P0)
    rng = np.random.default_rng(0); bs = []; bsb = []
    for _ in range(10000):
        i = rng.integers(0, len(nights), len(nights))
        if n[i].sum():
            bs.append(k[i].sum() / n[i].sum() / P0); bsb.append(k[i].sum() / exp_b[i].sum())
    out['bootstrap95_uniform'] = [float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))]
    out['bootstrap95_bearing_conditional'] = [float(np.percentile(bsb, 2.5)), float(np.percentile(bsb, 97.5))]
    out['P_bootstrap_gt2'] = float(np.mean(np.array(bs) > 2))
    out['nights_enrich_gt2'] = int(sum(1 for d in nights if per[d][0] and per[d][1] / per[d][0] / P0 > 2))
    out['n_nights'] = len(nights)
    OUTN['C3_' + label] = out


# ---------------- F1: planted single line in Z ----------------
def night_tables(setting):
    """per night: clear Z area, baseline compatible-in-Z segments (by granule)."""
    T = collections.defaultdict(lambda: dict(area=0.0, gran={}))
    for fn in glob.glob(R + '/base/*.json'):
        b = json.load(open(fn)); t = T[b['day']]
        t['area'] += b['zone_clear_km2']
        t['gran'][b['hhmm']] = [s['score'] for s in b['settings'][setting]['segments'] if s['compat_inZ']]
    return T


def f1(setting):
    T = night_tables(setting)
    S = {d: (sum(len(v) for v in t['gran'].values()) / t['area'] * 1e5 if t['area'] > 1e4 else None) for d, t in T.items()}
    compS = np.array([v for d, v in S.items() if d != TARGET and v is not None])
    res = collections.defaultdict(lambda: collections.defaultdict(list))
    for fn in sorted(glob.glob(R + '/inz/*.json')):
        r = json.load(open(fn)); d, h, dT = r['day'], r['hhmm'], r['dT']
        grp = 'target' if d == TARGET else 'comparison'
        st = r['settings'][setting]; t = T[d]
        clutter = [s['score'] for s in st['segments'] if s['compat_inZ'] and s['plant'] is None]
        for hh, sc in t['gran'].items():
            if hh != h:
                clutter += sc
        clutter = np.array(clutter)
        for p in st['plants']:
            det = p['detected']; bsc = p['best_score']
            rank = (1 + int((clutter > bsc).sum())) if (det and bsc is not None) else None
            dS = p['n_matched_compat_inZ'] / t['area'] * 1e5
            newS = len(clutter) / t['area'] * 1e5 + dS
            res[(grp, dT)]['det'].append(det); res[(grp, dT)]['rank'].append(rank)
            res[(grp, dT)]['nseg'].append(p['n_matched_compat_inZ']); res[(grp, dT)]['dS'].append(dS)
            res[(grp, dT)]['newS_gt_max'].append(bool(newS > compS.max()))
            res[(grp, dT)]['nclutter'].append(len(clutter)); res[(grp, dT)]['night'].append(d)
    out = {}
    for (grp, dT), v in sorted(res.items()):
        rk = v['rank']; n = len(rk)
        out['%s_%gK' % (grp, dT)] = dict(
            n_plants=n, n_nights=len(set(v['night'])), P_detected=float(np.mean(v['det'])),
            **{'P_top%d' % k: float(np.mean([r is not None and r <= k for r in rk])) for k in (1, 3, 5)},
            median_rank_if_detected=float(np.median([r for r in rk if r is not None])) if any(r is not None for r in rk) else None,
            mean_segments_per_plant=float(np.mean(v['nseg'])), mean_dS=float(np.mean(v['dS'])),
            P_newS_above_comparison_max=float(np.mean(v['newS_gt_max'])),
            median_clutter_segments=float(np.median(v['nclutter'])))
    tS = S.get(TARGET)
    out['S_from_base'] = dict(target=tS, comp_max=float(compS.max()), comp_median=float(np.median(compS)), n_comp=int(compS.size),
                              rank=int(1 + (compS > tS).sum()), p_emp=float((1 + (compS >= tS).sum()) / (1 + compS.size)))
    OUTN['F1_' + setting] = out


# ---------------- N3 / N6: recall by BT12 factor, VZA, night ----------------
def recall():
    rows = []
    for fn in glob.glob(R + '/ratio/*.json'):
        r = json.load(open(fn))
        for st, rec in r['recovered'].items():
            for v, ok in zip(r['vza'], rec):
                rows.append((r['f12'], st, r['dT'], r['day'], v, ok))
    out = {}
    for f12 in (1.4, 1.6):
        for st in ('5/0/60', '4/2/40'):
            sub = [x for x in rows if x[0] == f12 and x[1] == st]
            d = {}
            for dT in (1.0, 2.0, 3.0, 5.0):
                s = [x for x in sub if x[2] == dT]
                if not s:
                    continue
                d['%gK' % dT] = dict(all=[int(sum(x[5] for x in s)), len(s)],
                                     **{'vza%d-%d' % (a, b): [int(sum(x[5] for x in s if a <= x[4] < b)), sum(1 for x in s if a <= x[4] < b)]
                                        for a, b in ((0, 20), (20, 40), (40, 61))},
                                     per_night={n: [int(sum(x[5] for x in s if x[3] == n)), sum(1 for x in s if x[3] == n)]
                                                for n in sorted(set(x[3] for x in s))})
            out['f%g_%s' % (f12, st)] = d
    OUTN['recall'] = out


# ---------------- post hoc: the Ulich (2015) turn-arc location ----------------
def ulich_box():
    out = {}
    for fn in glob.glob(R + '/base/%s_*.json' % TARGET):
        b = json.load(open(fn))
        for st, v in b['settings'].items():
            out.setdefault('modis_' + st, []).extend(
                [dict(s, hhmm=b['hhmm']) for s in v['segments'] if abs((s['ll'][0] + s['ll'][2]) / 2 - 7) <= 1.5 and abs((s['ll'][1] + s['ll'][3]) / 2 - 95) <= 1.5])
    e = json.load(open(O + '/eval_viirs_zd4_zc2_ml40_target.json'))
    out['viirs_4/2/40'] = [s for s in e['_segs'][TARGET] if abs((s[0] + s[2]) / 2 - 7) <= 1.5 and abs((s[1] + s[3]) / 2 - 95) <= 1.5]
    OUTN['ulich_7N95E_pm1.5deg'] = out


if __name__ == '__main__':
    grid, pb = bearing_null_table()
    OUTN['bearing_null_mean_p'] = float(pb.mean())
    summarize_c3(c3(O + '/eval_modis_zd5_zc0_ml60_target.json'), pb, '5/0/60')
    summarize_c3(c3(O + '/eval_modis_zd4_zc2_ml40.json'), pb, '4/2/40')
    for st in ('5/0/60', '4/2/40'):
        f1(st)
    recall(); ulich_box()
    json.dump(OUTN, open(R + '/r1_numbers.json', 'w'), indent=1)
    for k, v in OUTN.items():
        if k.startswith('C3'):
            print(k, {x: y for x, y in v.items() if x != 'per_night'})
        elif k.startswith('F1'):
            for a, b in v.items():
                print(k, a, b)
        elif k == 'recall':
            for a, b in v.items():
                print(a, {x: y['all'] for x, y in b.items()}, {x: {z: w for z, w in y.items() if z.startswith('vza')} for x, y in b.items() if x in ('2K', '3K')})
        elif k.startswith('ulich'):
            print(k, {a: len(b) for a, b in v.items()})
