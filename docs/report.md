# Solbeat — State of the Solana Network

> Generated 2026-12-18T11:07:03Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1118 is 1% complete (~26h remaining), with the cluster processing ~1,305 TPS (1,305 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $397.1K of Real Economic Value over the last 24h ($276/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.39 (-2.8% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,981,570 |
| Block height | 460,983,355 |
| Epoch | 1118 (1.29% complete, ~25.7h left) |
| TPS (10 min avg) | 1,305 |
| Non-vote TPS | 1,305 |
| Slot time (measured) | 216.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 118,501,394 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0027 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.39 (-2.8%/24h) |
| Market cap | $33.0B |
| **REV (24h)** | **$397.1K** (fees $321.1K + Jito tips $76.0K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (-5.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,707,586 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($149.2M), BisonFi ($130.0M), Raydium AMM ($117.3M), PumpSwap ($111.1M), Meteora DLMM ($110.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 45 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.4% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,545,408 | 4.01% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,296,380 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,045,708 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,323,790 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,984,767 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,219,285 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,921,892 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,196 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,650 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,523,885 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.7 |
| fear greed | 10 |
| momentum | 40.2 |
| news | 95 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 69.7% · headline tone (48h): +6

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 562 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 18 |
| Marinade | 2 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 97 |
| Coinbase (hot) | 26,332 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10625 ms |
| solana_rpc_validators | OK | 406 ms |
| coingecko | OK | 2027 ms |
| defillama_tvl | OK | 121 ms |
| defillama_dex | OK | 98 ms |
| defillama_fees | OK | 441 ms |
| defillama_stablecoins | OK | 377 ms |
| defillama_xstocks | FAILED | 3704 ms |
| jito_kobe | OK | 232 ms |
| stakewiz | OK | 1118 ms |
| github | OK | 867 ms |
| solana_com_news | FAILED | 144 ms |
| sentiment | OK | 2261 ms |
| solana_status_page | OK | 342 ms |
| solana_rpc_whales | OK | 1289 ms |
| solana_rpc_programs | OK | 2644 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*