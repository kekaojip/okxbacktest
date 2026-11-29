"""Checks the backtest engine before it touches real data.

1. The four worked examples in the strategy doc (section 5.11) must come out to the cent.
2. Rule logic on hand-built price paths: C1 shorts a crash, C2 refuses and books a shadow short;
   E waits 24h after the low and takes profit at (H+L)/2; A buys a post-shock discount and exits at the open.
3. Exchange calendar edge cases (US early close, DST switch, KRX exam-day hours).
"""
import math, sys
from datetime import datetime, date, timezone, timedelta
import backtest as bt

fails = 0


def check(name, got, want, tol=0.005):
    global fails
    ok = abs(got - want) <= tol if isinstance(want, (int, float)) else got == want
    print(("OK  " if ok else "FAIL"), name, "got", round(got, 6) if isinstance(got, float) else got, "want", want)
    if not ok:
        fails += 1


# ---------------------------------------------------------------- 1. doc 5.11 examples
fund = bt.Funding({"SKHYNIX": [(10, -0.0005), (20, -0.0005)]}, lambda inst, t: 800.0)
tr = bt.open_trade("A", "A", "SKHYNIX", 1, 0, 765.00, 2000.0, bt.SLIP_STOCK, "example 1")
check("A entry fill", tr["entry_px"], 765.3825, 1e-6)
check("A qty", tr["qty"], 2.613073, 1e-6)
bt.close_trade(tr, 30, 835.00, "time", fund)
check("A exit fill", tr["exit_px"], 834.5825, 1e-6)
check("A gross", tr["gross"], 180.82)
check("A fees", tr["fees"], 2.09)
check("A funding", tr["funding"], 2.09)
check("A net", tr["net"], 180.82)
check("A return %", tr["ret"] * 100, 9.04)

tr = bt.open_trade("B", "B", "SKHYNIX", -1, 0, 873.50, 1000.0, bt.SLIP_STOCK, "example 2")
check("B entry fill", tr["entry_px"], 873.0633, 5e-5)
check("B qty", tr["qty"], 1.145392, 1e-6)
check("B stop", tr["entry_px"] * 1.05, 916.72)
bt.close_trade(tr, 30, 850.00, "close", None)
check("B exit fill", tr["exit_px"], 850.4250, 1e-6)
check("B gross", tr["gross"], 25.93)
check("B fees", tr["fees"], 0.99)
check("B net", tr["net"], 24.94)
check("B return %", tr["ret"] * 100, 2.49)

tr = bt.open_trade("C", "C1", "ETH", -1, 0, 2048.0, 2000.0, bt.SLIP_CRYPTO, "example 3")
check("C entry fill", tr["entry_px"], 2047.5904, 1e-6)
check("C qty", tr["qty"], 0.976758, 1e-6)
bt.close_trade(tr, 30, 2190.0, "channel", None)
check("C exit fill", tr["exit_px"], 2190.4380, 1e-6)
check("C gross", tr["gross"], -139.53)
check("C fees", tr["fees"], 2.07)
check("C net", tr["net"], -141.60)
check("C return %", tr["ret"] * 100, -7.08)

tr = bt.open_trade("E", "E", "SKHYNIX", 1, 0, 745.00, 2000.0, bt.SLIP_STOCK, "example 4")
check("E entry fill", tr["entry_px"], 745.3725, 1e-6)
check("E qty", tr["qty"], 2.683222, 1e-6)
check("E target", (980 + 720) / 2, 850.0)
check("E stop", tr["entry_px"] * 0.90, 670.84)
bt.close_trade(tr, 30, 850.00, "tp", None)
check("E exit fill", tr["exit_px"], 849.5750, 1e-6)
check("E gross", tr["gross"], 279.60)
check("E fees", tr["fees"], 2.14)
check("E net", tr["net"], 277.46)
check("E return %", tr["ret"] * 100, 13.87)

# ---------------------------------------------------------------- 2a. module C on a hand-built crash
t0 = int(datetime(2022, 3, 1, tzinfo=timezone.utc).timestamp() * 1000)
bars, prev = [], 100.0
for i in range(232):
    if i < 200:
        c, hi, lo = 100.0, 100.5, 99.5
    elif i == 200:
        c, hi, lo = 75.0, 100.0, 74.0
    elif i <= 210:
        c, hi, lo = 75.0, 75.5, 74.5
    elif i == 211:
        c, hi, lo = 90.0, 90.5, 75.0
    else:
        c, hi, lo = 90.0, 90.5, 89.5
    bars.append((t0 + i * bt.H4, prev, hi, lo, c))
    prev = c
C, curves = bt.run_C({"ETH": bars}, None)
check("C1 trades", len(C["C1"]), 1)
check("C1 side short", C["C1"][0]["side"] if C["C1"] else None, -1)
check("C1 entry = open after crash bar", C["C1"][0]["entry_raw"] if C["C1"] else None, 75.0)
check("C1 exit = open after breakout", C["C1"][0]["exit_raw"] if C["C1"] else None, 90.0)
check("C2 trades (blocked)", len(C["C2"]), 0)
check("C2 shadow trades", len(C["C2_shadow"]), 1)
check("C2 shadow net == C1 net", C["C2_shadow"][0]["net"] if C["C2_shadow"] else None, C["C1"][0]["net"] if C["C1"] else None, 1e-9)
check("C2 equity flat", curves["C2"][-1][1], 10000.0, 1e-9)
check("C1 equity = 10000 + net", curves["C1"][-1][1], 10000.0 + C["C1"][0]["net"], 1e-6)

# ---------------------------------------------------------------- 2b. module E on a hand-built drawdown
start = int(datetime(2026, 5, 1, tzinfo=timezone.utc).timestamp() * 1000)
b15, p = [], 100.0
n_flat = 31 * 96
for i in range(n_flat + 96 * 8):
    t = start + i * bt.M15
    if i < n_flat:
        o = c = 100.0
        hi, lo = 100.2, 99.8
    elif i < n_flat + 96:            # one-day slide to 75, low 74 in the last hour
        k = i - n_flat
        c = 100.0 - 25.0 * (k + 1) / 96
        o = p
        hi, lo = max(o, c) + 0.05, min(o, c) - 0.05
        if k >= 92:
            lo = 74.0
    elif i < n_flat + 96 * 3:        # two quiet days, no new low
        o, c = p, 77.0
        hi, lo = 77.2, 76.8
    else:                            # recovery to 92
        k = i - (n_flat + 96 * 3)
        c = min(92.0, 77.0 + 0.05 * (k + 1))
        o = p
        hi, lo = max(o, c) + 0.02, min(o, c) - 0.02
    b15.append((t, o, hi, lo, c))
    p = c
eq = {"MU": bt.Series(b15)}
E, E_sh, skipped = bt.run_E(eq, None)
check("E trades", len(E), 1)
if E:
    e = E[0]
    H, L = e["H"], e["L"]
    check("E H", H, 100.2, 1e-9)
    check("E L", L, 74.0, 1e-9)
    t_low_bar = (start + (n_flat + 92) * bt.M15) // bt.H4 * bt.H4
    check("E waits 6 closed 4H bars after the low", e["entry_ts"], t_low_bar + 7 * bt.H4)
    check("E exit reason", e["reason_out"].startswith("止盈"), True)
    check("E exit price >= target", e["exit_raw"] >= (H + L) / 2, True)
check("E shadow trades", len(E_sh), 1)
if E_sh:
    check("E shadow enters at first 4H close <= 0.8H", E_sh[0]["entry_raw"] <= 0.8 * 100.2, True)
    check("E shadow enters before the rule trade", E_sh[0]["entry_ts"] < E[0]["entry_ts"] if E else False, True)

# ---------------------------------------------------------------- 2c. module A on a hand-built weekend shock
fri = date(2026, 5, 8)
o_fri, c_fri = bt.us_session(fri)
o_mon, c_mon = bt.us_session(date(2026, 5, 11))
t_start = c_fri - 2 * bt.D1
t_end = c_mon + bt.D1
nv, ix, btc, usdc, usd1 = [], [], [], [], []
t = t_start
while t < t_end:
    if t < c_fri:
        px = 200.0
    elif t < c_fri + 20 * bt.H1:
        px = 200.0
    elif t < c_fri + 40 * bt.H1:
        px = 188.0                    # -6%: discounted while BTC panics
    elif t < o_mon:
        px = 190.0                    # still -5% after BTC calms down
    else:
        px = 196.0                    # Monday: back up, but below P0
    nv.append((t, px, px, px, px))
    usdc.append((t, 1.0, 1.0, 1.0, 1.0))
    usd1.append((t, 1.0, 1.0, 1.0, 1.0))
    t += bt.M15
t = t_start // bt.H1 * bt.H1
while t < t_end:
    if t < c_fri + 10 * bt.H1:
        b = (t, 60000.0, 60000.0, 60000.0, 60000.0)
    elif t < c_fri + 14 * bt.H1:
        b = (t, 60000.0, 60000.0, 56000.0, 56500.0)   # -6.7% from the closure high
    else:
        b = (t, 57000.0, 57500.0, 56800.0, 57000.0)   # no new low afterwards
    btc.append(b)
    t += bt.H1
t = t_start // bt.M30 * bt.M30
while t < t_end:
    ix.append((t, 200.0, 200.0, 200.0, 200.0))
    t += bt.M30
eqA = {"NVDA": bt.Series(nv)}
idxA = {"NVDA": {b[0]: b for b in ix}}
A, A_sh, A_ev = bt.run_A(eqA, idxA, btc, {"USDC": usdc, "USD1": usd1}, None)
check("A trades", len(A), 1)
if A:
    a = A[0]
    check("A buys at the discount", a["entry_raw"], 188.0)
    check("A entry after the shock ended", a["entry_ts"] > c_fri + 14 * bt.H1, True)
    check("A exit 30 min after Monday open", a["exit_ts"], o_mon + bt.M30)
    check("A exit price", a["exit_raw"], 196.0)
check("A control shadows (none: there was a shock)", len(A_sh), 0)
shock = [e for e in A_ev if e["shock"]]
check("A shock closures", len(shock), 1)

# ---------------------------------------------------------------- 3. calendars
o, c = bt.us_session(date(2026, 11, 27))
check("US early close 11/27 13:00 ET = 18:00 UTC", datetime.fromtimestamp(c / 1000, timezone.utc).hour, 18)
check("US Thanksgiving closed", bt.us_session(date(2026, 11, 26)), None)
o, c = bt.us_session(date(2026, 3, 6))
check("US open before DST 14:30 UTC", datetime.fromtimestamp(o / 1000, timezone.utc).hour * 60 + datetime.fromtimestamp(o / 1000, timezone.utc).minute, 14 * 60 + 30)
o, c = bt.us_session(date(2026, 3, 9))
check("US open after DST 13:30 UTC", datetime.fromtimestamp(o / 1000, timezone.utc).hour * 60 + datetime.fromtimestamp(o / 1000, timezone.utc).minute, 13 * 60 + 30)
o, c = bt.kr_session(date(2026, 11, 19))
check("KRX exam day opens 10:00 KST = 01:00 UTC", datetime.fromtimestamp(o / 1000, timezone.utc).hour, 1)
check("KRX Chuseok closed", bt.kr_session(date(2026, 9, 24)), None)

print("\nfailures:", fails)
sys.exit(1 if fails else 0)
