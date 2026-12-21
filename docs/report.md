# Solbeat — State of the Solana Network

> Generated 2026-12-21T10:49:43Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1120 is 77% complete (~6h remaining), with the cluster processing ~1,152 TPS (1,152 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $302.2K of Real Economic Value over the last 24h ($210/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.93 (-3.0% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,173,427 |
| Block height | 462,174,981 |
| Epoch | 1120 (77.18% complete, ~5.9h left) |
| TPS (10 min avg) | 1,152 |
| Non-vote TPS | 1,152 |
| Slot time (measured) | 217.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 110,831,629 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.93 (-3.0%/24h) |
| Market cap | $34.5B |
| **REV (24h)** | **$302.2K** (fees $243.6K + Jito tips $58.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $884.5M (3.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,913,116 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($148.1M), PumpSwap ($130.3M), Raydium AMM ($109.3M), BisonFi ($106.4M), pump.fun ($75.0M)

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

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 62.5 |
| fear greed | 14 |
| momentum | 55.2 |
| news | 58 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 62.5% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 667 |
| Raydium AMM v4 | 1,200 |
| Orca Whirlpool | 1,200 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 43 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 28,202 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10422 ms |
| solana_rpc_validators | OK | 281 ms |
| coingecko | OK | 1725 ms |
| defillama_tvl | OK | 245 ms |
| defillama_dex | OK | 1263 ms |
| defillama_fees | OK | 1035 ms |
| defillama_stablecoins | OK | 793 ms |
| defillama_xstocks | FAILED | 818 ms |
| jito_kobe | OK | 122 ms |
| stakewiz | OK | 1390 ms |
| github | OK | 780 ms |
| solana_com_news | FAILED | 72 ms |
| sentiment | OK | 3454 ms |
| solana_status_page | OK | 233 ms |
| solana_rpc_whales | OK | 1117 ms |
| solana_rpc_programs | OK | 1910 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*