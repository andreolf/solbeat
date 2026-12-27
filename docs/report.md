# Solbeat — State of the Solana Network

> Generated 2026-12-27T17:25:58Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1126 is 57% complete (~11h remaining), with the cluster processing ~2,148 TPS (2,148 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $345.4K of Real Economic Value over the last 24h ($240/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.59 (+0.7% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,679,486 |
| Block height | 464,678,748 |
| Epoch | 1126 (57.29% complete, ~11.1h left) |
| TPS (10 min avg) | 2,148 |
| Non-vote TPS | 2,148 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 161,536,603 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.59 (+0.7%/24h) |
| Market cap | $36.1B |
| **REV (24h)** | **$345.4K** (fees $273.9K + Jito tips $71.5K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $908.1M (-27.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,691,613 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($196.4M), Raydium AMM ($83.4M), pump.fun ($83.0M), BisonFi ($80.9M), Orca DEX ($76.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 53 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,221,211 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,295,510 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,154,319 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,445,423 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,884,768 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,065,285 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,966,481 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,154,256 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,403 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,600,848 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.7 |
| fear greed | 16 |
| momentum | 39.1 |
| news | 74 |

Crypto Fear & Greed: 16 (Extreme Fear) · CoinGecko votes bullish: 76.67% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 431 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 77 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 59,051 |
| Coinbase (hot) | 56,545 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 12482 ms |
| solana_rpc_validators | OK | 388 ms |
| coingecko | OK | 1644 ms |
| defillama_tvl | OK | 782 ms |
| defillama_dex | OK | 984 ms |
| defillama_fees | OK | 12802 ms |
| defillama_stablecoins | OK | 670 ms |
| defillama_xstocks | FAILED | 659 ms |
| jito_kobe | OK | 257 ms |
| stakewiz | OK | 1089 ms |
| github | OK | 787 ms |
| solana_com_news | FAILED | 230 ms |
| sentiment | OK | 2196 ms |
| solana_status_page | OK | 199 ms |
| solana_rpc_whales | OK | 1032 ms |
| solana_rpc_programs | OK | 1973 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*