# Solbeat — State of the Solana Network

> Generated 2026-12-22T10:54:05Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 70% complete (~8h remaining), with the cluster processing ~1,323 TPS (1,323 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $379.6K of Real Economic Value over the last 24h ($264/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.73 (-0.3% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,573,845 |
| Block height | 462,575,196 |
| Epoch | 1121 (69.87% complete, ~7.8h left) |
| TPS (10 min avg) | 1,323 |
| Non-vote TPS | 1,323 |
| Slot time (measured) | 214.6 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 120,564,050 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0025 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.73 (-0.3%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$379.6K** (fees $297.6K + Jito tips $82.1K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $917.3M (6.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,967,983 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($138.7M), Raydium AMM ($127.5M), PumpSwap ($109.6M), BisonFi ($102.8M), Manifest Trade ($77.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 47 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,705,804 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,659 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,068,164 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,432,151 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,988,496 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,239,145 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,400 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,104,879 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,939,401 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,563,335 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.2 |
| fear greed | 12 |
| momentum | 59.6 |
| news | 42 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 76.19% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 703 |
| Raydium AMM v4 | 210 |
| Orca Whirlpool | 703 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 30 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 25,083 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9859 ms |
| solana_rpc_validators | OK | 267 ms |
| coingecko | OK | 1758 ms |
| defillama_tvl | OK | 50 ms |
| defillama_dex | OK | 1181 ms |
| defillama_fees | OK | 1868 ms |
| defillama_stablecoins | OK | 890 ms |
| defillama_xstocks | FAILED | 33 ms |
| jito_kobe | OK | 99 ms |
| stakewiz | OK | 950 ms |
| github | FAILED | 6144 ms |
| solana_com_news | FAILED | 63 ms |
| sentiment | OK | 2198 ms |
| solana_status_page | OK | 223 ms |
| solana_rpc_whales | OK | 1012 ms |
| solana_rpc_programs | OK | 2848 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*