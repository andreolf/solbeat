# Solbeat — State of the Solana Network

> Generated 2026-12-13T08:35:25Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1113 is 29% complete (~18h remaining), with the cluster processing ~1,264 TPS (1,264 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $332.4K of Real Economic Value over the last 24h ($231/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.97 (+0.4% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,942,780 |
| Block height | 458,949,909 |
| Epoch | 1113 (29.35% complete, ~18.1h left) |
| TPS (10 min avg) | 1,264 |
| Non-vote TPS | 1,264 |
| Slot time (measured) | 213.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 116,723,749 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.97 (+0.4%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$332.4K** (fees $256.3K + Jito tips $76.1K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $888.3M (-19.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,326,998 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($131.2M), Meteora DLMM ($116.5M), PumpSwap ($109.9M), Raydium AMM ($85.3M), pump.fun ($84.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 44 |
| Delinquent stake | 0.14% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 670 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,370,083 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,344,582 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,392,762 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,265,394 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,970,399 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,975,460 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,297 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,971,463 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,641 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,768 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**33/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 55.6 |
| fear greed | 7 |
| momentum | 34.8 |
| news | 26 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 55.56% · headline tone (48h): -3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 620 |
| Raydium AMM v4 | 339 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,405 |
| Coinbase (hot) | 16,466 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10473 ms |
| solana_rpc_validators | OK | 247 ms |
| coingecko | OK | 1703 ms |
| defillama_tvl | OK | 185 ms |
| defillama_dex | OK | 873 ms |
| defillama_fees | OK | 1476 ms |
| defillama_stablecoins | OK | 87 ms |
| defillama_xstocks | FAILED | 610 ms |
| jito_kobe | OK | 266 ms |
| stakewiz | OK | 1026 ms |
| github | OK | 756 ms |
| solana_com_news | FAILED | 93 ms |
| sentiment | OK | 2180 ms |
| solana_status_page | OK | 313 ms |
| solana_rpc_whales | OK | 1100 ms |
| solana_rpc_programs | OK | 2049 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*