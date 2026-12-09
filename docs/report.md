# Solbeat — State of the Solana Network

> Generated 2026-12-09T06:31:13Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 48% complete (~13h remaining), with the cluster processing ~1,336 TPS (1,336 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $380.6K of Real Economic Value over the last 24h ($264/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.65 (-0.6% / 24h). Decentralization: Nakamoto coefficient 18, 632 active validators, 2.9% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,296,018 |
| Block height | 457,304,466 |
| Epoch | 1109 (48.15% complete, ~13.3h left) |
| TPS (10 min avg) | 1,336 |
| Non-vote TPS | 1,336 |
| Slot time (measured) | 213.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 127,245,770 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.65 (-0.6%/24h) |
| Market cap | $35.4B |
| **REV (24h)** | **$380.6K** (fees $294.4K + Jito tips $86.1K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.2B (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,169 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($175.7M), BisonFi ($165.2M), Meteora DLMM ($143.8M), Raydium AMM ($137.2M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 632 / 42 |
| Delinquent stake | 2.87% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.5% / 5.0% |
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
| community | 75.0 |
| fear greed | 5 |
| momentum | 14.9 |
| news | 42 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 75.0% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 927 |
| Raydium AMM v4 | 227 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 14 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 36,155 |
| Coinbase (hot) | 19,052 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11101 ms |
| solana_rpc_validators | OK | 292 ms |
| coingecko | OK | 1684 ms |
| defillama_tvl | OK | 116 ms |
| defillama_dex | OK | 865 ms |
| defillama_fees | OK | 5958 ms |
| defillama_stablecoins | OK | 113 ms |
| defillama_xstocks | FAILED | 608 ms |
| jito_kobe | OK | 328 ms |
| stakewiz | OK | 1053 ms |
| github | OK | 887 ms |
| solana_com_news | FAILED | 97 ms |
| sentiment | OK | 2207 ms |
| solana_status_page | OK | 371 ms |
| solana_rpc_whales | OK | 1122 ms |
| solana_rpc_programs | OK | 2274 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*