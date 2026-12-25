# Solbeat — State of the Solana Network

> Generated 2026-12-25T15:46:47Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1124 is 66% complete (~9h remaining), with the cluster processing ~2,091 TPS (2,091 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $366.7K of Real Economic Value over the last 24h ($255/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.74 (-1.0% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,852,255 |
| Block height | 463,852,524 |
| Epoch | 1124 (65.8% complete, ~8.9h left) |
| TPS (10 min avg) | 2,091 |
| Non-vote TPS | 2,091 |
| Slot time (measured) | 217.2 ms |
| Confirmation time (measured) | 0.43 s |
| Finality time (measured) | 0.43 s — **Alpenglow active** |
| Est. daily transactions | 132,243,414 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.74 (-1.0%/24h) |
| Market cap | $36.2B |
| **REV (24h)** | **$366.7K** (fees $294.3K + Jito tips $72.5K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (13.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,582,239 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Manifest Trade ($182.7M), Orca DEX ($178.4M), PumpSwap ($170.4M), BisonFi ($127.7M), Raydium AMM ($121.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 14.3% / 5% |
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

- **[WARNING]** TPS spike: 2,091 vs 12h mean 1,514 (z=+2.3)

## Solana Pulse — sentiment (experimental)

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.4 |
| fear greed | 15 |
| momentum | 67.3 |
| news | 50 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 72.41% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 998 |
| Raydium AMM v4 | 599 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 59,531 |
| Coinbase (hot) | 40,779 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10841 ms |
| solana_rpc_validators | OK | 375 ms |
| coingecko | OK | 1781 ms |
| defillama_tvl | OK | 151 ms |
| defillama_dex | OK | 125 ms |
| defillama_fees | OK | 1487 ms |
| defillama_stablecoins | OK | 743 ms |
| defillama_xstocks | FAILED | 628 ms |
| jito_kobe | OK | 162 ms |
| stakewiz | OK | 1173 ms |
| github | OK | 650 ms |
| solana_com_news | FAILED | 136 ms |
| sentiment | OK | 2289 ms |
| solana_status_page | OK | 361 ms |
| solana_rpc_whales | OK | 1206 ms |
| solana_rpc_programs | OK | 2239 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*