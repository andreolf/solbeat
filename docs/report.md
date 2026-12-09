# Solbeat — State of the Solana Network

> Generated 2026-12-09T03:28:13Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 36% complete (~16h remaining), with the cluster processing ~1,270 TPS (1,270 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $379.8K of Real Economic Value over the last 24h ($264/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.99 (-0.6% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,244,555 |
| Block height | 457,253,047 |
| Epoch | 1109 (36.24% complete, ~16.3h left) |
| TPS (10 min avg) | 1,270 |
| Non-vote TPS | 1,270 |
| Slot time (measured) | 213.4 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 150,085,014 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.99 (-0.6%/24h) |
| Market cap | $35.0B |
| **REV (24h)** | **$379.8K** (fees $294.4K + Jito tips $85.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.2B (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,208 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($178.9M), BisonFi ($165.2M), Meteora DLMM ($143.8M), Raydium AMM ($127.5M), PumpSwap ($104.9M)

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

**36/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 67.7 |
| fear greed | 5 |
| momentum | 15.2 |
| news | 66 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 67.74% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,336 |
| Raydium AMM v4 | 480 |
| Orca Whirlpool | 1,336 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 44 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 36,155 |
| Coinbase (hot) | 17,804 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10820 ms |
| solana_rpc_validators | OK | 295 ms |
| coingecko | OK | 1653 ms |
| defillama_tvl | OK | 812 ms |
| defillama_dex | OK | 972 ms |
| defillama_fees | OK | 1594 ms |
| defillama_stablecoins | OK | 683 ms |
| defillama_xstocks | FAILED | 622 ms |
| jito_kobe | OK | 408 ms |
| stakewiz | OK | 1086 ms |
| github | OK | 839 ms |
| solana_com_news | FAILED | 99 ms |
| sentiment | OK | 2268 ms |
| solana_status_page | OK | 228 ms |
| solana_rpc_whales | OK | 1180 ms |
| solana_rpc_programs | OK | 2362 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*