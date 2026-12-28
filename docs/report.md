# Solbeat — State of the Solana Network

> Generated 2026-12-28T19:18:41Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1127 is 57% complete (~11h remaining), with the cluster processing ~2,050 TPS (2,050 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $323.6K of Real Economic Value over the last 24h ($225/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.08 (-3.2% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,109,962 |
| Block height | 465,109,058 |
| Epoch | 1127 (56.94% complete, ~11.2h left) |
| TPS (10 min avg) | 2,050 |
| Non-vote TPS | 2,050 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 195,872,857 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0013 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.08 (-3.2%/24h) |
| Market cap | $35.2B |
| **REV (24h)** | **$323.6K** (fees $256.6K + Jito tips $67.1K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $806.9M (-11.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,746,366 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($146.4M), Raydium AMM ($118.7M), Deriverse ($118.0M), PumpSwap ($99.5M), Manifest Trade ($87.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 54 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,230,478 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,299,722 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,346,919 | 2.72% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,451,857 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,886,366 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,169,867 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,970,865 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,156,652 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,995 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,606,114 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 58.8 |
| fear greed | 13 |
| momentum | 46.6 |
| news | 66 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 58.82% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,438 |
| Raydium AMM v4 | 734 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 23 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 26,237 |
| Coinbase (hot) | 46,784 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10485 ms |
| solana_rpc_validators | OK | 280 ms |
| coingecko | OK | 1709 ms |
| defillama_tvl | OK | 39 ms |
| defillama_dex | OK | 57 ms |
| defillama_fees | OK | 1367 ms |
| defillama_stablecoins | OK | 77 ms |
| defillama_xstocks | FAILED | 35 ms |
| jito_kobe | OK | 100 ms |
| stakewiz | OK | 1304 ms |
| github | OK | 692 ms |
| solana_com_news | FAILED | 63 ms |
| sentiment | OK | 2330 ms |
| solana_status_page | OK | 224 ms |
| solana_rpc_whales | OK | 1018 ms |
| solana_rpc_programs | OK | 1829 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*