# Solbeat — State of the Solana Network

> Generated 2026-12-03T10:13:31Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 1% complete (~25h remaining), with the cluster processing ~2,299 TPS (2,299 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $451.5K of Real Economic Value over the last 24h ($314/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $65.81 (-9.0% / 24h). Decentralization: Nakamoto coefficient 18, 643 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,933,315 |
| Block height | 454,944,597 |
| Epoch | 1104 (1.23% complete, ~25.4h left) |
| TPS (10 min avg) | 2,299 |
| Non-vote TPS | 2,299 |
| Slot time (measured) | 214.5 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 170,218,467 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $65.81 (-9.0%/24h) |
| Market cap | $38.9B |
| **REV (24h)** | **$451.5K** (fees $363.6K + Jito tips $87.9K) |
| Chain TVL | $4.5B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-7.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,415 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($212.3M), Raydium AMM ($158.8M), Meteora DLMM ($139.3M), BisonFi ($131.4M), Phoenix Spot ($124.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 643 / 30 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.1% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,786,177 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,323,681 | 3.86% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,610,276 | 2.75% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,147,349 | 2.4% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,942,453 | 2.35% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,623,623 | 2.28% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,125,958 | 2.16% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,081,405 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,320 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,745,202 | 1.6% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**43/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 60.7 |
| fear greed | 13 |
| momentum | 36.4 |
| news | 74 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 60.71% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 914 |
| Raydium AMM v4 | 412 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 28 |
| Marinade | 3 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 53,621 |
| Coinbase (hot) | 24,595 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9134 ms |
| solana_rpc_validators | OK | 247 ms |
| coingecko | OK | 1719 ms |
| defillama_tvl | OK | 46 ms |
| defillama_dex | OK | 1105 ms |
| defillama_fees | OK | 1829 ms |
| defillama_stablecoins | OK | 84 ms |
| defillama_xstocks | FAILED | 35 ms |
| jito_kobe | OK | 148 ms |
| stakewiz | OK | 1322 ms |
| github | OK | 935 ms |
| solana_com_news | FAILED | 48 ms |
| sentiment | OK | 2276 ms |
| solana_status_page | OK | 243 ms |
| solana_rpc_whales | OK | 969 ms |
| solana_rpc_programs | OK | 1726 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*