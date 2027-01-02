# Solbeat — State of the Solana Network

> Generated 2027-01-02T15:35:31Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1132 is 5% complete (~25h remaining), with the cluster processing ~3,224 TPS (3,224 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's slot-time reduction has reached step 4 of 4 (200ms target) on mainnet. The network earned $440.8K of Real Economic Value over the last 24h ($306/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.14 (-5.5% / 24h). Decentralization: Nakamoto coefficient 17, 636 active validators, 0.0% of stake delinquent. Alpenglow is live: measured finality is 0.22s, versus roughly 10s before the upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 489,044,902 |
| Block height | 467,043,195 |
| Epoch | 1132 (4.84% complete, ~24.9h left) |
| TPS (10 min avg) | 3,224 |
| Non-vote TPS | 3,224 |
| Slot time (measured) | 217.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 209,346,579 |
| Priority fee floor (median slot) | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.14 (-5.5%/24h) |
| Market cap | $34.1B |
| **REV (24h)** | **$440.8K** (fees $340.8K + Jito tips $100.0K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.1B (-23.6%/1d) |
| Tokenized equities (xStocks market cap, all chains) | $1.1B |
| Circulating supply | 597,054,762 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Deriverse ($149.4M), Orca DEX ($140.9M), Raydium AMM ($137.0M), PumpSwap ($122.4M), Manifest Trade ($111.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 58 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 17 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 671 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,332,043 | 4.15% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,179,260 | 3.87% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,641,523 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,525,284 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,926,125 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,228,391 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 9,035,625 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,228,680 | 1.97% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,959,414 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,633,546 | 1.59% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 3,224 vs 12h mean 2,376 (z=+2.4)

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 12 |
| momentum | 29.8 |
| news | 66 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,473 |
| Raydium AMM v4 | 1,473 |
| Orca Whirlpool | 1,473 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 52 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 35,175 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: step 4 of 4 (200ms) ACTIVE — measured slot time 218ms · proposal merged.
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
| solana_rpc | OK | 10078 ms |
| solana_rpc_validators | OK | 227 ms |
| coingecko | OK | 1753 ms |
| defillama_tvl | OK | 575 ms |
| defillama_dex | OK | 791 ms |
| defillama_fees | OK | 980 ms |
| defillama_stablecoins | OK | 795 ms |
| coingecko_xstocks | OK | 1667 ms |
| jito_kobe | OK | 104 ms |
| stakewiz | OK | 972 ms |
| github | OK | 709 ms |
| helius_news | OK | 143 ms |
| sentiment | OK | 2309 ms |
| solana_status_page | OK | 99 ms |
| solana_rpc_whales | OK | 951 ms |
| solana_rpc_programs | OK | 1702 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*