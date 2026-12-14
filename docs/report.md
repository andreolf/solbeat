# Solbeat — State of the Solana Network

> Generated 2026-12-14T14:36:49Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1114 is 46% complete (~14h remaining), with the cluster processing ~2,278 TPS (2,278 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $317.5K of Real Economic Value over the last 24h ($220/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.55 (+0.0% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,445,082 |
| Block height | 459,448,655 |
| Epoch | 1114 (45.62% complete, ~14.1h left) |
| TPS (10 min avg) | 2,278 |
| Non-vote TPS | 2,278 |
| Slot time (measured) | 215.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 119,821,023 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.0 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.55 (+0.0%/24h) |
| Market cap | $34.2B |
| **REV (24h)** | **$317.5K** (fees $248.3K + Jito tips $69.2K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $663.9M (-3.0%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,381,971 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($120.6M), PumpSwap ($117.4M), BisonFi ($80.4M), pump.fun ($77.4M), Raydium AMM ($67.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 47 |
| Delinquent stake | 0.25% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 671 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,457,490 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,351,297 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,114,374 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,289,150 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,972,248 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,979,716 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,868,352 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,055,889 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,913,854 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,471,853 | 1.56% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 2,278 vs 12h mean 1,364 (z=+4.9)

## Solana Pulse — sentiment (experimental)

**43/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.6 |
| fear greed | 6 |
| momentum | 41.1 |
| news | 58 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 69.57% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 511 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 58 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,404 |
| Coinbase (hot) | 23,284 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9996 ms |
| solana_rpc_validators | OK | 199 ms |
| coingecko | OK | 1856 ms |
| defillama_tvl | OK | 219 ms |
| defillama_dex | OK | 1170 ms |
| defillama_fees | OK | 1970 ms |
| defillama_stablecoins | OK | 792 ms |
| defillama_xstocks | FAILED | 738 ms |
| jito_kobe | OK | 128 ms |
| stakewiz | OK | 1501 ms |
| github | OK | 911 ms |
| solana_com_news | FAILED | 29 ms |
| sentiment | OK | 2289 ms |
| solana_status_page | OK | 170 ms |
| solana_rpc_whales | OK | 951 ms |
| solana_rpc_programs | OK | 1921 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*