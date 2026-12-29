# Solbeat — State of the Solana Network

> Generated 2026-12-29T07:35:33Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1128 is 4% complete (~25h remaining), with the cluster processing ~1,731 TPS (1,731 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $362.0K of Real Economic Value over the last 24h ($251/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.93 (+2.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,314,244 |
| Block height | 465,313,289 |
| Epoch | 1128 (4.22% complete, ~25.1h left) |
| TPS (10 min avg) | 1,731 |
| Non-vote TPS | 1,731 |
| Slot time (measured) | 218.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 178,462,523 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.93 (+2.6%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$362.0K** (fees $292.8K + Jito tips $69.2K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.1B (34.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,801,274 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($175.6M), Raydium AMM ($140.2M), Orca DEX ($129.3M), Deriverse ($114.3M), Manifest Trade ($90.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,226,893 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,290,300 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,608,982 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,514,677 | 2.53% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,888,437 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,174,047 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 9,050,842 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,165,233 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,955,106 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,605,505 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**55/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.9 |
| fear greed | 12 |
| momentum | 67.5 |
| news | 58 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 76.92% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 919 |
| Raydium AMM v4 | 570 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 5 |
| Magic Eden v2 | 15 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 63,785 |
| Coinbase (hot) | 41,821 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10914 ms |
| solana_rpc_validators | OK | 371 ms |
| coingecko | OK | 1717 ms |
| defillama_tvl | OK | 834 ms |
| defillama_dex | OK | 117 ms |
| defillama_fees | OK | 1652 ms |
| defillama_stablecoins | OK | 306 ms |
| defillama_xstocks | FAILED | 679 ms |
| jito_kobe | OK | 230 ms |
| stakewiz | OK | 1148 ms |
| github | OK | 650 ms |
| solana_com_news | FAILED | 142 ms |
| sentiment | OK | 2316 ms |
| solana_status_page | OK | 310 ms |
| solana_rpc_whales | OK | 1193 ms |
| solana_rpc_programs | OK | 2159 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*