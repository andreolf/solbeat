# Solbeat — State of the Solana Network

> Generated 2026-12-04T04:03:24Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1104 is 70% complete (~8h remaining), with the cluster processing ~1,562 TPS (1,562 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $540.2K of Real Economic Value over the last 24h ($375/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $68.05 (-4.5% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,232,456 |
| Block height | 455,243,186 |
| Epoch | 1104 (70.48% complete, ~7.6h left) |
| TPS (10 min avg) | 1,562 |
| Non-vote TPS | 1,562 |
| Slot time (measured) | 214.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 157,321,768 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0028 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $68.05 (-4.5%/24h) |
| Market cap | $40.3B |
| **REV (24h)** | **$540.2K** (fees $441.0K + Jito tips $99.2K) |
| Chain TVL | $4.5B |
| Stablecoin supply | $12.1B |
| DEX volume (24h) | $1.9B (62.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,947,376 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($543.3M), Raydium AMM ($248.0M), PumpSwap ($160.9M), BisonFi ($148.2M), Meteora DLMM ($146.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 34 |
| Delinquent stake | 0.09% |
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

- **[SERIOUS]** Stablecoin supply contraction (z=-3.1 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.1 |
| fear greed | 6 |
| momentum | 56.2 |
| news | 74 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 73.08% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,112 |
| Raydium AMM v4 | 639 |
| Orca Whirlpool | 639 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 48 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,281 |
| Coinbase (hot) | 9,297 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11812 ms |
| solana_rpc_validators | OK | 323 ms |
| coingecko | OK | 1714 ms |
| defillama_tvl | OK | 270 ms |
| defillama_dex | OK | 916 ms |
| defillama_fees | OK | 120 ms |
| defillama_stablecoins | OK | 1105 ms |
| defillama_xstocks | FAILED | 650 ms |
| jito_kobe | OK | 274 ms |
| stakewiz | OK | 1158 ms |
| github | OK | 804 ms |
| solana_com_news | FAILED | 96 ms |
| sentiment | OK | 2361 ms |
| solana_status_page | OK | 321 ms |
| solana_rpc_whales | OK | 1117 ms |
| solana_rpc_programs | OK | 2336 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*