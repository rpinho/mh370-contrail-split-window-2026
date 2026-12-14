"""R1, post hoc: what the frozen Z maps show in the box 5.5-8.5N, 93.5-96.5E (Ulich 2015's claimed
final-turn contrail arc near 7N 95E, VIIRS I4 18:55 UTC). Clear fraction and Z_D / Z_C tails there."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import split as SP
out = {}
for sensor, h in (('modis', '1905'), ('modis', '1910'), ('viirs', '1854')):
    z = np.load('%s/z/%s_2014-03-07_%s.npz' % (SP.OUT, sensor, h)); shape = tuple(z['shape'])
    clear = np.unpackbits(z['clear'])[:shape[0] * shape[1]].reshape(shape).astype(bool)
    gf = SP.granule_files(sensor, '2014-03-07', h)[1]
    if sensor == 'modis':
        from pyhdf.SD import SD
        g = SD(gf); lat = g.select('Latitude')[:]; lon = g.select('Longitude')[:]; g.end()
    else:
        import netCDF4
        g = netCDF4.Dataset(gf); lat = g['geolocation_data']['latitude'][:]; lon = g['geolocation_data']['longitude'][:]; g.close()
        lat = np.asarray(lat); lon = np.asarray(lon)
    box = (lat >= 5.5) & (lat <= 8.5) & (lon >= 93.5) & (lon <= 96.5)
    n = int(box.sum())
    if n == 0:
        out['%s_%s' % (sensor, h)] = dict(pixels=0); continue
    zd = z['ZD'][box & clear].astype(np.float32); zc = z['ZC'][box & clear].astype(np.float32)
    out['%s_%s' % (sensor, h)] = dict(pixels=n, clear_frac=round(float(clear[box].mean()), 3),
        frac_ZD_ge5=round(float((zd >= 5).mean()), 4) if zd.size else None,
        frac_ZD_ge4_ZC_ge2=round(float(((zd >= 4) & (zc >= 2)).mean()), 4) if zd.size else None,
        ZD_p999=round(float(np.percentile(zd, 99.9)), 2) if zd.size else None)
json.dump(out, open(SP.ROOT + '/out_v2_r1/ulich_box.json', 'w'), indent=1); print(out)
