# Solbeat — State of the Solana Network

> Generated 2026-12-24T22:45:14Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 0% complete (~26h remaining), with the cluster processing ~2,246 TPS (2,246 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $405.2K of Real Economic Value over the last 24h ($281/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.88 (+3.3% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.3% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,568,746 |
| Block height | 463,569,319 |
| Epoch | 1124 (0.17% complete, ~26.0h left) |
| TPS (10 min avg) | 2,246 |
| Non-vote TPS | 2,246 |
| Slot time (measured) | 216.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 154,048,455 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.88 (+3.3%/24h) |
| Market cap | $36.3B |
| **REV (24h)** | **$405.2K** (fees $310.7K + Jito tips $94.5K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-14.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,626 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Manifest Trade ($159.7M), Orca DEX ($156.2M), Raydium AMM ($145.6M), BisonFi ($127.2M), Deriverse ($123.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.26% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 14.1% / 5% |
| Alpenglow BLS-key readiness | 678 validators, 100.0% of stake |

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

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.0 |
| fear greed | 13 |
| momentum | 56.7 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 72.0% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,203 |
| Raydium AMM v4 | 668 |
| Orca Whirlpool | 1,203 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 45 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 85,994 |
| Coinbase (hot) | 99,398 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10411 ms |
| solana_rpc_validators | OK | 182 ms |
| coingecko | OK | 1759 ms |
| defillama_tvl | OK | 128 ms |
| defillama_dex | OK | 1145 ms |
| defillama_fees | OK | 161 ms |
| defillama_stablecoins | OK | 816 ms |
| defillama_xstocks | FAILED | 6891 ms |
| jito_kobe | OK | 136 ms |
| stakewiz | OK | 1361 ms |
| github | OK | 951 ms |
| solana_com_news | FAILED | 113 ms |
| sentiment | OK | 2320 ms |
| solana_status_page | OK | 273 ms |
| solana_rpc_whales | OK | 906 ms |
| solana_rpc_programs | OK | 1736 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*