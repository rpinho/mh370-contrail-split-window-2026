"""R1, post hoc: the single-line view. For each night, the top score (length x mean Z_D) among its
route-compatible segments in Z (unplanted, base runs), compared with the best-segment scores of the planted
single lines (inz runs). Prints, per setting: target top-3 scores, the plant-score quantiles, the fraction of
plants (2 K, 3 K; target and comparison) that out-score the target's real top segment, and how many comparison
nights have a real top segment above the median 3 K / 2 K plant score."""
import os, json, glob, collections, numpy as np
R = os.path.join(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')), "out_v2_r1")
out = {}
for st in ('5/0/60', '4/2/40'):
    top = collections.defaultdict(list)
    for fn in glob.glob(R + '/base/*.json'):
        b = json.load(open(fn))
        top[b['day']] += [s['score'] for s in b['settings'][st]['segments'] if s['compat_inZ']]
    tops = {d: sorted(v, reverse=True) for d, v in top.items()}
    ps = collections.defaultdict(list)
    for fn in glob.glob(R + '/inz/*.json'):
        r = json.load(open(fn)); g = 'target' if r['day'] == '2014-03-07' else 'comparison'
        for p in r['settings'][st]['plants']:
            ps[(g, r['dT'])].append(p['best_score'] if (p['detected'] and p['best_score'] is not None) else 0.0)
    t1 = tops['2014-03-07'][0]
    o = dict(target_top3=[round(x, 1) for x in tops['2014-03-07'][:3]])
    for (g, dT), v in sorted(ps.items()):
        v = np.array(v); det = v[v > 0]
        o['%s_%gK' % (g, dT)] = dict(median_detected_score=round(float(np.median(det)), 1), q10=round(float(np.percentile(det, 10)), 1),
                                     P_plant_beats_target_top=round(float((v > t1).mean()), 3))
    comp_tops = {d: (v[0] if v else 0.0) for d, v in tops.items() if d != '2014-03-07'}
    for dT in (2.0, 3.0):
        m = float(np.median([x for x in ps[('comparison', dT)] if x > 0]))
        o['comparison_nights_with_top_above_median_%gK_plant' % dT] = '%d of %d' % (sum(x > m for x in comp_tops.values()), len(comp_tops))
    o['target_top_vs_comparison_tops_rank'] = '%d of %d' % (1 + sum(x > t1 for x in comp_tops.values()), 1 + len(comp_tops))
    out[st] = o
json.dump(out, open(R + '/topscore.json', 'w'), indent=1); print(json.dumps(out, indent=1))
