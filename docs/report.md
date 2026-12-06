# Solbeat — State of the Solana Network

> Generated 2026-12-06T15:14:15Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1107 is 1% complete (~25h remaining), with the cluster processing ~2,271 TPS (2,271 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $571.2K of Real Economic Value over the last 24h ($397/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.40 (+12.2% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 6 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,228,234 |
| Block height | 456,237,383 |
| Epoch | 1107 (0.98% complete, ~25.2h left) |
| TPS (10 min avg) | 2,271 |
| Non-vote TPS | 2,271 |
| Slot time (measured) | 211.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 129,728,780 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0027 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.40 (+12.2%/24h) |
| Market cap | $36.4B |
| **REV (24h)** | **$571.2K** (fees $346.8K + Jito tips $224.4K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.2B |
| DEX volume (24h) | $2.2B (-5.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,112,078 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: BisonFi ($327.6M), Orca DEX ($289.9M), Meteora DLMM ($220.0M), Scorch ($185.7M), Raydium AMM ($164.0M)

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

- **[WARNING]** TPS spike: 2,271 vs 12h mean 1,482 (z=+2.1)
- **[WARNING]** Solana TVL contraction (z=-2.2 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved +12.2% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**36/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.2 |
| fear greed | 8 |
| momentum | 23.6 |
| news | 26 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 76.19% · headline tone (48h): -3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,382 |
| Raydium AMM v4 | 367 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 21 |
| Marinade | 3 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 28,843 |
| Coinbase (hot) | 40,738 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9934 ms |
| solana_rpc_validators | OK | 205 ms |
| coingecko | OK | 1649 ms |
| defillama_tvl | OK | 100 ms |
| defillama_dex | OK | 1125 ms |
| defillama_fees | OK | 951 ms |
| defillama_stablecoins | OK | 726 ms |
| defillama_xstocks | FAILED | 24 ms |
| jito_kobe | OK | 148 ms |
| stakewiz | OK | 1359 ms |
| github | OK | 736 ms |
| solana_com_news | FAILED | 25 ms |
| sentiment | OK | 2487 ms |
| solana_status_page | OK | 166 ms |
| solana_rpc_whales | OK | 928 ms |
| solana_rpc_programs | OK | 1643 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*