"""Probe OKX public API from the GitHub runner: connectivity, instruments, history depth, funding, index behaviour."""
import json, os, time, urllib.request, urllib.error
from datetime import datetime, timezone

OUT = "results"
os.makedirs(OUT, exist_ok=True)
HOSTS = ["https://www.okx.com", "https://aws.okx.com", "https://my.okx.com", "https://okx.com"]
UA = {"User-Agent": "Mozilla/5.0 (okxbacktest probe)", "Accept": "application/json"}
EQUITY = ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "GOOG", "MU", "SNDK", "INTC",
          "HOOD", "MSTR", "COIN", "CRCL", "SPY", "QQQ", "SKHYNIX", "HYNIX", "000660", "SAMSUNG", "AMD", "AVGO", "TSM"]
COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE"]
report = {"started": datetime.now(timezone.utc).isoformat()}
md = []


def raw_get(url):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:500]
    except Exception as e:  # noqa
        return -1, repr(e)


def ms(dt):
    return int(dt.replace(tzinfo=timezone.utc).timestamp() * 1000)


def iso(ts):
    return datetime.fromtimestamp(int(ts) / 1000, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")


# 1. connectivity
conn = {}
host = None
for h in HOSTS:
    st, body = raw_get(h + "/api/v5/public/time")
    conn[h] = {"status": st, "body": body[:200]}
    if host is None and st == 200 and '"code":"0"' in body.replace(" ", ""):
        host = h
report["connectivity"] = conn
report["host"] = host
md.append(f"# OKX probe\n\nhost = {host}\n")
for h, v in conn.items():
    md.append(f"- {h}: {v['status']} {v['body'][:120]}")


def api(path):
    time.sleep(0.12)
    st, body = raw_get(host + path)
    try:
        j = json.loads(body)
    except Exception:
        return {"_status": st, "_body": body[:300]}
    j["_status"] = st
    return j


if host:
    # 2. instruments
    sw = api("/api/v5/public/instruments?instType=SWAP")
    data = sw.get("data", [])
    report["swap_count"] = len(data)
    report["swap_keys"] = list(data[0].keys()) if data else []
    compact = [{k: d.get(k) for k in ("instId", "uly", "instFamily", "ctVal", "ctValCcy", "ctMult", "listTime", "state", "settleCcy", "instCategory", "ruleType", "lotSz", "minSz", "tickSz")} for d in data]
    report["swap_compact"] = compact
    eq = [d for d in data if d.get("instId", "").split("-")[0].upper() in EQUITY or any(t in d.get("instId", "").upper() for t in ("XSTOCK", "STOCK"))]
    report["equity_full"] = eq
    md.append(f"\nSWAP count = {len(data)}; keys = {report['swap_keys']}\n\n## equity-like swaps")
    for d in eq:
        md.append(f"- {d.get('instId')} uly={d.get('uly')} fam={d.get('instFamily')} ctVal={d.get('ctVal')} {d.get('ctValCcy')} list={iso(d['listTime']) if d.get('listTime') else None} state={d.get('state')} cat={d.get('instCategory')}")
    # any instCategory values
    cats = {}
    for d in data:
        cats.setdefault(str(d.get("instCategory")), 0)
        cats[str(d.get("instCategory"))] += 1
    md.append(f"\ninstCategory counts: {cats}")
    md.append("\n## coin swaps")
    for c in COINS:
        m = [d for d in data if d.get("instId") == f"{c}-USDT-SWAP"]
        md.append(f"- {c}-USDT-SWAP: {'yes list=' + iso(m[0]['listTime']) if m else 'MISSING'} ctVal={m[0].get('ctVal') if m else ''}")
    # non-crypto categories: print instIds whose instCategory != most common
    if cats:
        common = max(cats, key=cats.get)
        odd = [d.get("instId") for d in data if str(d.get("instCategory")) != common]
        report["swap_noncommon_category"] = odd
        md.append(f"\nswaps with instCategory != {common}: {odd[:200]}")

    # 3. spot stablecoins
    sp = api("/api/v5/public/instruments?instType=SPOT")
    sd = sp.get("data", [])
    st_pairs = [d.get("instId") for d in sd if any(x in d.get("instId", "") for x in ("USDC", "USD1", "FDUSD", "PYUSD", "RLUSD"))]
    report["spot_stable_pairs"] = st_pairs
    md.append(f"\n## spot stable pairs\n{st_pairs}")

    # 4. candles depth for BTC 4H
    tests = {}
    j = api("/api/v5/market/history-candles?instId=BTC-USDT-SWAP&bar=4H&limit=300&after=" + str(ms(datetime(2023, 1, 1))))
    rows = j.get("data", [])
    tests["btc_4h_hist_limit300_2023"] = {"n": len(rows), "first": rows[0][:5] if rows else None, "last": rows[-1][:5] if rows else None, "code": j.get("code"), "msg": j.get("msg")}
    j = api("/api/v5/market/history-candles?instId=BTC-USDT-SWAP&bar=4H&limit=100&after=" + str(ms(datetime(2021, 1, 1))))
    rows = j.get("data", [])
    tests["btc_4h_hist_2021"] = {"n": len(rows), "first": rows[0][:5] if rows else None, "last": rows[-1][:5] if rows else None}
    j = api("/api/v5/market/candles?instId=BTC-USDT-SWAP&bar=4H&limit=3")
    tests["btc_4h_latest"] = j.get("data")
    j = api("/api/v5/market/history-candles?instId=BTC-USDT-SWAP&bar=1H&limit=3")
    tests["btc_1h_latest"] = j.get("data")
    for c in COINS:
        j = api(f"/api/v5/market/history-candles?instId={c}-USDT-SWAP&bar=4H&limit=100&after=" + str(ms(datetime(2023, 1, 1))))
        rows = j.get("data", [])
        tests[f"{c}_4h_2023"] = {"n": len(rows), "last": rows[-1][:2] if rows else None, "code": j.get("code")}
    report["candle_tests"] = tests
    md.append("\n## candle tests\n```\n" + json.dumps(tests, ensure_ascii=False, indent=1)[:4000] + "\n```")

    # 5. funding
    fund = {}
    j = api("/api/v5/public/funding-rate-history?instId=BTC-USDT-SWAP&limit=400")
    rows = j.get("data", [])
    fund["btc_hist_n"] = len(rows)
    if rows:
        fund["btc_hist_newest"] = {k: rows[0].get(k) for k in rows[0]}
        fund["btc_hist_oldest_time"] = iso(rows[-1]["fundingTime"])
        old = rows[-1]["fundingTime"]
        j2 = api(f"/api/v5/public/funding-rate-history?instId=BTC-USDT-SWAP&limit=400&after={old}")
        r2 = j2.get("data", [])
        fund["btc_hist_page2_n"] = len(r2)
        fund["btc_hist_page2_oldest"] = iso(r2[-1]["fundingTime"]) if r2 else None
        j3 = api("/api/v5/public/funding-rate-history?instId=BTC-USDT-SWAP&limit=100&after=" + str(ms(datetime(2024, 1, 1))))
        fund["btc_hist_2024_n"] = len(j3.get("data", []))
        fund["btc_hist_2024_msg"] = j3.get("msg")
    j = api("/api/v5/public/funding-rate?instId=BTC-USDT-SWAP")
    fund["btc_current"] = j.get("data")
    report["funding"] = fund
    md.append("\n## funding\n```\n" + json.dumps(fund, ensure_ascii=False, indent=1)[:3000] + "\n```")

    # 6. equity details
    eqd = {}
    pick = [d for d in eq if d.get("instId", "").startswith("NVDA")] or eq[:1]
    for d in pick[:1] + [x for x in eq if x.get("instId", "").startswith(("MU-", "SNDK-"))][:2]:
        iid = d["instId"]
        uly = d.get("uly") or d.get("instFamily")
        info = {}
        j = api(f"/api/v5/market/history-candles?instId={iid}&bar=30m&limit=100")
        rows = j.get("data", [])
        info["last_30m"] = [[iso(r[0])] + r[1:5] for r in rows]
        lt = int(d.get("listTime") or 0)
        if lt:
            j = api(f"/api/v5/market/history-candles?instId={iid}&bar=30m&limit=5&after={lt + 3*86400000}")
            info["near_listing"] = [[iso(r[0])] + r[1:5] for r in j.get("data", [])]
        for idx_id in [uly, iid.replace("-SWAP", "")]:
            j = api(f"/api/v5/market/history-index-candles?instId={idx_id}&bar=30m&limit=100")
            info[f"index_{idx_id}"] = {"code": j.get("code"), "msg": j.get("msg"), "rows": [[iso(r[0])] + r[1:5] for r in j.get("data", [])]}
            j = api(f"/api/v5/market/index-tickers?instId={idx_id}")
            info[f"index_ticker_{idx_id}"] = j.get("data") or {"code": j.get("code"), "msg": j.get("msg")}
        j = api(f"/api/v5/market/history-mark-price-candles?instId={iid}&bar=30m&limit=10")
        info["mark_30m"] = [[iso(r[0])] + r[1:5] for r in j.get("data", [])]
        j = api(f"/api/v5/public/funding-rate?instId={iid}")
        info["funding_now"] = j.get("data")
        j = api(f"/api/v5/public/funding-rate-history?instId={iid}&limit=20")
        info["funding_hist"] = [{"t": iso(r["fundingTime"]), "r": r.get("realizedRate") or r.get("fundingRate")} for r in j.get("data", [])]
        eqd[iid] = info
    report["equity_details"] = eqd
    for iid, info in eqd.items():
        md.append(f"\n## {iid}\nnear_listing: {info.get('near_listing')}\nfunding_now: {json.dumps(info.get('funding_now'))[:600]}\nfunding_hist: {info.get('funding_hist')}")
        md.append("last 30m (time, o, h, l, c) vs index:")
        idx_keys = [k for k in info if k.startswith("index_") and not k.startswith("index_ticker")]
        for k in idx_keys:
            md.append(f"{k}: code={info[k]['code']} msg={info[k]['msg']} n={len(info[k]['rows'])}")
        best = None
        for k in idx_keys:
            if info[k]["rows"]:
                best = {r[0]: r for r in info[k]["rows"]}
                break
        for r in info["last_30m"][:100]:
            ir = best.get(r[0]) if best else None
            md.append(f"  {r[0]} last o={r[1]} h={r[2]} l={r[3]} c={r[4]} | index c={ir[4] if ir else '-'}")
        for k in info:
            if k.startswith("index_ticker"):
                md.append(f"{k}: {json.dumps(info[k])[:400]}")

    # 7. stablecoin candles
    sc = {}
    for p in st_pairs:
        if p in ("USDC-USDT", "USD1-USDT", "FDUSD-USDT"):
            j = api(f"/api/v5/market/history-candles?instId={p}&bar=5m&limit=3")
            sc[p] = j.get("data")
            j = api(f"/api/v5/market/history-candles?instId={p}&bar=5m&limit=3&after=" + str(ms(datetime(2026, 3, 1))))
            sc[p + "_2026-03"] = j.get("data")
    report["stable_candles"] = sc
    md.append("\n## stable candles\n```\n" + json.dumps(sc, ensure_ascii=False)[:2000] + "\n```")

report["finished"] = datetime.now(timezone.utc).isoformat()
with open(os.path.join(OUT, "probe.json"), "w") as f:
    json.dump(report, f, ensure_ascii=False, indent=1)
with open(os.path.join(OUT, "probe.md"), "w") as f:
    f.write("\n".join(md))
print("\n".join(md)[:3000])
