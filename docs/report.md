# Solbeat — State of the Solana Network

> Generated 2026-12-20T01:50:42Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1119 is 50% complete (~13h remaining), with the cluster processing ~1,470 TPS (1,470 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $384.4K of Real Economic Value over the last 24h ($267/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.94 (+1.0% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,624,544 |
| Block height | 461,626,191 |
| Epoch | 1119 (50.13% complete, ~12.9h left) |
| TPS (10 min avg) | 1,470 |
| Non-vote TPS | 1,470 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 140,734,552 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.94 (+1.0%/24h) |
| Market cap | $35.7B |
| **REV (24h)** | **$384.4K** (fees $305.7K + Jito tips $78.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $915.5M (-9.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,858,275 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($113.8M), Orca DEX ($111.3M), Raydium AMM ($108.2M), PumpSwap ($100.9M), pump.fun ($88.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 49 |
| Delinquent stake | 0.12% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 675 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,686,477 | 4.03% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,304,189 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,059,335 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,399,083 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,986,324 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,211,726 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,952,954 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,085,031 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,934,484 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,542,894 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.5 |
| fear greed | 13 |
| momentum | 51.0 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 77.55% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 534 |
| Orca Whirlpool | 828 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 16 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 34,791 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10328 ms |
| solana_rpc_validators | OK | 299 ms |
| coingecko | OK | 1645 ms |
| defillama_tvl | OK | 632 ms |
| defillama_dex | OK | 904 ms |
| defillama_fees | OK | 1567 ms |
| defillama_stablecoins | OK | 691 ms |
| defillama_xstocks | FAILED | 657 ms |
| jito_kobe | OK | 266 ms |
| stakewiz | OK | 1081 ms |
| github | OK | 734 ms |
| solana_com_news | FAILED | 94 ms |
| sentiment | OK | 2162 ms |
| solana_status_page | OK | 328 ms |
| solana_rpc_whales | OK | 1113 ms |
| solana_rpc_programs | OK | 2215 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*