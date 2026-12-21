# Solbeat — State of the Solana Network

> Generated 2026-12-21T13:53:37Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1120 is 89% complete (~3h remaining), with the cluster processing ~1,473 TPS (1,473 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $302.1K of Real Economic Value over the last 24h ($210/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.62 (-6.0% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,224,369 |
| Block height | 462,225,923 |
| Epoch | 1120 (88.97% complete, ~2.9h left) |
| TPS (10 min avg) | 1,473 |
| Non-vote TPS | 1,473 |
| Slot time (measured) | 216.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 107,694,907 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.62 (-6.0%/24h) |
| Market cap | $34.3B |
| **REV (24h)** | **$302.1K** (fees $243.6K + Jito tips $58.5K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.5M (0.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,913,078 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($153.4M), PumpSwap ($130.3M), Raydium AMM ($106.3M), BisonFi ($102.8M), Meteora DLMM ($73.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 642 / 45 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 14.0% / 5.0% |
| Alpenglow BLS-key readiness | 675 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,693,080 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,916 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,080,303 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,425,377 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,986,984 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,214,016 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,955,737 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,065,415 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,935,059 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,553,987 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.3 |
| fear greed | 14 |
| momentum | 52.5 |
| news | 66 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 73.33% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,497 |
| Raydium AMM v4 | 375 |
| Orca Whirlpool | 1,497 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 62 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 24,484 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10185 ms |
| solana_rpc_validators | OK | 282 ms |
| coingecko | OK | 1716 ms |
| defillama_tvl | OK | 1106 ms |
| defillama_dex | OK | 1140 ms |
| defillama_fees | OK | 1108 ms |
| defillama_stablecoins | OK | 280 ms |
| defillama_xstocks | FAILED | 34 ms |
| jito_kobe | OK | 207 ms |
| stakewiz | OK | 1370 ms |
| github | OK | 931 ms |
| solana_com_news | FAILED | 139 ms |
| sentiment | OK | 2260 ms |
| solana_status_page | OK | 341 ms |
| solana_rpc_whales | OK | 1345 ms |
| solana_rpc_programs | OK | 1919 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*