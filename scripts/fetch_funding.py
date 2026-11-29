"""Older funding-rate history from OKX's public download service (/api/v5/public/market-data-history, module 3).

The regular funding endpoint only serves about 3 months; this pulls the monthly files OKX publishes, keeps the raw
zips under data/fundhist_raw/ and writes data/fundhist_<SYM>.csv.gz (ts, realized, rate).
"""
import csv, gzip, io, json, os, time, urllib.request, urllib.error, zipfile
from datetime import datetime, timezone

HOST = "https://www.okx.com"
UA = {"User-Agent": "Mozilla/5.0 (okxbacktest fetch)", "Accept": "application/json"}
DATA, RES = "data", "results"
RAW = os.path.join(DATA, "fundhist_raw")
os.makedirs(RAW, exist_ok=True)
LOG = open(os.path.join(RES, "fetch_funding_log.txt"), "w")
COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE"]
EQUITY = ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "MU", "SNDK", "SKHYNIX"]


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def ms(y, m, d):
    return int(datetime(y, m, d, tzinfo=timezone.utc).timestamp() * 1000)


def get(url, binary=False, tries=5):
    for k in range(tries):
        try:
            time.sleep(0.25)
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read()
            return b if binary else json.loads(b.decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            body = e.read()[:300].decode("utf-8", "replace")
            log("  http", e.code, body, url[:170])
            if e.code == 400:
                try:
                    return json.loads(body)
                except Exception:  # noqa
                    return None
            time.sleep(2 * (k + 1))
        except Exception as e:  # noqa
            log("  retry", k, repr(e)[:150], url[:160])
            time.sleep(2 * (k + 1))
    return None


def urls_in(o, out):
    if isinstance(o, dict):
        for v in o.values():
            if isinstance(v, str) and v.startswith("http"):
                out.append(v)
            else:
                urls_in(v, out)
    elif isinstance(o, list):
        for v in o:
            urls_in(v, out)
    return out


def to_ms(v):
    v = str(v).strip()
    if v.isdigit():
        n = int(v)
        return n if n > 10 ** 12 else n * 1000
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M:%S.%f", "%Y/%m/%d %H:%M:%S"):
        try:
            return int(datetime.strptime(v[:26], fmt).replace(tzinfo=timezone.utc).timestamp() * 1000)
        except ValueError:
            pass
    return None


ranges = []
for y in range(2021, 2026):
    for q in range(4):
        m0 = 1 + 3 * q
        if (y, m0) < (2021, 10):
            continue
        end = ms(y + 1, 1, 1) - 86400000 if q == 3 else ms(y, m0 + 3, 1) - 86400000
        ranges.append((ms(y, m0, 1), end))
ranges.append((ms(2026, 1, 1), ms(2026, 9, 30)))
shown_head = 0
report = {}
for sym in COINS + EQUITY:
    fam = f"{sym}-USDT"
    rows = {}
    files = 0
    for b, e in ranges:
        if sym in EQUITY and e < ms(2026, 1, 1):
            continue
        q = (f"{HOST}/api/v5/public/market-data-history?module=3&instType=SWAP&instFamilyList={fam}"
             f"&dateAggrType=monthly&begin={b}&end={e}")
        j = get(q)
        if not j:
            log(sym, "no response", b)
            continue
        if j.get("code") != "0":
            log(sym, "code", j.get("code"), j.get("msg"))
            continue
        urls = urls_in(j.get("data"), [])
        if shown_head < 2:
            log("response sample:", json.dumps(j, ensure_ascii=False)[:1500])
        for u in urls:
            fn = u.split("/")[-1].split("?")[0]
            blob = get(u, binary=True)
            if blob is None:
                log("  download failed", fn)
                continue
            files += 1
            if len(os.listdir(RAW)) < 3:
                with open(os.path.join(RAW, fn), "wb") as f:
                    f.write(blob)
            members = []
            if fn.endswith(".zip"):
                try:
                    z = zipfile.ZipFile(io.BytesIO(blob))
                    members = [(n, z.read(n)) for n in z.namelist() if n.endswith(".csv")]
                except zipfile.BadZipFile:
                    log("  bad zip", fn)
            else:
                members = [(fn, blob)]
            for name, content in members:
                text = content.decode("utf-8-sig", "replace")
                rd = list(csv.reader(io.StringIO(text)))
                if not rd:
                    continue
                head = [h.strip().lower() for h in rd[0]]
                if shown_head < 2:
                    log("csv head:", name, head, rd[1:3])
                    shown_head += 1
                ti = next((i for i, h in enumerate(head) if "time" in h), None)
                ri = next((i for i, h in enumerate(head) if "real" in h and "rate" in h), None)
                fi = next((i for i, h in enumerate(head) if "rate" in h and "real" not in h), None)
                ii = next((i for i, h in enumerate(head) if "inst" in h or "symbol" in h or "name" in h), None)
                if ti is None or (ri is None and fi is None):
                    log("  unknown columns", name, head)
                    continue
                for r in rd[1:]:
                    if len(r) <= max(x for x in (ti, ri, fi) if x is not None):
                        continue
                    if ii is not None and r[ii] and "SWAP" in r[ii].upper() and not r[ii].upper().startswith(fam):
                        continue
                    t = to_ms(r[ti])
                    if t is None:
                        continue
                    real = r[ri] if ri is not None else ""
                    rate = r[fi] if fi is not None else ""
                    rows[t] = [t, real, rate]
    out = [rows[t] for t in sorted(rows)]
    with gzip.open(os.path.join(DATA, f"fundhist_{sym}.csv.gz"), "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ts", "realized", "rate"])
        w.writerows(out)
    first = datetime.fromtimestamp(out[0][0] / 1000, timezone.utc).strftime("%Y-%m-%d") if out else None
    last = datetime.fromtimestamp(out[-1][0] / 1000, timezone.utc).strftime("%Y-%m-%d") if out else None
    report[sym] = {"files": files, "rows": len(out), "first": first, "last": last}
    log(sym, json.dumps(report[sym]))
with open(os.path.join(RES, "fetch_funding_summary.json"), "w") as f:
    json.dump(report, f, indent=1)
