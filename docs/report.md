# Solbeat — State of the Solana Network

> Generated 2026-12-19T15:23:58Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1119 is 10% complete (~23h remaining), with the cluster processing ~1,455 TPS (1,455 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $385.3K of Real Economic Value over the last 24h ($268/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.43 (+8.3% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,450,776 |
| Block height | 461,452,460 |
| Epoch | 1119 (9.9% complete, ~23.3h left) |
| TPS (10 min avg) | 1,455 |
| Non-vote TPS | 1,455 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 101,737,136 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0030 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.43 (+8.3%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$385.3K** (fees $305.7K + Jito tips $79.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $1.0B (-4.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,758,446 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($186.4M), BisonFi ($113.8M), Raydium AMM ($111.0M), PumpSwap ($102.1M), pump.fun ($88.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 48 |
| Delinquent stake | 0.1% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.4% / 5% |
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

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.6 |
| fear greed | 12 |
| momentum | 55.6 |
| news | 58 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 77.59% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,074 |
| Raydium AMM v4 | 626 |
| Orca Whirlpool | 626 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 39,586 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8599 ms |
| solana_rpc_validators | OK | 62 ms |
| coingecko | OK | 1668 ms |
| defillama_tvl | OK | 31 ms |
| defillama_dex | OK | 27 ms |
| defillama_fees | OK | 61 ms |
| defillama_stablecoins | OK | 50 ms |
| defillama_xstocks | FAILED | 612 ms |
| jito_kobe | OK | 179 ms |
| stakewiz | OK | 649 ms |
| github | FAILED | 6031 ms |
| solana_com_news | FAILED | 24 ms |
| sentiment | OK | 2074 ms |
| solana_status_page | OK | 40 ms |
| solana_rpc_whales | OK | 751 ms |
| solana_rpc_programs | OK | 1281 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*