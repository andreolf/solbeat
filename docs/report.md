# Solbeat — State of the Solana Network

> Generated 2026-12-21T11:51:28Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1120 is 81% complete (~5h remaining), with the cluster processing ~1,216 TPS (1,216 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $302.3K of Real Economic Value over the last 24h ($210/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.86 (-3.3% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,190,527 |
| Block height | 462,192,081 |
| Epoch | 1120 (81.14% complete, ~4.9h left) |
| TPS (10 min avg) | 1,216 |
| Non-vote TPS | 1,216 |
| Slot time (measured) | 216.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 107,879,427 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.86 (-3.3%/24h) |
| Market cap | $34.5B |
| **REV (24h)** | **$302.3K** (fees $243.6K + Jito tips $58.7K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $871.2M (1.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,913,104 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($148.1M), PumpSwap ($130.3M), BisonFi ($106.4M), Raydium AMM ($99.8M), Meteora DLMM ($73.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 46 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 675 validators, 100.0% of stake |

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

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 60.0 |
| fear greed | 14 |
| momentum | 53.9 |
| news | 58 |

Crypto Fear & Greed: 14 (Extreme Fear) · CoinGecko votes bullish: 60.0% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 548 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 1 |
| Magic Eden v2 | 39 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 28,076 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10830 ms |
| solana_rpc_validators | OK | 353 ms |
| coingecko | OK | 1738 ms |
| defillama_tvl | OK | 482 ms |
| defillama_dex | OK | 1161 ms |
| defillama_fees | OK | 1108 ms |
| defillama_stablecoins | OK | 829 ms |
| defillama_xstocks | FAILED | 49 ms |
| jito_kobe | OK | 122 ms |
| stakewiz | OK | 1405 ms |
| github | OK | 709 ms |
| solana_com_news | FAILED | 72 ms |
| sentiment | OK | 2237 ms |
| solana_status_page | OK | 359 ms |
| solana_rpc_whales | OK | 1150 ms |
| solana_rpc_programs | OK | 2020 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*