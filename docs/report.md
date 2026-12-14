# Solbeat — State of the Solana Network

> Generated 2026-12-14T01:50:57Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1113 is 96% complete (~1h remaining), with the cluster processing ~1,501 TPS (1,501 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $331.4K of Real Economic Value over the last 24h ($230/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.28 (-0.2% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,232,042 |
| Block height | 459,239,070 |
| Epoch | 1113 (96.31% complete, ~0.9h left) |
| TPS (10 min avg) | 1,501 |
| Non-vote TPS | 1,501 |
| Slot time (measured) | 214.2 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 139,804,964 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.0 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.28 (-0.2%/24h) |
| Market cap | $34.0B |
| **REV (24h)** | **$331.4K** (fees $256.3K + Jito tips $75.1K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $669.3M (-2.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,326,746 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: PumpSwap ($109.9M), Orca DEX ($93.3M), Raydium AMM ($88.3M), pump.fun ($82.8M), BisonFi ($77.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 44 |
| Delinquent stake | 0.09% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.8% / 5.0% |
| Alpenglow BLS-key readiness | 670 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,370,083 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,344,582 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,392,762 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,265,394 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,970,399 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,975,460 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,297 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,971,463 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,641 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,768 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 6 |
| momentum | 41.6 |
| news | 42 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,039 |
| Raydium AMM v4 | 614 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 131 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,404 |
| Coinbase (hot) | 20,424 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.0 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8823 ms |
| solana_rpc_validators | OK | 262 ms |
| coingecko | OK | 1744 ms |
| defillama_tvl | OK | 48 ms |
| defillama_dex | OK | 1123 ms |
| defillama_fees | OK | 1922 ms |
| defillama_stablecoins | OK | 829 ms |
| defillama_xstocks | FAILED | 214 ms |
| jito_kobe | OK | 243 ms |
| stakewiz | OK | 1320 ms |
| github | FAILED | 6146 ms |
| solana_com_news | FAILED | 56 ms |
| sentiment | OK | 2220 ms |
| solana_status_page | OK | 319 ms |
| solana_rpc_whales | OK | 1028 ms |
| solana_rpc_programs | OK | 1816 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*