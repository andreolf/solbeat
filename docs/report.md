# Solbeat — State of the Solana Network

> Generated 2026-12-21T18:57:09Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 8% complete (~24h remaining), with the cluster processing ~1,956 TPS (1,956 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $324.4K of Real Economic Value over the last 24h ($225/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.29 (-5.1% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,308,595 |
| Block height | 462,310,051 |
| Epoch | 1121 (8.47% complete, ~23.8h left) |
| TPS (10 min avg) | 1,956 |
| Non-vote TPS | 1,956 |
| Slot time (measured) | 216.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 179,305,371 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0014 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.29 (-5.1%/24h) |
| Market cap | $34.1B |
| **REV (24h)** | **$324.4K** (fees $243.6K + Jito tips $80.8K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.5M (0.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,251 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Raydium AMM ($133.9M), PumpSwap ($130.3M), Orca DEX ($129.5M), BisonFi ($102.8M), Meteora DLMM ($73.6M)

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

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 86.7 |
| fear greed | 14 |
| momentum | 51.8 |
| news | 50 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 86.67% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 900 |
| Raydium AMM v4 | 563 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 73 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,573 |
| Coinbase (hot) | 30,596 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9584 ms |
| solana_rpc_validators | OK | 94 ms |
| coingecko | OK | 1749 ms |
| defillama_tvl | OK | 159 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | OK | 73 ms |
| defillama_stablecoins | OK | 84 ms |
| defillama_xstocks | FAILED | 31 ms |
| jito_kobe | OK | 238 ms |
| stakewiz | OK | 913 ms |
| github | OK | 669 ms |
| solana_com_news | FAILED | 29 ms |
| sentiment | OK | 2182 ms |
| solana_status_page | OK | 185 ms |
| solana_rpc_whales | OK | 919 ms |
| solana_rpc_programs | OK | 1307 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*