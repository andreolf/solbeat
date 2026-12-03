# Solbeat — State of the Solana Network

> Generated 2026-12-03T10:43:56Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 3% complete (~25h remaining), with the cluster processing ~1,848 TPS (1,848 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $449.1K of Real Economic Value over the last 24h ($312/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $64.85 (-10.3% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,941,785 |
| Block height | 454,953,019 |
| Epoch | 1104 (3.19% complete, ~25.3h left) |
| TPS (10 min avg) | 1,848 |
| Non-vote TPS | 1,848 |
| Slot time (measured) | 217.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 169,338,016 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $64.85 (-10.3%/24h) |
| Market cap | $38.5B |
| **REV (24h)** | **$449.1K** (fees $363.6K + Jito tips $85.5K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-7.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,371 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($212.3M), Raydium AMM ($169.7M), Meteora DLMM ($139.3M), BisonFi ($131.4M), Phoenix Spot ($124.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 642 / 31 |
| Delinquent stake | 0.13% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.2% / 5.0% |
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
- **[WARNING]** SOL moved -10.3% in 24h

## Solana Pulse — sentiment (experimental)

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 63.0 |
| fear greed | 13 |
| momentum | 34.8 |
| news | 74 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 62.96% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,154 |
| Raydium AMM v4 | 283 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 31 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 50,967 |
| Coinbase (hot) | 24,473 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9323 ms |
| solana_rpc_validators | OK | 223 ms |
| coingecko | OK | 1706 ms |
| defillama_tvl | OK | 59 ms |
| defillama_dex | OK | 1126 ms |
| defillama_fees | OK | 1958 ms |
| defillama_stablecoins | OK | 80 ms |
| defillama_xstocks | FAILED | 732 ms |
| jito_kobe | OK | 134 ms |
| stakewiz | OK | 1490 ms |
| github | FAILED | 6138 ms |
| solana_com_news | FAILED | 48 ms |
| sentiment | OK | 2217 ms |
| solana_status_page | OK | 286 ms |
| solana_rpc_whales | OK | 977 ms |
| solana_rpc_programs | OK | 1711 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*