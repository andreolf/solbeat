# Solbeat — State of the Solana Network

> Generated 2026-12-09T15:39:54Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 84% complete (~4h remaining), with the cluster processing ~2,009 TPS (2,009 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $385.9K of Real Economic Value over the last 24h ($268/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $62.75 (+6.7% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.4% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,450,289 |
| Block height | 457,458,449 |
| Epoch | 1109 (83.86% complete, ~4.1h left) |
| TPS (10 min avg) | 2,009 |
| Non-vote TPS | 2,009 |
| Slot time (measured) | 211.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 122,013,755 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0024 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $62.75 (+6.7%/24h) |
| Market cap | $37.3B |
| **REV (24h)** | **$385.9K** (fees $294.4K + Jito tips $91.4K) |
| Chain TVL | $4.3B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.0B (-27.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,047 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($188.9M), Meteora DLMM ($140.9M), Raydium AMM ($128.9M), BisonFi ($119.3M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 39 |
| Delinquent stake | 0.41% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5% |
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

**34/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.0 |
| fear greed | 5 |
| momentum | 17.5 |
| news | 42 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 70.97% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 756 |
| Raydium AMM v4 | 756 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 21 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 26,446 |
| Coinbase (hot) | 21,138 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9138 ms |
| solana_rpc_validators | OK | 77 ms |
| coingecko | OK | 1600 ms |
| defillama_tvl | OK | 81 ms |
| defillama_dex | OK | 771 ms |
| defillama_fees | OK | 73 ms |
| defillama_stablecoins | OK | 86 ms |
| defillama_xstocks | FAILED | 158 ms |
| jito_kobe | OK | 287 ms |
| stakewiz | OK | 945 ms |
| github | OK | 826 ms |
| solana_com_news | FAILED | 28 ms |
| sentiment | OK | 2157 ms |
| solana_status_page | OK | 194 ms |
| solana_rpc_whales | OK | 778 ms |
| solana_rpc_programs | OK | 1449 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*