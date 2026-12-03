# Solbeat — State of the Solana Network

> Generated 2026-12-03T01:33:50Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1103 is 68% complete (~8h remaining), with the cluster processing ~1,550 TPS (1,550 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $498.0K of Real Economic Value over the last 24h ($346/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $71.11 (-1.6% / 24h). Decentralization: Nakamoto coefficient 18, 645 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,788,104 |
| Block height | 454,799,503 |
| Epoch | 1103 (67.62% complete, ~8.3h left) |
| TPS (10 min avg) | 1,550 |
| Non-vote TPS | 1,550 |
| Slot time (measured) | 214.1 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 157,639,104 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0026 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $71.11 (-1.6%/24h) |
| Market cap | $42.1B |
| **REV (24h)** | **$498.0K** (fees $402.8K + Jito tips $95.2K) |
| Chain TVL | $4.6B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-7.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,890,958 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($165.9M), Raydium AMM ($154.4M), Meteora DLMM ($139.3M), BisonFi ($131.4M), pump.fun ($95.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 645 / 28 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.3% / 5% |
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

- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.2 |
| fear greed | 13 |
| momentum | 47.5 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 65.22% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 508 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 23 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,499 |
| Coinbase (hot) | 56,405 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8900 ms |
| solana_rpc_validators | OK | 224 ms |
| coingecko | OK | 1647 ms |
| defillama_tvl | OK | 49 ms |
| defillama_dex | OK | 55 ms |
| defillama_fees | OK | 89 ms |
| defillama_stablecoins | OK | 82 ms |
| defillama_xstocks | FAILED | 33 ms |
| jito_kobe | OK | 195 ms |
| stakewiz | OK | 1320 ms |
| github | FAILED | 6145 ms |
| solana_com_news | FAILED | 57 ms |
| sentiment | OK | 2217 ms |
| solana_status_page | OK | 202 ms |
| solana_rpc_whales | OK | 1017 ms |
| solana_rpc_programs | OK | 1739 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*