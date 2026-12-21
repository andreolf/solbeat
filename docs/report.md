# Solbeat — State of the Solana Network

> Generated 2026-12-21T20:28:47Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 14% complete (~22h remaining), with the cluster processing ~2,228 TPS (2,228 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $324.1K of Real Economic Value over the last 24h ($225/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.07 (-5.5% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,333,990 |
| Block height | 462,335,446 |
| Epoch | 1121 (14.35% complete, ~22.2h left) |
| TPS (10 min avg) | 2,228 |
| Non-vote TPS | 2,228 |
| Slot time (measured) | 216.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 177,805,572 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0014 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.07 (-5.5%/24h) |
| Market cap | $34.0B |
| **REV (24h)** | **$324.1K** (fees $243.6K + Jito tips $80.4K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.5M (0.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,223 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Raydium AMM ($136.3M), PumpSwap ($130.3M), Orca DEX ($129.5M), BisonFi ($102.8M), Meteora DLMM ($73.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 49 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5% |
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

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 83.3 |
| fear greed | 14 |
| momentum | 51.1 |
| news | 42 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 83.33% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,374 |
| Raydium AMM v4 | 485 |
| Orca Whirlpool | 1,374 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 149 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,573 |
| Coinbase (hot) | 30,543 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11480 ms |
| solana_rpc_validators | OK | 297 ms |
| coingecko | OK | 1647 ms |
| defillama_tvl | OK | 1511 ms |
| defillama_dex | OK | 3650 ms |
| defillama_fees | OK | 1638 ms |
| defillama_stablecoins | OK | 632 ms |
| defillama_xstocks | FAILED | 604 ms |
| jito_kobe | OK | 374 ms |
| stakewiz | OK | 1137 ms |
| github | OK | 812 ms |
| solana_com_news | FAILED | 83 ms |
| sentiment | OK | 2281 ms |
| solana_status_page | OK | 241 ms |
| solana_rpc_whales | OK | 1091 ms |
| solana_rpc_programs | OK | 1914 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*