# Solbeat — State of the Solana Network

> Generated 2026-12-25T08:29:08Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 38% complete (~16h remaining), with the cluster processing ~1,837 TPS (1,837 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $368.3K of Real Economic Value over the last 24h ($256/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.74 (+2.7% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,730,841 |
| Block height | 463,731,234 |
| Epoch | 1124 (37.69% complete, ~16.2h left) |
| TPS (10 min avg) | 1,837 |
| Non-vote TPS | 1,837 |
| Slot time (measured) | 216.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 134,445,128 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.74 (+2.7%/24h) |
| Market cap | $36.8B |
| **REV (24h)** | **$368.3K** (fees $294.3K + Jito tips $74.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (11.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,349 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($170.9M), Manifest Trade ($170.4M), PumpSwap ($170.4M), Raydium AMM ($140.4M), BisonFi ($127.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 50 |
| Delinquent stake | 0.16% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 14.1% / 5.0% |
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

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 15 |
| momentum | 67.9 |
| news | 50 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 810 |
| Raydium AMM v4 | 526 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 25 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 67,344 |
| Coinbase (hot) | 85,057 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9972 ms |
| solana_rpc_validators | OK | 262 ms |
| coingecko | OK | 1710 ms |
| defillama_tvl | OK | 409 ms |
| defillama_dex | OK | 61 ms |
| defillama_fees | OK | 1382 ms |
| defillama_stablecoins | OK | 797 ms |
| defillama_xstocks | FAILED | 831 ms |
| jito_kobe | OK | 139 ms |
| stakewiz | OK | 1306 ms |
| github | FAILED | 6136 ms |
| solana_com_news | FAILED | 55 ms |
| sentiment | OK | 2302 ms |
| solana_status_page | OK | 227 ms |
| solana_rpc_whales | OK | 1021 ms |
| solana_rpc_programs | OK | 3692 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*