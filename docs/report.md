# Solbeat — State of the Solana Network

> Generated 2026-12-18T15:11:18Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1118 is 17% complete (~22h remaining), with the cluster processing ~2,068 TPS (2,068 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $400.3K of Real Economic Value over the last 24h ($278/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.53 (-3.4% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,049,064 |
| Block height | 461,050,821 |
| Epoch | 1118 (16.91% complete, ~21.8h left) |
| TPS (10 min avg) | 2,068 |
| Non-vote TPS | 2,068 |
| Slot time (measured) | 218.2 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 126,662,291 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0025 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.53 (-3.4%/24h) |
| Market cap | $33.1B |
| **REV (24h)** | **$400.3K** (fees $321.1K + Jito tips $79.2K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (-7.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,707,359 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($139.5M), BisonFi ($121.0M), Raydium AMM ($120.6M), Meteora DLMM ($112.1M), PumpSwap ($111.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 44 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.5% / 5.0% |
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

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 67.7 |
| fear greed | 10 |
| momentum | 39.0 |
| news | 50 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 67.65% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 774 |
| Raydium AMM v4 | 774 |
| Orca Whirlpool | 774 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 32 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 64,132 |
| Coinbase (hot) | 25,634 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11599 ms |
| solana_rpc_validators | OK | 423 ms |
| coingecko | OK | 1819 ms |
| defillama_tvl | OK | 133 ms |
| defillama_dex | OK | 936 ms |
| defillama_fees | OK | 1668 ms |
| defillama_stablecoins | OK | 185 ms |
| defillama_xstocks | FAILED | 49 ms |
| jito_kobe | OK | 254 ms |
| stakewiz | OK | 1101 ms |
| github | OK | 881 ms |
| solana_com_news | FAILED | 145 ms |
| sentiment | OK | 2284 ms |
| solana_status_page | OK | 444 ms |
| solana_rpc_whales | OK | 1257 ms |
| solana_rpc_programs | OK | 2245 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*