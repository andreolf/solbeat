# Solbeat — State of the Solana Network

> Generated 2026-12-09T01:41:12Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 29% complete (~18h remaining), with the cluster processing ~1,552 TPS (1,552 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $412.9K of Real Economic Value over the last 24h ($287/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.75 (+1.0% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,214,481 |
| Block height | 457,222,989 |
| Epoch | 1109 (29.28% complete, ~18.1h left) |
| TPS (10 min avg) | 1,552 |
| Non-vote TPS | 1,552 |
| Slot time (measured) | 212.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 162,095,183 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.75 (+1.0%/24h) |
| Market cap | $35.5B |
| **REV (24h)** | **$412.9K** (fees $326.2K + Jito tips $86.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.3B (-11.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,232 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($182.1M), BisonFi ($165.2M), PumpSwap ($158.1M), Meteora DLMM ($143.8M), Raydium AMM ($130.4M)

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
| community | 66.7 |
| fear greed | 5 |
| momentum | 17.2 |
| news | 66 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 507 |
| Raydium AMM v4 | 379 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 25 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 36,155 |
| Coinbase (hot) | 16,878 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9093 ms |
| solana_rpc_validators | OK | 216 ms |
| coingecko | OK | 1699 ms |
| defillama_tvl | OK | 812 ms |
| defillama_dex | OK | 1161 ms |
| defillama_fees | OK | 1879 ms |
| defillama_stablecoins | OK | 774 ms |
| defillama_xstocks | FAILED | 222 ms |
| jito_kobe | OK | 90 ms |
| stakewiz | OK | 1302 ms |
| github | OK | 743 ms |
| solana_com_news | FAILED | 51 ms |
| sentiment | OK | 2606 ms |
| solana_status_page | OK | 225 ms |
| solana_rpc_whales | OK | 971 ms |
| solana_rpc_programs | OK | 11469 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*