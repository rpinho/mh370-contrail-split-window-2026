"""FREEZE_v2 split-window contrail detector (MODIS MYD021KM/MYD03, VIIRS VNP02MOD/VNP03MOD), swath space.

Stage 1 (expensive, thresholds not involved):
  split.py zmap <sensor> <YYYY-MM-DD> <HHMM> [<dT> <seed>]
    -> out_v2/z/<sensor>_<day>_<HHMM>[_p<dT>].npz with Z_D, Z_C (float16), clear mask, geo summaries, plants
Stage 2 (cheap): see stage2.py (thresholds, Hough, statistics).
The target night (2014-03-07) is refused unless out_v2/TARGET_OPEN exists (created only after FREEZE_v2.1
or the decision to keep v2 is written).
"""
import sys, os, glob, json, numpy as np
from scipy import ndimage, signal

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
DL = ROOT + '/dl/laads'
OUT = ROOT + '/out_v2'
TARGET = '2014-03-07'
ZONE = (0.0, 12.0, 88.0, 99.0)
PKM = {'modis': 1.0, 'viirs': 0.75}
C1 = 1.191042e8      # W um^4 m^-2 sr^-1
C2 = 1.4387752e4     # um K
LAM = {31: 11.03, 32: 12.02}   # um (band centres; see deviation V2-D1)


def planck_bt(L, lam):
    with np.errstate(invalid='ignore', divide='ignore'):
        return (C2 / lam) / np.log1p(C1 / (lam ** 5 * L))


def granule_files(sensor, day, hhmm):
    doy = __import__('datetime').date.fromisoformat(day).timetuple().tm_yday
    tag = 'A%d%03d.%s' % (int(day[:4]), doy, hhmm)
    if sensor == 'modis':
        a = glob.glob('%s/%s/MYD021KM.%s.*.hdf' % (DL, day, tag)); g = glob.glob('%s/%s/MYD03.%s.*.hdf' % (DL, day, tag))
    else:
        a = glob.glob('%s/%s/VNP02MOD.%s.*.nc' % (DL, day, tag)); g = glob.glob('%s/%s/VNP03MOD.%s.*.nc' % (DL, day, tag))
    return a[0], g[0]


def load(sensor, day, hhmm):
    f, gf = granule_files(sensor, day, hhmm)
    if sensor == 'modis':
        from pyhdf.SD import SD
        s = SD(f); e = s.select('EV_1KM_Emissive'); at = e.attributes()
        bands = at['band_names'].split(','); out = []
        for b in (31, 32):
            i = bands.index(str(b)); dn = e[i, :, :].astype(np.float32)
            bad = dn > 32767
            L = (dn - at['radiance_offsets'][i]) * at['radiance_scales'][i]
            bt = planck_bt(L, LAM[b]).astype(np.float32); bt[bad | (L <= 0)] = np.nan
            out.append(bt)
        s.end()
        g = SD(gf)
        lat = g.select('Latitude')[:].astype(np.float32); lon = g.select('Longitude')[:].astype(np.float32)
        vz = g.select('SensorZenith')[:].astype(np.float32) * 0.01
        g.end()
        bad = (lat < -90) | (lon < -180)
        lat[bad] = np.nan; lon[bad] = np.nan
    else:
        import netCDF4
        d = netCDF4.Dataset(f); d.set_auto_maskandscale(False); o = d['observation_data']; out = []
        for b in ('M15', 'M16'):
            dn = o[b][:]; lut = o[b + '_brightness_temperature_lut'][:].astype(np.float32)
            bt = lut[np.minimum(dn, 65535)]; bt[(dn > 65527) | (bt <= 0) | (bt > 400)] = np.nan
            out.append(bt.astype(np.float32))
        d.close()
        g = netCDF4.Dataset(gf); gd = g['geolocation_data']
        lat = gd['latitude'][:].astype(np.float32); lon = gd['longitude'][:].astype(np.float32)
        vz = gd['sensor_zenith'][:].astype(np.float32)
        lat[lat < -900] = np.nan; lon[lon < -900] = np.nan; vz[vz < -900] = np.nan
        g.close()
    return out[0], out[1], lat, lon, vz


def kernels(L_px, side):
    n = int(L_px) | 1; h = n // 2 + side + 1
    yy, xx = np.mgrid[-h:h + 1, -h:h + 1].astype(np.float32)
    ks = []
    for th in np.radians(np.arange(0, 180, 15)):
        al = xx * np.cos(th) + yy * np.sin(th); ac = -xx * np.sin(th) + yy * np.cos(th)
        inl = np.abs(al) <= L_px / 2
        c = inl & (np.abs(ac) <= 0.5); sd = inl & ((np.abs(ac - side) <= 0.5) | (np.abs(ac + side) <= 0.5))
        k = np.zeros_like(xx); k[c] = 1.0 / c.sum(); k[sd] = -1.0 / sd.sum(); ks.append(k)
    return ks


def zmaps(bt11, bt12, vz, pkm):
    nod = ~np.isfinite(bt11) | ~np.isfinite(bt12) | ~np.isfinite(vz) | (vz > 60)
    cold = np.zeros_like(nod); cold[~nod] = bt11[~nod] < 250.0
    dil = max(1, int(round(3.0 / pkm)))
    mask = nod | ndimage.binary_dilation(cold, iterations=dil)
    clear = ~mask
    L_px = 41.0 / pkm; side = max(2, int(round(4.0 / pkm))); bgsz = int(round(15.0 / pkm)) | 1
    ks = kernels(L_px, side)
    H = bt11.shape[0]; blk = 500; halo = int(L_px + bgsz + 2 * side + 4)
    R = {'D': np.zeros(bt11.shape, np.float32), 'C': np.zeros(bt11.shape, np.float32)}
    for a in range(0, H, blk):
        lo, hi = max(0, a - halo), min(H, a + blk + halo)
        m = mask[lo:hi]
        if m.all():
            continue
        idx = ndimage.distance_transform_edt(m, return_distances=False, return_indices=True).astype(np.int32)
        for key, fld in (('D', bt11[lo:hi] - bt12[lo:hi]), ('C', -bt11[lo:hi])):
            f = fld[idx[0], idx[1]]
            A = (f - ndimage.median_filter(f, size=bgsz)).astype(np.float32); A[m] = 0
            Rb = None
            for k in ks:
                r = signal.oaconvolve(A, k, mode='same').astype(np.float32)
                Rb = r if Rb is None else np.maximum(Rb, r)
            n = min(blk, H - a)
            R[key][a:a + n] = Rb[a - lo:a - lo + n]
        del idx
    Z = {}
    for key in R:
        rc = R[key][clear]; med = np.median(rc); mad = 1.4826 * np.median(np.abs(rc - med))
        R[key] -= med; R[key] /= mad
        Z[key] = R[key].astype(np.float16); R[key] = None
    return Z['D'], Z['C'], clear


def pixel_area(lat, lon):
    R = 6371.0; out = np.zeros(lat.shape, np.float32); H = lat.shape[0]; blk = 400
    for a in range(0, H, blk):
        lo_, hi_ = max(0, a - 1), min(H, a + blk + 1)
        la = np.radians(np.nan_to_num(lat[lo_:hi_])).astype(np.float32); lo = np.radians(np.nan_to_num(lon[lo_:hi_])).astype(np.float32)
        dla0, dlo0 = np.gradient(la, axis=0), np.gradient(lo, axis=0); dla1, dlo1 = np.gradient(la, axis=1), np.gradient(lo, axis=1)
        c = np.cos(la)
        A = np.abs((dla0 * R) * (dlo1 * R * c) - (dla1 * R) * (dlo0 * R * c))
        n = min(blk, H - a); out[a:a + n] = A[a - lo_:a - lo_ + n]
    return out


def plant(bt11, bt12, clear, pkm, dT, n, seed):
    rng = np.random.default_rng(seed); H, W = bt11.shape; pls = []; tries = 0
    Lp = 120.0 / pkm; fw = np.hypot(2.0, pkm)
    while len(pls) < n and tries < 200 * n:
        tries += 1
        y0, x0, th = rng.uniform(0, H), rng.uniform(0, W), rng.uniform(0, np.pi)
        ys = y0 + np.linspace(-Lp / 2, Lp / 2, 50) * np.cos(th); xs = x0 + np.linspace(-Lp / 2, Lp / 2, 50) * np.sin(th)
        if ys.min() < 0 or xs.min() < 0 or ys.max() >= H or xs.max() >= W:
            continue
        if clear[ys.astype(int), xs.astype(int)].mean() < 0.8:
            continue
        pls.append((float(y0), float(x0), float(th)))
    for y0, x0, th in pls:
        hw = int(Lp / 2 + 3 * fw / pkm) + 2
        r0, r1 = max(0, int(y0) - hw), min(H, int(y0) + hw); c0, c1 = max(0, int(x0) - hw), min(W, int(x0) + hw)
        yy, xx = np.mgrid[r0:r1, c0:c1]; dy, dx = yy - y0, xx - x0
        al = dy * np.cos(th) + dx * np.sin(th); ac = -dy * np.sin(th) + dx * np.cos(th)
        prof = dT * (2.0 / fw) * np.exp(-4 * np.log(2) * (ac * pkm) ** 2 / fw ** 2); prof[np.abs(al) > Lp / 2] = 0
        bt11[r0:r1, c0:c1] -= prof.astype(np.float32); bt12[r0:r1, c0:c1] -= 1.4 * prof.astype(np.float32)  # V2-D2: BTD rises by 0.4 dT
    return pls


def zmap(sensor, day, hhmm, dT=None, seed=None):
    if day == TARGET and not os.path.exists(OUT + '/TARGET_OPEN'):
        print('refused: target night is closed until FREEZE_v2.1 (or the keep-v2 decision) is written'); return 4
    os.makedirs(OUT + '/z', exist_ok=True)
    tag = '%s_%s_%s' % (sensor, day, hhmm) + ('' if dT is None else '_p%g' % dT)
    fn = '%s/z/%s.npz' % (OUT, tag)
    if os.path.exists(fn):
        return 0
    bt11, bt12, lat, lon, vz = load(sensor, day, hhmm)
    pkm = PKM[sensor]; pls = []
    if dT is not None:
        nod = ~np.isfinite(bt11) | ~np.isfinite(bt12) | ~np.isfinite(vz) | (vz > 60)
        cold = np.zeros_like(nod); cold[~nod] = bt11[~nod] < 250.0
        clear0 = ~(nod | ndimage.binary_dilation(cold, iterations=max(1, int(round(3.0 / pkm)))))
        pls = plant(bt11, bt12, clear0, pkm, dT, 50, seed)
    ZD, ZC, clear = zmaps(bt11, bt12, vz, pkm)
    del bt11, bt12
    area = pixel_area(lat, lon)
    inz = (lat >= ZONE[0]) & (lat <= ZONE[1]) & (lon >= ZONE[2]) & (lon <= ZONE[3])
    zone_clear_km2 = float(area[clear & inz].sum()); zone_km2 = float(area[inz & np.isfinite(vz) & (vz <= 60)].sum())
    np.savez_compressed(fn + '.tmp.npz', ZD=ZD, ZC=ZC, clear=np.packbits(clear), shape=np.array(clear.shape),
                        plants=np.array(pls, dtype=np.float64).reshape(-1, 3), zone_clear_km2=zone_clear_km2,
                        zone_km2=zone_km2, clear_km2=float(area[clear].sum()))
    os.replace(fn + '.tmp.npz', fn)
    print(tag, 'zone clear %.0f of %.0f km2' % (zone_clear_km2, zone_km2), 'plants', len(pls), flush=True)
    return 0


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'zmap':
        dT = float(a[5]) if len(a) > 5 else None; seed = int(a[6]) if len(a) > 6 else None
        sys.exit(zmap(a[2], a[3], a[4], dT, seed))
