# Solbeat — State of the Solana Network

> Generated 2026-12-03T13:48:09Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 15% complete (~22h remaining), with the cluster processing ~2,214 TPS (2,214 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $457.1K of Real Economic Value over the last 24h ($317/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $64.42 (-11.0% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 5 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,993,222 |
| Block height | 455,004,305 |
| Epoch | 1104 (15.1% complete, ~21.9h left) |
| TPS (10 min avg) | 2,214 |
| Non-vote TPS | 2,214 |
| Slot time (measured) | 214.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 164,972,231 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $64.42 (-11.0%/24h) |
| Market cap | $38.2B |
| **REV (24h)** | **$457.1K** (fees $363.6K + Jito tips $93.6K) |
| Chain TVL | $4.3B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-11.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,184 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($212.3M), Raydium AMM ($192.6M), BisonFi ($148.2M), Meteora DLMM ($146.3M), Phoenix Spot ($112.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 642 / 31 |
| Delinquent stake | 0.08% |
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

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)
- **[WARNING]** SOL moved -11.0% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.2 |
| fear greed | 13 |
| momentum | 29.3 |
| news | 74 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 72.22% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,205 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 21 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 23,980 |
| Coinbase (hot) | 23,637 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10546 ms |
| solana_rpc_validators | OK | 399 ms |
| coingecko | OK | 1751 ms |
| defillama_tvl | OK | 115 ms |
| defillama_dex | OK | 986 ms |
| defillama_fees | OK | 1834 ms |
| defillama_stablecoins | OK | 868 ms |
| defillama_xstocks | FAILED | 690 ms |
| jito_kobe | OK | 256 ms |
| stakewiz | OK | 830 ms |
| github | OK | 940 ms |
| solana_com_news | FAILED | 170 ms |
| sentiment | OK | 2236 ms |
| solana_status_page | OK | 353 ms |
| solana_rpc_whales | OK | 1208 ms |
| solana_rpc_programs | OK | 2079 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*