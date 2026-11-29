"""Backtest of the 熬鹰规则模拟盘 rules (strategy doc v1.0, sections 5.2-5.9) on OKX public data.

Run after scripts/fetch.py has filled data/.  Standard library only.

Accounting (doc 5.8)
  fill      = price * (1 + side * slippage)        side = +1 long, -1 short
  qty       = notional / entry fill
  gross     = side * (exit fill - entry fill) * qty
  fees      = (notional + qty * exit fill) * 0.05%
  funding   = sum(-side * qty * mark * rate) over settlements with entry < t <= exit
  net       = gross - fees + funding
Shadow trades are recorded with the same accounting and never touch account equity.
"""
import csv, gzip, json, math, os, statistics, sys
from datetime import datetime, timedelta, timezone, date, time as dtime
from zoneinfo import ZoneInfo

DATA = os.environ.get("BT_DATA", "data")
RES = os.environ.get("BT_RES", "results")
FEE = 0.0005
SLIP_STOCK = 0.0005
SLIP_CRYPTO = 0.0002
CAP = 10000.0
M15 = 15 * 60 * 1000
M30 = 2 * M15
H1 = 4 * M15
H4 = 16 * M15
D1 = 96 * M15
UTC = timezone.utc
CN = timezone(timedelta(hours=8))
NY = ZoneInfo("America/New_York")
SEOUL = ZoneInfo("Asia/Seoul")

COINS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE"]
US_STOCKS = ["NVDA", "TSLA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "MU", "SNDK"]
KR_STOCKS = ["SKHYNIX"]
STOCKS = US_STOCKS + KR_STOCKS
C_TRADE_START = int(datetime(2022, 1, 1, tzinfo=UTC).timestamp() * 1000)
C_SPLIT = int(datetime(2024, 7, 1, tzinfo=UTC).timestamp() * 1000)

# 2026 exchange calendars (holidays the exchanges are closed; early closes).
US_HOLIDAYS = {date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 4, 3), date(2026, 5, 25),
               date(2026, 6, 19), date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 12, 25)}
US_EARLY = {date(2026, 11, 27): dtime(13, 0), date(2026, 12, 24): dtime(13, 0)}
KR_HOLIDAYS = {date(2026, 1, 1), date(2026, 2, 16), date(2026, 2, 17), date(2026, 2, 18), date(2026, 3, 2),
               date(2026, 5, 1), date(2026, 5, 5), date(2026, 5, 25), date(2026, 6, 3), date(2026, 8, 17),
               date(2026, 9, 24), date(2026, 9, 25), date(2026, 10, 5), date(2026, 10, 9), date(2026, 12, 25),
               date(2026, 12, 31)}
KR_SPECIAL = {date(2026, 11, 19): (dtime(10, 0), dtime(16, 30)), date(2026, 1, 2): (dtime(10, 0), dtime(15, 30))}


def cn(ts):
    return datetime.fromtimestamp(ts / 1000, tz=CN).strftime("%Y-%m-%d %H:%M")


def utc_ms(dt):
    return int(dt.timestamp() * 1000)


# ---------------------------------------------------------------- loading
def load(name):
    p = os.path.join(DATA, name + ".csv.gz")
    if not os.path.exists(p):
        return []
    out = []
    with gzip.open(p, "rt") as f:
        r = csv.reader(f)
        next(r, None)
        for x in r:
            if len(x) >= 6 and x[5] == "0":
                continue
            out.append((int(x[0]), float(x[1]), float(x[2]), float(x[3]), float(x[4])))
    out.sort()
    return out


def load_funding(name):
    p = os.path.join(DATA, name + ".csv.gz")
    if not os.path.exists(p):
        return []
    out = []
    with gzip.open(p, "rt") as f:
        r = csv.reader(f)
        next(r, None)
        for x in r:
            v = x[1] if x[1] not in ("", None) else x[2]
            try:
                out.append((int(x[0]), float(v)))
            except ValueError:
                pass
    out.sort()
    return out


# Share splits seen in the data: contract prices before the split are divided by the ratio so that
# highs, lows and P0 stay comparable.  SanDisk split 8-for-1; OKX switched the contract at 2026-11-20 03:00 UTC.
SPLITS = {"SNDK": [(int(datetime(2026, 11, 20, 3, 0, tzinfo=UTC).timestamp() * 1000), 8.0)]}


def adjust_splits(sym, bars):
    for t_split, ratio in SPLITS.get(sym, []):
        out = []
        for ts, o, h, l, c in bars:
            if ts < t_split:
                o, h, l, c = o / ratio, h / ratio, l / ratio, c / ratio
            else:
                o = o / ratio if o > 4 * c else o
                h = h / ratio if h > 4 * c else h
                l = l / ratio if l > 4 * c else l
            out.append((ts, o, h, l, c))
        bars = out
    return bars


# ---------------------------------------------------------------- accounting
class Funding:
    """Funding settlements per instrument; `cover_from` = first settlement we actually have."""

    def __init__(self, events_by_inst, mark_fn):
        self.ev = events_by_inst
        self.mark = mark_fn

    def apply(self, inst, side, qty, t_in, t_out):
        ev = self.ev.get(inst) or []
        if not ev:
            return 0.0, "缺失", 0
        cover_from = ev[0][0]
        total, n = 0.0, 0
        for t, rate in ev:
            if t_in < t <= t_out:
                m = self.mark(inst, t)
                if m is None:
                    continue
                total += -side * qty * m * rate
                n += 1
        if t_out <= cover_from:
            status = "缺失"
        elif t_in < cover_from - 8 * H1:
            status = "部分缺失"
        else:
            status = "完整"
        return total, status, n


def open_trade(module, account, inst, side, t, raw_px, notional, slip, reason, shadow=False, **extra):
    px = raw_px * (1 + side * slip)
    tr = {"module": module, "account": account, "shadow": shadow, "inst": inst, "side": side,
          "entry_ts": t, "entry_raw": raw_px, "entry_px": px, "notional": notional, "qty": notional / px,
          "slip": slip, "reason_in": reason}
    tr.update(extra)
    return tr


def close_trade(tr, t, raw_px, reason, funding=None):
    side, qty = tr["side"], tr["qty"]
    px = raw_px * (1 - side * tr["slip"])
    gross = side * (px - tr["entry_px"]) * qty
    fees = (tr["notional"] + qty * px) * FEE
    if funding is not None:
        fund, fstat, fn = funding.apply(tr["inst"], side, qty, tr["entry_ts"], t)
    else:
        fund, fstat, fn = 0.0, "缺失", 0
    tr.update({"exit_ts": t, "exit_raw": raw_px, "exit_px": px, "gross": gross, "fees": fees, "funding": fund,
               "funding_status": fstat, "funding_n": fn, "net": gross - fees + fund,
               "ret": (gross - fees + fund) / tr["notional"], "reason_out": reason})
    return tr


# ---------------------------------------------------------------- stats
def stats(trades, cap=CAP, curve=None):
    n = len(trades)
    if n == 0:
        return {"n": 0, "win": None, "net": 0.0, "avg": None, "avg_ret": None, "mdd": 0.0, "pf": None}
    nets = [t["net"] for t in trades]
    wins = [x for x in nets if x > 0]
    losses = [x for x in nets if x <= 0]
    if curve is None:
        eq, peak, mdd = cap, cap, 0.0
        for t in sorted(trades, key=lambda x: x["exit_ts"]):
            eq += t["net"]
            peak = max(peak, eq)
            mdd = max(mdd, (peak - eq) / peak)
    else:
        peak, mdd = cap, 0.0
        for _, v in curve:
            peak = max(peak, v)
            mdd = max(mdd, (peak - v) / peak)
    tval = None
    if n > 2:
        sd = statistics.stdev(nets)
        tval = (sum(nets) / n) / (sd / math.sqrt(n)) if sd > 0 else None
    return {"n": n, "win": len(wins) / n, "net": sum(nets), "avg": sum(nets) / n, "t": tval,
            "avg_ret": sum(t["ret"] for t in trades) / n, "mdd": mdd,
            "pf": (sum(wins) / -sum(losses)) if losses and sum(losses) < 0 else None,
            "avg_win": (sum(wins) / len(wins)) if wins else None,
            "avg_loss": (sum(losses) / len(losses)) if losses else None}


# ---------------------------------------------------------------- module C
def run_C(c4h, funding):
    out = {"C1": [], "C2": [], "C2_shadow": []}
    curves = {}
    for acct in ("C1", "C2"):
        for coin in COINS:
            bars = c4h.get(coin) or []
            n = len(bars)
            if n < 200:
                continue
            ts = [b[0] for b in bars]
            o = [b[1] for b in bars]
            h = [b[2] for b in bars]
            l = [b[3] for b in bars]
            c = [b[4] for b in bars]
            inst = coin
            pos, shadow = None, None
            start = max(180, next((i for i in range(n) if ts[i] >= C_TRADE_START), n))
            for i in range(start, n - 1):
                hh20, ll20 = max(h[i - 20:i]), min(l[i - 20:i])
                hh10, ll10 = max(h[i - 10:i]), min(l[i - 10:i])
                hi180 = max(h[i - 179:i + 1])
                t1, o1 = ts[i + 1], o[i + 1]
                if pos is not None:
                    if pos["side"] == 1 and c[i] < ll10:
                        out[acct].append(close_trade(pos, t1, o1, "收盘跌破前 10 根最低价", funding))
                        pos = None
                    elif pos["side"] == -1 and c[i] > hh10:
                        out[acct].append(close_trade(pos, t1, o1, "收盘突破前 10 根最高价", funding))
                        pos = None
                if shadow is not None and c[i] > hh10:
                    out["C2_shadow"].append(close_trade(shadow, t1, o1, "收盘突破前 10 根最高价", funding))
                    shadow = None
                if pos is None:
                    if c[i] > hh20:
                        pos = open_trade("C", acct, inst, 1, t1, o1, 2000.0, SLIP_CRYPTO,
                                         f"收盘 {c[i]:g} > 前 20 根最高价 {hh20:g}")
                    elif c[i] < ll20:
                        dd = c[i] / hi180 - 1
                        why = f"收盘 {c[i]:g} < 前 20 根最低价 {ll20:g}，离 30 天高点 {dd*100:.2f}%"
                        if acct == "C2" and dd <= -0.20:
                            if shadow is None:
                                shadow = open_trade("C", "C2", inst, -1, t1, o1, 2000.0, SLIP_CRYPTO,
                                                    why + "（C2 不追空，记影子单）", shadow=True)
                        else:
                            pos = open_trade("C", acct, inst, -1, t1, o1, 2000.0, SLIP_CRYPTO, why)
            if pos is not None:
                out[acct].append(close_trade(pos, ts[-1], c[-1], "期末未平，按最新收盘价计", funding))
            if acct == "C2" and shadow is not None:
                out["C2_shadow"].append(close_trade(shadow, ts[-1], c[-1], "期末未平，按最新收盘价计", funding))
        curves[acct] = mtm_curve(out[acct], c4h)
    return out, curves


def mtm_curve(trades, c4h):
    """Account equity at every 4H close: start capital + realised net + open positions marked at the close."""
    closes = {}
    for coin, bars in c4h.items():
        for b in bars:
            if b[0] + H4 >= C_TRADE_START:
                closes.setdefault(b[0], {})[coin] = b[4]
    times = sorted(closes)
    by_exit = sorted(trades, key=lambda t: t["exit_ts"])
    curve, realised, k = [], 0.0, 0
    last_px = {}
    for t in times:
        last_px.update(closes[t])
        bar_close = t + H4
        while k < len(by_exit) and by_exit[k]["exit_ts"] <= bar_close:
            realised += by_exit[k]["net"]
            k += 1
        unreal = 0.0
        for tr in trades:
            if tr["entry_ts"] <= t and tr["exit_ts"] > bar_close:
                p = last_px.get(tr["inst"])
                if p:
                    unreal += tr["side"] * (p - tr["entry_px"]) * tr["qty"]
        curve.append((bar_close, CAP + realised + unreal))
    return curve


# ---------------------------------------------------------------- stock helpers
class Series:
    def __init__(self, bars):
        self.bars = bars
        self.by_ts = {b[0]: b for b in bars}
        self.ts = [b[0] for b in bars]

    def price_at(self, t, step=M15):
        """Price seen at check time t = close of the bar that ends at t."""
        b = self.by_ts.get(t - step)
        return b[4] if b else None

    def bar(self, t):
        return self.by_ts.get(t)


def to_4h(bars15):
    agg = {}
    for ts, o, h, l, c in bars15:
        k = ts // H4 * H4
        if k not in agg:
            agg[k] = [k, o, h, l, c, ts]
        else:
            a = agg[k]
            a[2] = max(a[2], h)
            a[3] = min(a[3], l)
            if ts >= a[5]:
                a[4], a[5] = c, ts
    return [tuple(a[:5]) for a in sorted(agg.values())]


def us_session(d):
    if d.weekday() >= 5 or d in US_HOLIDAYS:
        return None
    op = datetime.combine(d, dtime(9, 30), NY)
    cl = datetime.combine(d, US_EARLY.get(d, dtime(16, 0)), NY)
    return utc_ms(op), utc_ms(cl)


def kr_session(d):
    if d.weekday() >= 5 or d in KR_HOLIDAYS:
        return None
    o, c = KR_SPECIAL.get(d, (dtime(9, 0), dtime(15, 30)))
    return utc_ms(datetime.combine(d, o, SEOUL)), utc_ms(datetime.combine(d, c, SEOUL))


def sessions(market, d0, d1):
    f = us_session if market == "US" else kr_session
    out, d = [], d0
    while d <= d1:
        s = f(d)
        if s:
            out.append((s[0], s[1], d))
        d += timedelta(days=1)
    return out


def ceil_to(t, step):
    return -(-t // step) * step


# ---------------------------------------------------------------- module E
def run_E(eq, funding, max_pos=5):
    cands, shadows = [], []
    for sym in STOCKS:
        s15 = eq.get(sym)
        if not s15 or len(s15.bars) < 1000:
            continue
        b4 = to_4h(s15.bars)
        n = len(b4)
        h = [b[2] for b in b4]
        l = [b[3] for b in b4]
        c = [b[4] for b in b4]
        ts = [b[0] for b in b4]
        used_L = set()
        below_prev = None
        for i in range(179, n - 1):
            w0 = i - 179
            H = max(h[w0:i + 1])
            j = max(k for k in range(w0, i + 1) if h[k] == H)
            L = min(l[j:i + 1])
            kL = max(k for k in range(j, i + 1) if l[k] == L)
            t_check = ts[i] + H4
            # shadow: the 4H close crosses from above to below H x 0.80, i.e. buying into the panic
            below = c[i] <= 0.8 * H
            if below and below_prev is False:
                shadows.append({"sym": sym, "t": t_check, "px": c[i], "H": H, "L": L, "tH": ts[j], "tL": ts[kL]})
            below_prev = below
            if L <= 0.8 * H and i - kL >= 6 and (ts[kL], round(L, 8)) not in used_L:
                used_L.add((ts[kL], round(L, 8)))
                cands.append({"sym": sym, "t": t_check, "px": c[i], "H": H, "L": L, "tH": ts[j], "tL": ts[kL]})

    def simulate(sig, shadow):
        s15 = eq[sig["sym"]]
        tr = open_trade("E", "E", sig["sym"], 1, sig["t"], sig["px"], 2000.0, SLIP_STOCK,
                        f"H {sig['H']:g}（{cn(sig['tH'])}），L {sig['L']:g}（{cn(sig['tL'])}），跌幅 {(sig['L']/sig['H']-1)*100:.2f}%",
                        shadow=shadow, H=sig["H"], L=sig["L"])
        tp = (sig["H"] + sig["L"]) / 2
        stop = tr["entry_px"] * 0.90
        deadline = sig["t"] + 10 * D1
        t = sig["t"] + M15
        last = s15.ts[-1] + M15
        while t <= last:
            p = s15.price_at(t)
            if p is not None:
                if p <= stop:
                    return close_trade(tr, t, p, "止损 −10%", funding)
                if p >= tp:
                    return close_trade(tr, t, p, f"止盈，到 (H+L)/2 = {tp:g}", funding)
                if t >= deadline:
                    return close_trade(tr, t, p, "满 10 天平仓", funding)
            t += M15
        p = s15.bars[-1][4]
        return close_trade(tr, last, p, "期末未平，按最新价计", funding)

    trades, open_pos, skipped = [], [], []
    for sig in sorted(cands, key=lambda x: x["t"]):
        open_pos = [x for x in open_pos if x["exit_ts"] > sig["t"]]
        if len(open_pos) >= max_pos:
            skipped.append(sig)
            continue
        tr = simulate(sig, False)
        trades.append(tr)
        open_pos.append(tr)
    sh = [simulate(s, True) for s in sorted(shadows, key=lambda x: x["t"])]
    return trades, sh, skipped


# ---------------------------------------------------------------- module B
def run_B(eq, funding):
    group = ["SKHYNIX", "MU", "SNDK"]
    nv = eq.get("NVDA")
    if not nv:
        return [], []
    first = min(s.ts[0] for s in eq.values() if s.ts)
    last = max(s.ts[-1] for s in eq.values() if s.ts)
    d0 = datetime.fromtimestamp(first / 1000, tz=UTC).date()
    d1 = datetime.fromtimestamp(last / 1000, tz=UTC).date()
    slots = []
    for o, c, d in sessions("KR", d0, d1):
        slots.append((o + H1, "SKHYNIX", c - M15))
    for o, c, d in sessions("US", d0, d1):
        for s in ("MU", "SNDK"):
            slots.append((o + H1, s, c - M15))
    slots.sort()

    def chg(sym, t):
        s = eq.get(sym)
        if not s:
            return None
        p, q = s.price_at(t), s.price_at(t - D1)
        return (p / q - 1) if p and q else None

    def off_high(sym, t):
        s = eq[sym]
        hs = [b[2] for b in s.bars if t - 30 * D1 <= b[0] < t]
        p = s.price_at(t)
        return (p / max(hs) - 1) if hs and p else None

    trades, log = [], []
    last_entry = -10 ** 18
    for t, sym, t_close in slots:
        nvc = chg("NVDA", t)
        if nvc is None or nvc < 0.10:
            continue
        ch = {g: chg(g, t) for g in group if eq.get(g) and eq[g].ts and eq[g].ts[0] < t - D1}
        ch = {k: v for k, v in ch.items() if v is not None}
        if sym not in ch:
            continue
        weakest = min(ch, key=ch.get)
        oh = off_high(sym, t)
        row = {"t": cn(t), "sym": sym, "nvda_24h": nvc, "group_24h": ch, "weakest": weakest, "off_30d_high": oh}
        ok = weakest == sym and ch[sym] < 0.02 and oh is not None and oh > -0.20 and t >= last_entry + 3 * D1
        row["traded"] = ok
        log.append(row)
        if not ok:
            continue
        s = eq[sym]
        p = s.price_at(t)
        tr = open_trade("B", "B", sym, -1, t, p, 1000.0, SLIP_STOCK,
                        f"英伟达 24h {nvc*100:+.2f}%，{sym} 24h {ch[sym]*100:+.2f}%（组内最弱），离 30 天高点 {oh*100:.2f}%")
        stop = tr["entry_px"] * 1.05
        tt = t + M15
        done = None
        while tt <= t_close:
            q = s.price_at(tt)
            if q is not None and q >= stop:
                done = close_trade(tr, tt, q, "止损 +5%", funding)
                break
            if tt >= t_close and q is not None:
                done = close_trade(tr, tt, q, "收盘前 15 分钟平仓", funding)
                break
            tt += M15
        if done is None:
            q = s.price_at(t_close) or s.bars[-1][4]
            done = close_trade(tr, t_close, q, "收盘前平仓（数据缺口）", funding)
        trades.append(done)
        last_entry = t
    return trades, log


# ---------------------------------------------------------------- module A
def run_A(eq, idx, btc1h, stables, funding, max_pos=5):
    btc = {b[0]: b for b in btc1h}
    st = {k: Series(v) for k, v in stables.items()}
    first = min(s.ts[0] for s in eq.values() if s.ts)
    last = max(s.ts[-1] for s in eq.values() if s.ts)
    d0 = datetime.fromtimestamp(first / 1000, tz=UTC).date() - timedelta(days=1)
    d1 = datetime.fromtimestamp(last / 1000, tz=UTC).date()
    events, cands, shadows = [], [], []
    for market, syms in (("US", US_STOCKS), ("KR", KR_STOCKS)):
        ss = sessions(market, d0, d1)
        for k in range(len(ss) - 1):
            c_start, nxt_open = ss[k][1], ss[k + 1][0]
            cid = f"{market}-{ss[k][2].isoformat()}"
            live = [s for s in syms if eq.get(s) and eq[s].ts and eq[s].ts[0] < c_start - D1 and eq[s].ts[-1] > nxt_open]
            if not live:
                continue
            p0 = {}
            for s in live:
                ib = idx.get(s, {}).get(c_start - M30)
                p0[s] = (ib[4], "指数") if ib else ((eq[s].price_at(c_start), "最新价") if eq[s].price_at(c_start) else None)
            ev = {"id": cid, "market": market, "start": c_start, "open": nxt_open, "shock": None, "shock_t": None,
                  "btc_dd": 0.0, "st_min": {}, "trades": 0, "shadows": 0, "missing": 0}
            hi, lows = None, []
            st_min = {k2: 9.9 for k2 in st}
            shock = False
            streak = {s: 0 for s in live}
            t = c_start + M15
            first_h = ceil_to(c_start, H1)
            while t < nxt_open - M30:
                # BTC 1H bars closed by t
                hb = first_h + len(lows) * H1
                while hb + H1 <= t:
                    b = btc.get(hb)
                    if b:
                        hi = b[2] if hi is None else max(hi, b[2])
                        lows.append(b[3])
                        dd = b[3] / hi - 1
                        ev["btc_dd"] = min(ev["btc_dd"], dd)
                        if dd <= -0.05 and not shock:
                            shock, ev["shock"], ev["shock_t"] = True, f"BTC 从休市高点跌 {dd*100:.2f}%", hb + H1
                    else:
                        lows.append(None)
                    hb += H1
                for name, s in st.items():
                    b = s.by_ts.get(t - M15)
                    if b:
                        st_min[name] = min(st_min[name], b[3])
                        if b[3] < 0.99 and not shock:
                            shock, ev["shock"], ev["shock_t"] = True, f"{name} 最低 {b[3]:g}", t
                ended = False
                if shock:
                    cur = [s.price_at(t) for s in st.values()]
                    lv = [x for x in lows if x is not None]
                    ended = (all(x is not None and x >= 0.995 for x in cur) and len(lv) >= 3 and
                             min(lv[-2:]) > min(lv[:-2]))
                for s in live:
                    p = eq[s].price_at(t)
                    if p is None or p0.get(s) is None:
                        ev["missing"] += 1
                        continue
                    P0 = p0[s][0]
                    disloc = p / P0 - 1
                    streak[s] = streak[s] + 1 if disloc <= -0.04 else 0
                    if shock and ended and disloc <= -0.04:
                        cands.append({"cid": cid, "sym": s, "t": t, "px": p, "P0": P0, "p0src": p0[s][1],
                                      "open": nxt_open, "why": f"{ev['shock']}；冲击已结束；错价 {disloc*100:.2f}%"})
                    if not shock and streak[s] >= 8:
                        shadows.append({"cid": cid, "sym": s, "t": t, "px": p, "P0": P0, "p0src": p0[s][1],
                                        "open": nxt_open, "why": f"无冲击，错价 ≤ −4% 已连续 2 小时（{disloc*100:.2f}%）"})
                t += M15
            ev["st_min"] = st_min
            events.append(ev)

    def simulate(c, shadow):
        s = eq[c["sym"]]
        tr = open_trade("A", "A", c["sym"], 1, c["t"], c["px"], 2000.0, SLIP_STOCK,
                        c["why"] + f"；P0 {c['P0']:g}（{c['p0src']}）", shadow=shadow, P0=c["P0"], event=c["cid"])
        t = c["t"] + M15
        end = c["open"] + M30
        while t <= end:
            p = s.price_at(t)
            if p is not None:
                if p >= c["P0"]:
                    return close_trade(tr, t, p, "回到 P0", funding)
                if t >= end:
                    return close_trade(tr, t, p, "开盘后 30 分钟平仓", funding)
            t += M15
        p = s.price_at(end) or s.bars[-1][4]
        return close_trade(tr, end, p, "开盘后平仓（数据缺口）", funding)

    trades, open_pos, done = [], [], set()
    for c in sorted(cands, key=lambda x: x["t"]):
        key = (c["cid"], c["sym"])
        if key in done:
            continue
        open_pos = [x for x in open_pos if x["exit_ts"] > c["t"]]
        if len(open_pos) >= max_pos:
            continue
        tr = simulate(c, False)
        trades.append(tr)
        open_pos.append(tr)
        done.add(key)
    sh, sdone = [], set()
    for c in sorted(shadows, key=lambda x: x["t"]):
        key = (c["cid"], c["sym"])
        if key in sdone:
            continue
        sdone.add(key)
        sh.append(simulate(c, True))
    for ev in events:
        ev["trades"] = sum(1 for t in trades if t["event"] == ev["id"])
        ev["shadows"] = sum(1 for t in sh if t["event"] == ev["id"])
    return trades, sh, events


def closure_now(eq, idx, btc1h, stables):
    """State of the closure that is still running at the end of the data (it has no exit yet, so it is not in A)."""
    now = max(sr.ts[-1] for sr in eq.values() if sr.ts) + M15
    today = datetime.fromtimestamp(now / 1000, tz=UTC).date()
    st = {k: Series(v) for k, v in stables.items()}
    out = []
    for market, syms in (("US", US_STOCKS), ("KR", KR_STOCKS)):
        ss = sessions(market, today - timedelta(days=10), today + timedelta(days=10))
        for k in range(len(ss) - 1):
            c_start, nxt_open = ss[k][1], ss[k + 1][0]
            if not (c_start <= now < nxt_open):
                continue
            hb = [b for b in btc1h if b[0] >= ceil_to(c_start, H1) and b[0] + H1 <= now]
            hi, dd = None, 0.0
            for b in hb:
                hi = b[2] if hi is None else max(hi, b[2])
                dd = min(dd, b[3] / hi - 1)
            smin = {n: min((b[3] for b in sr.bars if c_start <= b[0] < now), default=None) for n, sr in st.items()}
            rows = []
            for sym in syms:
                sr = eq.get(sym)
                ib = idx.get(sym, {}).get(c_start - M30)
                if not sr or not ib:
                    continue
                P0 = ib[4]
                closes = [b[4] for b in sr.bars if c_start <= b[0] < now]
                if closes:
                    rows.append({"sym": sym, "P0": P0, "min": min(closes) / P0 - 1, "now": closes[-1] / P0 - 1})
            out.append({"market": market, "since": cn(c_start), "open": cn(nxt_open), "btc_dd": dd, "st_min": smin,
                        "shock": dd <= -0.05 or any(v is not None and v < 0.99 for v in smin.values()), "rows": rows})
    return out


# ---------------------------------------------------------------- observation F
def run_F(eq, btc1h):
    nv = eq.get("NVDA")
    if not nv or not btc1h:
        return {}
    bc = {b[0] + H1: b[4] for b in btc1h}   # close known at bar end

    def btc_at(t):
        k = t // H1 * H1
        return bc.get(k)

    evs, last = [], -10 ** 18
    prev = None
    for b in nv.bars:
        t = b[0] + M15
        p, q = nv.price_at(t), nv.price_at(t - D1)
        if not p or not q:
            prev = None
            continue
        ch = p / q - 1
        if ch <= -0.05 and (prev is None or prev > -0.05) and t - last >= D1:
            b0, b4, b12 = btc_at(t), btc_at(t + 4 * H1), btc_at(t + 12 * H1)
            if b0 and b4 and b12:
                evs.append({"t": cn(t), "nvda_24h": ch, "btc_4h": b4 / b0 - 1, "btc_12h": b12 / b0 - 1})
                last = t
        prev = ch
    t0 = nv.ts[0]
    base4, base12 = [], []
    for k in sorted(bc):
        if k < t0:
            continue
        a, b4, b12 = bc.get(k), bc.get(k + 4 * H1), bc.get(k + 12 * H1)
        if a and b4 and b12:
            base4.append(b4 / a - 1)
            base12.append(b12 / a - 1)

    def summ(xs):
        return {"n": len(xs), "mean": statistics.mean(xs) if xs else None,
                "median": statistics.median(xs) if xs else None,
                "up": (sum(1 for x in xs if x > 0) / len(xs)) if xs else None}
    return {"events": evs, "after_4h": summ([e["btc_4h"] for e in evs]), "after_12h": summ([e["btc_12h"] for e in evs]),
            "all_4h": summ(base4), "all_12h": summ(base12)}


# ---------------------------------------------------------------- output
FIELDS = ["module", "account", "shadow", "inst", "side", "entry_cn", "exit_cn", "entry_raw", "entry_px", "exit_raw",
          "exit_px", "notional", "qty", "gross", "fees", "funding", "funding_status", "net", "ret", "reason_in",
          "reason_out", "event"]


def write_trades(name, trades):
    with open(os.path.join(RES, name + ".csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(FIELDS)
        for t in sorted(trades, key=lambda x: x["entry_ts"]):
            row = dict(t)
            row["entry_cn"], row["exit_cn"] = cn(t["entry_ts"]), cn(t["exit_ts"])
            row["side"] = "多" if t["side"] == 1 else "空"
            row["shadow"] = "是" if t["shadow"] else "否"
            for k in ("entry_px", "exit_px", "entry_raw", "exit_raw"):
                row[k] = f"{t[k]:.6g}" if t[k] < 10 else f"{t[k]:.4f}"
            row["qty"] = f"{t['qty']:.6f}"
            for k in ("gross", "fees", "funding", "net", "notional"):
                row[k] = f"{t[k]:.2f}"
            row["ret"] = f"{t['ret']*100:.2f}%"
            w.writerow([row.get(k, "") for k in FIELDS])


def pct(x, d=2):
    return "—" if x is None else f"{x*100:.{d}f}%"


def money(x):
    return "—" if x is None else f"{x:+,.2f}"


def main():
    os.makedirs(RES, exist_ok=True)
    c4h = {c: load(f"c4h_{c}") for c in COINS}
    eqbars = {s: adjust_splits(s, load(f"eq15_{s}")) for s in STOCKS}
    eq = {s: Series(b) for s, b in eqbars.items() if b}
    idx = {}
    for s in STOCKS:
        idx[s] = {b[0]: b for b in adjust_splits(s, load(f"idx30_{s}"))}
    btc1h = load("btc1h")
    stables = {"USDC": load("st15_USDC"), "USD1": load("st15_USD1")}
    stables = {k: v for k, v in stables.items() if v}

    fund_ev = {}
    for c in COINS:
        ev = load_funding(f"fund_{c}")
        old = load_funding(f"fundhist_{c}")
        merged = {t: r for t, r in old}
        merged.update({t: r for t, r in ev})
        fund_ev[c] = sorted(merged.items())
    for s in STOCKS:
        merged = {t: r for t, r in load_funding(f"fundhist_{s}")}
        merged.update({t: r for t, r in load_funding(f"fund_{s}")})
        fund_ev[s] = sorted(merged.items())
    c4_open = {c: {b[0]: b[1] for b in bars} for c, bars in c4h.items()}

    def mark(inst, t):
        if inst in c4_open:
            return c4_open[inst].get(t // H4 * H4)
        s = eq.get(inst)
        if s:
            b = s.by_ts.get(t) or s.by_ts.get(t - M15)
            return b[1] if b else None
        return None
    funding = Funding(fund_ev, mark)

    C, curves = run_C(c4h, funding)
    E, E_sh, E_skip = run_E(eq, funding)
    B, B_log = run_B(eq, funding)
    A, A_sh, A_ev = run_A(eq, idx, btc1h, stables, funding)
    # A trades whose contract already gapped >= 3% in the first hour after the close (looks like earnings/news, not crypto)
    starts = {e["id"]: e["start"] for e in A_ev}
    for t in A + A_sh:
        st0 = starts.get(t["event"])
        sr = eq[t["inst"]]
        p0, p1 = (sr.price_at(st0), sr.price_at(st0 + H1)) if st0 else (None, None)
        t["gap1h"] = (p1 / p0 - 1) if p0 and p1 else None
    F = run_F(eq, btc1h)
    NOW = closure_now(eq, idx, btc1h, stables)

    for name, tr in (("trades_C1", C["C1"]), ("trades_C2", C["C2"]), ("shadow_C2", C["C2_shadow"]),
                     ("trades_E", E), ("shadow_E", E_sh), ("trades_B", B), ("trades_A", A), ("shadow_A", A_sh)):
        write_trades(name, tr)

    summary = {"generated_cn": cn(int(datetime.now(UTC).timestamp() * 1000))}
    rng = {}
    for c, bars in c4h.items():
        if bars:
            rng[c] = (cn(bars[0][0]), cn(bars[-1][0]), len(bars))
    for s, srs in eq.items():
        rng[s] = (cn(srs.ts[0]), cn(srs.ts[-1]), len(srs.ts))
    summary["ranges"] = rng
    def closed(tr):
        return [t for t in tr if "期末" not in t["reason_out"]]

    def still_open(tr):
        o = [t for t in tr if "期末" in t["reason_out"]]
        return {"n": len(o), "net": sum(t["net"] for t in o)}
    summary["C"] = {}
    for acct in ("C1", "C2"):
        summary.setdefault("open", {})[acct] = still_open(C[acct])
        tr = closed(C[acct])
        ins = [t for t in tr if t["entry_ts"] < C_SPLIT]
        oos = [t for t in tr if t["entry_ts"] >= C_SPLIT]
        summary["C"][acct] = {"all": stats(tr, curve=curves[acct]), "in": stats(ins), "out": stats(oos),
                              "long": stats([t for t in tr if t["side"] == 1]),
                              "short": stats([t for t in tr if t["side"] == -1]),
                              "by_coin": {c: stats([t for t in tr if t["inst"] == c]) for c in COINS},
                              "funding_full": sum(1 for t in tr if t["funding_status"] == "完整"),
                              "funding_sum": sum(t["funding"] for t in tr)}
    summary["open"]["C2_shadow"] = still_open(C["C2_shadow"])
    sh = closed(C["C2_shadow"])
    summary["C"]["C2_shadow"] = {"all": stats(sh), "in": stats([t for t in sh if t["entry_ts"] < C_SPLIT]),
                                 "out": stats([t for t in sh if t["entry_ts"] >= C_SPLIT])}

    def year(t):
        return datetime.fromtimestamp(t["entry_ts"] / 1000, tz=UTC).year
    c1c, c2c = closed(C["C1"]), closed(C["C2"])
    years = sorted({year(t) for t in c1c})
    summary["C"]["by_year"] = {y: {"C1": stats([t for t in c1c if year(t) == y]),
                                   "C2": stats([t for t in c2c if year(t) == y]),
                                   "shadow": stats([t for t in sh if year(t) == y])} for y in years}
    c1s = [t for t in c1c if t["side"] == -1]
    summary["C"]["C1_short_deep"] = stats([t for t in c1s if "离 30 天高点 -" in t["reason_in"] and
                                           float(t["reason_in"].split("离 30 天高点 ")[1].rstrip("%")) <= -20])
    Ec, Esc = closed(E), closed(E_sh)
    above = [t for t in E if t["reason_out"].startswith("止盈") and t["entry_raw"] >= (t["H"] + t["L"]) / 2]
    summary["E"] = {"trades": stats(Ec), "shadow": stats(Esc), "skipped_max5": len(E_skip),
                    "open": still_open(E), "open_list": [{"sym": t["inst"], "in": cn(t["entry_ts"]), "px": t["entry_px"],
                                                          "now": t["exit_raw"], "net": t["net"]} for t in E if "期末" in t["reason_out"]],
                    "shadow_open": still_open(E_sh),
                    "above_target": {"n": len(above), "net": sum(t["net"] for t in above)},
                    "by_sym": {x: {"rule": stats([t for t in Ec if t["inst"] == x]),
                                   "shadow": stats([t for t in Esc if t["inst"] == x])} for x in STOCKS}}
    summary["now"] = NOW
    summary["B"] = {"trades": stats(B), "nvda_10pct_slots": len(B_log), "log": B_log}
    shock_ev = [e for e in A_ev if e["shock"]]
    ev_net = {}
    for t in A:
        ev_net.setdefault(t["event"], 0.0)
        ev_net[t["event"]] += t["net"]
    sev_net = {}
    for t in A_sh:
        sev_net.setdefault(t["event"], 0.0)
        sev_net[t["event"]] += t["net"]
    summary["A"] = {"closures": len(A_ev), "shock_closures": len(shock_ev),
                    "shock_list": [{"id": e["id"], "shock": e["shock"], "at": cn(e["shock_t"]), "btc_dd": e["btc_dd"],
                                    "st_min": e["st_min"], "trades": e["trades"]} for e in shock_ev],
                    "trades": stats(A), "events_traded": len(ev_net),
                    "event_avg": (sum(ev_net.values()) / len(ev_net)) if ev_net else None,
                    "shadow": stats(A_sh), "shadow_events": len(sev_net),
                    "shadow_event_avg": (sum(sev_net.values()) / len(sev_net)) if sev_net else None,
                    "missing_checks": sum(e["missing"] for e in A_ev)}
    summary["F"] = F
    with open(os.path.join(RES, "summary.json"), "w") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1, default=str)
    write_report(summary, C, E, E_sh, B, A, A_sh)
    print(json.dumps({k: summary[k] for k in ("C", "E")}, ensure_ascii=False, default=str)[:3000])


def verdict_C(s):
    c1, c2, shd = s["C1"], s["C2"], s["C2_shadow"]
    enough = c1["all"]["n"] >= 200 and c2["all"]["n"] >= 200
    if not enough:
        return "样本不足"
    ok = (shd["all"]["net"] < 0 and c2["all"]["mdd"] <= c1["all"]["mdd"] and
          shd["in"]["net"] < 0 and shd["out"]["net"] < 0)
    return "通过" if ok else "不通过"


def verdict_E(e):
    x, y = e["trades"], e["shadow"]
    if x["n"] < 30:
        return "样本不足"
    return "通过" if x["avg"] > 0 and (y["avg"] is None or x["avg"] > y["avg"]) else "不通过"


def verdict_B(b):
    x = b["trades"]
    if x["n"] < 20:
        return "样本不足"
    return "通过" if x["avg"] > 0 else "不通过"


def verdict_A(a):
    if a["events_traded"] < 30:
        return "样本不足"
    ok = a["event_avg"] > 0 and (a["shadow_event_avg"] is None or a["event_avg"] > a["shadow_event_avg"])
    return "通过" if ok else "不通过"


def write_report(s, C, E, E_sh, B, A, A_sh):
    L = []
    w = L.append
    w("# 熬鹰规则回测报告（欧易公开数据）\n")
    w(f"生成时间：{s['generated_cn']}（UTC+8）。数据全部来自欧易公开接口（不用登录、不用 Key），合约价格。\n")
    w("规则按策略需求文档 v1.0 的 5.2–5.9 执行：每笔名义金额固定，手续费每边 0.05%，滑点股票 0.05%、币 0.02%，资金费有数据就照实算。影子单不计入账户。\n")
    w("## 一句话结论\n")
    c = s["C"]
    w(f"- **C（币圈通道突破）**：C1 {c['C1']['all']['n']} 笔，合计 {money(c['C1']['all']['net'])} U；C2 {c['C2']['all']['n']} 笔，合计 {money(c['C2']['all']['net'])} U。C2 拦下的空单影子合计 {money(c['C2_shadow']['all']['net'])} U。判定：**{verdict_C(c)}**。")
    e = s["E"]
    w(f"- **E（大跌后等恐慌停了再抄底）**：{e['trades']['n']} 笔，合计 {money(e['trades']['net'])} U；“恐慌当天就抄”的影子单 {e['shadow']['n']} 笔，合计 {money(e['shadow']['net'])} U。判定：**{verdict_E(e)}**（样本要求 30 笔，{'已够' if e['trades']['n'] >= 30 else '还不够'}）。")
    b = s["B"]
    w(f"- **B（龙头暴涨空小弟）**：英伟达 24 小时涨 10% 以上的检查点 {b['nvda_10pct_slots']} 个，成交 {b['trades']['n']} 笔，合计 {money(b['trades']['net'])} U。判定：**{verdict_B(b)}**（样本要求 20 次）。")
    a = s["A"]
    w(f"- **A（休市错价）**：{a['closures']} 次休市里有加密冲击的 {a['shock_closures']} 次；成交 {a['trades']['n']} 笔（{a['events_traded']} 个独立事件），合计 {money(a['trades']['net'])} U；对照组影子 {a['shadow']['n']} 笔，合计 {money(a['shadow']['net'])} U。判定：**{verdict_A(a)}**（样本要求 30 个独立事件）。\n")

    w("## C：币圈 4 小时通道突破（BTC、ETH、SOL、BNB、XRP、DOGE）\n")
    w(f"时间：2022-01-01 到最新（BNB 从欧易上线 30 天后开始）。参数开跑前就定死、没有优化过，所以按开仓时间切成前后两半，看两段是不是一致。\n")
    w("| 账户 | 笔数 | 胜率 | 平均每笔 | 合计净盈亏 | 最大回撤 | 盈亏比 |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for k, nm in (("C1", "C1 全做"), ("C2", "C2 不追空")):
        x = c[k]["all"]
        pf = "—" if x["pf"] is None else f"{x['pf']:.2f}"
        w(f"| {nm} | {x['n']} | {pct(x['win'])} | {money(x['avg'])} | {money(x['net'])} | {pct(x['mdd'])} | {pf} |")
    x = c["C2_shadow"]["all"]
    w(f"| C2 拦下的空单（影子） | {x['n']} | {pct(x['win'])} | {money(x['avg'])} | {money(x['net'])} | — | — |\n")
    w("| 分段 | C1 笔数 | C1 合计 | C2 笔数 | C2 合计 | 影子空单笔数 | 影子空单合计 |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for seg, nm in (("in", "前半段（2022-01 至 2024-06）"), ("out", "后半段（2024-07 至今）")):
        w(f"| {nm} | {c['C1'][seg]['n']} | {money(c['C1'][seg]['net'])} | {c['C2'][seg]['n']} | {money(c['C2'][seg]['net'])} | {c['C2_shadow'][seg]['n']} | {money(c['C2_shadow'][seg]['net'])} |")
    w("")
    w("| 方向 | C1 笔数 | C1 胜率 | C1 合计 | C2 笔数 | C2 合计 |")
    w("| --- | --- | --- | --- | --- | --- |")
    for side, nm in (("long", "做多"), ("short", "做空")):
        w(f"| {nm} | {c['C1'][side]['n']} | {pct(c['C1'][side]['win'])} | {money(c['C1'][side]['net'])} | {c['C2'][side]['n']} | {money(c['C2'][side]['net'])} |")
    w("")
    w("| 币 | C1 笔数 | C1 合计 | C2 笔数 | C2 合计 |")
    w("| --- | --- | --- | --- | --- |")
    for coin in COINS:
        w(f"| {coin} | {c['C1']['by_coin'][coin]['n']} | {money(c['C1']['by_coin'][coin]['net'])} | {c['C2']['by_coin'][coin]['n']} | {money(c['C2']['by_coin'][coin]['net'])} |")
    w("\n| 年份 | C1 笔数 | C1 合计 | C2 笔数 | C2 合计 | 拦下的空单（影子）笔数 | 影子合计 |")
    w("| --- | --- | --- | --- | --- | --- | --- |")
    for y, v in c["by_year"].items():
        w(f"| {y} | {v['C1']['n']} | {money(v['C1']['net'])} | {v['C2']['n']} | {money(v['C2']['net'])} | {v['shadow']['n']} | {money(v['shadow']['net'])} |")
    op = s.get("open", {})
    w(f"\n上面只算已经平仓的单子。期末还开着的：C1 {op['C1']['n']} 笔（浮动 {money(op['C1']['net'])} U），C2 {op['C2']['n']} 笔（浮动 {money(op['C2']['net'])} U）。")
    t1, t2 = c["C1"]["all"]["t"], c["C2"]["all"]["t"]
    w(f"\n平均每笔离 0 有多远（t 值，大于 2 才算比较可靠）：C1 {t1:.2f}，C2 {t2:.2f}，影子空单 {c['C2_shadow']['all']['t']:.2f}。")
    w(f"\n资金费：C1 有 {c['C1']['funding_full']} 笔有完整资金费数据（合计 {money(c['C1']['funding_sum'])} U），其余没有数据，按“数据缺失”记 0。\n")

    w("## E：大跌 20% 后、24 小时不创新低再买（股票合约）\n")
    x, y = e["trades"], e["shadow"]
    w(f"| 组 | 笔数 | 胜率 | 平均每笔 | 合计 |\n| --- | --- | --- | --- | --- |\n| 规则单 | {x['n']} | {pct(x['win'])} | {money(x['avg'])} | {money(x['net'])} |\n| 影子：跌破 20% 当场就抄 | {y['n']} | {pct(y['win'])} | {money(y['avg'])} | {money(y['net'])} |\n")
    w("| 品种 | 规则单笔数 | 规则单合计 | 影子笔数 | 影子合计 |\n| --- | --- | --- | --- | --- |")
    for sym, v in e["by_sym"].items():
        if v["rule"]["n"] or v["shadow"]["n"]:
            w(f"| {sym} | {v['rule']['n']} | {money(v['rule']['net'])} | {v['shadow']['n']} | {money(v['shadow']['net'])} |")
    eo = e["open"]
    w(f"上面只算已经平仓的 {x['n']} 笔。另有 {eo['n']} 笔是 11 月 22–27 日存储股暴跌后买的，还没平，按最新价浮动 {money(eo['net'])} U，不计入判定：")
    for r in e["open_list"]:
        w(f"- {r['sym']} {r['in']} 买 {r['px']:.2f}，现价 {r['now']:.2f}，浮动 {money(r['net'])} U")
    ab = e["above_target"]
    if ab["n"]:
        w(f"\n有 {ab['n']} 笔买的时候价格已经高过目标价 (H+L)/2，下一次检查就“止盈”平掉（合计 {money(ab['net'])} U）。文档没写“买入时价格要低于目标价”，建议补上。")
    te = "—" if x["t"] is None else f"{x['t']:.2f}"
    w(f"\n平均每笔的 t 值：规则单 {te}。SNDK 在 2026-11-20 做了 1 拆 8，之前的价格都已除以 8。\n")
    if e["skipped_max5"]:
        w(f"因为同时最多 5 笔，跳过了 {e['skipped_max5']} 个信号。\n")
    w("| 品种 | 买入（UTC+8） | 买价 | 卖出 | 卖价 | 原因 | 净盈亏 |\n| --- | --- | --- | --- | --- | --- | --- |")
    for t in sorted(E, key=lambda x: x["entry_ts"]):
        w(f"| {t['inst']} | {cn(t['entry_ts'])} | {t['entry_px']:.2f} | {cn(t['exit_ts'])} | {t['exit_px']:.2f} | {t['reason_out']} | {money(t['net'])} |")
    w("")

    w("## B：英伟达 24 小时涨 10% 以上，空存储股里最弱的\n")
    w(f"英伟达 24h ≥ +10% 的开仓检查点 {b['nvda_10pct_slots']} 个，满足全部条件成交 {b['trades']['n']} 笔。\n")
    if b["log"]:
        w("| 时间（UTC+8） | 候选 | 英伟达 24h | 组内 24h | 最弱 | 离 30 天高点 | 成交 |\n| --- | --- | --- | --- | --- | --- | --- |")
        for r in b["log"]:
            g = "，".join(f"{k} {v*100:+.1f}%" for k, v in r["group_24h"].items())
            w(f"| {r['t']} | {r['sym']} | {r['nvda_24h']*100:+.2f}% | {g} | {r['weakest']} | {pct(r['off_30d_high'])} | {'是' if r['traded'] else '否'} |")
    for t in B:
        w(f"\n成交：{t['inst']} {cn(t['entry_ts'])} 空 {t['entry_px']:.2f} → {cn(t['exit_ts'])} {t['exit_px']:.2f}，{t['reason_out']}，净 {money(t['net'])} U")
    w("")

    w("## A：休市时加密冲击后的错价\n")
    w(f"统计了 {a['closures']} 次休市（美股 + 韩股），其中出现加密冲击（BTC 从休市高点跌 5%，或 USDC、USD1 跌破 0.99）的 {a['shock_closures']} 次。\n")
    if a["shock_list"]:
        w("| 休市 | 冲击 | 发生（UTC+8） | BTC 最大跌幅 | USDC 最低 | USD1 最低 | 成交笔数 |\n| --- | --- | --- | --- | --- | --- | --- |")
        for r in a["shock_list"]:
            sm = r["st_min"]
            w(f"| {r['id']} | {r['shock']} | {r['at']} | {pct(r['btc_dd'])} | {sm.get('USDC', '—')} | {sm.get('USD1', '—')} | {r['trades']} |")
    w(f"\n规则单 {a['trades']['n']} 笔，独立事件 {a['events_traded']} 个，每个事件平均 {money(a['event_avg'])} U；对照组影子 {a['shadow']['n']} 笔（{a['shadow_events']} 个事件），每个事件平均 {money(a['shadow_event_avg'])} U。\n")
    for t in sorted(A, key=lambda x: x["entry_ts"]):
        flag = "【收盘后 1 小时内就跳空 {:.2f}%，像是财报或新闻，不是币圈带崩】".format(t["gap1h"] * 100) if t.get("gap1h") is not None and abs(t["gap1h"]) >= 0.03 else ""
        w(f"- {t['inst']} {cn(t['entry_ts'])} 买 {t['entry_px']:.2f} → {cn(t['exit_ts'])} {t['exit_px']:.2f}，{t['reason_out']}，净 {money(t['net'])} U（{t['reason_in']}）{flag}")
    gapped = [t for t in A if t.get("gap1h") is not None and abs(t["gap1h"]) >= 0.03]
    if gapped:
        rest = [t for t in A if t not in gapped]
        w(f"\n去掉收盘后马上跳空的 {len(gapped)} 笔，A 剩 {len(rest)} 笔，合计 {money(sum(t['net'] for t in rest))} U。文档的模块 D 只管财报前 24 小时不开仓，管不到“财报已经出了、价格已经跳空”的情况，建议给 A 加一条：收盘后 1 小时内已经跳空 3% 以上的合约，这次休市不做。")
    w("")
    for nw in s.get("now") or []:
        sm = "，".join(f"{k} 最低 {v:g}" for k, v in nw["st_min"].items() if v is not None)
        rows = "，".join(f"{r['sym']} 最低 {r['min']*100:+.2f}% / 现在 {r['now']*100:+.2f}%" for r in nw["rows"])
        w(f"- 还没结束的休市（{'美股' if nw['market'] == 'US' else '韩股'}，{nw['since']} 收盘，{nw['open']} 开盘）：BTC 最大跌幅 {nw['btc_dd']*100:.2f}%，{sm}，{'有' if nw['shock'] else '没有'}加密冲击。相对 P0：{rows}。还没到 −4%，规则 A 不会买。" if all(r['min'] > -0.04 for r in nw['rows']) else
          f"- 还没结束的休市（{nw['market']}，{nw['since']} 收盘）：BTC 最大跌幅 {nw['btc_dd']*100:.2f}%，{sm}。相对 P0：{rows}。")
    w("")
    F = s.get("F") or {}
    if F:
        w("## 观察 F：英伟达 24 小时跌 5% 以上后，BTC 怎么走\n")
        w(f"事件 {F['after_4h']['n']} 次。之后 4 小时 BTC 平均 {pct(F['after_4h']['mean'])}（上涨占 {pct(F['after_4h']['up'], 0)}），12 小时平均 {pct(F['after_12h']['mean'])}（上涨占 {pct(F['after_12h']['up'], 0)}）。同期所有时段的平均：4 小时 {pct(F['all_4h']['mean'], 3)}，12 小时 {pct(F['all_12h']['mean'], 3)}。只记录，不交易。\n")
    w("## 这次回测和 Muse 实跑的差别\n")
    w("- 用的是欧易数据，Muse 文档写的是币安。欧易的股票合约休市时指数也会动（币安是固定在收盘价），所以 A 的 P0 取的是“收盘那一刻的欧易指数价”。")
    w("- 股票合约 2026 年 2–3 月才上线（海力士 6 月 10 日），A、B、E 的样本都很少，只能看方向，不能下结论。")
    w("- 资金费：用欧易公开的历史资金费文件（2022-01-16 起）加最近 3 个月的接口数据；更早的几笔记为数据缺失（按 0 算）。")
    w("- 每 15 分钟检查一次，用的是 15 分钟 K 线收盘价；C 用 4 小时 K 线，信号出来后按下一根开盘价成交。")
    w("- 模块 D（财报保护）没有测：拿不到财报日期。美股、韩股的节假日按 2026 年交易所日历手工写入。")
    with open(os.path.join(RES, "REPORT.md"), "w") as f:
        f.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
