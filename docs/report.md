# Solbeat — State of the Solana Network

> Generated 2026-12-09T16:52:43Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 89% complete (~3h remaining), with the cluster processing ~1,933 TPS (1,933 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $384.2K of Real Economic Value over the last 24h ($267/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $62.27 (+5.5% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,470,682 |
| Block height | 457,478,814 |
| Epoch | 1109 (88.58% complete, ~2.9h left) |
| TPS (10 min avg) | 1,933 |
| Non-vote TPS | 1,933 |
| Slot time (measured) | 214.1 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 139,540,920 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $62.27 (+5.5%/24h) |
| Market cap | $37.0B |
| **REV (24h)** | **$384.2K** (fees $294.4K + Jito tips $89.8K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.0B (-27.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,016 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($188.9M), Meteora DLMM ($140.9M), Raydium AMM ($132.5M), BisonFi ($119.3M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 38 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,257,790 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,202,296 | 3.93% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,349,123 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,218,770 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 10,157,192 | 2.46% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,023,233 | 2.19% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,889,433 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,941,890 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 7,033,699 | 1.7% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,421,685 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**35/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 74.2 |
| fear greed | 5 |
| momentum | 17.1 |
| news | 42 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 74.19% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 950 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 43 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 26,050 |
| Coinbase (hot) | 19,972 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10361 ms |
| solana_rpc_validators | OK | 292 ms |
| coingecko | OK | 1856 ms |
| defillama_tvl | OK | 83 ms |
| defillama_dex | OK | 1087 ms |
| defillama_fees | OK | 117 ms |
| defillama_stablecoins | OK | 824 ms |
| defillama_xstocks | FAILED | 47 ms |
| jito_kobe | OK | 132 ms |
| stakewiz | OK | 1355 ms |
| github | OK | 667 ms |
| solana_com_news | FAILED | 60 ms |
| sentiment | OK | 2314 ms |
| solana_status_page | OK | 289 ms |
| solana_rpc_whales | OK | 1114 ms |
| solana_rpc_programs | OK | 2002 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*