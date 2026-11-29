"""Download every OKX public series the backtest needs into data/*.csv.gz (no login, no API key).

Series
  c4h_<COIN>     crypto USDT perpetual, 4H candles, from 2021-11-01      (module C)
  eq15_<SYM>     equity USDT perpetual, 15m last-price candles, from listing (modules A, B, E)
  idx30_<SYM>    equity index, 30m candles, from listing                   (P0 = index at session close)
  btc1h          BTC-USDT-SWAP 1H candles, from 2026-02-01                 (module A shock, observation F)
  st15_<PAIR>    USDC-USDT / USD1-USDT spot 15m candles, from 2026-02-15   (module A stablecoin shock)
  fund_<INST>    funding-rate history the API still serves (about 3 months)
  fundhist_*     older funding history via /public/market-data-history, if OKX serves it
"""
import csv, gzip, io, json, os, sys, time, urllib.request, urllib.error, zipfile
from datetime import datetime, timezone

HOST = "https://www.okx.com"
UA = {"User-Agent": "Mozilla/5.0 (okxbacktest fetch)", "Accept": "application/json"}
DATA = "data"
RES = "results"
os.makedirs(DATA, exist_ok=True)
os.makedirs(RES, exist_ok=True)
LOG = open(os.path.join(RES, "fetch_log.txt"), "w")

COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE"]
EQUITY = ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "MU", "SNDK", "SKHYNIX"]
STABLES = ["USDC-USDT", "USD1-USDT"]


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def ms(y, m, d, H=0):
    return int(datetime(y, m, d, H, tzinfo=timezone.utc).timestamp() * 1000)


def iso(t):
    return datetime.fromtimestamp(int(t) / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")


NOW = int(time.time() * 1000)


def get_json(path, pause=0.06, tries=6):
    url = HOST + path
    for k in range(tries):
        time.sleep(pause)
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=30) as r:
                j = json.loads(r.read().decode("utf-8", "replace"))
            if j.get("code") == "0":
                return j
            log("  api code", j.get("code"), j.get("msg"), path)
            if j.get("code") in ("50011", "50013", "50001", "50004"):
                time.sleep(1.5 * (k + 1))
                continue
            return j
        except urllib.error.HTTPError as e:
            log("  http", e.code, path)
            time.sleep(1.5 * (k + 1))
        except Exception as e:  # noqa
            log("  err", repr(e)[:120], path)
            time.sleep(1.5 * (k + 1))
    return {"code": "fail", "data": []}


def paged_candles(endpoint, inst, bar, start, limit=300, pause=0.06):
    """Walk backwards with `after` until start. Returns ascending rows [ts,o,h,l,c,confirm]."""
    rows = {}
    after = None
    n_req = 0
    while True:
        q = f"{endpoint}?instId={inst}&bar={bar}&limit={limit}" + (f"&after={after}" if after else "")
        j = get_json(q, pause=pause)
        n_req += 1
        d = j.get("data") or []
        if not d:
            break
        for r in d:
            ts = int(r[0])
            confirm = r[8] if len(r) > 8 else (r[5] if len(r) == 6 else "1")
            rows[ts] = [ts, r[1], r[2], r[3], r[4], confirm]
        oldest = min(int(r[0]) for r in d)
        if oldest <= start:
            break
        if after is not None and oldest >= after:
            break
        after = oldest
    out = [rows[t] for t in sorted(rows) if t >= start]
    return out, n_req


def save(name, header, rows):
    p = os.path.join(DATA, name + ".csv.gz")
    with gzip.open(p, "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return p


summary = {"fetched_at_utc": iso(NOW), "series": {}}


def do_candles(name, endpoint, inst, bar, start, limit=300, pause=0.06):
    t0 = time.time()
    rows, n = paged_candles(endpoint, inst, bar, start, limit, pause)
    save(name, ["ts", "o", "h", "l", "c", "confirm"], rows)
    info = {"inst": inst, "bar": bar, "rows": len(rows), "requests": n,
            "first": iso(rows[0][0]) if rows else None, "last": iso(rows[-1][0]) if rows else None,
            "secs": round(time.time() - t0, 1)}
    summary["series"][name] = info
    log(name, json.dumps(info))


# instruments (listing times)
ins = get_json("/api/v5/public/instruments?instType=SWAP").get("data", [])
listing = {d["instId"]: int(d.get("listTime") or 0) for d in ins}
summary["listing"] = {k: iso(v) for k, v in listing.items() if k.split("-")[0] in COINS + EQUITY and k.endswith("USDT-SWAP")}

# 1. crypto 4H
for c in COINS:
    inst = f"{c}-USDT-SWAP"
    do_candles(f"c4h_{c}", "/api/v5/market/history-candles", inst, "4H", max(ms(2021, 11, 1), listing.get(inst, 0)))

# 2. BTC 1H for module A / F
do_candles("btc1h", "/api/v5/market/history-candles", "BTC-USDT-SWAP", "1H", ms(2026, 2, 1))

# 3. stablecoins 15m
for p in STABLES:
    do_candles("st15_" + p.split("-")[0], "/api/v5/market/history-candles", p, "15m", ms(2026, 2, 15))

# 4. equities: 15m last price, 30m index
for s in EQUITY:
    inst = f"{s}-USDT-SWAP"
    lt = listing.get(inst, ms(2026, 2, 25))
    do_candles(f"eq15_{s}", "/api/v5/market/history-candles", inst, "15m", lt)
    do_candles(f"idx30_{s}", "/api/v5/market/history-index-candles", f"{s}-USDT", "30m", lt, limit=100, pause=0.21)

# 5. funding history the API serves (~3 months)
for inst in [f"{c}-USDT-SWAP" for c in COINS] + [f"{s}-USDT-SWAP" for s in EQUITY]:
    rows = {}
    after = None
    for _ in range(40):
        q = f"/api/v5/public/funding-rate-history?instId={inst}&limit=100" + (f"&after={after}" if after else "")
        j = get_json(q, pause=0.11)
        d = j.get("data") or []
        if not d:
            break
        for r in d:
            rows[int(r["fundingTime"])] = [int(r["fundingTime"]), r.get("realizedRate") or r.get("fundingRate"), r.get("fundingRate")]
        oldest = min(int(r["fundingTime"]) for r in d)
        if after is not None and oldest >= after:
            break
        after = oldest
    out = [rows[t] for t in sorted(rows)]
    name = "fund_" + inst.split("-")[0]
    save(name, ["ts", "realized", "rate"], out)
    summary["series"][name] = {"rows": len(out), "first": iso(out[0][0]) if out else None, "last": iso(out[-1][0]) if out else None}
    log(name, json.dumps(summary["series"][name]))

# 6. older funding via market-data-history (best effort; logged in full so it can be inspected)
mdh = {}
os.makedirs(os.path.join(DATA, "fundhist_raw"), exist_ok=True)
try:
    fams = ",".join(f"{c}-USDT" for c in COINS)
    q = (f"/api/v5/public/market-data-history?module=3&instType=SWAP&instFamilyList={fams}"
         f"&dateAggrType=monthly&begin={ms(2021, 11, 1)}&end={ms(2026, 9, 1)}")
    j = get_json(q, pause=0.3)
    mdh["response_head"] = json.dumps(j, ensure_ascii=False)[:4000]
    urls = []

    def walk(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if isinstance(v, str) and v.startswith("http") and (".zip" in v or ".csv" in v):
                    urls.append(v)
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(j.get("data"))
    mdh["n_urls"] = len(urls)
    got = 0
    for u in urls[:400]:
        fn = u.split("/")[-1].split("?")[0]
        try:
            time.sleep(0.05)
            req = urllib.request.Request(u, headers={"User-Agent": UA["User-Agent"]})
            with urllib.request.urlopen(req, timeout=60) as r:
                blob = r.read()
            with open(os.path.join(DATA, "fundhist_raw", fn), "wb") as f:
                f.write(blob)
            got += 1
        except Exception as e:  # noqa
            log("  dl fail", fn, repr(e)[:100])
    mdh["downloaded"] = got
except Exception as e:  # noqa
    mdh["error"] = repr(e)
summary["market_data_history"] = mdh
log("market-data-history:", json.dumps(mdh, ensure_ascii=False)[:1500])

with open(os.path.join(RES, "fetch_summary.json"), "w") as f:
    json.dump(summary, f, ensure_ascii=False, indent=1)
log("done", iso(int(time.time() * 1000)))
