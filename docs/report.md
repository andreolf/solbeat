# Solbeat — State of the Solana Network

> Generated 2026-12-19T05:21:10Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1118 is 71% complete (~8h remaining), with the cluster processing ~1,491 TPS (1,491 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $391.0K of Real Economic Value over the last 24h ($272/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.83 (+8.0% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,283,758 |
| Block height | 461,285,475 |
| Epoch | 1118 (71.24% complete, ~7.5h left) |
| TPS (10 min avg) | 1,491 |
| Non-vote TPS | 1,491 |
| Slot time (measured) | 218.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 146,783,829 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.83 (+8.0%/24h) |
| Market cap | $35.6B |
| **REV (24h)** | **$391.0K** (fees $305.7K + Jito tips $85.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $1.1B (0.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,703,292 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($162.6M), Raydium AMM ($135.8M), BisonFi ($121.0M), Meteora DLMM ($112.1M), PumpSwap ($102.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 44 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,545,408 | 4.01% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,296,380 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,045,708 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,323,790 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,984,767 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,219,285 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,921,892 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,196 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,650 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,523,885 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.1 |
| fear greed | 12 |
| momentum | 56.5 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 72.09% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,170 |
| Raydium AMM v4 | 350 |
| Orca Whirlpool | 1,170 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 113 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,575 |
| Coinbase (hot) | 42,765 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9668 ms |
| solana_rpc_validators | OK | 191 ms |
| coingecko | OK | 1698 ms |
| defillama_tvl | OK | 56 ms |
| defillama_dex | OK | 1450 ms |
| defillama_fees | OK | 2178 ms |
| defillama_stablecoins | OK | 231 ms |
| defillama_xstocks | FAILED | 944 ms |
| jito_kobe | OK | 672 ms |
| stakewiz | OK | 1354 ms |
| github | OK | 745 ms |
| solana_com_news | FAILED | 43 ms |
| sentiment | OK | 2234 ms |
| solana_status_page | OK | 203 ms |
| solana_rpc_whales | OK | 921 ms |
| solana_rpc_programs | OK | 1966 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*