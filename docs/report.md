# Solbeat — State of the Solana Network

> Generated 2026-12-03T17:22:54Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 29% complete (~18h remaining), with the cluster processing ~2,528 TPS (2,528 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $462.7K of Real Economic Value over the last 24h ($321/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $68.25 (-5.4% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,053,203 |
| Block height | 455,064,112 |
| Epoch | 1104 (28.98% complete, ~18.3h left) |
| TPS (10 min avg) | 2,528 |
| Non-vote TPS | 2,528 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 223,795,821 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $68.25 (-5.4%/24h) |
| Market cap | $40.5B |
| **REV (24h)** | **$462.7K** (fees $363.6K + Jito tips $99.2K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-11.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,094 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($319.7M), Raydium AMM ($221.6M), BisonFi ($148.2M), Meteora DLMM ($146.3M), Manifest Trade ($128.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 33 |
| Delinquent stake | 0.12% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.2% / 5.0% |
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

- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**40/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.8 |
| fear greed | 13 |
| momentum | 36.8 |
| news | 26 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 73.81% · headline tone (48h): -3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,195 |
| Raydium AMM v4 | 1,195 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 24 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,281 |
| Coinbase (hot) | 24,237 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10392 ms |
| solana_rpc_validators | OK | 344 ms |
| coingecko | OK | 1694 ms |
| defillama_tvl | OK | 786 ms |
| defillama_dex | OK | 1148 ms |
| defillama_fees | OK | 113 ms |
| defillama_stablecoins | OK | 240 ms |
| defillama_xstocks | FAILED | 805 ms |
| jito_kobe | OK | 290 ms |
| stakewiz | OK | 1357 ms |
| github | OK | 700 ms |
| solana_com_news | FAILED | 104 ms |
| sentiment | OK | 2243 ms |
| solana_status_page | OK | 352 ms |
| solana_rpc_whales | OK | 1173 ms |
| solana_rpc_programs | OK | 1850 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*