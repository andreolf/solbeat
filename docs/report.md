# Solbeat — State of the Solana Network

> Generated 2026-12-27T04:37:54Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1126 is 8% complete (~24h remaining), with the cluster processing ~1,889 TPS (1,889 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $344.5K of Real Economic Value over the last 24h ($239/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.82 (+0.1% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,466,192 |
| Block height | 464,465,810 |
| Epoch | 1126 (7.91% complete, ~23.9h left) |
| TPS (10 min avg) | 1,889 |
| Non-vote TPS | 1,889 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 170,899,099 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.82 (+0.1%/24h) |
| Market cap | $35.6B |
| **REV (24h)** | **$344.5K** (fees $273.9K + Jito tips $70.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.0B (-16.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,691,808 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($229.5M), BisonFi ($107.9M), Orca DEX ($100.9M), Raydium AMM ($99.6M), pump.fun ($74.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 53 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 678 validators, 100.0% of stake |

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

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.3 |
| fear greed | 16 |
| momentum | 41.8 |
| news | 34 |

Crypto Fear & Greed: 16 (Extreme Fear) · CoinGecko votes bullish: 77.27% · headline tone (48h): -2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,284 |
| Raydium AMM v4 | 473 |
| Orca Whirlpool | 360 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 99 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 28,875 |
| Coinbase (hot) | 33,186 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10471 ms |
| solana_rpc_validators | OK | 383 ms |
| coingecko | OK | 1692 ms |
| defillama_tvl | OK | 686 ms |
| defillama_dex | OK | 491 ms |
| defillama_fees | OK | 1538 ms |
| defillama_stablecoins | OK | 1117 ms |
| defillama_xstocks | FAILED | 614 ms |
| jito_kobe | OK | 342 ms |
| stakewiz | OK | 1112 ms |
| github | OK | 772 ms |
| solana_com_news | FAILED | 77 ms |
| sentiment | OK | 2210 ms |
| solana_status_page | OK | 292 ms |
| solana_rpc_whales | OK | 1090 ms |
| solana_rpc_programs | OK | 4061 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*