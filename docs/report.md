# Solbeat — State of the Solana Network

> Generated 2026-12-11T13:09:22Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1111 is 61% complete (~10h remaining), with the cluster processing ~1,338 TPS (1,338 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $395.3K of Real Economic Value over the last 24h ($274/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.22 (-4.8% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,213,845 |
| Block height | 458,221,445 |
| Epoch | 1111 (60.61% complete, ~10.1h left) |
| TPS (10 min avg) | 1,338 |
| Non-vote TPS | 1,338 |
| Slot time (measured) | 214.7 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 122,744,651 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0025 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.22 (-4.8%/24h) |
| Market cap | $34.0B |
| **REV (24h)** | **$395.3K** (fees $311.6K + Jito tips $83.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $1.1B (-16.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,180,711 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($186.5M), Meteora DLMM ($135.7M), PumpSwap ($125.2M), Raydium AMM ($124.2M), BisonFi ($117.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 42 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 666 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,336,394 | 3.96% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,316,860 | 3.96% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,404,734 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,173,284 | 2.47% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,966,167 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,978,085 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,949,201 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,984,247 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,909,490 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,449,307 | 1.56% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**36/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 57.1 |
| fear greed | 5 |
| momentum | 30.6 |
| news | 58 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 57.14% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,037 |
| Raydium AMM v4 | 613 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 48 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 40,005 |
| Coinbase (hot) | 5,107 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9797 ms |
| solana_rpc_validators | OK | 143 ms |
| coingecko | OK | 1587 ms |
| defillama_tvl | OK | 63 ms |
| defillama_dex | OK | 796 ms |
| defillama_fees | OK | 575 ms |
| defillama_stablecoins | OK | 524 ms |
| defillama_xstocks | FAILED | 32 ms |
| jito_kobe | OK | 215 ms |
| stakewiz | OK | 769 ms |
| github | OK | 782 ms |
| solana_com_news | FAILED | 48 ms |
| sentiment | OK | 2026 ms |
| solana_status_page | OK | 198 ms |
| solana_rpc_whales | OK | 1012 ms |
| solana_rpc_programs | OK | 1489 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*