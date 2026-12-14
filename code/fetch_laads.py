"""Resumable LAADS DAAC fetch for the split-window contrail check (FREEZE_v2.md).

Usage (run by someone with their own Earthdata token):
  python -I fetch_laads.py manifest            # anonymous: build manifest.json from CMR + LAADS listings (no token)
  python -I fetch_laads.py fetch targets       # download target-night files (<= 0.45 GB per run)
  python -I fetch_laads.py fetch controls      # next <= 0.45 GB of control-night files; run again to continue

Token handling: read inside Python from ~/.config/earthdata/token, sent only as an
"Authorization: Bearer" header to ladsweb.modaps.eosdis.nasa.gov. It is never printed, logged,
put in a URL, an environment variable or a command line. Redirects are not followed: any 3xx
(for example to urs.earthdata.nasa.gov/oauth, a licence/EULA page or an app-authorisation form) or an
HTML body stops the run, and only the status code and the redirect host/path are printed.
Exceptions are caught and only their class name is printed (no traceback, no message text).
"""
import sys, os, json, datetime as dt
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DEST = ROOT + '/dl/laads'
MANIFEST = DEST + '/manifest.json'
TOKEN_PATH = os.path.expanduser('~/.config/earthdata/token')
HOST = 'ladsweb.modaps.eosdis.nasa.gov'
BASE = 'https://' + HOST + '/archive/allData'
COLL = {'MYD021KM': '61', 'MYD03': '61', 'VNP02MOD': '5200', 'VNP03MOD': '5200'}
BOX = '85,-15,105,15'
TARGET = dt.date(2014, 3, 7)
CONTROLS = [dt.date(2014, 2, 25) + dt.timedelta(k) for k in range(10)] + \
           [dt.date(2014, 3, 10) + dt.timedelta(k) for k in range(10)]
BUDGET = 0.45e9      # bytes per run ("step")
WORKERS = 3
CHUNK = 1 << 20


class Stop(Exception):
    pass


def build_manifest():
    import requests  # anonymous metadata only
    out = []
    for day in [TARGET] + CONTROLS:
        for sn, coll in COLL.items():
            q = ('https://cmr.earthdata.nasa.gov/search/granules.json?short_name=%s&temporal=%sT17:00:00Z,%sT21:30:00Z'
                 '&bounding_box=%s&day_night_flag=night&page_size=50') % (sn, day, day, BOX)
            names = set()
            for e in requests.get(q, timeout=60).json()['feed']['entry']:
                # main pass only: footprint centre longitude in 86-104 E (drops the adjacent orbits)
                try:
                    v = [float(x) for x in e['polygons'][0][0].split()]
                    clon = sum(v[1::2][:-1]) / (len(v) // 2 - 1)
                except (KeyError, IndexError, ValueError):
                    continue
                if not 86.0 <= clon <= 104.0:
                    continue
                for l in e['links']:
                    h = l['href']
                    if h.startswith('https') and h.split('/')[-1].startswith(sn + '.') and \
                            h.endswith('.hdf' if coll == '61' else '.nc'):
                        names.add(h.split('/')[-1])
            doy = day.timetuple().tm_yday
            listing = requests.get('%s/%s/%s/%d/%03d.json' % (BASE, coll, sn, day.year, doy), timeout=60).json()
            sizes = {c['name']: int(c['size']) for c in listing['content']}
            for n in sorted(names):
                if n not in sizes:
                    print('not in LAADS listing:', n); continue
                # keep only the night pass that crosses the box in the turn window (17:00-21:30 UTC)
                out.append(dict(group='targets' if day == TARGET else 'controls', day=day.isoformat(),
                                product=sn, name=n, size=sizes[n],
                                url='%s/%s/%s/%d/%03d/%s' % (BASE, coll, sn, day.year, doy, n)))
    os.makedirs(DEST, exist_ok=True)
    json.dump(out, open(MANIFEST, 'w'), indent=1)
    for g in ('targets', 'controls'):
        sel = [m for m in out if m['group'] == g]
        print(g, len(sel), 'files', '%.2f GB' % (sum(m['size'] for m in sel) / 1e9))


def _token():
    st = os.stat(TOKEN_PATH)
    if st.st_mode & 0o077:
        raise Stop('token file permissions are not 600')
    with open(TOKEN_PATH) as f:
        return f.read().strip()


def _fetch_one(m, session, headers):
    path = os.path.join(DEST, m['day'], m['name']); part = path + '.part'
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path) and os.path.getsize(path) == m['size']:
        return m['name'], 'skip', 0
    have = os.path.getsize(part) if os.path.exists(part) else 0
    if have > m['size']:
        os.replace(part, part + '.bad'); have = 0
    h = dict(headers)
    if have:
        h['Range'] = 'bytes=%d-' % have
    r = session.get(m['url'], headers=h, stream=True, allow_redirects=False, timeout=120)
    try:
        if 300 <= r.status_code < 400:
            loc = r.headers.get('Location', '')
            from urllib.parse import urlsplit
            u = urlsplit(loc)
            raise Stop('HTTP %d redirect to %s%s (auth/EULA/app-approval step?)' % (r.status_code, u.netloc, u.path))
        if r.status_code not in (200, 206):
            raise Stop('HTTP %d' % r.status_code)
        if 'text/html' in r.headers.get('Content-Type', ''):
            raise Stop('HTTP %d returned an HTML page instead of the file (terms/approval form?)' % r.status_code)
        mode = 'ab' if (have and r.status_code == 206) else 'wb'
        got = 0
        with open(part, mode) as f:
            for chunk in r.iter_content(CHUNK):
                f.write(chunk); got += len(chunk)
    finally:
        r.close()
    n = os.path.getsize(part)
    if n != m['size']:
        return m['name'], 'incomplete %d/%d' % (n, m['size']), got
    os.replace(part, path)
    return m['name'], 'ok', got


def fetch(group):
    import requests
    if not os.path.exists(TOKEN_PATH):
        print('no token file yet; nothing done'); return 2
    man = [m for m in json.load(open(MANIFEST)) if m['group'] == group]
    todo, budget = [], 0
    for m in man:
        path = os.path.join(DEST, m['day'], m['name'])
        if os.path.exists(path) and os.path.getsize(path) == m['size']:
            continue
        part = path + '.part'
        rest = m['size'] - (os.path.getsize(part) if os.path.exists(part) else 0)
        if todo and budget + rest > BUDGET:
            break
        todo.append(m); budget += rest
    if not todo:
        print(group, 'complete'); return 0
    headers = {'Authorization': 'Bearer ' + _token(), 'User-Agent': 'open-science-fetch/1.0'}
    s = requests.Session(); s.trust_env = False  # no .netrc / proxy env leakage
    rc = 0
    with ThreadPoolExecutor(WORKERS) as ex:
        futs = [ex.submit(_fetch_one, m, s, headers) for m in todo]
        for f in futs:
            try:
                name, status, got = f.result()
                print(name, status, '%.1f MB' % (got / 1e6))
            except Stop as e:
                print('STOP:', e); rc = 3
            except BaseException as e:  # never show messages or tracebacks (could echo request headers)
                print('error:', type(e).__name__); rc = 1
    del headers
    left = [m for m in man if not (os.path.exists(os.path.join(DEST, m['day'], m['name'])) and
                                    os.path.getsize(os.path.join(DEST, m['day'], m['name'])) == m['size'])]
    print(group, 'remaining files:', len(left), '%.2f GB' % (sum(m['size'] for m in left) / 1e9))
    return rc


if __name__ == '__main__':
    try:
        if sys.argv[1] == 'manifest':
            build_manifest(); sys.exit(0)
        elif sys.argv[1] == 'fetch':
            sys.exit(fetch(sys.argv[2]))
    except Stop as e:
        print('STOP:', e); sys.exit(3)
    except SystemExit:
        raise
    except BaseException as e:
        print('error:', type(e).__name__); sys.exit(1)
