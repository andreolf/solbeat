# Solbeat — State of the Solana Network

> Generated 2026-12-10T12:49:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1110 is 66% complete (~9h remaining), with the cluster processing ~1,113 TPS (1,113 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $434.1K of Real Economic Value over the last 24h ($301/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.98 (-3.0% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,805,539 |
| Block height | 457,813,436 |
| Epoch | 1110 (66.1% complete, ~8.7h left) |
| TPS (10 min avg) | 1,113 |
| Non-vote TPS | 1,113 |
| Slot time (measured) | 214.5 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 106,711,389 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0033 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.98 (-3.0%/24h) |
| Market cap | $35.6B |
| **REV (24h)** | **$434.1K** (fees $353.5K + Jito tips $80.6K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $13.6B |
| DEX volume (24h) | $1.3B (27.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,920,838 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($243.2M), PumpSwap ($188.9M), Raydium AMM ($172.5M), Meteora DLMM ($154.7M), BisonFi ($135.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 38 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.5% / 5% |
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

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 88.2 |
| fear greed | 5 |
| momentum | 40.6 |
| news | 66 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 88.24% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 747 |
| Raydium AMM v4 | 300 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 37 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 79,223 |
| Coinbase (hot) | 67,223 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10512 ms |
| solana_rpc_validators | OK | 343 ms |
| coingecko | OK | 1659 ms |
| defillama_tvl | OK | 297 ms |
| defillama_dex | OK | 875 ms |
| defillama_fees | OK | 1053 ms |
| defillama_stablecoins | OK | 678 ms |
| defillama_xstocks | FAILED | 588 ms |
| jito_kobe | OK | 370 ms |
| stakewiz | OK | 1011 ms |
| github | OK | 884 ms |
| solana_com_news | FAILED | 107 ms |
| sentiment | OK | 5053 ms |
| solana_status_page | OK | 228 ms |
| solana_rpc_whales | OK | 1151 ms |
| solana_rpc_programs | OK | 1983 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*