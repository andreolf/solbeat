# Solbeat — State of the Solana Network

> Generated 2026-12-20T05:14:20Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1119 is 63% complete (~10h remaining), with the cluster processing ~1,111 TPS (1,111 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $346.2K of Real Economic Value over the last 24h ($240/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.40 (-0.4% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,681,021 |
| Block height | 461,682,667 |
| Epoch | 1119 (63.2% complete, ~9.5h left) |
| TPS (10 min avg) | 1,111 |
| Non-vote TPS | 1,111 |
| Slot time (measured) | 216.0 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 122,179,104 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.40 (-0.4%/24h) |
| Market cap | $35.4B |
| **REV (24h)** | **$346.2K** (fees $268.1K + Jito tips $78.1K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $915.5M (-9.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,858,230 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($113.8M), Orca DEX ($111.3M), PumpSwap ($100.9M), Raydium AMM ($99.3M), pump.fun ($88.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 48 |
| Delinquent stake | 0.1% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 675 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,686,477 | 4.03% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,304,189 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,059,335 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,399,083 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,986,324 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,211,726 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,952,954 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,085,031 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,934,484 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,542,894 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.8 |
| fear greed | 13 |
| momentum | 49.6 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 77.78% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 802 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 23 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 33,728 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10600 ms |
| solana_rpc_validators | OK | 262 ms |
| coingecko | OK | 1700 ms |
| defillama_tvl | OK | 222 ms |
| defillama_dex | OK | 56 ms |
| defillama_fees | OK | 1875 ms |
| defillama_stablecoins | OK | 94 ms |
| defillama_xstocks | FAILED | 39 ms |
| jito_kobe | OK | 84 ms |
| stakewiz | OK | 954 ms |
| github | FAILED | 6143 ms |
| solana_com_news | FAILED | 87 ms |
| sentiment | OK | 2280 ms |
| solana_status_page | OK | 216 ms |
| solana_rpc_whales | OK | 1133 ms |
| solana_rpc_programs | OK | 2237 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*