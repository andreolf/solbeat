# Solbeat — State of the Solana Network

> Generated 2026-12-08T19:34:08Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 5% complete (~24h remaining), with the cluster processing ~2,105 TPS (2,105 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $413.0K of Real Economic Value over the last 24h ($287/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.20 (+1.3% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,111,406 |
| Block height | 457,120,073 |
| Epoch | 1109 (5.42% complete, ~24.3h left) |
| TPS (10 min avg) | 2,105 |
| Non-vote TPS | 2,105 |
| Slot time (measured) | 214.2 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 183,583,741 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.20 (+1.3%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$413.0K** (fees $326.2K + Jito tips $86.8K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $1.4B (19.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,359 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($185.5M), BisonFi ($165.2M), PumpSwap ($158.1M), Meteora DLMM ($143.8M), Raydium AMM ($137.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 38 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.4% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,257,790 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,202,296 | 3.93% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,349,123 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,218,770 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 10,157,192 | 2.46% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,023,233 | 2.19% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,889,433 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,941,890 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 7,033,699 | 1.7% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,421,685 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.4 |
| fear greed | 7 |
| momentum | 33.5 |
| news | 66 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 68.42% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,000 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,000 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 37,183 |
| Coinbase (hot) | 23,423 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9099 ms |
| solana_rpc_validators | OK | 138 ms |
| coingecko | OK | 1798 ms |
| defillama_tvl | OK | 139 ms |
| defillama_dex | OK | 1183 ms |
| defillama_fees | OK | 1111 ms |
| defillama_stablecoins | OK | 231 ms |
| defillama_xstocks | FAILED | 71 ms |
| jito_kobe | OK | 146 ms |
| stakewiz | OK | 1010 ms |
| github | OK | 1130 ms |
| solana_com_news | FAILED | 97 ms |
| sentiment | OK | 2419 ms |
| solana_status_page | OK | 293 ms |
| solana_rpc_whales | OK | 1007 ms |
| solana_rpc_programs | OK | 1600 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*