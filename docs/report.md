# Solbeat — State of the Solana Network

> Generated 2026-12-13T18:42:36Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1113 is 69% complete (~8h remaining), with the cluster processing ~1,991 TPS (1,991 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $331.6K of Real Economic Value over the last 24h ($230/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.83 (+0.7% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,112,342 |
| Block height | 459,119,418 |
| Epoch | 1113 (68.6% complete, ~8.1h left) |
| TPS (10 min avg) | 1,991 |
| Non-vote TPS | 1,991 |
| Slot time (measured) | 215.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 126,373,946 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.83 (+0.7%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$331.6K** (fees $256.3K + Jito tips $75.3K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.2B |
| DEX volume (24h) | $684.1M (-38.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,326,861 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: PumpSwap ($109.9M), Raydium AMM ($88.5M), Orca DEX ($88.5M), pump.fun ($82.8M), BisonFi ($77.1M)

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

**36/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 77.8 |
| fear greed | 7 |
| momentum | 29.0 |
| news | 18 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 77.78% · headline tone (48h): -4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,282 |
| Raydium AMM v4 | 691 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 55 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,404 |
| Coinbase (hot) | 16,682 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11495 ms |
| solana_rpc_validators | OK | 305 ms |
| coingecko | OK | 1667 ms |
| defillama_tvl | OK | 84 ms |
| defillama_dex | OK | 908 ms |
| defillama_fees | OK | 6738 ms |
| defillama_stablecoins | OK | 693 ms |
| defillama_xstocks | FAILED | 584 ms |
| jito_kobe | OK | 313 ms |
| stakewiz | OK | 1026 ms |
| github | OK | 791 ms |
| solana_com_news | FAILED | 86 ms |
| sentiment | OK | 2209 ms |
| solana_status_page | OK | 319 ms |
| solana_rpc_whales | OK | 1040 ms |
| solana_rpc_programs | OK | 2365 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*