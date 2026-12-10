# Solbeat — State of the Solana Network

> Generated 2026-12-10T14:21:11Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1110 is 72% complete (~7h remaining), with the cluster processing ~1,349 TPS (1,349 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $434.6K of Real Economic Value over the last 24h ($302/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.33 (-2.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,831,138 |
| Block height | 457,839,023 |
| Epoch | 1110 (72.02% complete, ~7.2h left) |
| TPS (10 min avg) | 1,349 |
| Non-vote TPS | 1,349 |
| Slot time (measured) | 214.2 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 111,580,041 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0032 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.33 (-2.6%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$434.6K** (fees $353.5K + Jito tips $81.2K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $13.6B |
| DEX volume (24h) | $1.3B (27.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,920,815 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($231.0M), PumpSwap ($188.9M), Raydium AMM ($168.6M), Meteora DLMM ($154.7M), BisonFi ($135.3M)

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
| community | 88.6 |
| fear greed | 5 |
| momentum | 40.9 |
| news | 66 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 88.57% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 510 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 304 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 76,119 |
| Coinbase (hot) | 66,922 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10782 ms |
| solana_rpc_validators | OK | 299 ms |
| coingecko | OK | 1693 ms |
| defillama_tvl | OK | 110 ms |
| defillama_dex | OK | 2666 ms |
| defillama_fees | OK | 1924 ms |
| defillama_stablecoins | OK | 117 ms |
| defillama_xstocks | FAILED | 600 ms |
| jito_kobe | OK | 281 ms |
| stakewiz | OK | 1089 ms |
| github | OK | 892 ms |
| solana_com_news | FAILED | 87 ms |
| sentiment | OK | 2299 ms |
| solana_status_page | OK | 312 ms |
| solana_rpc_whales | OK | 1154 ms |
| solana_rpc_programs | OK | 1891 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*