# Solbeat — State of the Solana Network

> Generated 2026-12-30T04:26:30Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1128 is 84% complete (~4h remaining), with the cluster processing ~2,207 TPS (2,207 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $393.6K of Real Economic Value over the last 24h ($273/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.16 (-1.6% / 24h). Decentralization: Nakamoto coefficient 18, 634 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,660,417 |
| Block height | 465,659,357 |
| Epoch | 1128 (84.36% complete, ~4.1h left) |
| TPS (10 min avg) | 2,207 |
| Non-vote TPS | 2,207 |
| Slot time (measured) | 217.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 203,905,947 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.16 (-1.6%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$393.6K** (fees $325.0K + Jito tips $68.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-7.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,800,820 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($141.8M), Raydium AMM ($139.4M), PumpSwap ($133.2M), BisonFi ($106.7M), Manifest Trade ($91.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 634 / 59 |
| Delinquent stake | 0.13% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.7% / 5.0% |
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

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 61.5 |
| fear greed | 10 |
| momentum | 47.7 |
| news | 58 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 61.54% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 82,587 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10244 ms |
| solana_rpc_validators | OK | 109 ms |
| coingecko | OK | 1689 ms |
| defillama_tvl | OK | 52 ms |
| defillama_dex | OK | 51 ms |
| defillama_fees | OK | 94 ms |
| defillama_stablecoins | OK | 104 ms |
| defillama_xstocks | FAILED | 517 ms |
| jito_kobe | OK | 168 ms |
| stakewiz | OK | 915 ms |
| github | OK | 650 ms |
| solana_com_news | FAILED | 47 ms |
| sentiment | OK | 2082 ms |
| solana_status_page | OK | 248 ms |
| solana_rpc_whales | OK | 977 ms |
| solana_rpc_programs | OK | 1436 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*