# Solbeat — State of the Solana Network

> Generated 2026-12-01T07:23:40Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1102 is 4% complete (~25h remaining), with the cluster processing ~1,138 TPS (1,138 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $391.6K of Real Economic Value over the last 24h ($272/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $72.96 (+1.4% / 24h). Decentralization: Nakamoto coefficient 18, 648 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,080,138 |
| Block height | 454,092,073 |
| Epoch | 1102 (3.74% complete, ~24.7h left) |
| TPS (10 min avg) | 1,138 |
| Non-vote TPS | 1,138 |
| Slot time (measured) | 213.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 131,923,685 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $72.96 (+1.4%/24h) |
| Market cap | $43.2B |
| **REV (24h)** | **$391.6K** (fees $304.8K + Jito tips $86.8K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (13.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,595,564 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($197.8M), PumpSwap ($140.9M), Raydium AMM ($137.9M), BisonFi ($100.2M), Meteora DLMM ($82.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 648 / 25 |
| Delinquent stake | 0.15% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.1% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,824,278 | 3.98% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,023,997 | 3.79% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,718,694 | 2.77% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,144,356 | 2.4% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,949,988 | 2.35% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,630,848 | 2.28% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,171,707 | 2.17% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,054,971 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,976,304 | 1.65% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,743,436 | 1.59% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 67.6 |
| fear greed | 12 |
| momentum | 62.3 |
| news | 66 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 67.57% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,050 |
| Raydium AMM v4 | 438 |
| Orca Whirlpool | 618 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 18,452 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 13861 ms |
| solana_rpc_validators | OK | 104 ms |
| coingecko | OK | 1671 ms |
| defillama_tvl | OK | 30 ms |
| defillama_dex | OK | 398 ms |
| defillama_fees | OK | 292 ms |
| defillama_stablecoins | OK | 43 ms |
| defillama_xstocks | FAILED | 138 ms |
| jito_kobe | OK | 90 ms |
| stakewiz | OK | 906 ms |
| github | OK | 587 ms |
| solana_com_news | FAILED | 25 ms |
| sentiment | OK | 1990 ms |
| solana_status_page | OK | 42 ms |
| solana_rpc_whales | OK | 947 ms |
| solana_rpc_programs | OK | 3766 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*