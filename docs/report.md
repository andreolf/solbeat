# Solbeat — State of the Solana Network

> Generated 2026-12-03T14:18:37Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 17% complete (~22h remaining), with the cluster processing ~2,482 TPS (2,482 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $459.5K of Real Economic Value over the last 24h ($319/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $66.41 (-7.7% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.4% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 3 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,001,723 |
| Block height | 455,012,780 |
| Epoch | 1104 (17.07% complete, ~21.5h left) |
| TPS (10 min avg) | 2,482 |
| Non-vote TPS | 2,482 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 173,170,952 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $66.41 (-7.7%/24h) |
| Market cap | $39.4B |
| **REV (24h)** | **$459.5K** (fees $363.6K + Jito tips $95.9K) |
| Chain TVL | $4.3B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-11.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,173 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($319.7M), Raydium AMM ($192.6M), BisonFi ($148.2M), Meteora DLMM ($146.3M), Phoenix Spot ($112.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 34 |
| Delinquent stake | 0.38% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.2% / 5% |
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

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.7 |
| fear greed | 13 |
| momentum | 31.7 |
| news | 74 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 73.68% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 12,046 |
| Coinbase (hot) | 23,336 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10567 ms |
| solana_rpc_validators | OK | 292 ms |
| coingecko | OK | 1746 ms |
| defillama_tvl | OK | 876 ms |
| defillama_dex | OK | 974 ms |
| defillama_fees | OK | 1674 ms |
| defillama_stablecoins | OK | 877 ms |
| defillama_xstocks | FAILED | 57 ms |
| jito_kobe | OK | 132 ms |
| stakewiz | OK | 1169 ms |
| github | OK | 880 ms |
| solana_com_news | FAILED | 168 ms |
| sentiment | OK | 2220 ms |
| solana_status_page | OK | 43549 ms |
| solana_rpc_whales | OK | 1274 ms |
| solana_rpc_programs | OK | 2104 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*