# OKX probe

host = https://www.okx.com

- https://www.okx.com: 200 {"code":"0","data":[{"ts":"1795942522112"}],"msg":""}
- https://aws.okx.com: -1 URLError(gaierror(-5, 'No address associated with hostname'))
- https://my.okx.com: 200 {"code":"0","data":[{"ts":"1795942522417"}],"msg":""}
- https://okx.com: 200 {"code":"0","data":[{"ts":"1795942523033"}],"msg":""}

SWAP count = 554; keys = ['alias', 'auctionEndTime', 'baseCcy', 'category', 'contTdSwTime', 'ctMult', 'ctType', 'ctVal', 'ctValCcy', 'expTime', 'floatPxLmtPct', 'freq', 'futureSettlement', 'groupId', 'initPxLmtPct', 'instCategory', 'instFamily', 'instId', 'instIdCode', 'instType', 'lever', 'listTime', 'longPosRemainingQuota', 'lotSz', 'maxIcebergSz', 'maxLmtAmt', 'maxLmtSz', 'maxMktAmt', 'maxMktSz', 'maxPlatOICoinLmt', 'maxPlatOILmt', 'maxPxLmtPct', 'maxStopSz', 'maxTriggerSz', 'maxTwapSz', 'method', 'minSz', 'openType', 'optType', 'posLmtAmt', 'posLmtPct', 'preMktSwTime', 'quoteCcy', 'rpiMinLevel', 'rpiMinPxBand', 'ruleType', 'seriesId', 'settleCcy', 'shortPosRemainingQuota', 'state', 'stk', 'tickSz', 'tradeQuoteCcyList', 'uly', 'upcChg']

## equity-like swaps
- AAPL-USDT-SWAP uly=AAPL-USDT fam=AAPL-USDT ctVal=1 AAPL list=2026-03-04 08:15 state=live cat=3
- AMD-USDT-SWAP uly=AMD-USDT fam=AMD-USDT ctVal=1 AMD list=2026-03-11 10:00 state=live cat=3
- AMZN-USDT-SWAP uly=AMZN-USDT fam=AMZN-USDT ctVal=1 AMZN list=2026-02-26 07:30 state=live cat=3
- AVGO-USDT-SWAP uly=AVGO-USDT fam=AVGO-USDT ctVal=1 AVGO list=2026-04-29 06:00 state=live cat=3
- COIN-USDT-SWAP uly=COIN-USDT fam=COIN-USDT ctVal=1 COIN list=2026-02-26 07:45 state=live cat=3
- CRCL-USDT-SWAP uly=CRCL-USDT fam=CRCL-USDT ctVal=1 CRCL list=2026-02-26 08:00 state=live cat=3
- GOOGL-USDT-SWAP uly=GOOGL-USDT fam=GOOGL-USDT ctVal=1 GOOGL list=2026-03-04 07:45 state=live cat=3
- HOOD-USDT-SWAP uly=HOOD-USDT fam=HOOD-USDT ctVal=1 HOOD list=2026-02-25 07:00 state=live cat=3
- INTC-USDT-SWAP uly=INTC-USDT fam=INTC-USDT ctVal=1 INTC list=2026-02-26 07:00 state=live cat=3
- META-USDT-SWAP uly=META-USDT fam=META-USDT ctVal=1 META list=2026-03-04 08:30 state=live cat=3
- MSFT-USDT-SWAP uly=MSFT-USDT fam=MSFT-USDT ctVal=1 MSFT list=2026-03-04 08:00 state=live cat=3
- MSTR-USDT-SWAP uly=MSTR-USDT fam=MSTR-USDT ctVal=1 MSTR list=2026-02-25 10:00 state=live cat=3
- MU-USDT-SWAP uly=MU-USDT fam=MU-USDT ctVal=1 MU list=2026-03-04 07:15 state=live cat=3
- NVDA-USDT-SWAP uly=NVDA-USDT fam=NVDA-USDT ctVal=1 NVDA list=2026-03-04 07:00 state=live cat=3
- QQQ-USDT-SWAP uly=QQQ-USDT fam=QQQ-USDT ctVal=1 QQQ list=2026-03-04 08:45 state=live cat=3
- SAMSUNG-USDT-SWAP uly=SAMSUNG-USDT fam=SAMSUNG-USDT ctVal=1 SAMSUNG list=2026-06-10 05:45 state=live cat=3
- SKHYNIX-USDT-SWAP uly=SKHYNIX-USDT fam=SKHYNIX-USDT ctVal=1 SKHYNIX list=2026-06-10 05:50 state=live cat=3
- SNDK-USDT-SWAP uly=SNDK-USDT fam=SNDK-USDT ctVal=1 SNDK list=2026-03-04 07:30 state=live cat=3
- SPY-USDT-SWAP uly=SPY-USDT fam=SPY-USDT ctVal=1 SPY list=2026-03-04 09:00 state=live cat=3
- TSLA-USDT-SWAP uly=TSLA-USDT fam=TSLA-USDT ctVal=1 TSLA list=2026-02-25 09:00 state=live cat=3
- TSM-USDT-SWAP uly=TSM-USDT fam=TSM-USDT ctVal=1 TSM list=2026-03-11 10:00 state=live cat=3

instCategory counts: {'1': 304, '3': 241, '4': 9}

## coin swaps
- BTC-USDT-SWAP: yes list=2019-11-12 11:16 ctVal=0.01
- ETH-USDT-SWAP: yes list=2019-11-12 11:16 ctVal=0.1
- SOL-USDT-SWAP: yes list=2021-01-22 07:00 ctVal=1
- BNB-USDT-SWAP: yes list=2022-12-23 06:53 ctVal=0.01
- XRP-USDT-SWAP: yes list=2019-11-12 11:16 ctVal=100
- DOGE-USDT-SWAP: yes list=2020-04-21 10:12 ctVal=1000

swaps with instCategory != 1: ['ANTHROPIC-USDT-SWAP', 'AAOI-USDT-SWAP', 'AAPL-USDT-SWAP', 'ABBV-USDT-SWAP', 'ACN-USDT-SWAP', 'ADBE-USDT-SWAP', 'ADI-USDT-SWAP', 'AEHR-USDT-SWAP', 'AGPU-USDT-SWAP', 'ALAB-USDT-SWAP', 'AMAT-USDT-SWAP', 'AMC-USDT-SWAP', 'AMD-USDT-SWAP', 'AMDL-USDT-SWAP', 'AMGN-USDT-SWAP', 'AMZN-USDT-SWAP', 'APLD-USDT-SWAP', 'APP-USDT-SWAP', 'ARM-USDT-SWAP', 'ASML-USDT-SWAP', 'ASTS-USDT-SWAP', 'AVGO-USDT-SWAP', 'AXTI-USDT-SWAP', 'BAC-USDT-SWAP', 'BB-USDT-SWAP', 'BE-USDT-SWAP', 'BIDU-USDT-SWAP', 'BMNR-USDT-SWAP', 'BOT-USDT-SWAP', 'BRKB-USDT-SWAP', 'BSP-USDT-SWAP', 'BWET-USDT-SWAP', 'BX-USDT-SWAP', 'BZ-USDT-SWAP', 'CBRS-USDT-SWAP', 'CEG-USDT-SWAP', 'CGNX-USDT-SWAP', 'CIEN-USDT-SWAP', 'CL-USDT-SWAP', 'COHR-USDT-SWAP', 'COIN-USDT-SWAP', 'COST-USDT-SWAP', 'CRCL-USDT-SWAP', 'CRDO-USDT-SWAP', 'CRM-USDT-SWAP', 'CRML-USDT-SWAP', 'CRWV-USDT-SWAP', 'CRWD-USDT-SWAP', 'CSCO-USDT-SWAP', 'CSOPSKHYNIX2L-USDT-SWAP', 'CSOPSAMSUNG2L-USDT-SWAP', 'CVNA-USDT-SWAP', 'CXMT-USDT-SWAP', 'CYPH-USDT-SWAP', 'DDOG-USDT-SWAP', 'DELL-USDT-SWAP', 'DJT-USDT-SWAP', 'DKNG-USDT-SWAP', 'DRAM-USDT-SWAP', 'EIDO-USDT-SWAP', 'EWJ-USDT-SWAP', 'EWY-USDT-SWAP', 'EWZ-USDT-SWAP', 'EWZS-USDT-SWAP', 'FLEX-USDT-SWAP', 'FLNC-USDT-SWAP', 'FLY-USDT-SWAP', 'FWDI-USDT-SWAP', 'GE-USDT-SWAP', 'GEV-USDT-SWAP', 'GIGADEV-USDT-SWAP', 'GILD-USDT-SWAP', 'GLW-USDT-SWAP', 'GME-USDT-SWAP', 'GOOGL-USDT-SWAP', 'GPRO-USDT-SWAP', 'GS-USDT-SWAP', 'GTLB-USDT-SWAP', 'H100-USDT-SWAP', 'HANMI-USDT-SWAP', 'HIMS-USDT-SWAP', 'HOOD-USDT-SWAP', 'HPE-USDT-SWAP', 'HUT-USDT-SWAP', 'HYUNDAI-USDT-SWAP', 'IBKR-USDT-SWAP', 'IBM-USDT-SWAP', 'INFQ-USDT-SWAP', 'INTC-USDT-SWAP', 'INTW-USDT-SWAP', 'IONQ-USDT-SWAP', 'IREN-USDT-SWAP', 'ISRG-USDT-SWAP', 'IWM-USDT-SWAP', 'JD-USDT-SWAP', 'JNJ-USDT-SWAP', 'JP225-USDT-SWAP', 'JPM-USDT-SWAP', 'KIOXIA-USDT-SWAP', 'KLAC-USDT-SWAP', 'KO-USDT-SWAP', 'KORU-USDT-SWAP', 'KR200-USDT-SWAP', 'KSTR-USDT-SWAP', 'KUAISHOU-USDT-SWAP', 'KWEB-USDT-SWAP', 'LGELECTRONICS-USDT-SWAP', 'LITE-USDT-SWAP', 'LLY-USDT-SWAP', 'LRCX-USDT-SWAP', 'LUNR-USDT-SWAP', 'LYTE-USDT-SWAP', 'MARA-USDT-SWAP', 'MCD-USDT-SWAP', 'MEITUAN-USDT-SWAP', 'MELI-USDT-SWAP', 'META-USDT-SWAP', 'MINIMAX-USDT-SWAP', 'MOONSHOT-USDT-SWAP', 'MP-USDT-SWAP', 'MPWR-USDT-SWAP', 'MRK-USDT-SWAP', 'MRNA-USDT-SWAP', 'MRVL-USDT-SWAP', 'MSFT-USDT-SWAP', 'MSTR-USDT-SWAP', 'MSTU-USDT-SWAP', 'MU-USDT-SWAP', 'MURATA-USDT-SWAP', 'MUU-USDT-SWAP', 'MVLL-USDT-SWAP', 'NAVER-USDT-SWAP', 'NBIS-USDT-SWAP', 'NET-USDT-SWAP', 'NFLX-USDT-SWAP', 'NG-USDT-SWAP', 'NKE-USDT-SWAP', 'NOK-USDT-SWAP', 'NOW-USDT-SWAP', 'NVDA-USDT-SWAP', 'NVDL-USDT-SWAP', 'NVO-USDT-SWAP', 'OKLO-USDT-SWAP', 'OKTA-USDT-SWAP', 'ON-USDT-SWAP', 'ONDS-USDT-SWAP', 'OPENAI-USDT-SWAP', 'ORCL-USDT-SWAP', 'OSCR-USDT-SWAP', 'OURA-USDT-SWAP', 'OUST-USDT-SWAP', 'OXY-USDT-SWAP', 'PANW-USDT-SWAP', 'PDD-USDT-SWAP', 'PENG-USDT-SWAP', 'PEP-USDT-SWAP', 'PFE-USDT-SWAP', 'PLTR-USDT-SWAP', 'POET-USDT-SWAP', 'POPMART-USDT-SWAP', 'PURR-USDT-SWAP', 'PYPL-USDT-SWAP', 'QCOM-USDT-SWAP', 'QNT-USDT-SWAP', 'QQQ-USDT-SWAP', 'RAM-USDT-SWAP', 'RDDT-USDT-SWAP', 'RDW-USDT-SWAP', 'RIOT-USDT-SWAP', 'RIVN-USDT-SWAP', 'RKLB-USDT-SWAP', 'ROK-USDT-SWAP', 'RUM-USDT-SWAP', 'SAMSUNG-USDT-SWAP', 'SECZ-USDT-SWAP', 'SHAZ-USDT-SWAP', 'SHEIN-USDT-SWAP', 'SHLD-USDT-SWAP', 'SHOP-USDT-SWAP', 'SIMO-USDT-SWAP', 'SKDD-USDT-SWAP', 'SKHYNIX-USDT-SWAP', 'SKHY-USDT-SWAP', 'SKUU-USDT-SWAP', 'SMCI-USDT-SWAP', 'SMH-USDT-SWAP', 'SMR-USDT-SWAP', 'SNDK-USDT-SWAP', 'SNOW-USDT-SWAP', 'SNXX-USDT-SWAP', 'SOFTBANK-USDT-SWAP', 'SOFI-USDT-SWAP', 'SONY-USDT-SWAP', 'SOXL-USDT-SWAP', 'SOXS-USDT-SWAP', 'SOXX-USDT-SWAP', 'SPCX-USDT-SWAP', 'SPCH-USDT-SWAP', 'SPY-USDT-SWAP', 'SQQQ-USDT-SWAP']

## spot stable pairs
['USDC-PLN', 'USDC-SGD', 'USDC-AUD', 'USDC-AED', 'USDC-BRL', 'USDC-EUR', 'USDC-TRY', 'PYUSD-USDT', 'RLUSD-USDT', 'USDC-USDT', 'USD1-USDT', 'BTC-USDC', 'ETH-USDC', 'OKB-USDC', 'SOL-USDC', 'DOGE-USDC', 'XRP-USDC', 'BCH-USDC', 'DOOD-USDC', 'ZEC-USDC', '1INCH-USDC', '2Z-USDC', 'A-USDC', 'AAVE-USDC', 'ACE-USDC', 'ACH-USDC', 'ADA-USDC', 'AERO-USDC', 'AEVO-USDC', 'AGLD-USDC', 'AI-USDC', 'AIXBT-USDC', 'ALGO-USDC', 'ALLO-USDC', 'ANIME-USDC', 'APE-USDC', 'API3-USDC', 'APT-USDC', 'AR-USDC', 'ARB-USDC', 'ARG-USDC', 'ARKM-USDC', 'ASP-USDC', 'ASTR-USDC', 'ASTER-USDC', 'ATH-USDC', 'ATOM-USDC', 'AUCTION-USDC', 'AVAX-USDC', 'AVNT-USDC', 'AXS-USDC', 'BABYDOGE-USDC', 'BABY-USDC', 'BAND-USDC', 'BANANA-USDC', 'BARD-USDC', 'BASED-USDC', 'BAT-USDC', 'BERA-USDC', 'BICO-USDC', 'BIGTIME-USDC', 'BIO-USDC', 'BLUR-USDC', 'BNB-USDC', 'BNT-USDC', 'BOME-USDC', 'BONK-USDC', 'BREV-USDC', 'CARDS-USDC', 'CATI-USDC', 'CAT-USDC', 'CC-USDC', 'CELO-USDC', 'CELR-USDC', 'CETUS-USDC', 'CFG-USDC', 'CFX-USDC', 'CHIP-USDC', 'CHZ-USDC', 'CITY-USDC', 'COMP-USDC', 'CORE-USDC', 'CP-USDC', 'CRO-USDC', 'CRV-USDC', 'CSPR-USDC', 'CT-USDC', 'CTC-USDC', 'CVC-USDC', 'CVX-USDC', 'DASH-USDC', 'DEGEN-USDC', 'DGB-USDC', 'DOGS-USDC', 'DOS-USDC', 'DOT-USDC', 'DYDX-USDC', 'EDGE-USDC', 'EGLD-USDC', 'EIGEN-USDC', 'ENA-USDC', 'ENJ-USDC', 'ENS-USDC', 'ETC-USDC', 'ETHFI-USDC', 'ETHW-USDC', 'EURC-USDC', 'FET-USDC', 'FIL-USDC', 'FLOW-USDC', 'FLOKI-USDC', 'FLR-USDC', 'FLUID-USDC', 'FOGO-USDC', 'G-USDC', 'GALA-USDC', 'GAS-USDC', 'GLM-USDC', 'GMT-USDC', 'GOAT-USDC', 'GRASS-USDC', 'GRT-USDC', 'GRVT-USDC', 'HBAR-USDC', 'HMSTR-USDC', 'HUMA-USDC', 'HYPE-USDC', 'ICP-USDC', 'ID-USDC', 'ILV-USDC', 'IMX-USDC', 'INJ-USDC', 'IOST-USDC', 'IOTA-USDC', 'DATA-USDC', 'IRYS-USDC', 'JOE-USDC', 'JTO-USDC', 'JUP-USDC', 'KAIA-USDC', 'KAITO-USDC', 'KAT-USDC', 'KITE-USDC', 'KMNO-USDC', 'KNC-USDC', 'KSM-USDC', 'LAT-USDC', 'LAYER-USDC', 'LDO-USDC', 'LEO-USDC', 'LINK-USDC', 'LINEA-USDC', 'LIT-USDC', 'LPT-USDC', 'LQTY-USDC', 'LRC-USDC', 'LSK-USDC', 'LTC-USDC', 'LUNA-USDC', 'MAGIC-USDC', 'MANA-USDC', 'MASK-USDC', 'ME-USDC', 'MEGA-USDC', 'MEME-USDC', 'MENGO-USDC', 'MERL-USDC', 'METIS-USDC', 'MEW-USDC', 'MINA-USDC', 'MMT-USDC', 'MON-USDC', 'MOODENG-USDC', 'MORPHO-USDC', 'MOVE-USDC', 'NAVX-USDC', 'NEAR-USDC', 'NEIRO-USDC', 'NEO-USDC', 'NES-USDC', 'NIGHT-USDC', 'NMR-USDC', 'NOT-USDC', 'OFC-USDC', 'OL-USDC', 'OMI-USDC', 'ONDO-USDC', 'ONE-USDC', 'ONT-USDC', 'OP-USDC', 'ORBS-USDC', 'ORDI-USDC', 'PARTI-USDC', 'PENGU-USDC', 'PENDLE-USDC', 'PEOPLE-USDC', 'PEPE-USDC', 'PI-USDC', 'PNUT-USDC', 'POL-USDC', 'POR-USDC', 'PROVE-USDC', 'PROMPT-USDC', 'PROS-USDC', 'PUMP-USDC', 'PYTH-USDC', 'QTUM-USDC', 'RAY-USDC', 'RE-USDC', 'RENDER-USDC', 'RESOLV-USDC', 'ROBO-USDC', 'RON-USDC', 'RPL-USDC', 'RSR-USDC', 'RVN-USDC', 'S-USDC', 'SAFE-USDC', 'SAHARA-USDC', 'SAND-USDC', 'SATS-USDC', 'SCR-USDC', 'SEI-USDC', 'SENT-USDC', 'SHIB-USDC', 'SKL-USDC', 'SKY-USDC', 'SLX-USDC', 'SNT-USDC', 'SNX-USDC', 'SONIC-USDC', 'SOPH-USDC', 'SPACE-USDC', 'SPK-USDC', 'SPURS-USDC', 'SSV-USDC', 'STRK-USDC', 'STX-USDC', 'SUI-USDC', 'SUSHI-USDC', 'SWFTC-USDC', 'T-USDC', 'TAO-USDC', 'THETA-USDC', 'TIA-USDC', 'TNSR-USDC', 'GRAM-USDC', 'TOSHI-USDC', 'TRA-USDC', 'TRB-USDC', 'TRUMP-USDC', 'TRX-USDC', 'TURBO-USDC', 'UMA-USDC', 'UNI-USDC', 'VELO-USDC', 'VIRTUAL-USDC', 'W-USDC', 'WAXP-USDC', 'WCT-USDC', 'WIF-USDC', 'WIN-USDC', 'WLD-USDC', 'WLFI-USDC', 'WOO-USDC', 'XAAPL-USDC', 'XAMD-USDC', 'XAMZN-USDC', 'XANT-USDC', 'XASML-USDC', 'XAVGO-USDC', 'XBSP-USDC', 'XCBRS-USDC', 'XCH-USDC', 'XCOIN-USDC', 'XCRCL-USDC', 'XCRWV-USDC', 'XDP-USDC', 'XEWY-USDC', 'XGOOGL-USDC', 'XHOOD-USDC', 'XINTC-USDC', 'XIREN-USDC', 'XLITE-USDC', 'XLM-USDC', 'XMETA-USDC', 'XMRVL-USDC', 'XMSTR-USDC', 'XMU-USDC', 'XNBIS-USDC', 'XNFLX-USDC', 'XNVDA-USDC', 'XORCL-USDC', 'XPL-USDC', 'XQQQ-USDC', 'XSKHY-USDC', 'XSNDK-USDC', 'XSOXL-USDC', 'XSPY-USDC', 'XSPCX-USDC', 'XTSLA-USDC', 'XTTWO-USDC', 'XTZ-USDC', 'XWDC-USDC', 'YB-USDC', 'YFI-USDC', 'YGG-USDC', 'ZAMA-USDC', 'ZBCN-USDC', 'ZEN-USDC', 'ZENT-USDC', 'ZETA-USDC', 'ZIL-USDC', 'ZK-USDC', 'ZORA-USDC', 'ZRO-USDC', 'ZRX-USDC']

## candle tests
```
{
 "btc_4h_hist_limit300_2023": {
  "n": 300,
  "first": [
   "1672516800000",
   "16571.9",
   "16576.4",
   "16470.1",
   "16544.8"
  ],
  "last": [
   "1668211200000",
   "17072.3",
   "17118.2",
   "16774.9",
   "16910.1"
  ],
  "code": "0",
  "msg": ""
 },
 "btc_4h_hist_2021": {
  "n": 100,
  "first": [
   "1609444800000",
   "28899",
   "29178.9",
   "28773",
   "28918.5"
  ],
  "last": [
   "1608019200000",
   "19197.3",
   "19356.5",
   "19071.8",
   "19288.3"
  ]
 },
 "btc_4h_latest": [
  [
   "1795939200000",
   "59350.1",
   "59350.1",
   "58350.6",
   "58720.1",
   "1153849.49",
   "11538.4949",
   "678033436.4782",
   "0"
  ],
  [
   "1795924800000",
   "59262.1",
   "59630.5",
   "59232",
   "59350.2",
   "560676.18",
   "5606.7618",
   "333321741.17661",
   "1"
  ],
  [
   "1795910400000",
   "59344.2",
   "59401.5",
   "59102.7",
   "59262.1",
   "453991.51",
   "4539.9151",
   "268997173.06924",
   "1"
  ]
 ],
 "btc_1h_latest": [
  [
   "1795939200000",
   "59350.1",
   "59350.1",
   "58350.6",
   "58720.1",
   "1153849.49",
   "11538.4949",
   "678033436.4782",
   "0"
  ],
  [
   "1795935600000",
   "59439.9",
   "59630.5",
   "59302.7",
   "59350.2",
   "151208.31",
   "1512.0831",
   "89899325.98778",
   "1"
  ],
  [
   "1795932000000",
   "59544.8",
   "59590",
   "59422.4",
   "59440",
   "130374.15",
   "1303.7415",
   "77565891.49975",
   "1"
  ]
 ],
 "BTC_4h_2023": {
  "n": 100,
  "last": [
   "1671091200000",
   "17691"
  ],
  "code": "0"
 },
 "ETH_4h_2023": {
  "n": 100,
  "last": [
   "1671091200000",
   "1287"
  ],
  "code": "0"
 },
 "SOL_4h_2023": {
  "n": 100,
  "last": [
   "1671091200000",
   "14.14"
  ],
  "code": "0"
 },
 "BNB_4h_2023": {
  "n": 53,
  "last": [
   "1671768000000",
   "252.74"
  ],
  "code": "0"
 },
 "XRP_4h_2023": {
  "n": 100,
  "last": [
   "1671091200000",
   "0.38086"
  ],
  "code": "0"
 },
 "DOGE_4h_2023": {
  "n": 100,
  "last": [
   "1671091200000",
   "0.08765"
  ],
  "code": "0"
 }
}
```

## funding
```
{
 "btc_hist_n": 285,
 "btc_hist_newest": {
  "formulaType": "withRate",
  "fundingRate": "0.0000081572755895",
  "fundingTime": "1795939200000",
  "instId": "BTC-USDT-SWAP",
  "instType": "SWAP",
  "method": "current_period",
  "realizedRate": "0.0000081572755895"
 },
 "btc_hist_oldest_time": "2026-08-26 16:00",
 "btc_hist_page2_n": 0,
 "btc_hist_page2_oldest": null,
 "btc_hist_2024_n": 0,
 "btc_hist_2024_msg": "",
 "btc_current": [
  {
   "formulaType": "withRate",
   "fundingRate": "0.0000017664543287",
   "fundingTime": "1795968000000",
   "impactValue": "20000.0000000000000000",
   "instId": "BTC-USDT-SWAP",
   "instType": "SWAP",
   "interestRate": "0.0001000000000000",
   "maxFundingRate": "0.00375",
   "method": "current_period",
   "minFundingRate": "-0.00375",
   "nextFundingRate": "",
   "nextFundingTime": "1795996800000",
   "premium": "-0.0006118728518733",
   "prevFundingTime": "1795939200000",
   "settFundingRate": "0.0000081572755895",
   "settState": "settled",
   "ts": "1795942503768"
  }
 ]
}
```

## NVDA-USDT-SWAP
near_listing: [['2026-03-07 06:30', '175.27', '175.99', '175.27', '175.48'], ['2026-03-07 06:00', '176.21', '176.25', '175.24', '175.24'], ['2026-03-07 05:30', '176.55', '176.65', '176.19', '176.19'], ['2026-03-07 05:00', '177.06', '177.06', '176.45', '176.55'], ['2026-03-07 04:30', '176.65', '177.24', '176.54', '177.07']]
funding_now: [{"formulaType": "withRate", "fundingRate": "0.0000000000000000", "fundingTime": "1795968000000", "impactValue": "10000.0000000000000000", "instId": "NVDA-USDT-SWAP", "instType": "SWAP", "interestRate": "0.0000000000000000", "maxFundingRate": "0.01", "method": "current_period", "minFundingRate": "-0.01", "nextFundingRate": "", "nextFundingTime": "1795996800000", "premium": "-0.0006022483940043", "prevFundingTime": "1795939200000", "settFundingRate": "0.0002133449232180", "settState": "settled", "ts": "1795942504939"}]
funding_hist: [{'t': '2026-11-29 08:00', 'r': '0.000213344923218'}, {'t': '2026-11-29 00:00', 'r': '0'}, {'t': '2026-11-28 16:00', 'r': '0'}, {'t': '2026-11-28 08:00', 'r': '0'}, {'t': '2026-11-28 00:00', 'r': '0'}, {'t': '2026-11-27 16:00', 'r': '0.0002740874554093'}, {'t': '2026-11-27 08:00', 'r': '0.0002478787083888'}, {'t': '2026-11-27 00:00', 'r': '0'}, {'t': '2026-11-26 16:00', 'r': '0'}, {'t': '2026-11-26 08:00', 'r': '-0.0000231097245711'}, {'t': '2026-11-26 00:00', 'r': '0.0000976025450889'}, {'t': '2026-11-25 16:00', 'r': '0'}, {'t': '2026-11-25 08:00', 'r': '0'}, {'t': '2026-11-25 00:00', 'r': '0'}, {'t': '2026-11-24 16:00', 'r': '0'}, {'t': '2026-11-24 08:00', 'r': '0'}, {'t': '2026-11-24 00:00', 'r': '0'}, {'t': '2026-11-23 16:00', 'r': '0'}, {'t': '2026-11-23 08:00', 'r': '0.0003293842615'}, {'t': '2026-11-23 00:00', 'r': '0.0003610661840765'}]
last 30m (time, o, h, l, c) vs index:
index_NVDA-USDT: code=0 msg= n=100
  2026-11-29 08:30 last o=149.19 h=149.69 l=149.03 c=149.32 | index c=149.44
  2026-11-29 08:00 last o=150.08 h=150.2 l=147.79 c=149.18 | index c=149.68
  2026-11-29 07:30 last o=150.38 h=150.56 l=149.91 c=150.08 | index c=150.25
  2026-11-29 07:00 last o=150.31 h=150.4 l=150.04 c=150.4 | index c=150.3
  2026-11-29 06:30 last o=150.05 h=150.67 l=149.88 c=150.32 | index c=150.26
  2026-11-29 06:00 last o=150.32 h=150.7 l=149.89 c=150.04 | index c=150.05
  2026-11-29 05:30 last o=149.3 h=150.69 l=149.23 c=150.32 | index c=149.81
  2026-11-29 05:00 last o=149.36 h=149.67 l=149.3 c=149.3 | index c=149.39
  2026-11-29 04:30 last o=149.09 h=149.58 l=149.05 c=149.35 | index c=149.28
  2026-11-29 04:00 last o=149.42 h=149.45 l=149.02 c=149.09 | index c=149.16
  2026-11-29 03:30 last o=148.96 h=149.66 l=148.86 c=149.41 | index c=149.16
  2026-11-29 03:00 last o=148.99 h=149.38 l=148.87 c=148.96 | index c=148.97
  2026-11-29 02:30 last o=148.7 h=149.24 l=148.35 c=148.98 | index c=148.78
  2026-11-29 02:00 last o=148.43 h=148.92 l=148.33 c=148.7 | index c=148.57
  2026-11-29 01:30 last o=148.09 h=148.45 l=148.08 c=148.43 | index c=148.25
  2026-11-29 01:00 last o=148.29 h=148.29 l=148 c=148.09 | index c=148.1
  2026-11-29 00:30 last o=148.07 h=148.29 l=148.03 c=148.29 | index c=148.18
  2026-11-29 00:00 last o=148.33 h=148.37 l=148 c=148.07 | index c=148.21
  2026-11-28 23:30 last o=148.32 h=148.5 l=148.2 c=148.32 | index c=148.31
  2026-11-28 23:00 last o=148.32 h=148.43 l=148.25 c=148.32 | index c=148.33
  2026-11-28 22:30 last o=148.17 h=148.39 l=148.16 c=148.33 | index c=148.28
  2026-11-28 22:00 last o=148.23 h=148.42 l=148.11 c=148.15 | index c=148.15
  2026-11-28 21:30 last o=148.24 h=148.25 l=147.96 c=148.23 | index c=148.17
  2026-11-28 21:00 last o=148.31 h=148.36 l=148.14 c=148.24 | index c=148.22
  2026-11-28 20:30 last o=148.33 h=148.33 l=148.14 c=148.31 | index c=148.26
  2026-11-28 20:00 last o=148.34 h=148.57 l=148.27 c=148.33 | index c=148.35
  2026-11-28 19:30 last o=148.35 h=148.44 l=148.21 c=148.33 | index c=148.28
  2026-11-28 19:00 last o=148.37 h=148.44 l=148.25 c=148.35 | index c=148.28
  2026-11-28 18:30 last o=147.96 h=148.46 l=147.96 c=148.37 | index c=148.16
  2026-11-28 18:00 last o=147.88 h=148.02 l=147.75 c=147.97 | index c=147.89
  2026-11-28 17:30 last o=147.99 h=148.03 l=147.71 c=147.89 | index c=147.88
  2026-11-28 17:00 last o=147.97 h=148.21 l=147.9 c=147.99 | index c=147.98
  2026-11-28 16:30 last o=147.69 h=148.19 l=147.61 c=147.98 | index c=147.88
  2026-11-28 16:00 last o=147.95 h=148.07 l=147.69 c=147.7 | index c=147.78
  2026-11-28 15:30 last o=147.87 h=148.17 l=147.69 c=147.95 | index c=147.86
  2026-11-28 15:00 last o=148.02 h=148.08 l=147.79 c=147.86 | index c=147.84
  2026-11-28 14:30 last o=147.67 h=148.36 l=147.61 c=148.03 | index c=147.7
  2026-11-28 14:00 last o=147.4 h=147.8 l=147.19 c=147.68 | index c=147.44
  2026-11-28 13:30 last o=147.35 h=147.61 l=146.76 c=147.4 | index c=147.24
  2026-11-28 13:00 last o=147.6 h=147.66 l=147.28 c=147.36 | index c=147.53
  2026-11-28 12:30 last o=147.65 h=147.8 l=147.47 c=147.6 | index c=147.6
  2026-11-28 12:00 last o=147.79 h=147.9 l=147.44 c=147.66 | index c=147.66
  2026-11-28 11:30 last o=147.74 h=147.86 l=147.54 c=147.8 | index c=147.75
  2026-11-28 11:00 last o=147.59 h=147.83 l=147.33 c=147.74 | index c=147.64
  2026-11-28 10:30 last o=148.18 h=148.19 l=147.27 c=147.59 | index c=147.72
  2026-11-28 10:00 last o=148.23 h=148.23 l=147.92 c=148.18 | index c=148.04
  2026-11-28 09:30 last o=147.89 h=148.26 l=147.8 c=148.22 | index c=148.02
  2026-11-28 09:00 last o=148.06 h=148.07 l=147.43 c=147.89 | index c=147.86
  2026-11-28 08:30 last o=148.32 h=148.39 l=146.4 c=148.07 | index c=148.09
  2026-11-28 08:00 last o=148.78 h=148.78 l=148.23 c=148.33 | index c=148.46
  2026-11-28 07:30 last o=148.79 h=148.87 l=148.63 c=148.79 | index c=148.71
  2026-11-28 07:00 last o=148.38 h=148.8 l=148.03 c=148.78 | index c=148.58
  2026-11-28 06:30 last o=148.44 h=148.74 l=148.35 c=148.38 | index c=148.51
  2026-11-28 06:00 last o=148.4 h=148.56 l=148.04 c=148.44 | index c=148.43
  2026-11-28 05:30 last o=148.75 h=148.75 l=148.24 c=148.41 | index c=148.59
  2026-11-28 05:00 last o=149.29 h=149.29 l=148.38 c=148.75 | index c=148.89
  2026-11-28 04:30 last o=149.47 h=149.7 l=149.22 c=149.29 | index c=149.41
  2026-11-28 04:00 last o=149.29 h=149.5 l=149.15 c=149.47 | index c=149.35
  2026-11-28 03:30 last o=149.14 h=149.42 l=149.1 c=149.29 | index c=149.3
  2026-11-28 03:00 last o=149.26 h=149.66 l=149.11 c=149.14 | index c=149.35
  2026-11-28 02:30 last o=149.65 h=149.74 l=149.17 c=149.26 | index c=149.45
  2026-11-28 02:00 last o=149.46 h=149.94 l=149.42 c=149.66 | index c=149.57
  2026-11-28 01:30 last o=149.4 h=149.7 l=149.23 c=149.46 | index c=149.33
  2026-11-28 01:00 last o=148.82 h=149.57 l=148.37 c=149.4 | index c=149.08
  2026-11-28 00:30 last o=148.89 h=149.05 l=148.62 c=148.81 | index c=148.87
  2026-11-28 00:00 last o=149.24 h=149.36 l=148.82 c=148.88 | index c=148.98
  2026-11-27 23:30 last o=148.87 h=149.28 l=148.72 c=149.24 | index c=148.99
  2026-11-27 23:00 last o=148.84 h=149.36 l=148.54 c=148.87 | index c=148.81
  2026-11-27 22:30 last o=148.43 h=148.86 l=148.01 c=148.83 | index c=148.66
  2026-11-27 22:00 last o=150.08 h=150.13 l=146.12 c=148.4 | index c=148.93
  2026-11-27 21:30 last o=150.17 h=150.17 l=149.88 c=150.07 | index c=149.99
  2026-11-27 21:00 last o=150.28 h=150.3 l=150.08 c=150.18 | index c=150.1
  2026-11-27 20:30 last o=150.19 h=150.53 l=150.08 c=150.27 | index c=150.23
  2026-11-27 20:00 last o=149.88 h=150.25 l=149.75 c=150.19 | index c=150.11
  2026-11-27 19:30 last o=150.21 h=150.22 l=149.78 c=149.89 | index c=149.86
  2026-11-27 19:00 last o=149.83 h=150.42 l=149.83 c=150.21 | index c=150.11
  2026-11-27 18:30 last o=149.83 h=150.16 l=149.58 c=149.83 | index c=149.72
  2026-11-27 18:00 last o=150.8 h=151.05 l=149.77 c=149.84 | index c=149.79
  2026-11-27 17:30 last o=149.64 h=151.12 l=148.74 c=150.76 | index c=150.67
  2026-11-27 17:00 last o=149.12 h=150.01 l=148.44 c=149.64 | index c=149.52
  2026-11-27 16:30 last o=149.1 h=149.93 l=148.71 c=149.12 | index c=149.07
  2026-11-27 16:00 last o=147.72 h=149.19 l=147.58 c=149.1 | index c=148.95
  2026-11-27 15:30 last o=147.31 h=148.93 l=146.73 c=147.72 | index c=147.65
  2026-11-27 15:00 last o=146.6 h=147.72 l=145.66 c=147.3 | index c=147.1
  2026-11-27 14:30 last o=152.23 h=152.24 l=145.6 c=146.58 | index c=146.51
  2026-11-27 14:00 last o=153.22 h=153.25 l=151.74 c=152.22 | index c=152.11
  2026-11-27 13:30 last o=153.18 h=153.6 l=152.8 c=153.23 | index c=153.1
  2026-11-27 13:00 last o=154.24 h=154.66 l=152.89 c=153.19 | index c=153.02
  2026-11-27 12:30 last o=152.97 h=154.31 l=152.77 c=154.24 | index c=154.07
  2026-11-27 12:00 last o=153.12 h=153.44 l=151.49 c=152.97 | index c=152.92
  2026-11-27 11:30 last o=155.12 h=155.28 l=151.45 c=153.12 | index c=153.07
  2026-11-27 11:00 last o=156.12 h=156.12 l=155.03 c=155.12 | index c=155.03
  2026-11-27 10:30 last o=155.85 h=156.29 l=155.51 c=156.14 | index c=155.95
  2026-11-27 10:00 last o=155.21 h=156.07 l=154.69 c=155.86 | index c=155.67
  2026-11-27 09:30 last o=156.76 h=157.28 l=155.15 c=155.19 | index c=155.06
  2026-11-27 09:00 last o=156.73 h=157.17 l=156.15 c=156.76 | index c=156.68
  2026-11-27 08:30 last o=156.12 h=156.84 l=155.67 c=156.73 | index c=156.54
  2026-11-27 08:00 last o=155.27 h=156.67 l=155.24 c=156.11 | index c=156
  2026-11-27 07:30 last o=155.23 h=155.75 l=154.05 c=155.31 | index c=155.18
  2026-11-27 07:00 last o=155.97 h=156.55 l=154.94 c=155.24 | index c=155.11
index_ticker_NVDA-USDT: [{"instId": "NVDA-USDT", "idxPx": "149.43", "high24h": "150.4", "low24h": "147.16", "open24h": "148.08", "sodUtc0": "148.31", "sodUtc8": "147.86", "ts": "1795942529813"}]

## MU-USDT-SWAP
near_listing: [['2026-03-07 07:00', '365.54', '367.78', '364.65', '366.36'], ['2026-03-07 06:30', '364.74', '365.93', '364.74', '365.57'], ['2026-03-07 06:00', '364.77', '366.3', '364.22', '365.08'], ['2026-03-07 05:30', '364.83', '365.08', '364.26', '364.72'], ['2026-03-07 05:00', '365.4', '365.68', '364.56', '364.57']]
funding_now: [{"formulaType": "withRate", "fundingRate": "0.0000000000000000", "fundingTime": "1795968000000", "impactValue": "10000.0000000000000000", "instId": "MU-USDT-SWAP", "instType": "SWAP", "interestRate": "0.0000000000000000", "maxFundingRate": "0.01", "method": "current_period", "minFundingRate": "-0.01", "nextFundingRate": "", "nextFundingTime": "1795996800000", "premium": "-0.0016275827345180", "prevFundingTime": "1795939200000", "settFundingRate": "0.0000000000000000", "settState": "settled", "ts": "1795942505054"}]
funding_hist: [{'t': '2026-11-29 08:00', 'r': '0'}, {'t': '2026-11-29 00:00', 'r': '0'}, {'t': '2026-11-28 16:00', 'r': '0'}, {'t': '2026-11-28 08:00', 'r': '0'}, {'t': '2026-11-28 00:00', 'r': '0'}, {'t': '2026-11-27 16:00', 'r': '0.0001332146982655'}, {'t': '2026-11-27 08:00', 'r': '0.000339105135909'}, {'t': '2026-11-27 00:00', 'r': '0'}, {'t': '2026-11-26 16:00', 'r': '0'}, {'t': '2026-11-26 08:00', 'r': '-0.0000336038817128'}, {'t': '2026-11-26 00:00', 'r': '0'}, {'t': '2026-11-25 16:00', 'r': '0.000139965357433'}, {'t': '2026-11-25 08:00', 'r': '0.0001588585367865'}, {'t': '2026-11-25 00:00', 'r': '0.0000291353095809'}, {'t': '2026-11-24 16:00', 'r': '0.0000024541792846'}, {'t': '2026-11-24 08:00', 'r': '0'}, {'t': '2026-11-24 00:00', 'r': '0'}, {'t': '2026-11-23 16:00', 'r': '0'}, {'t': '2026-11-23 08:00', 'r': '0.000247272701443'}, {'t': '2026-11-23 00:00', 'r': '0'}]
last 30m (time, o, h, l, c) vs index:
index_MU-USDT: code=0 msg= n=100
  2026-11-29 08:30 last o=648.98 h=650.31 l=648.32 c=648.63 | index c=649.77
  2026-11-29 08:00 last o=652.38 h=652.99 l=646.28 c=648.98 | index c=651.15
  2026-11-29 07:30 last o=653.54 h=654.58 l=651.82 c=652.37 | index c=653.14
  2026-11-29 07:00 last o=653.66 h=653.74 l=652.5 c=653.53 | index c=653.45
  2026-11-29 06:30 last o=654.29 h=655.54 l=653.58 c=653.67 | index c=654.23
  2026-11-29 06:00 last o=654.32 h=656.62 l=654 c=654.25 | index c=654.09
  2026-11-29 05:30 last o=650.52 h=655.8 l=650.45 c=654.32 | index c=652.73
  2026-11-29 05:00 last o=651.19 h=652.75 l=650.41 c=650.52 | index c=651.28
  2026-11-29 04:30 last o=650.54 h=652.42 l=650.39 c=651.2 | index c=651.46
  2026-11-29 04:00 last o=652.14 h=652.79 l=650.15 c=650.62 | index c=651.02
  2026-11-29 03:30 last o=649.66 h=653.64 l=649.3 c=652.13 | index c=650.96
  2026-11-29 03:00 last o=649.88 h=650.87 l=649.52 c=649.65 | index c=649.57
  2026-11-29 02:30 last o=647.24 h=651.26 l=646.69 c=649.89 | index c=648.55
  2026-11-29 02:00 last o=646.46 h=648.17 l=645.87 c=647.24 | index c=647.13
  2026-11-29 01:30 last o=645.79 h=646.49 l=645.76 c=646.44 | index c=646.13
  2026-11-29 01:00 last o=645.48 h=645.84 l=645.32 c=645.7 | index c=645.57
  2026-11-29 00:30 last o=645.09 h=646 l=644.98 c=645.48 | index c=645.53
  2026-11-29 00:00 last o=645.73 h=646 l=644.93 c=644.94 | index c=645.34
  2026-11-28 23:30 last o=644.98 h=645.85 l=644.84 c=645.74 | index c=645.31
  2026-11-28 23:00 last o=644.18 h=645.46 l=643.65 c=644.99 | index c=644.85
  2026-11-28 22:30 last o=644.35 h=645.49 l=644.17 c=644.17 | index c=644.5
  2026-11-28 22:00 last o=644.3 h=645 l=643.19 c=644.36 | index c=644.01
  2026-11-28 21:30 last o=644.11 h=644.28 l=642.94 c=644.26 | index c=644.01
  2026-11-28 21:00 last o=644.61 h=644.68 l=643.89 c=644.12 | index c=644.23
  2026-11-28 20:30 last o=644.73 h=644.73 l=643.8 c=644.63 | index c=644.29
  2026-11-28 20:00 last o=644.6 h=646.08 l=644.37 c=644.79 | index c=644.61
  2026-11-28 19:30 last o=643.88 h=644.6 l=643.43 c=644.6 | index c=644.06
  2026-11-28 19:00 last o=643.92 h=644.17 l=643.37 c=643.89 | index c=643.66
  2026-11-28 18:30 last o=641.75 h=644.33 l=641.75 c=643.93 | index c=643.12
  2026-11-28 18:00 last o=641.34 h=642.26 l=640.91 c=641.76 | index c=641.68
  2026-11-28 17:30 last o=641.73 h=642.06 l=640.71 c=641.34 | index c=641.5
  2026-11-28 17:00 last o=641.07 h=641.85 l=640.78 c=641.73 | index c=641.49
  2026-11-28 16:30 last o=640.93 h=642.99 l=640.57 c=641.1 | index c=641.71
  2026-11-28 16:00 last o=641.71 h=641.96 l=640.82 c=640.94 | index c=641.43
  2026-11-28 15:30 last o=642.74 h=642.85 l=641.01 c=641.71 | index c=641.95
  2026-11-28 15:00 last o=643.02 h=643.34 l=642.28 c=642.74 | index c=642.53
  2026-11-28 14:30 last o=642.01 h=643.35 l=641.28 c=643.03 | index c=641.95
  2026-11-28 14:00 last o=640.73 h=642.06 l=639.1 c=642.01 | index c=641.05
  2026-11-28 13:30 last o=643.32 h=643.64 l=639.51 c=640.72 | index c=641.4
  2026-11-28 13:00 last o=644.41 h=644.56 l=642.94 c=643.32 | index c=643.62
  2026-11-28 12:30 last o=644.01 h=644.61 l=643.66 c=644.42 | index c=644.24
  2026-11-28 12:00 last o=644.4 h=645 l=643.66 c=644.01 | index c=644.22
  2026-11-28 11:30 last o=643.83 h=644.98 l=643.09 c=644.41 | index c=644.31
  2026-11-28 11:00 last o=644.03 h=644.25 l=643.15 c=643.86 | index c=643.87
  2026-11-28 10:30 last o=645.5 h=645.52 l=642.81 c=644.16 | index c=644.16
  2026-11-28 10:00 last o=645.09 h=645.51 l=644.44 c=645.51 | index c=644.83
  2026-11-28 09:30 last o=643.55 h=645.4 l=643.37 c=645.22 | index c=644.22
  2026-11-28 09:00 last o=644.83 h=644.92 l=642.53 c=643.55 | index c=643.58
  2026-11-28 08:30 last o=644.09 h=645 l=642.14 c=644.83 | index c=644.3
  2026-11-28 08:00 last o=646.07 h=646.1 l=643.4 c=644.09 | index c=644.58
  2026-11-28 07:30 last o=646.13 h=646.72 l=645.65 c=646.08 | index c=645.98
  2026-11-28 07:00 last o=644.33 h=646.29 l=643.08 c=646.13 | index c=645.14
  2026-11-28 06:30 last o=643.65 h=645.26 l=643.65 c=644.23 | index c=644.35
  2026-11-28 06:00 last o=642.76 h=644.21 l=641.98 c=643.78 | index c=643.47
  2026-11-28 05:30 last o=644.81 h=644.81 l=642.24 c=642.82 | index c=644
  2026-11-28 05:00 last o=646.72 h=646.72 l=644.05 c=644.81 | index c=645.6
  2026-11-28 04:30 last o=648.19 h=649.44 l=646.59 c=646.87 | index c=647.72
  2026-11-28 04:00 last o=647.23 h=648.47 l=646.23 c=648.17 | index c=647.37
  2026-11-28 03:30 last o=646.55 h=647.75 l=646.45 c=647.23 | index c=647.14
  2026-11-28 03:00 last o=646.42 h=648.56 l=646.31 c=646.49 | index c=647.03
  2026-11-28 02:30 last o=647.86 h=648.38 l=646.23 c=646.42 | index c=646.73
  2026-11-28 02:00 last o=645.66 h=648.35 l=645.59 c=647.86 | index c=646.8
  2026-11-28 01:30 last o=644.99 h=645.9 l=644.79 c=645.66 | index c=645.16
  2026-11-28 01:00 last o=645.08 h=646.11 l=642.82 c=644.98 | index c=644.73
  2026-11-28 00:30 last o=644.19 h=645.3 l=643.89 c=645.08 | index c=644.75
  2026-11-28 00:00 last o=645.14 h=647.06 l=644.12 c=644.19 | index c=644.96
  2026-11-27 23:30 last o=643.64 h=645.38 l=643.39 c=645.14 | index c=644.25
  2026-11-27 23:00 last o=642.91 h=645.02 l=641.89 c=643.57 | index c=643.32
  2026-11-27 22:30 last o=643.1 h=644.92 l=642.32 c=642.9 | index c=643.47
  2026-11-27 22:00 last o=646.6 h=646.6 l=635.14 c=643.17 | index c=643.27
  2026-11-27 21:30 last o=647.12 h=647.13 l=645.34 c=646.6 | index c=646.32
  2026-11-27 21:00 last o=646.85 h=648.33 l=645.62 c=647.1 | index c=646.98
  2026-11-27 20:30 last o=646.21 h=647.48 l=645.34 c=646.8 | index c=646.58
  2026-11-27 20:00 last o=644.51 h=646.84 l=643.9 c=646.22 | index c=645.84
  2026-11-27 19:30 last o=646.92 h=647.44 l=644.15 c=644.51 | index c=644.28
  2026-11-27 19:00 last o=645.88 h=649.59 l=645.68 c=646.89 | index c=646.79
  2026-11-27 18:30 last o=645.38 h=646.17 l=643.29 c=645.87 | index c=645.61
  2026-11-27 18:00 last o=649.81 h=652.48 l=645.2 c=645.38 | index c=645.43
  2026-11-27 17:30 last o=639.9 h=655 l=635.9 c=649.81 | index c=653.04
  2026-11-27 17:00 last o=641.21 h=643.15 l=638.19 c=639.81 | index c=639.43
  2026-11-27 16:30 last o=640.82 h=648.37 l=640.31 c=641.24 | index c=641.15
  2026-11-27 16:00 last o=637.16 h=643.08 l=635.66 c=640.9 | index c=640.49
  2026-11-27 15:30 last o=626.45 h=640.05 l=625.62 c=637.18 | index c=637.23
  2026-11-27 15:00 last o=614.97 h=628.95 l=611.16 c=626.4 | index c=625.43
  2026-11-27 14:30 last o=631.4 h=632.2 l=608.58 c=614.99 | index c=614.83
  2026-11-27 14:00 last o=639.33 h=639.33 l=631.06 c=631.29 | index c=631.06
  2026-11-27 13:30 last o=636.28 h=641.21 l=635.59 c=639.33 | index c=638.88
  2026-11-27 13:00 last o=641 h=641.2 l=635.36 c=636.24 | index c=635.67
  2026-11-27 12:30 last o=635.26 h=641.04 l=633.54 c=640.93 | index c=640.45
  2026-11-27 12:00 last o=637.53 h=637.81 l=630.67 c=635.27 | index c=634.81
  2026-11-27 11:30 last o=640.22 h=641.33 l=635.79 c=637.52 | index c=637.38
  2026-11-27 11:00 last o=645.76 h=645.76 l=639.72 c=640.22 | index c=639.75
  2026-11-27 10:30 last o=642.35 h=645.89 l=642.35 c=645.76 | index c=645.35
  2026-11-27 10:00 last o=637.54 h=642.36 l=636.27 c=642.36 | index c=641.57
  2026-11-27 09:30 last o=649.48 h=650 l=637.51 c=637.59 | index c=637.13
  2026-11-27 09:00 last o=642.48 h=651.53 l=642.12 c=649.47 | index c=649.16
  2026-11-27 08:30 last o=642.03 h=644.66 l=639.57 c=642.48 | index c=641.77
  2026-11-27 08:00 last o=636.31 h=644.33 l=636.13 c=642.03 | index c=641.44
  2026-11-27 07:30 last o=634.71 h=636.5 l=629.48 c=636.37 | index c=635.9
  2026-11-27 07:00 last o=639.87 h=642.15 l=633.44 c=634.72 | index c=634.26
index_ticker_MU-USDT: [{"instId": "MU-USDT", "idxPx": "649.77", "high24h": "654.55", "low24h": "640.57", "open24h": "644.18", "sodUtc0": "645.31", "sodUtc8": "641.95", "ts": "1795942532102"}]

## SNDK-USDT-SWAP
near_listing: [['2026-03-07 07:00', '511.16', '515.52', '508.81', '514.56'], ['2026-03-07 06:30', '510.63', '512.97', '510.09', '510.64'], ['2026-03-07 06:00', '512.67', '512.67', '509.58', '510.88'], ['2026-03-07 05:30', '514.58', '514.89', '513.71', '513.73'], ['2026-03-07 05:00', '513.14', '516.06', '513.13', '514.45']]
funding_now: [{"formulaType": "withRate", "fundingRate": "0.0000000000000000", "fundingTime": "1795968000000", "impactValue": "15000.0000000000000000", "instId": "SNDK-USDT-SWAP", "instType": "SWAP", "interestRate": "0.0000000000000000", "maxFundingRate": "0.01", "method": "current_period", "minFundingRate": "-0.01", "nextFundingRate": "", "nextFundingTime": "1795996800000", "premium": "-0.0012730008100914", "prevFundingTime": "1795939200000", "settFundingRate": "0.0001918369159041", "settState": "settled", "ts": "1795942505030"}]
funding_hist: [{'t': '2026-11-29 08:00', 'r': '0.0001918369159041'}, {'t': '2026-11-29 00:00', 'r': '0'}, {'t': '2026-11-28 16:00', 'r': '0'}, {'t': '2026-11-28 08:00', 'r': '0'}, {'t': '2026-11-28 00:00', 'r': '0'}, {'t': '2026-11-27 16:00', 'r': '0'}, {'t': '2026-11-27 08:00', 'r': '0.0001568493715662'}, {'t': '2026-11-27 00:00', 'r': '-0.0000245982662647'}, {'t': '2026-11-26 16:00', 'r': '0'}, {'t': '2026-11-26 08:00', 'r': '-0.0000737940613154'}, {'t': '2026-11-26 00:00', 'r': '0'}, {'t': '2026-11-25 16:00', 'r': '0'}, {'t': '2026-11-25 08:00', 'r': '0'}, {'t': '2026-11-25 00:00', 'r': '0'}, {'t': '2026-11-24 16:00', 'r': '0.0000461953189291'}, {'t': '2026-11-24 08:00', 'r': '0'}, {'t': '2026-11-24 00:00', 'r': '0'}, {'t': '2026-11-23 16:00', 'r': '0'}, {'t': '2026-11-23 08:00', 'r': '0.0000409225804376'}, {'t': '2026-11-23 00:00', 'r': '0.0006037648796968'}]
last 30m (time, o, h, l, c) vs index:
index_SNDK-USDT: code=0 msg= n=100
  2026-11-29 08:30 last o=86.14 h=86.46 l=86.09 c=86.25 | index c=86.4
  2026-11-29 08:00 last o=86.79 h=86.94 l=85.7 c=86.13 | index c=86.58
  2026-11-29 07:30 last o=86.95 h=87.28 l=86.69 c=86.79 | index c=86.94
  2026-11-29 07:00 last o=87.07 h=87.07 l=86.81 c=86.95 | index c=86.97
  2026-11-29 06:30 last o=87.14 h=87.37 l=87.07 c=87.07 | index c=87.15
  2026-11-29 06:00 last o=87.3 h=87.75 l=87.08 c=87.15 | index c=87.12
  2026-11-29 05:30 last o=86.42 h=87.65 l=86.39 c=87.31 | index c=86.79
  2026-11-29 05:00 last o=86.57 h=86.78 l=86.36 c=86.41 | index c=86.52
  2026-11-29 04:30 last o=86.37 h=86.71 l=86.35 c=86.58 | index c=86.54
  2026-11-29 04:00 last o=86.68 h=86.78 l=86.31 c=86.36 | index c=86.45
  2026-11-29 03:30 last o=86.09 h=86.96 l=86.03 c=86.68 | index c=86.41
  2026-11-29 03:00 last o=85.97 h=86.44 l=85.95 c=86.09 | index c=86.08
  2026-11-29 02:30 last o=85.76 h=86.3 l=85.62 c=85.97 | index c=85.86
  2026-11-29 02:00 last o=85.61 h=86 l=85.53 c=85.75 | index c=85.7
  2026-11-29 01:30 last o=85.46 h=85.63 l=85.44 c=85.62 | index c=85.52
  2026-11-29 01:00 last o=85.53 h=85.55 l=85.4 c=85.46 | index c=85.45
  2026-11-29 00:30 last o=85.37 h=85.55 l=85.36 c=85.53 | index c=85.47
  2026-11-29 00:00 last o=85.48 h=85.55 l=85.33 c=85.36 | index c=85.42
  2026-11-28 23:30 last o=85.39 h=85.57 l=85.37 c=85.48 | index c=85.44
  2026-11-28 23:00 last o=85.38 h=85.52 l=85.28 c=85.39 | index c=85.42
  2026-11-28 22:30 last o=85.49 h=85.59 l=85.37 c=85.39 | index c=85.42
  2026-11-28 22:00 last o=85.35 h=85.49 l=85.2 c=85.49 | index c=85.35
  2026-11-28 21:30 last o=85.38 h=85.45 l=85.23 c=85.35 | index c=85.36
  2026-11-28 21:00 last o=85.49 h=85.51 l=85.35 c=85.38 | index c=85.43
  2026-11-28 20:30 last o=85.52 h=85.52 l=85.36 c=85.5 | index c=85.46
  2026-11-28 20:00 last o=85.56 h=85.76 l=85.47 c=85.53 | index c=85.53
  2026-11-28 19:30 last o=85.5 h=85.57 l=85.41 c=85.56 | index c=85.49
  2026-11-28 19:00 last o=85.5 h=85.63 l=85.41 c=85.51 | index c=85.48
  2026-11-28 18:30 last o=85.13 h=85.7 l=85.13 c=85.51 | index c=85.38
  2026-11-28 18:00 last o=84.99 h=85.18 l=84.9 c=85.13 | index c=85.08
  2026-11-28 17:30 last o=85.02 h=85.12 l=84.87 c=84.99 | index c=85.02
  2026-11-28 17:00 last o=85.13 h=85.22 l=84.96 c=85.01 | index c=85.06
  2026-11-28 16:30 last o=85.02 h=85.32 l=84.96 c=85.14 | index c=85.12
  2026-11-28 16:00 last o=85.17 h=85.19 l=84.99 c=85.03 | index c=85.1
  2026-11-28 15:30 last o=85.33 h=85.37 l=85.08 c=85.17 | index c=85.22
  2026-11-28 15:00 last o=85.43 h=85.45 l=85.22 c=85.32 | index c=85.31
  2026-11-28 14:30 last o=85.39 h=85.48 l=85.25 c=85.44 | index c=85.34
  2026-11-28 14:00 last o=85.24 h=85.48 l=84.88 c=85.39 | index c=85.23
  2026-11-28 13:30 last o=85.47 h=85.52 l=84.97 c=85.24 | index c=85.23
  2026-11-28 13:00 last o=85.55 h=85.57 l=85.36 c=85.47 | index c=85.46
  2026-11-28 12:30 last o=85.52 h=85.62 l=85.5 c=85.56 | index c=85.54
  2026-11-28 12:00 last o=85.53 h=85.64 l=85.45 c=85.52 | index c=85.53
  2026-11-28 11:30 last o=85.49 h=85.69 l=85.34 c=85.53 | index c=85.52
  2026-11-28 11:00 last o=85.42 h=85.54 l=85.28 c=85.48 | index c=85.42
  2026-11-28 10:30 last o=85.67 h=85.68 l=85.25 c=85.43 | index c=85.44
  2026-11-28 10:00 last o=85.59 h=85.72 l=85.46 c=85.67 | index c=85.56
  2026-11-28 09:30 last o=85.37 h=85.66 l=85.33 c=85.59 | index c=85.47
  2026-11-28 09:00 last o=85.63 h=85.68 l=85.17 c=85.37 | index c=85.35
  2026-11-28 08:30 last o=85.39 h=85.69 l=85.12 c=85.62 | index c=85.45
  2026-11-28 08:00 last o=85.64 h=85.67 l=85.29 c=85.38 | index c=85.44
  2026-11-28 07:30 last o=85.73 h=85.8 l=85.58 c=85.65 | index c=85.64
  2026-11-28 07:00 last o=85.45 h=85.78 l=85.3 c=85.73 | index c=85.53
  2026-11-28 06:30 last o=85.24 h=85.55 l=85.23 c=85.45 | index c=85.36
  2026-11-28 06:00 last o=85.01 h=85.3 l=84.91 c=85.24 | index c=85.15
  2026-11-28 05:30 last o=85.34 h=85.34 l=84.81 c=85.01 | index c=85.17
  2026-11-28 05:00 last o=85.48 h=85.53 l=85.11 c=85.35 | index c=85.4
  2026-11-28 04:30 last o=85.75 h=85.9 l=85.43 c=85.49 | index c=85.64
  2026-11-28 04:00 last o=85.58 h=85.79 l=85.35 c=85.74 | index c=85.61
  2026-11-28 03:30 last o=85.54 h=85.76 l=85.52 c=85.58 | index c=85.64
  2026-11-28 03:00 last o=85.64 h=85.9 l=85.52 c=85.54 | index c=85.66
  2026-11-28 02:30 last o=85.82 h=85.97 l=85.5 c=85.64 | index c=85.67
  2026-11-28 02:00 last o=85.53 h=86.04 l=85.48 c=85.83 | index c=85.68
  2026-11-28 01:30 last o=85.43 h=85.6 l=85.32 c=85.52 | index c=85.45
  2026-11-28 01:00 last o=85.52 h=85.68 l=85.13 c=85.44 | index c=85.44
  2026-11-28 00:30 last o=85.32 h=85.55 l=85.22 c=85.52 | index c=85.44
  2026-11-28 00:00 last o=85.58 h=86.24 l=85.31 c=85.32 | index c=85.56
  2026-11-27 23:30 last o=85.13 h=85.58 l=85.09 c=85.57 | index c=85.27
  2026-11-27 23:00 last o=85.02 h=85.37 l=84.88 c=85.12 | index c=85.09
  2026-11-27 22:30 last o=85.3 h=85.36 l=84.95 c=84.99 | index c=85.14
  2026-11-27 22:00 last o=85.49 h=85.49 l=84.32 c=85.31 | index c=85.11
  2026-11-27 21:30 last o=85.27 h=85.49 l=85.07 c=85.49 | index c=85.43
  2026-11-27 21:00 last o=85.23 h=85.35 l=85.05 c=85.27 | index c=85.31
  2026-11-27 20:30 last o=85.3 h=85.46 l=85.05 c=85.22 | index c=85.24
  2026-11-27 20:00 last o=85.01 h=85.37 l=84.8 c=85.3 | index c=85.27
  2026-11-27 19:30 last o=85.33 h=85.62 l=84.88 c=85.01 | index c=85.02
  2026-11-27 19:00 last o=85.08 h=85.98 l=84.97 c=85.33 | index c=85.3
  2026-11-27 18:30 last o=85.01 h=85.32 l=84.66 c=85.08 | index c=85.07
  2026-11-27 18:00 last o=85.05 h=86.54 l=84.58 c=85.02 | index c=85.11
  2026-11-27 17:30 last o=83.26 h=85.53 l=82.89 c=85.04 | index c=85.42
  2026-11-27 17:00 last o=84.19 h=84.49 l=83.02 c=83.26 | index c=83.19
  2026-11-27 16:30 last o=83.08 h=84.45 l=82.86 c=84.19 | index c=84.23
  2026-11-27 16:00 last o=83.53 h=83.93 l=82.59 c=83.08 | index c=83.05
  2026-11-27 15:30 last o=82.1 h=84.87 l=81.81 c=83.54 | index c=83.59
  2026-11-27 15:00 last o=79.49 h=82.09 l=78.77 c=82.08 | index c=81.9
  2026-11-27 14:30 last o=80.07 h=80.88 l=77.23 c=79.48 | index c=79.59
  2026-11-27 14:00 last o=81.54 h=81.55 l=79.94 c=80.06 | index c=79.95
  2026-11-27 13:30 last o=81.1 h=81.98 l=80.94 c=81.53 | index c=81.51
  2026-11-27 13:00 last o=81.84 h=81.85 l=80.95 c=81.1 | index c=81.05
  2026-11-27 12:30 last o=80.8 h=81.91 l=80.61 c=81.84 | index c=81.78
  2026-11-27 12:00 last o=80.98 h=81.13 l=79.88 c=80.79 | index c=80.73
  2026-11-27 11:30 last o=81.55 h=81.67 l=80.28 c=80.99 | index c=80.94
  2026-11-27 11:00 last o=82.2 h=82.2 l=81.38 c=81.56 | index c=81.5
  2026-11-27 10:30 last o=81.81 h=82.26 l=81.68 c=82.21 | index c=82.14
  2026-11-27 10:00 last o=80.89 h=81.83 l=80.7 c=81.81 | index c=81.74
  2026-11-27 09:30 last o=82.3 h=82.54 l=80.88 c=80.88 | index c=80.91
  2026-11-27 09:00 last o=80.72 h=82.61 l=80.68 c=82.29 | index c=82.26
  2026-11-27 08:30 last o=80.44 h=80.82 l=80.02 c=80.72 | index c=80.69
  2026-11-27 08:00 last o=79.72 h=80.71 l=79.66 c=80.43 | index c=80.37
  2026-11-27 07:30 last o=79.92 h=80.15 l=79.05 c=79.74 | index c=79.67
  2026-11-27 07:00 last o=80.45 h=80.78 l=79.83 c=79.91 | index c=79.89
index_ticker_SNDK-USDT: [{"instId": "SNDK-USDT", "idxPx": "86.4", "high24h": "87.19", "low24h": "85.01", "open24h": "85.43", "sodUtc0": "85.44", "sodUtc8": "85.22", "ts": "1795942535052"}]

## stable candles
```
{"USDC-USDT": [["1795942500000", "1.00078", "1.00079", "1.00078", "1.00079", "202831.831893", "202990.09110861547", "202990.09110861547", "0"], ["1795942200000", "1.00079", "1.0008", "1.00078", "1.00079", "53364.400592", "53406.67587258551", "53406.67587258551", "1"], ["1795941900000", "1.00079", "1.0008", "1.00078", "1.00079", "272260.536437", "272475.61144473598", "272475.61144473598", "1"]], "USDC-USDT_2026-03": [["1772322900000", "1", "1", "0.9999", "1", "1025612.24697", "1025612.2042706675", "1025612.2042706675", "1"], ["1772322600000", "1", "1", "0.9999", "1", "31093.587542", "31093.0561410413", "31093.0561410413", "1"], ["1772322300000", "1", "1", "1", "1", "10910.434393", "10910.434393", "10910.434393", "1"]], "USD1-USDT": [["1795942500000", "0.9989", "0.9989", "0.9989", "0.9989", "0", "0", "0", "0"], ["1795942200000", "0.9989", "0.9989", "0.9989", "0.9989", "0", "0", "0", "1"], ["1795941900000", "0.9989", "0.9989", "0.9989", "0.9989", "89.9667", "89.86773663", "89.86773663", "1"]], "USD1-USDT_2026-03": [["1772322900000", "0.9994", "0.9994", "0.9994", "0.9994", "0", "0", "0", "1"], ["1772322600000", "0.9994", "0.9994", "0.9994", "0.9994", "0", "0", "0", "1"], ["1772322300000", "0.9994", "0.9994", "0.9994", "0.9994", "0", "0", "0", "1"]]}
```