# Solbeat — State of the Solana Network

> Generated 2026-12-31T14:27:36Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1130 is 15% complete (~22h remaining), with the cluster processing ~2,322 TPS (2,322 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $435.9K of Real Economic Value over the last 24h ($303/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $62.48 (+3.0% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,226,847 |
| Block height | 466,225,463 |
| Epoch | 1130 (15.47% complete, ~21.8h left) |
| TPS (10 min avg) | 2,322 |
| Non-vote TPS | 2,322 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 187,651,214 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $62.48 (+3.0%/24h) |
| Market cap | $37.3B |
| **REV (24h)** | **$435.9K** (fees $350.5K + Jito tips $85.3K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (9.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,906,452 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($184.9M), PumpSwap ($150.8M), Raydium AMM ($141.9M), BisonFi ($131.8M), pump.fun ($101.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,295,942 | 4.15% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,157,164 | 3.88% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,533,974 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,440,317 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,892,609 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,207,546 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,909,570 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,202,424 | 1.97% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,957,718 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,614,213 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**55/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.0 |
| fear greed | 19 |
| momentum | 55.0 |
| news | 82 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 71.05% · headline tone (48h): +4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 910 |
| Raydium AMM v4 | 910 |
| Orca Whirlpool | 910 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 96 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 53,627 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11237 ms |
| solana_rpc_validators | OK | 159 ms |
| coingecko | OK | 1720 ms |
| defillama_tvl | OK | 78 ms |
| defillama_dex | OK | 50 ms |
| defillama_fees | OK | 102 ms |
| defillama_stablecoins | OK | 95 ms |
| defillama_xstocks | FAILED | 33 ms |
| jito_kobe | OK | 284 ms |
| stakewiz | OK | 694 ms |
| github | OK | 653 ms |
| solana_com_news | FAILED | 39 ms |
| sentiment | OK | 2078 ms |
| solana_status_page | OK | 146 ms |
| solana_rpc_whales | OK | 793 ms |
| solana_rpc_programs | OK | 1489 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*