# Solbeat — State of the Solana Network

> Generated 2026-12-11T04:01:07Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1111 is 25% complete (~19h remaining), with the cluster processing ~1,568 TPS (1,568 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $396.6K of Real Economic Value over the last 24h ($275/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.97 (-4.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,060,472 |
| Block height | 458,068,229 |
| Epoch | 1111 (25.11% complete, ~19.2h left) |
| TPS (10 min avg) | 1,568 |
| Non-vote TPS | 1,568 |
| Slot time (measured) | 214.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 157,505,241 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.97 (-4.6%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$396.6K** (fees $311.6K + Jito tips $85.0K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $1.2B (-11.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,180,839 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($195.2M), Meteora DLMM ($154.7M), Raydium AMM ($145.9M), BisonFi ($135.3M), PumpSwap ($125.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 41 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.4% / 5% |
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

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.4 |
| fear greed | 5 |
| momentum | 34.4 |
| news | 58 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 71.43% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 802 |
| Raydium AMM v4 | 256 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 46 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 53,106 |
| Coinbase (hot) | 51,312 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9822 ms |
| solana_rpc_validators | OK | 233 ms |
| coingecko | OK | 1742 ms |
| defillama_tvl | OK | 47 ms |
| defillama_dex | OK | 3977 ms |
| defillama_fees | OK | 5882 ms |
| defillama_stablecoins | OK | 823 ms |
| defillama_xstocks | FAILED | 29 ms |
| jito_kobe | OK | 187 ms |
| stakewiz | OK | 937 ms |
| github | OK | 719 ms |
| solana_com_news | FAILED | 49 ms |
| sentiment | OK | 2252 ms |
| solana_status_page | OK | 341 ms |
| solana_rpc_whales | OK | 968 ms |
| solana_rpc_programs | OK | 1729 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*