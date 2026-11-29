# okxbacktest

熬鹰规则模拟盘的回测：按《熬鹰规则模拟盘 · 策略需求文档 v1.0》第 5.2–5.9 节的规则，用欧易公开接口的历史数据跑一遍。不用登录，不用 API Key，不下真单。

## 先看哪里

- `results/REPORT.md`：回测报告（中文）。
- `results/trades_*.csv`：每一笔规则单；`results/shadow_*.csv`：影子单（只记录，不算钱）。
- `results/summary.json`：全部统计数字。

## 文件说明

| 文件 | 作用 |
| --- | --- |
| `scripts/fetch.py` | 从欧易拉 K 线、指数、稳定币和最近 3 个月资金费，存到 `data/` |
| `scripts/fetch_funding.py` | 从欧易历史数据下载服务拉 2022 年以来的资金费 |
| `scripts/backtest.py` | 回测引擎：模块 A、B、C1/C2、E 和观察指标 F |
| `scripts/selftest.py` | 自检：文档 5.11 的四条示例必须算到分毫不差，再用造好的行情检查规则逻辑 |
| `.github/workflows/backtest.yml` | 每次改动 `scripts/` 就在 GitHub 服务器上自动跑 `scripts/run.sh`，结果存回 `results/` |

## 记账口径

每笔名义金额固定（A、C、E 2,000 U，B 1,000 U），手续费每边 0.05%，滑点股票 0.05%、币 0.02%，资金费按欧易历史资金费照实算。每个模块各自一个 10,000 U 账户。
