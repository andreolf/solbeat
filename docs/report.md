# Solbeat — State of the Solana Network

> Generated 2026-12-03T15:50:43Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 23% complete (~20h remaining), with the cluster processing ~1,995 TPS (1,995 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $461.4K of Real Economic Value over the last 24h ($320/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $67.41 (-6.2% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,027,480 |
| Block height | 455,038,425 |
| Epoch | 1104 (23.03% complete, ~19.9h left) |
| TPS (10 min avg) | 1,995 |
| Non-vote TPS | 1,995 |
| Slot time (measured) | 215.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 194,902,550 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $67.41 (-6.2%/24h) |
| Market cap | $40.0B |
| **REV (24h)** | **$461.4K** (fees $363.6K + Jito tips $97.8K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (-11.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,946,134 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($319.7M), Raydium AMM ($212.6M), BisonFi ($148.2M), Meteora DLMM ($146.3M), Phoenix Spot ($112.3M)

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

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.8 |
| fear greed | 13 |
| momentum | 34.6 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 71.79% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,060 |
| Raydium AMM v4 | 621 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 44 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 45,880 |
| Coinbase (hot) | 24,656 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9506 ms |
| solana_rpc_validators | OK | 367 ms |
| coingecko | OK | 1770 ms |
| defillama_tvl | OK | 264 ms |
| defillama_dex | OK | 1002 ms |
| defillama_fees | OK | 1641 ms |
| defillama_stablecoins | OK | 146 ms |
| defillama_xstocks | FAILED | 638 ms |
| jito_kobe | OK | 143 ms |
| stakewiz | OK | 1172 ms |
| github | OK | 846 ms |
| solana_com_news | FAILED | 127 ms |
| sentiment | OK | 2248 ms |
| solana_status_page | OK | 338 ms |
| solana_rpc_whales | OK | 1149 ms |
| solana_rpc_programs | OK | 2000 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*