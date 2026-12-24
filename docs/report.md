# Solbeat — State of the Solana Network

> Generated 2026-12-24T15:37:04Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1123 is 73% complete (~7h remaining), with the cluster processing ~1,784 TPS (1,784 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $406.0K of Real Economic Value over the last 24h ($282/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.66 (+6.1% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,450,265 |
| Block height | 463,451,010 |
| Epoch | 1123 (72.75% complete, ~7.1h left) |
| TPS (10 min avg) | 1,784 |
| Non-vote TPS | 1,784 |
| Slot time (measured) | 217.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 139,829,448 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.66 (+6.1%/24h) |
| Market cap | $36.8B |
| **REV (24h)** | **$406.0K** (fees $310.7K + Jito tips $95.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-14.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,527,491 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($152.8M), Manifest Trade ($136.8M), Raydium AMM ($129.7M), Deriverse ($128.6M), BisonFi ($127.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 14.4% / 5% |
| Alpenglow BLS-key readiness | 679 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,735,594 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,308,047 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,091,278 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,473,619 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,878,026 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,039 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,923,483 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,127,460 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,412 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,576,669 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 79.2 |
| fear greed | 13 |
| momentum | 58.9 |
| news | 42 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 79.17% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,436 |
| Raydium AMM v4 | 1,436 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 34 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 33,419 |
| Coinbase (hot) | 23,544 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9971 ms |
| solana_rpc_validators | OK | 93 ms |
| coingecko | OK | 1630 ms |
| defillama_tvl | OK | 38 ms |
| defillama_dex | OK | 35 ms |
| defillama_fees | OK | 675 ms |
| defillama_stablecoins | OK | 165 ms |
| defillama_xstocks | FAILED | 148 ms |
| jito_kobe | OK | 89 ms |
| stakewiz | OK | 671 ms |
| github | OK | 646 ms |
| solana_com_news | FAILED | 32 ms |
| sentiment | OK | 2058 ms |
| solana_status_page | OK | 136 ms |
| solana_rpc_whales | OK | 817 ms |
| solana_rpc_programs | OK | 1369 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*