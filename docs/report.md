# Solbeat — State of the Solana Network

> Generated 2026-12-05T03:50:02Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1105 is 63% complete (~10h remaining), with the cluster processing ~1,798 TPS (1,798 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $478.1K of Real Economic Value over the last 24h ($332/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $56.79 (-17.0% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 7 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,631,590 |
| Block height | 455,641,850 |
| Epoch | 1105 (62.87% complete, ~9.5h left) |
| TPS (10 min avg) | 1,798 |
| Non-vote TPS | 1,798 |
| Slot time (measured) | 213.6 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 245,992,788 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $56.79 (-17.0%/24h) |
| Market cap | $33.6B |
| **REV (24h)** | **$478.1K** (fees $387.2K + Jito tips $90.9K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.3B |
| DEX volume (24h) | $2.4B (-5.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,002,455 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($561.3M), BisonFi ($347.2M), Meteora DLMM ($257.8M), PumpSwap ($182.1M), Raydium AMM ($161.6M)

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

- **[WARNING]** TPS drop: 1,798 vs 12h mean 2,893 (z=-2.3)
- **[WARNING]** SOL price contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Solana TVL contraction (z=-2.5 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved -17.0% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**37/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 9 |
| momentum | 17.2 |
| news | 66 |

Crypto Fear & Greed: 9 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 796 |
| Raydium AMM v4 | 796 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 138 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,280 |
| Coinbase (hot) | 40,875 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10192 ms |
| solana_rpc_validators | OK | 287 ms |
| coingecko | OK | 1670 ms |
| defillama_tvl | OK | 674 ms |
| defillama_dex | OK | 903 ms |
| defillama_fees | OK | 1510 ms |
| defillama_stablecoins | OK | 844 ms |
| defillama_xstocks | FAILED | 583 ms |
| jito_kobe | OK | 291 ms |
| stakewiz | OK | 1011 ms |
| github | OK | 789 ms |
| solana_com_news | FAILED | 94 ms |
| sentiment | OK | 2247 ms |
| solana_status_page | OK | 442 ms |
| solana_rpc_whales | OK | 1097 ms |
| solana_rpc_programs | OK | 2021 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*