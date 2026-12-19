# Solbeat — State of the Solana Network

> Generated 2026-12-19T03:49:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1118 is 65% complete (~9h remaining), with the cluster processing ~1,657 TPS (1,657 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $390.7K of Real Economic Value over the last 24h ($271/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.47 (+7.1% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,258,527 |
| Block height | 461,260,248 |
| Epoch | 1118 (65.4% complete, ~9.0h left) |
| TPS (10 min avg) | 1,657 |
| Non-vote TPS | 1,657 |
| Slot time (measured) | 217.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 156,010,497 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.47 (+7.1%/24h) |
| Market cap | $35.4B |
| **REV (24h)** | **$390.7K** (fees $305.7K + Jito tips $85.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.9B |
| DEX volume (24h) | $1.1B (0.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,703,315 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($162.6M), Raydium AMM ($141.9M), BisonFi ($121.0M), Meteora DLMM ($112.1M), PumpSwap ($102.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 45 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,545,408 | 4.01% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,296,380 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,045,708 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,323,790 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,984,767 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,219,285 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,921,892 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,196 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,650 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,523,885 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.4 |
| fear greed | 12 |
| momentum | 55.7 |
| news | 58 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 68.42% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 922 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 20 |
| Marinade | n/a |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,575 |
| Coinbase (hot) | 43,165 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9709 ms |
| solana_rpc_validators | OK | 192 ms |
| coingecko | OK | 1675 ms |
| defillama_tvl | OK | 48 ms |
| defillama_dex | OK | 36 ms |
| defillama_fees | OK | 1980 ms |
| defillama_stablecoins | OK | 70 ms |
| defillama_xstocks | FAILED | 29 ms |
| jito_kobe | OK | 201 ms |
| stakewiz | OK | 1315 ms |
| github | OK | 777 ms |
| solana_com_news | FAILED | 25 ms |
| sentiment | OK | 3470 ms |
| solana_status_page | OK | 170 ms |
| solana_rpc_whales | OK | 952 ms |
| solana_rpc_programs | OK | 6671 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*