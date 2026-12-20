# Solbeat — State of the Solana Network

> Generated 2026-12-20T23:20:43Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1120 is 33% complete (~17h remaining), with the cluster processing ~1,525 TPS (1,525 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $328.4K of Real Economic Value over the last 24h ($228/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.19 (-1.7% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,982,333 |
| Block height | 461,983,902 |
| Epoch | 1120 (32.95% complete, ~17.4h left) |
| TPS (10 min avg) | 1,525 |
| Non-vote TPS | 1,525 |
| Slot time (measured) | 216.0 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 143,933,733 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.19 (-1.7%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$328.4K** (fees $268.1K + Jito tips $60.2K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $855.2M (-15.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,913,275 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($126.2M), BisonFi ($106.4M), Raydium AMM ($102.5M), PumpSwap ($100.9M), pump.fun ($75.0M)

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

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 13 |
| momentum | 46.3 |
| news | 58 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 404 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,574 |
| Coinbase (hot) | 29,701 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11340 ms |
| solana_rpc_validators | OK | 104 ms |
| coingecko | OK | 1729 ms |
| defillama_tvl | OK | 91 ms |
| defillama_dex | OK | 57 ms |
| defillama_fees | OK | 104 ms |
| defillama_stablecoins | OK | 101 ms |
| defillama_xstocks | FAILED | 515 ms |
| jito_kobe | OK | 244 ms |
| stakewiz | OK | 935 ms |
| github | OK | 604 ms |
| solana_com_news | FAILED | 59 ms |
| sentiment | OK | 2136 ms |
| solana_status_page | OK | 175 ms |
| solana_rpc_whales | OK | 868 ms |
| solana_rpc_programs | OK | 1552 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*