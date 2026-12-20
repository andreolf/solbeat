# Solbeat — State of the Solana Network

> Generated 2026-12-20T14:15:10Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1119 is 98% complete (~0h remaining), with the cluster processing ~1,538 TPS (1,538 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $346.8K of Real Economic Value over the last 24h ($241/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.36 (+0.1% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,831,129 |
| Block height | 461,832,738 |
| Epoch | 1119 (97.95% complete, ~0.5h left) |
| TPS (10 min avg) | 1,538 |
| Non-vote TPS | 1,538 |
| Slot time (measured) | 217.8 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 94,170,506 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0028 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.36 (+0.1%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$346.8K** (fees $268.1K + Jito tips $78.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $855.2M (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,858,129 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: BisonFi ($106.4M), PumpSwap ($100.9M), Raydium AMM ($95.4M), Orca DEX ($80.3M), pump.fun ($75.0M)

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

**47/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 70.4 |
| fear greed | 13 |
| momentum | 49.0 |
| news | 50 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 70.37% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 17 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 31,465 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10984 ms |
| solana_rpc_validators | OK | 153 ms |
| coingecko | OK | 1581 ms |
| defillama_tvl | OK | 53 ms |
| defillama_dex | OK | 39 ms |
| defillama_fees | OK | 911 ms |
| defillama_stablecoins | OK | 582 ms |
| defillama_xstocks | FAILED | 29 ms |
| jito_kobe | OK | 106 ms |
| stakewiz | OK | 692 ms |
| github | OK | 701 ms |
| solana_com_news | FAILED | 49 ms |
| sentiment | OK | 2100 ms |
| solana_status_page | OK | 152 ms |
| solana_rpc_whales | OK | 850 ms |
| solana_rpc_programs | OK | 1582 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*