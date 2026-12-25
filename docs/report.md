# Solbeat — State of the Solana Network

> Generated 2026-12-25T01:47:53Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 12% complete (~23h remaining), with the cluster processing ~1,672 TPS (1,672 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $367.3K of Real Economic Value over the last 24h ($255/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.40 (+4.0% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,619,386 |
| Block height | 463,619,875 |
| Epoch | 1124 (11.89% complete, ~23.0h left) |
| TPS (10 min avg) | 1,672 |
| Non-vote TPS | 1,672 |
| Slot time (measured) | 217.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 154,663,370 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.40 (+4.0%/24h) |
| Market cap | $36.6B |
| **REV (24h)** | **$367.3K** (fees $294.3K + Jito tips $73.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (6.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,450 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Manifest Trade ($172.7M), Orca DEX ($168.4M), Raydium AMM ($149.4M), BisonFi ($127.2M), Deriverse ($121.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 642 / 48 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 14.1% / 5.0% |
| Alpenglow BLS-key readiness | 679 validators, 100.0% of stake |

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

**54/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.2 |
| fear greed | 15 |
| momentum | 64.0 |
| news | 66 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 69.23% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 763 |
| Raydium AMM v4 | 763 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 25 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 78,456 |
| Coinbase (hot) | 96,296 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10724 ms |
| solana_rpc_validators | OK | 189 ms |
| coingecko | OK | 1813 ms |
| defillama_tvl | OK | 71 ms |
| defillama_dex | OK | 74 ms |
| defillama_fees | OK | 1045 ms |
| defillama_stablecoins | OK | 115 ms |
| defillama_xstocks | FAILED | 762 ms |
| jito_kobe | OK | 222 ms |
| stakewiz | OK | 1331 ms |
| github | OK | 976 ms |
| solana_com_news | FAILED | 100 ms |
| sentiment | OK | 2360 ms |
| solana_status_page | OK | 329 ms |
| solana_rpc_whales | OK | 942 ms |
| solana_rpc_programs | OK | 1672 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*