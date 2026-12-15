# Solbeat — State of the Solana Network

> Generated 2026-12-15T03:50:58Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1114 is 96% complete (~1h remaining), with the cluster processing ~1,536 TPS (1,536 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $368.5K of Real Economic Value over the last 24h ($256/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.19 (-4.4% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,664,475 |
| Block height | 459,667,265 |
| Epoch | 1114 (96.41% complete, ~0.9h left) |
| TPS (10 min avg) | 1,536 |
| Non-vote TPS | 1,536 |
| Slot time (measured) | 217.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 204,645,289 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0015 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.19 (-4.4%/24h) |
| Market cap | $32.8B |
| **REV (24h)** | **$368.5K** (fees $302.8K + Jito tips $65.7K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $811.8M (22.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,386,980 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($175.3M), Raydium AMM ($121.5M), PumpSwap ($109.6M), BisonFi ($80.4M), pump.fun ($77.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 47 |
| Delinquent stake | 0.25% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5% |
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

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 5 |
| momentum | 48.8 |
| news | 74 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 379 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 29,314 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9920 ms |
| solana_rpc_validators | OK | 341 ms |
| coingecko | OK | 1648 ms |
| defillama_tvl | OK | 1107 ms |
| defillama_dex | OK | 7951 ms |
| defillama_fees | OK | 849 ms |
| defillama_stablecoins | OK | 159 ms |
| defillama_xstocks | FAILED | 609 ms |
| jito_kobe | OK | 192 ms |
| stakewiz | OK | 1160 ms |
| github | OK | 800 ms |
| solana_com_news | FAILED | 149 ms |
| sentiment | OK | 2306 ms |
| solana_status_page | OK | 332 ms |
| solana_rpc_whales | OK | 1095 ms |
| solana_rpc_programs | OK | 7472 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*