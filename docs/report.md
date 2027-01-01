# Solbeat — State of the Solana Network

> Generated 2027-01-01T22:48:51Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1131 is 40% complete (~16h remaining), with the cluster processing ~3,246 TPS (3,246 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's slot-time reduction has reached step 4 of 4 (200ms target) on mainnet. The network earned $431.1K of Real Economic Value over the last 24h ($299/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.97 (-2.1% / 24h). Decentralization: Nakamoto coefficient 17, 636 active validators, 0.0% of stake delinquent. Alpenglow is live: measured finality is 0.22s, versus roughly 10s before the upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,765,422 |
| Block height | 466,763,804 |
| Epoch | 1131 (40.14% complete, ~15.5h left) |
| TPS (10 min avg) | 3,246 |
| Non-vote TPS | 3,246 |
| Slot time (measured) | 215.8 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 275,894,593 |
| Priority fee floor (median slot) | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0013 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.97 (-2.1%/24h) |
| Market cap | $35.2B |
| **REV (24h)** | **$431.1K** (fees $363.7K + Jito tips $67.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.4B (10.1%/1d) |
| Tokenized equities (xStocks market cap, all chains) | $1.1B |
| Circulating supply | 597,000,034 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: BisonFi ($150.9M), Raydium AMM ($134.2M), PumpSwap ($121.0M), Meteora DLMM ($113.6M), Orca DEX ($111.3M)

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

**56/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 74.4 |
| fear greed | 19 |
| momentum | 50.4 |
| news | 90 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 74.36% · headline tone (48h): +5

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 764 |
| Raydium AMM v4 | 764 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 44 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 34,916 |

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
| solana_rpc | OK | 10816 ms |
| solana_rpc_validators | OK | 236 ms |
| coingecko | OK | 1640 ms |
| defillama_tvl | OK | 106 ms |
| defillama_dex | OK | 477 ms |
| defillama_fees | OK | 688 ms |
| defillama_stablecoins | OK | 657 ms |
| coingecko_xstocks | OK | 1636 ms |
| jito_kobe | OK | 295 ms |
| stakewiz | OK | 1095 ms |
| github | OK | 735 ms |
| helius_news | OK | 259 ms |
| sentiment | OK | 2199 ms |
| solana_status_page | OK | 243 ms |
| solana_rpc_whales | OK | 1184 ms |
| solana_rpc_programs | OK | 6736 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*