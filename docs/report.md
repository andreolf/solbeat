# Solbeat — State of the Solana Network

> Generated 2026-12-23T05:23:36Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 41% complete (~15h remaining), with the cluster processing ~1,466 TPS (1,466 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $427.7K of Real Economic Value over the last 24h ($297/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.30 (+1.3% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,880,847 |
| Block height | 462,882,144 |
| Epoch | 1122 (40.94% complete, ~15.3h left) |
| TPS (10 min avg) | 1,466 |
| Non-vote TPS | 1,466 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 146,510,813 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0024 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.30 (+1.3%/24h) |
| Market cap | $34.8B |
| **REV (24h)** | **$427.7K** (fees $345.1K + Jito tips $82.7K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (31.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,472,761 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($232.2M), Deriverse ($163.7M), Raydium AMM ($157.3M), PumpSwap ($148.7M), BisonFi ($102.2M)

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

**61/100 — Bullish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 86.7 |
| fear greed | 10 |
| momentum | 76.1 |
| news | 66 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 86.67% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 751 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 31 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 54,073 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10729 ms |
| solana_rpc_validators | OK | 322 ms |
| coingecko | OK | 1622 ms |
| defillama_tvl | OK | 1283 ms |
| defillama_dex | OK | 1012 ms |
| defillama_fees | OK | 1942 ms |
| defillama_stablecoins | OK | 1027 ms |
| defillama_xstocks | FAILED | 1287 ms |
| jito_kobe | OK | 288 ms |
| stakewiz | OK | 1103 ms |
| github | OK | 883 ms |
| solana_com_news | FAILED | 135 ms |
| sentiment | OK | 2229 ms |
| solana_status_page | OK | 202 ms |
| solana_rpc_whales | OK | 1141 ms |
| solana_rpc_programs | OK | 1913 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*