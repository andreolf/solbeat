# Solbeat — State of the Solana Network

> Generated 2026-12-27T02:35:32Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1126 is 0% complete (~26h remaining), with the cluster processing ~1,609 TPS (1,609 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $328.5K of Real Economic Value over the last 24h ($228/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.52 (-2.8% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,432,213 |
| Block height | 464,431,855 |
| Epoch | 1126 (0.05% complete, ~26.0h left) |
| TPS (10 min avg) | 1,609 |
| Non-vote TPS | 1,609 |
| Slot time (measured) | 217.0 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 172,469,460 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.52 (-2.8%/24h) |
| Market cap | $35.5B |
| **REV (24h)** | **$328.5K** (fees $273.9K + Jito tips $54.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.0B (-16.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,668,816 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($229.5M), BisonFi ($107.9M), Orca DEX ($100.9M), Raydium AMM ($99.6M), pump.fun ($74.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 53 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,219,859 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,294,372 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,153,677 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,444,636 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,884,144 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,064,699 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,966,133 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,153,743 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,949,931 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,600,664 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 80.0 |
| fear greed | 16 |
| momentum | 41.4 |
| news | 50 |

Crypto Fear & Greed: 16 (Extreme Fear) · CoinGecko votes bullish: 80.0% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 899 |
| Raydium AMM v4 | 562 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | n/a |
| Magic Eden v2 | 102 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 30,855 |
| Coinbase (hot) | 32,656 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11660 ms |
| solana_rpc_validators | OK | 337 ms |
| coingecko | OK | 1660 ms |
| defillama_tvl | OK | 900 ms |
| defillama_dex | OK | 486 ms |
| defillama_fees | OK | 4615 ms |
| defillama_stablecoins | OK | 641 ms |
| defillama_xstocks | FAILED | 640 ms |
| jito_kobe | OK | 218 ms |
| stakewiz | OK | 1079 ms |
| github | OK | 810 ms |
| solana_com_news | FAILED | 76 ms |
| sentiment | OK | 2183 ms |
| solana_status_page | OK | 367 ms |
| solana_rpc_whales | OK | 998 ms |
| solana_rpc_programs | OK | 12262 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*