# Solbeat — State of the Solana Network

> Generated 2026-12-09T02:57:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 34% complete (~17h remaining), with the cluster processing ~1,311 TPS (1,311 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $380.6K of Real Economic Value over the last 24h ($264/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.23 (+0.1% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,235,979 |
| Block height | 457,244,479 |
| Epoch | 1109 (34.25% complete, ~16.7h left) |
| TPS (10 min avg) | 1,311 |
| Non-vote TPS | 1,311 |
| Slot time (measured) | 212.2 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 154,502,224 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.23 (+0.1%/24h) |
| Market cap | $35.2B |
| **REV (24h)** | **$380.6K** (fees $294.4K + Jito tips $86.2K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.2B (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,215 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($178.9M), BisonFi ($165.2M), Meteora DLMM ($143.8M), Raydium AMM ($129.0M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 39 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.4% / 5% |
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
| momentum | 15.3 |
| news | 66 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 67.74% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 640 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 48 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 36,155 |
| Coinbase (hot) | 17,480 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10762 ms |
| solana_rpc_validators | OK | 289 ms |
| coingecko | OK | 1701 ms |
| defillama_tvl | OK | 675 ms |
| defillama_dex | OK | 904 ms |
| defillama_fees | OK | 1553 ms |
| defillama_stablecoins | OK | 761 ms |
| defillama_xstocks | FAILED | 67 ms |
| jito_kobe | OK | 390 ms |
| stakewiz | OK | 1073 ms |
| github | OK | 794 ms |
| solana_com_news | FAILED | 84 ms |
| sentiment | OK | 2215 ms |
| solana_status_page | OK | 308 ms |
| solana_rpc_whales | OK | 1252 ms |
| solana_rpc_programs | OK | 3526 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*