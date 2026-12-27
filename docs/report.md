# Solbeat — State of the Solana Network

> Generated 2026-12-27T21:07:41Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1126 is 72% complete (~7h remaining), with the cluster processing ~1,929 TPS (1,929 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $344.8K of Real Economic Value over the last 24h ($239/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.39 (+0.4% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,740,902 |
| Block height | 464,740,119 |
| Epoch | 1126 (71.51% complete, ~7.4h left) |
| TPS (10 min avg) | 1,929 |
| Non-vote TPS | 1,929 |
| Slot time (measured) | 217.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 187,665,688 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0015 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.39 (+0.4%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$344.8K** (fees $273.9K + Jito tips $71.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $908.1M (-27.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,691,537 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($196.4M), Raydium AMM ($91.2M), pump.fun ($83.0M), BisonFi ($80.9M), Orca DEX ($76.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 53 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5.0% |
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

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 78.1 |
| fear greed | 16 |
| momentum | 38.9 |
| news | 82 |

Crypto Fear & Greed: 16 (Extreme Fear) · CoinGecko votes bullish: 78.13% · headline tone (48h): +4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 887 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 35 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 51,728 |
| Coinbase (hot) | 55,294 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10840 ms |
| solana_rpc_validators | OK | 217 ms |
| coingecko | OK | 1756 ms |
| defillama_tvl | OK | 117 ms |
| defillama_dex | OK | 69 ms |
| defillama_fees | OK | 1025 ms |
| defillama_stablecoins | OK | 1282 ms |
| defillama_xstocks | FAILED | 57 ms |
| jito_kobe | OK | 227 ms |
| stakewiz | OK | 1336 ms |
| github | OK | 956 ms |
| solana_com_news | FAILED | 91 ms |
| sentiment | OK | 2316 ms |
| solana_status_page | OK | 305 ms |
| solana_rpc_whales | OK | 997 ms |
| solana_rpc_programs | OK | 13421 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*