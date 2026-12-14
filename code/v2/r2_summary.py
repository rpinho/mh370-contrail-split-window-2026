"""R2 revision (post hoc), JSON only: summarises out_v2_r2/cells/*.json against out_v2/grid_modis.jsonl.
  (item 4)  C1 recall at 3 K under BTD +0.6 dT for the 22 cells that pass C3, which of them pass both gates,
            and which one the FREEZE_v2 rule (lowest comparison-night median S) would pick;
  (item 12) recall at 2 K and 3 K with new seeds (original seed + 500000), BTD +0.4 dT, at 5/0/60 and 4/2/40;
  (item 3)  the realised peak BT11 drop of a plant relative to the nominal dT.
Writes out_v2_r2/r2_summary.json.
"""
import os, json, glob, numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
O, R2 = os.path.join(ROOT, 'out_v2'), os.path.join(ROOT, 'out_v2_r2')
grid = {'%g/%g/%g' % (r['zd'], r['zc'], r['minlen']): r for r in map(json.loads, open(os.path.join(O, 'grid_modis.jsonl')))}
runs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(R2, 'cells', '*.json')))]
out = {}
f16 = [r for r in runs if r['f12'] == 1.6 and r['dT'] == 3.0]
cells = {}
for c in f16[0]['recovered'] if f16 else []:
    k = sum(sum(r['recovered'][c]) for r in f16); n = sum(len(r['recovered'][c]) for r in f16)
    g = grid[c]
    cells[c] = dict(recall3K_f1_6=[k, n, k / n], recall3K_f1_4=g['recall']['3.0'], gateC3=g['gateC3'],
                    enrich=g['C3']['enrich'], medianS=g['medianS'], pass_both_f1_6=bool(g['gateC3'] and k / n >= 0.7))
out['item4_f1.6_3K'] = cells
both = [c for c, v in cells.items() if v['pass_both_f1_6']]
out['item4_pass_both_f1.6'] = both
out['item4_rule_choice_f1.6'] = min(both, key=lambda c: cells[c]['medianS']) if both else None
new = [r for r in runs if r['f12'] == 1.4 and r['seed'] > 500000]
d = {}
for dT in (2.0, 3.0):
    for c in ('5/0/60', '4/2/40'):
        rr = [r for r in new if r['dT'] == dT]
        k = sum(sum(r['recovered'][c]) for r in rr); n = sum(len(r['recovered'][c]) for r in rr)
        d['%gK_%s' % (dT, c)] = [k, n, k / n if n else None]
out['item12_new_seeds_f1.4'] = d
# realised peak: profile peak dT*2/fw on the centreline, sampled at pixel centres (offset u uniform in +-0.5 px)
fw = np.hypot(2.0, 1.0); u = np.linspace(-0.5, 0.5, 10001)
samp = (2 / fw) * np.exp(-4 * np.log(2) * u ** 2 / fw ** 2)
out['item3_peak_over_dT'] = dict(centreline=float(2 / fw), pixel_sampled_mean=float(samp.mean()), pixel_sampled_min=float(samp.min()))
json.dump(out, open(os.path.join(R2, 'r2_summary.json'), 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'item4_f1.6_3K'}, indent=1))
for c, v in sorted(cells.items(), key=lambda x: -x[1]['recall3K_f1_6'][2]):
    print(c, 'recall3K f1.6 %.2f (f1.4 %.2f) C3 %.2f medS %.2f both %s' % (v['recall3K_f1_6'][2], v['recall3K_f1_4'][2], v['enrich'], v['medianS'], v['pass_both_f1_6']))
