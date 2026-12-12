# Solbeat — State of the Solana Network

> Generated 2026-12-12T17:44:36Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1112 is 72% complete (~7h remaining), with the cluster processing ~2,092 TPS (2,092 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $423.8K of Real Economic Value over the last 24h ($294/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.71 (+1.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,693,737 |
| Block height | 458,701,059 |
| Epoch | 1112 (71.7% complete, ~7.3h left) |
| TPS (10 min avg) | 2,092 |
| Non-vote TPS | 2,092 |
| Slot time (measured) | 216.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 135,179,512 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.71 (+1.6%/24h) |
| Market cap | $34.3B |
| **REV (24h)** | **$423.8K** (fees $314.1K + Jito tips $109.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.2B |
| DEX volume (24h) | $1.1B (0.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,235,645 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: PumpSwap ($164.5M), BisonFi ($131.2M), Orca DEX ($118.5M), Raydium AMM ($116.9M), Meteora DLMM ($116.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 44 |
| Delinquent stake | 0.2% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.9% / 5% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,346,658 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,329,427 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,401,710 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,238,975 | 2.47% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,968,109 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,988,782 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,928,114 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,985,455 | 1.93% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,242 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,461,344 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 7 |
| momentum | 52.5 |
| news | 42 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 789 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 94 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,405 |
| Coinbase (hot) | 21,782 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10614 ms |
| solana_rpc_validators | OK | 373 ms |
| coingecko | OK | 1654 ms |
| defillama_tvl | OK | 814 ms |
| defillama_dex | OK | 969 ms |
| defillama_fees | OK | 1506 ms |
| defillama_stablecoins | OK | 643 ms |
| defillama_xstocks | FAILED | 602 ms |
| jito_kobe | OK | 273 ms |
| stakewiz | OK | 1061 ms |
| github | OK | 804 ms |
| solana_com_news | FAILED | 134 ms |
| sentiment | OK | 2231 ms |
| solana_status_page | OK | 382 ms |
| solana_rpc_whales | OK | 1219 ms |
| solana_rpc_programs | OK | 2185 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*