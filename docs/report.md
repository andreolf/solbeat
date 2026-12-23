# Solbeat — State of the Solana Network

> Generated 2026-12-23T20:54:06Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1123 is 1% complete (~26h remaining), with the cluster processing ~1,843 TPS (1,843 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $429.7K of Real Economic Value over the last 24h ($298/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.28 (-0.5% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,139,073 |
| Block height | 463,140,298 |
| Epoch | 1123 (0.71% complete, ~25.6h left) |
| TPS (10 min avg) | 1,843 |
| Non-vote TPS | 1,843 |
| Slot time (measured) | 214.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 192,789,769 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.28 (-0.5%/24h) |
| Market cap | $35.4B |
| **REV (24h)** | **$429.7K** (fees $345.1K + Jito tips $84.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (51.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,528,004 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($243.7M), Deriverse ($152.6M), PumpSwap ($148.7M), BisonFi ($143.1M), Raydium AMM ($135.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 50 |
| Delinquent stake | 0.04% |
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

**55/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 63.9 |
| fear greed | 10 |
| momentum | 78.3 |
| news | 66 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 63.89% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 863 |
| Raydium AMM v4 | 863 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 72 |
| Marinade | 3 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,795 |
| Coinbase (hot) | 34,390 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10941 ms |
| solana_rpc_validators | OK | 338 ms |
| coingecko | OK | 1661 ms |
| defillama_tvl | OK | 186 ms |
| defillama_dex | OK | 76 ms |
| defillama_fees | OK | 693 ms |
| defillama_stablecoins | OK | 682 ms |
| defillama_xstocks | FAILED | 45 ms |
| jito_kobe | OK | 415 ms |
| stakewiz | OK | 1139 ms |
| github | OK | 756 ms |
| solana_com_news | FAILED | 157 ms |
| sentiment | OK | 2293 ms |
| solana_status_page | OK | 247 ms |
| solana_rpc_whales | OK | 1041 ms |
| solana_rpc_programs | OK | 2051 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*