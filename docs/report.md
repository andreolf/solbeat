# Solbeat — State of the Solana Network

> Generated 2026-12-06T20:49:32Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1107 is 23% complete (~20h remaining), with the cluster processing ~2,077 TPS (2,077 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $420.8K of Real Economic Value over the last 24h ($292/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $62.05 (+10.3% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 5 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,322,459 |
| Block height | 456,331,568 |
| Epoch | 1107 (22.79% complete, ~19.8h left) |
| TPS (10 min avg) | 2,077 |
| Non-vote TPS | 2,077 |
| Slot time (measured) | 213.8 ms |
| Confirmation time (measured) | 0.0 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 174,128,717 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $62.05 (+10.3%/24h) |
| Market cap | $36.8B |
| **REV (24h)** | **$420.8K** (fees $346.8K + Jito tips $74.0K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $12.2B |
| DEX volume (24h) | $2.2B (-5.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,111,814 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: BisonFi ($327.6M), Orca DEX ($239.4M), Meteora DLMM ($220.0M), Scorch ($185.7M), Raydium AMM ($154.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 34 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.3% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,274,084 | 3.92% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,122,930 | 3.88% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,313,098 | 2.72% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,151,958 | 2.44% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,030,194 | 2.41% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,023,172 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,846,835 | 2.13% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,926,475 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,930,094 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,389,601 | 1.54% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.1 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved +10.3% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.0 |
| fear greed | 8 |
| momentum | 25.9 |
| news | 58 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 77.05% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,361 |
| Raydium AMM v4 | 1,361 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 20 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 28,843 |
| Coinbase (hot) | 36,178 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10945 ms |
| solana_rpc_validators | OK | 363 ms |
| coingecko | OK | 1712 ms |
| defillama_tvl | OK | 119 ms |
| defillama_dex | OK | 930 ms |
| defillama_fees | OK | 1594 ms |
| defillama_stablecoins | OK | 137 ms |
| defillama_xstocks | FAILED | 50 ms |
| jito_kobe | OK | 215 ms |
| stakewiz | OK | 1086 ms |
| github | OK | 948 ms |
| solana_com_news | FAILED | 180 ms |
| sentiment | OK | 2174 ms |
| solana_status_page | OK | 588 ms |
| solana_rpc_whales | OK | 1101 ms |
| solana_rpc_programs | OK | 2006 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*