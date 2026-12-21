# Solbeat — State of the Solana Network

> Generated 2026-12-21T22:29:19Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 22% complete (~20h remaining), with the cluster processing ~2,027 TPS (2,027 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $325.5K of Real Economic Value over the last 24h ($226/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.74 (-2.8% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,367,393 |
| Block height | 462,368,841 |
| Epoch | 1121 (22.08% complete, ~20.1h left) |
| TPS (10 min avg) | 2,027 |
| Non-vote TPS | 2,027 |
| Slot time (measured) | 215.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 185,199,061 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0013 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.74 (-2.8%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$325.5K** (fees $243.6K + Jito tips $81.9K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.5M (0.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,177 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($139.5M), Raydium AMM ($136.3M), PumpSwap ($130.3M), BisonFi ($102.8M), Meteora DLMM ($73.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 47 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.7% / 5% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,705,804 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,659 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,068,164 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,432,151 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,988,496 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,239,145 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,400 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,104,879 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,939,401 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,563,335 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 84.6 |
| fear greed | 14 |
| momentum | 52.1 |
| news | 50 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 84.62% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,024 |
| Raydium AMM v4 | 433 |
| Orca Whirlpool | 608 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 59 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,573 |
| Coinbase (hot) | 30,615 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10381 ms |
| solana_rpc_validators | OK | 193 ms |
| coingecko | OK | 1654 ms |
| defillama_tvl | OK | 47 ms |
| defillama_dex | OK | 35 ms |
| defillama_fees | OK | 971 ms |
| defillama_stablecoins | OK | 318 ms |
| defillama_xstocks | FAILED | 219 ms |
| jito_kobe | OK | 229 ms |
| stakewiz | OK | 1337 ms |
| github | OK | 822 ms |
| solana_com_news | FAILED | 38 ms |
| sentiment | OK | 2486 ms |
| solana_status_page | OK | 217 ms |
| solana_rpc_whales | OK | 920 ms |
| solana_rpc_programs | OK | 1635 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*