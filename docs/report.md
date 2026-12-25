# Solbeat — State of the Solana Network

> Generated 2026-12-25T02:18:19Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 14% complete (~22h remaining), with the cluster processing ~1,581 TPS (1,581 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $368.3K of Real Economic Value over the last 24h ($256/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.58 (+4.1% / 24h). Decentralization: Nakamoto coefficient 18, 642 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,627,838 |
| Block height | 463,628,327 |
| Epoch | 1124 (13.85% complete, ~22.3h left) |
| TPS (10 min avg) | 1,581 |
| Non-vote TPS | 1,581 |
| Slot time (measured) | 215.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 154,071,277 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.58 (+4.1%/24h) |
| Market cap | $36.7B |
| **REV (24h)** | **$368.3K** (fees $294.3K + Jito tips $74.1K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (11.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,442 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Manifest Trade ($172.7M), PumpSwap ($170.4M), Orca DEX ($168.4M), Raydium AMM ($149.4M), BisonFi ($127.2M)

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

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.2 |
| fear greed | 15 |
| momentum | 67.1 |
| news | 58 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 69.23% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 626 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 14 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 75,751 |
| Coinbase (hot) | 93,932 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9718 ms |
| solana_rpc_validators | OK | 184 ms |
| coingecko | OK | 1807 ms |
| defillama_tvl | OK | 111 ms |
| defillama_dex | OK | 1106 ms |
| defillama_fees | OK | 1023 ms |
| defillama_stablecoins | OK | 122 ms |
| defillama_xstocks | FAILED | 61 ms |
| jito_kobe | OK | 140 ms |
| stakewiz | OK | 1343 ms |
| github | OK | 937 ms |
| solana_com_news | FAILED | 89 ms |
| sentiment | OK | 2282 ms |
| solana_status_page | OK | 310 ms |
| solana_rpc_whales | OK | 902 ms |
| solana_rpc_programs | OK | 1637 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*