# Solbeat — State of the Solana Network

> Generated 2026-12-31T16:45:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1130 is 24% complete (~20h remaining), with the cluster processing ~2,798 TPS (2,798 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $430.5K of Real Economic Value over the last 24h ($299/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.21 (-0.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,265,121 |
| Block height | 466,263,719 |
| Epoch | 1130 (24.33% complete, ~19.7h left) |
| TPS (10 min avg) | 2,798 |
| Non-vote TPS | 2,798 |
| Slot time (measured) | 217.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 269,037,515 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0013 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.21 (-0.6%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$430.5K** (fees $350.5K + Jito tips $80.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (9.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,906,382 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($184.9M), Raydium AMM ($154.4M), PumpSwap ($150.8M), BisonFi ($131.8M), Manifest Trade ($115.9M)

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

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.0 |
| fear greed | 19 |
| momentum | 54.3 |
| news | 66 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 71.05% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 2 |
| Magic Eden v2 | 319 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 52,686 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11814 ms |
| solana_rpc_validators | OK | 381 ms |
| coingecko | OK | 1770 ms |
| defillama_tvl | OK | 261 ms |
| defillama_dex | OK | 959 ms |
| defillama_fees | OK | 177 ms |
| defillama_stablecoins | OK | 146 ms |
| defillama_xstocks | FAILED | 648 ms |
| jito_kobe | OK | 136 ms |
| stakewiz | OK | 1102 ms |
| github | OK | 718 ms |
| solana_com_news | FAILED | 158 ms |
| sentiment | OK | 2172 ms |
| solana_status_page | OK | 269 ms |
| solana_rpc_whales | OK | 1227 ms |
| solana_rpc_programs | OK | 2211 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*