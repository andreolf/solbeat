# Solbeat — State of the Solana Network

> Generated 2026-12-12T09:37:00Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1112 is 40% complete (~15h remaining), with the cluster processing ~1,232 TPS (1,232 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $425.3K of Real Economic Value over the last 24h ($295/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.65 (+1.1% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,557,383 |
| Block height | 458,564,752 |
| Epoch | 1112 (40.13% complete, ~15.3h left) |
| TPS (10 min avg) | 1,232 |
| Non-vote TPS | 1,232 |
| Slot time (measured) | 212.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 117,551,947 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0027 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.65 (+1.1%/24h) |
| Market cap | $34.3B |
| **REV (24h)** | **$425.3K** (fees $314.1K + Jito tips $111.2K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.2B |
| DEX volume (24h) | $1.1B (0.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,235,759 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: PumpSwap ($164.5M), Orca DEX ($146.2M), Raydium AMM ($139.7M), Meteora DLMM ($135.7M), BisonFi ($117.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 45 |
| Delinquent stake | 0.22% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,346,658 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,329,427 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,401,710 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,238,975 | 2.47% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,968,109 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,988,782 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,928,114 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,985,455 | 1.93% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,242 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,461,344 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**47/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.9 |
| fear greed | 7 |
| momentum | 52.5 |
| news | 42 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 76.92% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 480 |
| Raydium AMM v4 | 480 |
| Orca Whirlpool | 480 |
| Pump.fun | 1,500 |
| Tensor | 3 |
| Magic Eden v2 | 37 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,406 |
| Coinbase (hot) | 14,544 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8976 ms |
| solana_rpc_validators | OK | 249 ms |
| coingecko | OK | 1768 ms |
| defillama_tvl | OK | 188 ms |
| defillama_dex | OK | 1126 ms |
| defillama_fees | OK | 1317 ms |
| defillama_stablecoins | OK | 58 ms |
| defillama_xstocks | FAILED | 727 ms |
| jito_kobe | OK | 109 ms |
| stakewiz | OK | 986 ms |
| github | OK | 771 ms |
| solana_com_news | FAILED | 23 ms |
| sentiment | OK | 2197 ms |
| solana_status_page | OK | 252 ms |
| solana_rpc_whales | OK | 949 ms |
| solana_rpc_programs | OK | 1956 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*