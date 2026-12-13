# Solbeat — State of the Solana Network

> Generated 2026-12-13T09:36:17Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1113 is 33% complete (~17h remaining), with the cluster processing ~1,157 TPS (1,157 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $332.1K of Real Economic Value over the last 24h ($231/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.00 (+0.6% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,959,774 |
| Block height | 458,966,901 |
| Epoch | 1113 (33.28% complete, ~17.2h left) |
| TPS (10 min avg) | 1,157 |
| Non-vote TPS | 1,157 |
| Slot time (measured) | 214.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 113,795,703 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.00 (+0.6%/24h) |
| Market cap | $34.5B |
| **REV (24h)** | **$332.1K** (fees $256.3K + Jito tips $75.8K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $888.3M (-19.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,326,986 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($131.2M), Meteora DLMM ($116.5M), PumpSwap ($109.9M), Raydium AMM ($90.1M), Orca DEX ($88.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 44 |
| Delinquent stake | 0.14% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 670 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,370,083 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,344,582 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,392,762 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,265,394 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,970,399 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,975,460 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,297 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,971,463 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,641 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,768 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**32/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 55.2 |
| fear greed | 7 |
| momentum | 35.0 |
| news | 18 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 55.17% · headline tone (48h): -4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,147 |
| Raydium AMM v4 | 348 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 30 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,405 |
| Coinbase (hot) | 16,087 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10600 ms |
| solana_rpc_validators | OK | 206 ms |
| coingecko | OK | 1675 ms |
| defillama_tvl | OK | 768 ms |
| defillama_dex | OK | 893 ms |
| defillama_fees | OK | 1481 ms |
| defillama_stablecoins | OK | 109 ms |
| defillama_xstocks | FAILED | 575 ms |
| jito_kobe | OK | 375 ms |
| stakewiz | OK | 1062 ms |
| github | OK | 938 ms |
| solana_com_news | FAILED | 138 ms |
| sentiment | OK | 2209 ms |
| solana_status_page | OK | 426 ms |
| solana_rpc_whales | OK | 1108 ms |
| solana_rpc_programs | OK | 2273 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*