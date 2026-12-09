# Solbeat — State of the Solana Network

> Generated 2026-12-09T10:35:30Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 64% complete (~9h remaining), with the cluster processing ~1,108 TPS (1,108 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $382.0K of Real Economic Value over the last 24h ($265/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.58 (+1.2% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,364,742 |
| Block height | 457,372,974 |
| Epoch | 1109 (64.06% complete, ~9.2h left) |
| TPS (10 min avg) | 1,108 |
| Non-vote TPS | 1,108 |
| Slot time (measured) | 213.6 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 105,002,279 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0028 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.58 (+1.2%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$382.0K** (fees $294.4K + Jito tips $87.6K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.2B (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,123 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($182.0M), BisonFi ($165.2M), Meteora DLMM ($143.8M), Raydium AMM ($129.0M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 39 |
| Delinquent stake | 0.1% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5% |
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

**35/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.4 |
| fear greed | 5 |
| momentum | 16.7 |
| news | 50 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 71.43% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,281 |
| Raydium AMM v4 | 473 |
| Orca Whirlpool | 473 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 22 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 35,363 |
| Coinbase (hot) | 21,688 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8976 ms |
| solana_rpc_validators | OK | 162 ms |
| coingecko | OK | 1691 ms |
| defillama_tvl | OK | 545 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | OK | 1283 ms |
| defillama_stablecoins | OK | 124 ms |
| defillama_xstocks | FAILED | 144 ms |
| jito_kobe | OK | 461 ms |
| stakewiz | OK | 901 ms |
| github | OK | 764 ms |
| solana_com_news | FAILED | 70 ms |
| sentiment | OK | 2084 ms |
| solana_status_page | OK | 193 ms |
| solana_rpc_whales | OK | 855 ms |
| solana_rpc_programs | OK | 1523 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*