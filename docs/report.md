# Solbeat — State of the Solana Network

> Generated 2026-12-10T00:29:47Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1110 is 18% complete (~21h remaining), with the cluster processing ~1,642 TPS (1,642 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $377.2K of Real Economic Value over the last 24h ($262/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.94 (+3.4% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,598,490 |
| Block height | 457,606,516 |
| Epoch | 1110 (18.17% complete, ~21.2h left) |
| TPS (10 min avg) | 1,642 |
| Non-vote TPS | 1,642 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 173,400,888 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.94 (+3.4%/24h) |
| Market cap | $36.8B |
| **REV (24h)** | **$377.2K** (fees $294.4K + Jito tips $82.8K) |
| Chain TVL | $4.3B |
| Stablecoin supply | $13.4B |
| DEX volume (24h) | $1.0B (-27.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,921,009 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($231.4M), Raydium AMM ($185.8M), Meteora DLMM ($140.9M), BisonFi ($119.3M), PumpSwap ($104.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 39 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,329,808 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,203,185 | 3.92% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,479,219 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,197,784 | 2.46% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 10,103,111 | 2.44% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,931,992 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,901,117 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,947,829 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 7,006,837 | 1.69% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,438,151 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**37/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.9 |
| fear greed | 5 |
| momentum | 18.5 |
| news | 50 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 76.92% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 863 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 23,242 |
| Coinbase (hot) | 21,523 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9507 ms |
| solana_rpc_validators | OK | 141 ms |
| coingecko | OK | 1835 ms |
| defillama_tvl | OK | 132 ms |
| defillama_dex | OK | 1163 ms |
| defillama_fees | OK | 1924 ms |
| defillama_stablecoins | OK | 199 ms |
| defillama_xstocks | FAILED | 775 ms |
| jito_kobe | OK | 160 ms |
| stakewiz | OK | 1399 ms |
| github | OK | 977 ms |
| solana_com_news | FAILED | 103 ms |
| sentiment | OK | 6241 ms |
| solana_status_page | OK | 266 ms |
| solana_rpc_whales | OK | 941 ms |
| solana_rpc_programs | OK | 1614 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*