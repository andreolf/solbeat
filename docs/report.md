# Solbeat — State of the Solana Network

> Generated 2026-12-02T09:15:05Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1103 is 4% complete (~19h remaining), with the cluster processing ~3,480 TPS (3,480 non-vote). Measured slot time is 162ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $531.6K of Real Economic Value over the last 24h ($369/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $72.74 (-0.7% / 24h). Decentralization: Nakamoto coefficient 18, 645 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,514,451 |
| Block height | 454,525,972 |
| Epoch | 1103 (4.27% complete, ~18.6h left) |
| TPS (10 min avg) | 3,480 |
| Non-vote TPS | 3,480 |
| Slot time (measured) | 161.9 ms |
| Confirmation time (measured) | 0.16 s |
| Finality time (measured) | 0.16 s — **Alpenglow active** |
| Est. daily transactions | 116,799,622 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0034 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $72.74 (-0.7%/24h) |
| Market cap | $43.1B |
| **REV (24h)** | **$531.6K** (fees $402.8K + Jito tips $128.8K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (3.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,650,590 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($196.7M), PumpSwap ($155.6M), Raydium AMM ($155.2M), BisonFi ($126.3M), Meteora DLMM ($121.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 645 / 28 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.1% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,834,059 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,049,455 | 3.78% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,641,380 | 2.74% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,145,838 | 2.39% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,932,152 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,623,223 | 2.27% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,175,403 | 2.16% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,077,603 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,977,214 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,744,355 | 1.59% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 3,480 vs 12h mean 1,300 (z=+4.1)
- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**54/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.6 |
| fear greed | 12 |
| momentum | 58.2 |
| news | 82 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 69.57% · headline tone (48h): +4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 687 |
| Raydium AMM v4 | 289 |
| Orca Whirlpool | 687 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 39 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,500 |
| Coinbase (hot) | 21,090 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 162ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8926 ms |
| solana_rpc_validators | OK | 305 ms |
| coingecko | OK | 1716 ms |
| defillama_tvl | OK | 106 ms |
| defillama_dex | OK | 948 ms |
| defillama_fees | OK | 704 ms |
| defillama_stablecoins | OK | 697 ms |
| defillama_xstocks | FAILED | 30 ms |
| jito_kobe | OK | 230 ms |
| stakewiz | OK | 1140 ms |
| github | OK | 805 ms |
| solana_com_news | FAILED | 86 ms |
| sentiment | OK | 2109 ms |
| solana_status_page | OK | 189 ms |
| solana_rpc_whales | OK | 1333 ms |
| solana_rpc_programs | OK | 1892 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*