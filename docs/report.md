# Solbeat — State of the Solana Network

> Generated 2026-12-18T08:03:19Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1117 is 90% complete (~3h remaining), with the cluster processing ~1,452 TPS (1,452 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $397.1K of Real Economic Value over the last 24h ($276/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.56 (-0.8% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,930,946 |
| Block height | 460,932,759 |
| Epoch | 1117 (89.57% complete, ~2.7h left) |
| TPS (10 min avg) | 1,452 |
| Non-vote TPS | 1,452 |
| Slot time (measured) | 217.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 127,269,631 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0025 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.56 (-0.8%/24h) |
| Market cap | $33.1B |
| **REV (24h)** | **$397.1K** (fees $321.1K + Jito tips $76.0K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (-4.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,652,191 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($151.6M), Raydium AMM ($130.7M), BisonFi ($130.0M), PumpSwap ($111.1M), Meteora DLMM ($110.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 45 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,516,919 | 4.0% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,375,158 | 3.96% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,059,286 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,366,289 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,980,527 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,151,826 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,907,483 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,073,209 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,691 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,498,498 | 1.57% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 70.6 |
| fear greed | 10 |
| momentum | 41.0 |
| news | 66 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 70.59% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 703 |
| Raydium AMM v4 | 703 |
| Orca Whirlpool | 703 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 16 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 38,750 |
| Coinbase (hot) | 27,336 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10613 ms |
| solana_rpc_validators | OK | 349 ms |
| coingecko | OK | 1694 ms |
| defillama_tvl | OK | 211 ms |
| defillama_dex | OK | 1241 ms |
| defillama_fees | OK | 1021 ms |
| defillama_stablecoins | OK | 89 ms |
| defillama_xstocks | FAILED | 30 ms |
| jito_kobe | OK | 115 ms |
| stakewiz | OK | 969 ms |
| github | OK | 1039 ms |
| solana_com_news | FAILED | 136 ms |
| sentiment | OK | 2299 ms |
| solana_status_page | OK | 252 ms |
| solana_rpc_whales | OK | 1200 ms |
| solana_rpc_programs | OK | 2197 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*