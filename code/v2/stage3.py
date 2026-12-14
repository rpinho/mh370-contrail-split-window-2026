import os
"""FREEZE_v2 stage 3: target night vs the 20 comparison nights at the frozen per-sensor setting.
  stage3.py <sensor> <zd> <zc> <minlen>
Reads out_v2/eval_<sensor>_..._target.json (written by stage2.py eval ... --target) and prints
S per night, the target rank and the empirical p-value (1 + #comparison S >= target S) / (1 + n).
"""
import sys, json, numpy as np
OUT = os.path.join(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')), "out_v2")
TARGET = '2014-03-07'
sensor, zd, zc, ml = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
tag = '%s_zd%g_zc%g_ml%g_target' % (sensor, zd, zc, ml)
r = json.load(open('%s/eval_%s.json' % (OUT, tag)))
N = r['nights']; t = N[TARGET]
comp = {d: v for d, v in N.items() if d != TARGET}
Sc = {d: v['S'] for d, v in comp.items() if v['S'] is not None}
St = t['S']
out = dict(sensor=sensor, setting=[zd, zc, ml], target=dict(S=St, zone=t['zone'], comp=t['comp'], n=t['n'],
           zone_clear_km2=t['zone_clear_km2'], zone_km2=t['zone_km2']),
           comparison={d: dict(S=v['S'], comp=v['comp'], zone_clear_km2=v['zone_clear_km2']) for d, v in sorted(comp.items())})
if St is not None and Sc:
    vals = np.array(list(Sc.values()))
    out['n_comp_with_S'] = len(vals)
    out['rank_desc'] = int(1 + (vals > St).sum())          # 1 = highest of n+1
    out['p_emp'] = float((1 + (vals >= St).sum()) / (1 + len(vals)))
    out['comp_max'] = float(vals.max()); out['comp_median'] = float(np.median(vals))
    out['above_max'] = bool(St > vals.max())
# compatible segments of the target in Z (for the record and for the growth test)
segs = r['_segs'].get(TARGET, [])
def compat(b): return (100 <= b <= 140) or b >= 160 or b <= 40
out['target_compatible_in_Z'] = [s for s in segs if 0 <= (s[0] + s[2]) / 2 <= 12 and 88 <= (s[1] + s[3]) / 2 <= 99 and compat(s[4])]
json.dump(out, open('%s/stage3_%s.json' % (OUT, sensor), 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k not in ('comparison', 'target_compatible_in_Z')}))
print('compatible target segments in Z:', len(out['target_compatible_in_Z']))
for s in out['target_compatible_in_Z']:
    print('  %.3f %.3f -> %.3f %.3f  bearing %.0f  len %.0f km' % tuple(s))
