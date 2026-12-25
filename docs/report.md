# Solbeat — State of the Solana Network

> Generated 2026-12-25T19:08:02Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 79% complete (~6h remaining), with the cluster processing ~2,009 TPS (2,009 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $367.0K of Real Economic Value over the last 24h ($255/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.02 (+1.7% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,908,149 |
| Block height | 463,908,358 |
| Epoch | 1124 (78.74% complete, ~5.5h left) |
| TPS (10 min avg) | 2,009 |
| Non-vote TPS | 2,009 |
| Slot time (measured) | 217.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 151,547,283 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.02 (+1.7%/24h) |
| Market cap | $36.4B |
| **REV (24h)** | **$367.0K** (fees $294.3K + Jito tips $72.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (13.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,180 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Manifest Trade ($175.1M), PumpSwap ($170.4M), Orca DEX ($164.7M), BisonFi ($127.7M), Raydium AMM ($125.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 53 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,203,129 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,288,387 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,112,926 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,463,897 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,881,856 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,248,954 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,931,338 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,139,604 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,743 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,587,477 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**56/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.0 |
| fear greed | 15 |
| momentum | 67.2 |
| news | 66 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 75.0% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 922 |
| Raydium AMM v4 | 922 |
| Orca Whirlpool | 922 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 58 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 57,334 |
| Coinbase (hot) | 39,478 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 12853 ms |
| solana_rpc_validators | OK | 350 ms |
| coingecko | OK | 1708 ms |
| defillama_tvl | OK | 235 ms |
| defillama_dex | OK | 896 ms |
| defillama_fees | OK | 1522 ms |
| defillama_stablecoins | OK | 1255 ms |
| defillama_xstocks | FAILED | 43 ms |
| jito_kobe | OK | 433 ms |
| stakewiz | OK | 1093 ms |
| github | OK | 756 ms |
| solana_com_news | FAILED | 103 ms |
| sentiment | OK | 2287 ms |
| solana_status_page | OK | 251 ms |
| solana_rpc_whales | OK | 1077 ms |
| solana_rpc_programs | OK | 1893 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*