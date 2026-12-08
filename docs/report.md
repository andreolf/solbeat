# Solbeat — State of the Solana Network

> Generated 2026-12-08T18:02:49Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1108 is 99% complete (~0h remaining), with the cluster processing ~1,886 TPS (1,886 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $407.4K of Real Economic Value over the last 24h ($283/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.20 (+0.3% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,085,747 |
| Block height | 457,094,435 |
| Epoch | 1108 (99.48% complete, ~0.1h left) |
| TPS (10 min avg) | 1,886 |
| Non-vote TPS | 1,886 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 151,185,532 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.20 (+0.3%/24h) |
| Market cap | $35.7B |
| **REV (24h)** | **$407.4K** (fees $326.2K + Jito tips $81.1K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $1.4B (19.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,811,196 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($185.5M), BisonFi ($165.2M), PumpSwap ($158.1M), Raydium AMM ($145.1M), Meteora DLMM ($143.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 38 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.5% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,274,243 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,182,802 | 3.9% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,051,685 | 2.67% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,154,923 | 2.45% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,081,223 | 2.43% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,027,323 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,860,043 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,932,068 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,931,308 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,409,411 | 1.55% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.4 |
| fear greed | 7 |
| momentum | 32.6 |
| news | 66 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 68.42% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,499 |
| Raydium AMM v4 | 750 |
| Orca Whirlpool | 1,499 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 37,183 |
| Coinbase (hot) | 19,327 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9412 ms |
| solana_rpc_validators | OK | 129 ms |
| coingecko | OK | 1707 ms |
| defillama_tvl | OK | 99 ms |
| defillama_dex | OK | 1183 ms |
| defillama_fees | OK | 1108 ms |
| defillama_stablecoins | OK | 157 ms |
| defillama_xstocks | FAILED | 61 ms |
| jito_kobe | OK | 265 ms |
| stakewiz | OK | 1360 ms |
| github | OK | 1178 ms |
| solana_com_news | FAILED | 136 ms |
| sentiment | OK | 2285 ms |
| solana_status_page | OK | 370 ms |
| solana_rpc_whales | OK | 1011 ms |
| solana_rpc_programs | OK | 1569 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*