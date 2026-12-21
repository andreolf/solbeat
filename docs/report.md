# Solbeat — State of the Solana Network

> Generated 2026-12-21T17:56:25Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 5% complete (~25h remaining), with the cluster processing ~2,222 TPS (2,222 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $324.5K of Real Economic Value over the last 24h ($225/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.31 (-4.8% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,291,779 |
| Block height | 462,293,241 |
| Epoch | 1121 (4.58% complete, ~24.7h left) |
| TPS (10 min avg) | 2,222 |
| Non-vote TPS | 2,222 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 166,301,324 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0015 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.31 (-4.8%/24h) |
| Market cap | $34.2B |
| **REV (24h)** | **$324.5K** (fees $243.6K + Jito tips $80.9K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.5M (0.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,328 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: PumpSwap ($130.3M), Orca DEX ($129.5M), Raydium AMM ($120.3M), BisonFi ($102.8M), Meteora DLMM ($73.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 48 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.5% / 5.0% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,705,804 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,659 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,068,164 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,432,151 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,988,496 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,239,145 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,400 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,104,879 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,939,401 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,563,335 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 85.7 |
| fear greed | 14 |
| momentum | 51.8 |
| news | 50 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 85.71% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,141 |
| Raydium AMM v4 | 453 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 59 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,573 |
| Coinbase (hot) | 29,117 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11797 ms |
| solana_rpc_validators | OK | 67 ms |
| coingecko | OK | 1697 ms |
| defillama_tvl | OK | 60 ms |
| defillama_dex | OK | 780 ms |
| defillama_fees | OK | 60 ms |
| defillama_stablecoins | OK | 157 ms |
| defillama_xstocks | FAILED | 28 ms |
| jito_kobe | OK | 161 ms |
| stakewiz | OK | 681 ms |
| github | OK | 607 ms |
| solana_com_news | FAILED | 36 ms |
| sentiment | OK | 2150 ms |
| solana_status_page | OK | 186 ms |
| solana_rpc_whales | OK | 757 ms |
| solana_rpc_programs | OK | 1359 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*