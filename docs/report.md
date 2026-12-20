# Solbeat — State of the Solana Network

> Generated 2026-12-20T21:26:54Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1120 is 26% complete (~19h remaining), with the cluster processing ~1,684 TPS (1,684 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $329.1K of Real Economic Value over the last 24h ($229/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.09 (-0.2% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,950,781 |
| Block height | 461,952,358 |
| Epoch | 1120 (25.64% complete, ~19.3h left) |
| TPS (10 min avg) | 1,684 |
| Non-vote TPS | 1,684 |
| Slot time (measured) | 216.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 147,194,436 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.09 (-0.2%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$329.1K** (fees $268.1K + Jito tips $61.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $855.2M (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,913,304 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($122.6M), BisonFi ($106.4M), Raydium AMM ($102.4M), PumpSwap ($100.9M), pump.fun ($75.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 46 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,693,080 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,916 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,080,303 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,425,377 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,986,984 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,214,016 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,955,737 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,065,415 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,935,059 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,553,987 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.4 |
| fear greed | 13 |
| momentum | 48.2 |
| news | 50 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 65.38% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,130 |
| Raydium AMM v4 | 645 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 4 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 29,104 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11154 ms |
| solana_rpc_validators | OK | 217 ms |
| coingecko | OK | 1673 ms |
| defillama_tvl | OK | 443 ms |
| defillama_dex | OK | 502 ms |
| defillama_fees | OK | 736 ms |
| defillama_stablecoins | OK | 665 ms |
| defillama_xstocks | FAILED | 611 ms |
| jito_kobe | OK | 262 ms |
| stakewiz | OK | 1123 ms |
| github | OK | 761 ms |
| solana_com_news | FAILED | 135 ms |
| sentiment | OK | 2243 ms |
| solana_status_page | OK | 267 ms |
| solana_rpc_whales | OK | 1117 ms |
| solana_rpc_programs | OK | 1991 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*