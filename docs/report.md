# Solbeat — State of the Solana Network

> Generated 2026-12-26T02:52:54Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1125 is 9% complete (~24h remaining), with the cluster processing ~2,042 TPS (2,042 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $294.1K of Real Economic Value over the last 24h ($204/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.89 (-0.9% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,037,147 |
| Block height | 464,037,178 |
| Epoch | 1125 (8.6% complete, ~23.9h left) |
| TPS (10 min avg) | 2,042 |
| Non-vote TPS | 2,042 |
| Slot time (measured) | 217.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 145,698,396 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.89 (-0.9%/24h) |
| Market cap | $36.3B |
| **REV (24h)** | **$294.1K** (fees $238.3K + Jito tips $55.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.4B (-2.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,637,166 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: PumpSwap ($229.5M), Manifest Trade ($147.6M), Orca DEX ($132.3M), BisonFi ($127.7M), Raydium AMM ($116.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 54 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,201,335 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,294,941 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,146,122 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,434,028 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,883,305 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,060,603 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,942,295 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,147,841 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,949,443 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,595,915 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 15 |
| momentum | 51.9 |
| news | 58 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,258 |
| Raydium AMM v4 | 1,258 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 22 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 54,302 |
| Coinbase (hot) | 36,634 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10843 ms |
| solana_rpc_validators | OK | 263 ms |
| coingecko | OK | 1734 ms |
| defillama_tvl | OK | 51 ms |
| defillama_dex | OK | 1125 ms |
| defillama_fees | OK | 78 ms |
| defillama_stablecoins | OK | 74 ms |
| defillama_xstocks | FAILED | 205 ms |
| jito_kobe | OK | 98 ms |
| stakewiz | OK | 1393 ms |
| github | FAILED | 6148 ms |
| solana_com_news | FAILED | 54 ms |
| sentiment | OK | 2219 ms |
| solana_status_page | OK | 282 ms |
| solana_rpc_whales | OK | 1026 ms |
| solana_rpc_programs | OK | 1800 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*