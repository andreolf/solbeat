# Solbeat — State of the Solana Network

> Generated 2026-12-03T21:26:31Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 45% complete (~14h remaining), with the cluster processing ~3,830 TPS (3,830 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $464.9K of Real Economic Value over the last 24h ($323/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $69.68 (-3.5% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,121,321 |
| Block height | 455,132,147 |
| Epoch | 1104 (44.75% complete, ~14.2h left) |
| TPS (10 min avg) | 3,830 |
| Non-vote TPS | 3,830 |
| Slot time (measured) | 214.6 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 209,678,835 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $69.68 (-3.5%/24h) |
| Market cap | $41.2B |
| **REV (24h)** | **$464.9K** (fees $363.6K + Jito tips $101.3K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-11.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,000 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($420.4M), Raydium AMM ($251.1M), BisonFi ($148.2M), Meteora DLMM ($146.3M), Manifest Trade ($138.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 36 |
| Delinquent stake | 0.17% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.1% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,786,177 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,323,681 | 3.86% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,610,276 | 2.75% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,147,349 | 2.4% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,942,453 | 2.35% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,623,623 | 2.28% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,125,958 | 2.16% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,081,405 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,320 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,745,202 | 1.6% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 3,830 vs 12h mean 2,370 (z=+3.3)
- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.5 |
| fear greed | 13 |
| momentum | 38.7 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 73.47% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,093 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 49 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,281 |
| Coinbase (hot) | 10,368 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10036 ms |
| solana_rpc_validators | OK | 287 ms |
| coingecko | OK | 1729 ms |
| defillama_tvl | OK | 997 ms |
| defillama_dex | OK | 1185 ms |
| defillama_fees | OK | 1009 ms |
| defillama_stablecoins | OK | 911 ms |
| defillama_xstocks | FAILED | 735 ms |
| jito_kobe | OK | 235 ms |
| stakewiz | OK | 1348 ms |
| github | OK | 676 ms |
| solana_com_news | FAILED | 95 ms |
| sentiment | OK | 2271 ms |
| solana_status_page | OK | 306 ms |
| solana_rpc_whales | OK | 1168 ms |
| solana_rpc_programs | OK | 2025 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*