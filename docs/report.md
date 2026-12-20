# Solbeat — State of the Solana Network

> Generated 2026-12-20T07:47:12Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1119 is 73% complete (~7h remaining), with the cluster processing ~1,126 TPS (1,126 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $347.0K of Real Economic Value over the last 24h ($241/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.66 (-1.0% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,723,446 |
| Block height | 461,725,063 |
| Epoch | 1119 (73.02% complete, ~7.0h left) |
| TPS (10 min avg) | 1,126 |
| Non-vote TPS | 1,126 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 109,931,136 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0024 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.66 (-1.0%/24h) |
| Market cap | $35.5B |
| **REV (24h)** | **$347.0K** (fees $268.1K + Jito tips $78.9K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $915.5M (-9.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,858,200 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($113.8M), PumpSwap ($100.9M), Orca DEX ($95.9M), Raydium AMM ($93.3M), pump.fun ($88.7M)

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

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.1 |
| fear greed | 13 |
| momentum | 50.1 |
| news | 66 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 77.14% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 798 |
| Raydium AMM v4 | 521 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 18 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 32,605 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10307 ms |
| solana_rpc_validators | OK | 277 ms |
| coingecko | OK | 1679 ms |
| defillama_tvl | OK | 47 ms |
| defillama_dex | OK | 51 ms |
| defillama_fees | OK | 1902 ms |
| defillama_stablecoins | OK | 79 ms |
| defillama_xstocks | FAILED | 730 ms |
| jito_kobe | OK | 119 ms |
| stakewiz | OK | 952 ms |
| github | FAILED | 6136 ms |
| solana_com_news | FAILED | 62 ms |
| sentiment | OK | 2221 ms |
| solana_status_page | OK | 173 ms |
| solana_rpc_whales | OK | 1031 ms |
| solana_rpc_programs | OK | 2343 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*