# Solbeat — State of the Solana Network

> Generated 2027-01-01T14:02:35Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1131 is 6% complete (~24h remaining), with the cluster processing ~2,168 TPS (2,168 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's slot-time reduction has reached step 4 of 4 (200ms target) on mainnet. The network earned $433.5K of Real Economic Value over the last 24h ($301/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.00 (-2.7% / 24h). Decentralization: Nakamoto coefficient 17, 636 active validators, 0.0% of stake delinquent. Alpenglow is live: measured finality is 0.22s, versus roughly 10s before the upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,619,454 |
| Block height | 466,617,927 |
| Epoch | 1131 (6.36% complete, ~24.2h left) |
| TPS (10 min avg) | 2,168 |
| Non-vote TPS | 2,168 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 173,064,852 |
| Priority fee floor (median slot) | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.00 (-2.7%/24h) |
| Market cap | $36.4B |
| **REV (24h)** | **$433.5K** (fees $363.7K + Jito tips $69.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.4B (10.1%/1d) |
| Tokenized equities (xStocks market cap, all chains) | $1.1B |
| Circulating supply | 597,000,318 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: BisonFi ($150.9M), Orca DEX ($142.3M), Raydium AMM ($132.6M), PumpSwap ($121.0M), Meteora DLMM ($113.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 58 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 17 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,311,812 | 4.16% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,165,152 | 3.88% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,608,577 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,494,489 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,924,810 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,232,012 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 9,033,637 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,217,889 | 1.97% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,958,563 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,619,966 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**55/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 81.2 |
| fear greed | 19 |
| momentum | 54.5 |
| news | 66 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 81.25% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 517 |
| Orca Whirlpool | 789 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 46 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 38,148 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: step 4 of 4 (200ms) ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: ACTIVE on mainnet — measured finality 0.22s.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

### Latest ecosystem news (Helius blog)

- [How Solana Is Going Post-Quantum: A Technical Overview](https://www.helius.dev/blog/solana-quantum-readiness) — 2026-12-09
- [Agave 4.5 Update: All You Need to Know](https://www.helius.dev/blog/agave-v4-5) — 2026-12-02
- [Introducing Solana Privacy Rings](https://www.helius.dev/blog/solana-privacy-rings) — 2026-11-10
- [Introducing the Parsed Events Scan API](https://www.helius.dev/blog/parsed-events-scan) — 2026-11-03
- [Agave 4.4 Update: All You Need to Know](https://www.helius.dev/blog/agave-v4-4) — 2026-10-28
- [The Price of Cheap Writes: How does RocksDB read?](https://www.helius.dev/blog/rocksdb-read-path) — 2026-10-19

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10046 ms |
| solana_rpc_validators | OK | 69 ms |
| coingecko | OK | 1625 ms |
| defillama_tvl | OK | 34 ms |
| defillama_dex | OK | 31 ms |
| defillama_fees | OK | 57 ms |
| defillama_stablecoins | OK | 91 ms |
| coingecko_xstocks | OK | 1912 ms |
| jito_kobe | OK | 146 ms |
| stakewiz | OK | 904 ms |
| github | OK | 580 ms |
| helius_news | OK | 138 ms |
| sentiment | OK | 2052 ms |
| solana_status_page | OK | 252 ms |
| solana_rpc_whales | OK | 821 ms |
| solana_rpc_programs | OK | 5189 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*