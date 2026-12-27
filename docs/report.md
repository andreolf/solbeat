# Solbeat — State of the Solana Network

> Generated 2026-12-27T02:05:03Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1125 is 98% complete (~0h remaining), with the cluster processing ~2,006 TPS (2,006 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $329.0K of Real Economic Value over the last 24h ($228/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.91 (-2.2% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,423,736 |
| Block height | 464,423,390 |
| Epoch | 1125 (98.09% complete, ~0.5h left) |
| TPS (10 min avg) | 2,006 |
| Non-vote TPS | 2,006 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 173,061,104 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.91 (-2.2%/24h) |
| Market cap | $35.7B |
| **REV (24h)** | **$329.0K** (fees $273.9K + Jito tips $55.1K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.0B (-16.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,636,751 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: PumpSwap ($229.5M), BisonFi ($107.9M), Orca DEX ($100.9M), Raydium AMM ($99.6M), pump.fun ($74.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 54 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,201,335 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,294,941 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,146,122 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,434,028 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,883,305 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,060,603 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,942,295 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,147,841 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,949,443 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,595,915 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 78.3 |
| fear greed | 16 |
| momentum | 42.1 |
| news | 42 |

Crypto Fear & Greed: 16 (Extreme Fear) · CoinGecko votes bullish: 78.26% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 674 |
| Raydium AMM v4 | 674 |
| Orca Whirlpool | 1,224 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 34 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 30,855 |
| Coinbase (hot) | 32,467 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10690 ms |
| solana_rpc_validators | OK | 251 ms |
| coingecko | OK | 1677 ms |
| defillama_tvl | OK | 934 ms |
| defillama_dex | OK | 487 ms |
| defillama_fees | OK | 1538 ms |
| defillama_stablecoins | OK | 1050 ms |
| defillama_xstocks | FAILED | 37 ms |
| jito_kobe | OK | 200 ms |
| stakewiz | OK | 1071 ms |
| github | OK | 865 ms |
| solana_com_news | FAILED | 95 ms |
| sentiment | OK | 2357 ms |
| solana_status_page | OK | 334 ms |
| solana_rpc_whales | OK | 1118 ms |
| solana_rpc_programs | OK | 4315 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*