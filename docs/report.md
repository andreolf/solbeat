# Solbeat — State of the Solana Network

> Generated 2026-12-04T23:28:34Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1105 is 46% complete (~14h remaining), with the cluster processing ~4,459 TPS (4,459 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $531.6K of Real Economic Value over the last 24h ($369/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.17 (-17.3% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.5% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 7 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,558,309 |
| Block height | 455,568,683 |
| Epoch | 1105 (45.9% complete, ~14.0h left) |
| TPS (10 min avg) | 4,459 |
| Non-vote TPS | 4,459 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 259,109,863 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.17 (-17.3%/24h) |
| Market cap | $34.0B |
| **REV (24h)** | **$531.6K** (fees $441.0K + Jito tips $90.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.1B |
| DEX volume (24h) | $2.5B (117.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,002,235 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($425.1M), BisonFi ($347.2M), Meteora DLMM ($257.8M), Raydium AMM ($161.1M), PumpSwap ($160.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 35 |
| Delinquent stake | 0.53% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.7% |
| Avg / median commission | 13.2% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,534,505 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,961,737 | 3.8% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,618,887 | 2.76% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,148,858 | 2.41% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,955,170 | 2.37% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,122,522 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,883,102 | 2.11% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,522 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,725 | 1.65% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,473,754 | 1.54% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 4,459 vs 12h mean 2,930 (z=+2.1)
- **[WARNING]** SOL price contraction (z=-2.1 vs its recent baseline)
- **[WARNING]** Solana TVL contraction (z=-2.3 vs its recent baseline)
- **[SERIOUS]** Stablecoin supply contraction (z=-3.1 vs its recent baseline)
- **[WARNING]** SOL moved -17.3% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**40/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 61.2 |
| fear greed | 6 |
| momentum | 38.4 |
| news | 58 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 61.22% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 2 |
| Magic Eden v2 | 66 |
| Marinade | 26 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,280 |
| Coinbase (hot) | 43,117 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10311 ms |
| solana_rpc_validators | OK | 291 ms |
| coingecko | OK | 1660 ms |
| defillama_tvl | OK | 266 ms |
| defillama_dex | OK | 889 ms |
| defillama_fees | OK | 1546 ms |
| defillama_stablecoins | OK | 694 ms |
| defillama_xstocks | FAILED | 640 ms |
| jito_kobe | OK | 243 ms |
| stakewiz | OK | 1065 ms |
| github | OK | 769 ms |
| solana_com_news | FAILED | 90 ms |
| sentiment | OK | 2279 ms |
| solana_status_page | OK | 305 ms |
| solana_rpc_whales | OK | 1052 ms |
| solana_rpc_programs | OK | 1912 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*