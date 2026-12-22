# Solbeat — State of the Solana Network

> Generated 2026-12-22T08:51:04Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 62% complete (~10h remaining), with the cluster processing ~1,185 TPS (1,185 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $378.1K of Real Economic Value over the last 24h ($263/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.36 (-1.4% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,539,732 |
| Block height | 462,541,091 |
| Epoch | 1121 (61.98% complete, ~9.9h left) |
| TPS (10 min avg) | 1,185 |
| Non-vote TPS | 1,185 |
| Slot time (measured) | 217.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 121,789,549 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0024 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.36 (-1.4%/24h) |
| Market cap | $34.2B |
| **REV (24h)** | **$378.1K** (fees $297.6K + Jito tips $80.6K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $919.2M (6.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,012 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Raydium AMM ($129.5M), Orca DEX ($129.4M), PumpSwap ($109.6M), BisonFi ($102.8M), Manifest Trade ($77.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 47 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.8% / 5% |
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

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.3 |
| fear greed | 12 |
| momentum | 58.7 |
| news | 42 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 77.27% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,236 |
| Raydium AMM v4 | 467 |
| Orca Whirlpool | 1,236 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 38 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 25,355 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10735 ms |
| solana_rpc_validators | OK | 80 ms |
| coingecko | OK | 1618 ms |
| defillama_tvl | OK | 621 ms |
| defillama_dex | OK | 33 ms |
| defillama_fees | OK | 733 ms |
| defillama_stablecoins | OK | 152 ms |
| defillama_xstocks | FAILED | 25 ms |
| jito_kobe | OK | 140 ms |
| stakewiz | OK | 673 ms |
| github | OK | 612 ms |
| solana_com_news | FAILED | 28 ms |
| sentiment | OK | 2407 ms |
| solana_status_page | OK | 279 ms |
| solana_rpc_whales | OK | 757 ms |
| solana_rpc_programs | OK | 1299 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*