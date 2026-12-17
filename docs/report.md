# Solbeat — State of the Solana Network

> Generated 2026-12-17T18:44:28Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1117 is 39% complete (~16h remaining), with the cluster processing ~2,209 TPS (2,209 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $381.7K of Real Economic Value over the last 24h ($265/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.95 (+8.5% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,710,618 |
| Block height | 460,712,497 |
| Epoch | 1117 (38.57% complete, ~15.8h left) |
| TPS (10 min avg) | 2,209 |
| Non-vote TPS | 2,209 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 220,509,516 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0014 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.95 (+8.5%/24h) |
| Market cap | $34.5B |
| **REV (24h)** | **$381.7K** (fees $301.3K + Jito tips $80.3K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (6.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,652,438 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($166.2M), Raydium AMM ($138.8M), BisonFi ($130.0M), PumpSwap ($127.5M), Meteora DLMM ($110.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 44 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,516,919 | 4.0% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,375,158 | 3.96% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,059,286 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,366,289 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,980,527 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,151,826 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,907,483 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,073,209 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,691 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,498,498 | 1.57% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.4 |
| fear greed | 8 |
| momentum | 47.1 |
| news | 74 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 71.43% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 811 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 127 |
| Marinade | n/a |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,402 |
| Coinbase (hot) | 28,535 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10813 ms |
| solana_rpc_validators | OK | 74 ms |
| coingecko | OK | 1603 ms |
| defillama_tvl | OK | 32 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | OK | 716 ms |
| defillama_stablecoins | OK | 47 ms |
| defillama_xstocks | FAILED | 158 ms |
| jito_kobe | OK | 109 ms |
| stakewiz | OK | 1207 ms |
| github | FAILED | 6033 ms |
| solana_com_news | FAILED | 24 ms |
| sentiment | OK | 2106 ms |
| solana_status_page | OK | 43 ms |
| solana_rpc_whales | OK | 710 ms |
| solana_rpc_programs | OK | 67386 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*