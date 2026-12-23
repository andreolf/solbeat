# Solbeat — State of the Solana Network

> Generated 2026-12-23T20:23:32Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 99% complete (~0h remaining), with the cluster processing ~2,263 TPS (2,263 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $429.6K of Real Economic Value over the last 24h ($298/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.24 (+2.2% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,130,560 |
| Block height | 463,131,785 |
| Epoch | 1122 (98.74% complete, ~0.3h left) |
| TPS (10 min avg) | 2,263 |
| Non-vote TPS | 2,263 |
| Slot time (measured) | 215.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 193,967,766 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.24 (+2.2%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$429.6K** (fees $345.1K + Jito tips $84.5K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (51.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,472,502 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($243.7M), Deriverse ($152.6M), PumpSwap ($148.7M), BisonFi ($143.1M), Raydium AMM ($135.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 50 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 14.1% / 5.0% |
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

**57/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.8 |
| fear greed | 10 |
| momentum | 78.3 |
| news | 74 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 65.79% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 898 |
| Orca Whirlpool | 898 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 58 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,795 |
| Coinbase (hot) | 34,534 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11575 ms |
| solana_rpc_validators | OK | 300 ms |
| coingecko | OK | 1660 ms |
| defillama_tvl | OK | 2393 ms |
| defillama_dex | OK | 1842 ms |
| defillama_fees | OK | 4425 ms |
| defillama_stablecoins | OK | 128 ms |
| defillama_xstocks | FAILED | 625 ms |
| jito_kobe | OK | 379 ms |
| stakewiz | OK | 1051 ms |
| github | OK | 888 ms |
| solana_com_news | FAILED | 94 ms |
| sentiment | OK | 2226 ms |
| solana_status_page | OK | 238 ms |
| solana_rpc_whales | OK | 1145 ms |
| solana_rpc_programs | OK | 1916 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*