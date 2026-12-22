# Solbeat — State of the Solana Network

> Generated 2026-12-22T22:09:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 13% complete (~22h remaining), with the cluster processing ~2,454 TPS (2,454 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $385.0K of Real Economic Value over the last 24h ($267/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.48 (+6.5% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,760,703 |
| Block height | 462,762,016 |
| Epoch | 1122 (13.13% complete, ~22.5h left) |
| TPS (10 min avg) | 2,454 |
| Non-vote TPS | 2,454 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 216,231,705 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0014 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.48 (+6.5%/24h) |
| Market cap | $36.7B |
| **REV (24h)** | **$385.0K** (fees $297.6K + Jito tips $87.5K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $956.1M (11.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,472,889 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($158.5M), Raydium AMM ($149.1M), Deriverse ($116.9M), PumpSwap ($109.6M), BisonFi ($102.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.4% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,724,183 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,297,727 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,071,957 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,439,983 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,876,489 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,642 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,918,133 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,112,296 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,942,384 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,544,999 | 1.57% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**58/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.9 |
| fear greed | 12 |
| momentum | 69.3 |
| news | 74 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 75.86% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,329 |
| Raydium AMM v4 | 1,329 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 65 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 22,475 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.1 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10243 ms |
| solana_rpc_validators | OK | 122 ms |
| coingecko | OK | 1650 ms |
| defillama_tvl | OK | 77 ms |
| defillama_dex | OK | 63 ms |
| defillama_fees | OK | 734 ms |
| defillama_stablecoins | OK | 222 ms |
| defillama_xstocks | FAILED | 32 ms |
| jito_kobe | OK | 83 ms |
| stakewiz | OK | 686 ms |
| github | OK | 1151 ms |
| solana_com_news | FAILED | 49 ms |
| sentiment | OK | 3458 ms |
| solana_status_page | OK | 187 ms |
| solana_rpc_whales | OK | 860 ms |
| solana_rpc_programs | OK | 1443 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*