# Solbeat — State of the Solana Network

> Generated 2026-12-23T11:55:11Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 66% complete (~9h remaining), with the cluster processing ~1,183 TPS (1,183 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $428.8K of Real Economic Value over the last 24h ($298/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.00 (+2.5% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,989,569 |
| Block height | 462,990,862 |
| Epoch | 1122 (66.1% complete, ~8.8h left) |
| TPS (10 min avg) | 1,183 |
| Non-vote TPS | 1,183 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 115,892,337 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0030 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.00 (+2.5%/24h) |
| Market cap | $35.2B |
| **REV (24h)** | **$428.8K** (fees $345.1K + Jito tips $83.7K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (51.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,472,670 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($228.3M), Deriverse ($162.7M), PumpSwap ($148.7M), BisonFi ($143.1M), Raydium AMM ($123.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 14.1% / 5% |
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

**63/100 — Bullish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 85.3 |
| fear greed | 10 |
| momentum | 77.8 |
| news | 74 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 85.29% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 560 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 24 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 50,506 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10737 ms |
| solana_rpc_validators | OK | 370 ms |
| coingecko | OK | 1707 ms |
| defillama_tvl | OK | 211 ms |
| defillama_dex | OK | 928 ms |
| defillama_fees | OK | 1523 ms |
| defillama_stablecoins | OK | 851 ms |
| defillama_xstocks | FAILED | 70 ms |
| jito_kobe | OK | 335 ms |
| stakewiz | OK | 1108 ms |
| github | OK | 633 ms |
| solana_com_news | FAILED | 74 ms |
| sentiment | OK | 2243 ms |
| solana_status_page | OK | 262 ms |
| solana_rpc_whales | OK | 1150 ms |
| solana_rpc_programs | OK | 2038 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*