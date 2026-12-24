# Solbeat — State of the Solana Network

> Generated 2026-12-24T08:48:12Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1123 is 47% complete (~14h remaining), with the cluster processing ~1,373 TPS (1,373 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $403.9K of Real Economic Value over the last 24h ($281/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.15 (+2.0% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 1.4% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,337,290 |
| Block height | 463,338,125 |
| Epoch | 1123 (46.59% complete, ~13.9h left) |
| TPS (10 min avg) | 1,373 |
| Non-vote TPS | 1,373 |
| Slot time (measured) | 216.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 122,825,124 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0025 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.15 (+2.0%/24h) |
| Market cap | $35.9B |
| **REV (24h)** | **$403.9K** (fees $310.7K + Jito tips $93.3K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.3B (-8.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,527,598 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($150.8M), BisonFi ($143.1M), Raydium AMM ($133.6M), Deriverse ($129.5M), Meteora DLMM ($109.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 52 |
| Delinquent stake | 1.43% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 14.1% / 5.0% |
| Alpenglow BLS-key readiness | 679 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,735,594 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,308,047 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,091,278 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,473,619 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,878,026 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,039 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,923,483 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,127,460 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,412 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,576,669 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 59.3 |
| fear greed | 13 |
| momentum | 58.3 |
| news | 50 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 59.26% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,006 |
| Raydium AMM v4 | 1,006 |
| Orca Whirlpool | 1,006 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 49 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,795 |
| Coinbase (hot) | 25,572 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11590 ms |
| solana_rpc_validators | OK | 350 ms |
| coingecko | OK | 1713 ms |
| defillama_tvl | OK | 97 ms |
| defillama_dex | OK | 934 ms |
| defillama_fees | OK | 1584 ms |
| defillama_stablecoins | OK | 964 ms |
| defillama_xstocks | FAILED | 199 ms |
| jito_kobe | OK | 267 ms |
| stakewiz | OK | 1087 ms |
| github | OK | 877 ms |
| solana_com_news | FAILED | 114 ms |
| sentiment | OK | 2146 ms |
| solana_status_page | OK | 245 ms |
| solana_rpc_whales | OK | 1064 ms |
| solana_rpc_programs | OK | 1848 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*