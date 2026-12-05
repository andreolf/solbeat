# Solbeat — State of the Solana Network

> Generated 2026-12-05T06:22:51Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1105 is 73% complete (~7h remaining), with the cluster processing ~1,881 TPS (1,881 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $479.0K of Real Economic Value over the last 24h ($333/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.52 (-14.6% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 6 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,674,453 |
| Block height | 455,684,685 |
| Epoch | 1105 (72.79% complete, ~7.0h left) |
| TPS (10 min avg) | 1,881 |
| Non-vote TPS | 1,881 |
| Slot time (measured) | 214.3 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 189,999,148 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.52 (-14.6%/24h) |
| Market cap | $34.1B |
| **REV (24h)** | **$479.0K** (fees $387.2K + Jito tips $91.7K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.3B |
| DEX volume (24h) | $2.4B (-5.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,002,413 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($609.2M), BisonFi ($347.2M), Raydium AMM ($261.2M), Meteora DLMM ($257.8M), PumpSwap ($182.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 34 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.7% |
| Avg / median commission | 13.4% / 5% |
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

- **[WARNING]** SOL price contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Solana TVL contraction (z=-2.5 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved -14.6% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**36/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.1 |
| fear greed | 9 |
| momentum | 18.0 |
| news | 50 |

Crypto Fear & Greed: 9 (Extreme Fear) · CoinGecko votes bullish: 68.06% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,200 |
| Raydium AMM v4 | 667 |
| Orca Whirlpool | 1,200 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 51 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,280 |
| Coinbase (hot) | 35,135 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9904 ms |
| solana_rpc_validators | OK | 142 ms |
| coingecko | OK | 1815 ms |
| defillama_tvl | OK | 235 ms |
| defillama_dex | OK | 1365 ms |
| defillama_fees | OK | 2086 ms |
| defillama_stablecoins | OK | 128 ms |
| defillama_xstocks | FAILED | 828 ms |
| jito_kobe | OK | 144 ms |
| stakewiz | OK | 1027 ms |
| github | OK | 990 ms |
| solana_com_news | FAILED | 101 ms |
| sentiment | OK | 2356 ms |
| solana_status_page | OK | 396 ms |
| solana_rpc_whales | OK | 962 ms |
| solana_rpc_programs | OK | 1652 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*