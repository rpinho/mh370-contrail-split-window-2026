"""Corridor geometry copied from code/summarize.py (v1), unchanged."""
import numpy as np
R = 6371.0
AP = {'KUL': (2.75, 101.71), 'SIN': (1.36, 103.99), 'DXB': (25.25, 55.36), 'DOH': (25.27, 51.61),
      'JED': (21.68, 39.16), 'LHR': (51.47, -0.45), 'FRA': (50.03, 8.57), 'CMB': (7.18, 79.88),
      'CGK': (-6.13, 106.66), 'PER': (-31.94, 115.97)}
PAIRS = [(a, b) for a in ('KUL', 'SIN') for b in ('DXB', 'DOH', 'JED', 'LHR', 'FRA', 'CMB')] + \
        [('CGK', 'JED'), ('CGK', 'DXB'), ('PER', 'DXB'), ('PER', 'CMB')]
def xyz(la, lo):
    la, lo = np.radians(la), np.radians(lo)
    return np.array([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])
def gc_info(p, a, b):
    """cross-track distance km of point p from great circle a-b, whether within the a-b arc, local bearing mod 180"""
    A, B, P = xyz(*a), xyz(*b), xyz(*p)
    n = np.cross(A, B); n /= np.linalg.norm(n)
    xt = abs(np.arcsin(np.clip(np.dot(P, n), -1, 1))) * R
    Q = P - np.dot(P, n) * n; Q /= np.linalg.norm(Q)
    ab = np.arccos(np.clip(np.dot(A, B), -1, 1)); inarc = np.arccos(np.clip(np.dot(A, Q), -1, 1)) <= ab and np.arccos(np.clip(np.dot(B, Q), -1, 1)) <= ab
    # local direction of the GC at Q: n x Q
    t = np.cross(n, Q); la = np.arcsin(Q[2]); lo = np.arctan2(Q[1], Q[0])
    east = np.array([-np.sin(lo), np.cos(lo), 0]); north = np.array([-np.sin(la) * np.cos(lo), -np.sin(la) * np.sin(lo), np.cos(la)])
    brg = np.degrees(np.arctan2(np.dot(t, east), np.dot(t, north))) % 180
    return xt, inarc, brg
def in_corridor(s):
    mid = ((s[0] + s[2]) / 2, (s[1] + s[3]) / 2)
    for a, b in PAIRS:
        xt, ia, brg = gc_info(mid, AP[a], AP[b])
        if xt <= 50 and ia and min(abs(brg - s[4]), 180 - abs(brg - s[4])) <= 15:
            return True
    return False
def corridor_area_frac(d=0.1):
    lats = np.arange(D.LAT1 + d / 2, D.LAT0, d); lons = np.arange(D.LON0 + d / 2, D.LON1, d)
    tot = inc = 0.0
    for la in lats:
        w = np.cos(np.radians(la))
        for lo in lons:
            tot += w
            if any(gc_info((la, lo), AP[a], AP[b])[0] <= 50 and gc_info((la, lo), AP[a], AP[b])[1] for a, b in PAIRS):
                inc += w
    return inc / tot
