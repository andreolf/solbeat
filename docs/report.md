# Solbeat — State of the Solana Network

> Generated 2027-01-01T03:42:13Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1130 is 66% complete (~9h remaining), with the cluster processing ~1,956 TPS (1,956 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's slot-time reduction has reached step 4 of 4 (200ms target) on mainnet. The network earned $445.5K of Real Economic Value over the last 24h ($309/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.01 (-2.0% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow is live: measured finality is 0.22s, versus roughly 10s before the upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,447,254 |
| Block height | 466,445,786 |
| Epoch | 1130 (66.49% complete, ~8.7h left) |
| TPS (10 min avg) | 1,956 |
| Non-vote TPS | 1,956 |
| Slot time (measured) | 215.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 186,840,553 |
| Priority fee floor (median slot) | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.01 (-2.0%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$445.5K** (fees $363.7K + Jito tips $81.8K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.3B (6.3%/1d) |
| Tokenized equities (xStocks market cap, all chains) | $1.1B |
| Circulating supply | 596,945,642 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($183.0M), Raydium AMM ($161.6M), Manifest Trade ($132.5M), BisonFi ($131.8M), PumpSwap ($121.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 58 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,295,942 | 4.15% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,157,164 | 3.88% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,533,974 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,440,317 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,892,609 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,207,546 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,909,570 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,202,424 | 1.97% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,957,718 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,614,213 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 70.0 |
| fear greed | 19 |
| momentum | 50.6 |
| news | 58 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 70.0% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 755 |
| Raydium AMM v4 | 755 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 136 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 40,797 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: step 4 of 4 (200ms) ACTIVE — measured slot time 215ms · proposal merged.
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
| solana_rpc | OK | 12581 ms |
| solana_rpc_validators | OK | 216 ms |
| coingecko | OK | 1715 ms |
| defillama_tvl | OK | 724 ms |
| defillama_dex | OK | 955 ms |
| defillama_fees | OK | 1559 ms |
| defillama_stablecoins | OK | 671 ms |
| coingecko_xstocks | OK | 1745 ms |
| jito_kobe | OK | 275 ms |
| stakewiz | OK | 1090 ms |
| github | OK | 764 ms |
| helius_news | OK | 281 ms |
| sentiment | OK | 2222 ms |
| solana_status_page | OK | 248 ms |
| solana_rpc_whales | OK | 1062 ms |
| solana_rpc_programs | OK | 2037 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*