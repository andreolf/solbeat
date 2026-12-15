# Solbeat — State of the Solana Network

> Generated 2026-12-15T16:34:28Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1115 is 45% complete (~14h remaining), with the cluster processing ~2,363 TPS (2,363 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $387.1K of Real Economic Value over the last 24h ($269/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.27 (-3.9% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,875,376 |
| Block height | 459,878,119 |
| Epoch | 1115 (45.23% complete, ~14.3h left) |
| TPS (10 min avg) | 2,363 |
| Non-vote TPS | 2,363 |
| Slot time (measured) | 218.0 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 137,886,744 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.27 (-3.9%/24h) |
| Market cap | $32.9B |
| **REV (24h)** | **$387.1K** (fees $302.8K + Jito tips $84.3K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $972.0M (46.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,541,470 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($176.9M), Raydium AMM ($130.9M), Meteora DLMM ($112.4M), PumpSwap ($109.6M), BisonFi ($108.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 46 |
| Delinquent stake | 0.22% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 672 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,495,182 | 3.98% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,378,457 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,161,811 | 2.69% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,337,340 | 2.49% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,973,181 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,154,687 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,879,307 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,071,577 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,919,730 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,454,112 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.3 |
| fear greed | 5 |
| momentum | 52.7 |
| news | 50 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 65.31% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 597 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 46 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 28,987 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11120 ms |
| solana_rpc_validators | OK | 109 ms |
| coingecko | OK | 2273 ms |
| defillama_tvl | OK | 84 ms |
| defillama_dex | OK | 699 ms |
| defillama_fees | OK | 1316 ms |
| defillama_stablecoins | OK | 327 ms |
| defillama_xstocks | FAILED | 321 ms |
| jito_kobe | OK | 117 ms |
| stakewiz | OK | 1033 ms |
| github | OK | 810 ms |
| solana_com_news | FAILED | 83 ms |
| sentiment | OK | 2508 ms |
| solana_status_page | OK | 241 ms |
| solana_rpc_whales | OK | 846 ms |
| solana_rpc_programs | OK | 8034 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*