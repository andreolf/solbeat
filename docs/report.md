# Solbeat — State of the Solana Network

> Generated 2026-12-14T05:26:52Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1114 is 10% complete (~23h remaining), with the cluster processing ~1,565 TPS (1,565 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $318.4K of Real Economic Value over the last 24h ($221/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.91 (-0.7% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,292,396 |
| Block height | 459,299,409 |
| Epoch | 1114 (10.28% complete, ~23.1h left) |
| TPS (10 min avg) | 1,565 |
| Non-vote TPS | 1,565 |
| Slot time (measured) | 214.1 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 134,263,783 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.91 (-0.7%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$318.4K** (fees $248.3K + Jito tips $70.1K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $675.9M (-1.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,382,104 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: PumpSwap ($117.4M), Orca DEX ($97.3M), Raydium AMM ($92.0M), pump.fun ($82.8M), BisonFi ($77.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 45 |
| Delinquent stake | 0.12% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 671 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,457,490 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,351,297 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,114,374 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,289,150 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,972,248 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,979,716 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,868,352 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,055,889 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,913,854 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,471,853 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**43/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.0 |
| fear greed | 6 |
| momentum | 43.2 |
| news | 42 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 75.0% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 950 |
| Raydium AMM v4 | 328 |
| Orca Whirlpool | 950 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 90 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,404 |
| Coinbase (hot) | 24,661 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10141 ms |
| solana_rpc_validators | OK | 142 ms |
| coingecko | OK | 1643 ms |
| defillama_tvl | OK | 51 ms |
| defillama_dex | OK | 34 ms |
| defillama_fees | OK | 698 ms |
| defillama_stablecoins | OK | 577 ms |
| defillama_xstocks | FAILED | 527 ms |
| jito_kobe | OK | 231 ms |
| stakewiz | OK | 666 ms |
| github | OK | 702 ms |
| solana_com_news | FAILED | 79 ms |
| sentiment | OK | 2121 ms |
| solana_status_page | OK | 180 ms |
| solana_rpc_whales | OK | 858 ms |
| solana_rpc_programs | OK | 1470 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*