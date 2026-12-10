# Solbeat — State of the Solana Network

> Generated 2026-12-10T08:15:05Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1110 is 48% complete (~13h remaining), with the cluster processing ~1,142 TPS (1,142 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $434.7K of Real Economic Value over the last 24h ($302/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.41 (+0.6% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,728,660 |
| Block height | 457,736,596 |
| Epoch | 1110 (48.3% complete, ~13.3h left) |
| TPS (10 min avg) | 1,142 |
| Non-vote TPS | 1,142 |
| Slot time (measured) | 214.3 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 124,803,385 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0028 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.41 (+0.6%/24h) |
| Market cap | $35.9B |
| **REV (24h)** | **$434.7K** (fees $353.5K + Jito tips $81.2K) |
| Chain TVL | $4.2B |
| Stablecoin supply | $13.6B |
| DEX volume (24h) | $1.2B (20.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,920,894 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($234.1M), PumpSwap ($188.9M), Raydium AMM ($178.1M), Meteora DLMM ($140.9M), BisonFi ($119.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 40 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,329,808 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,203,185 | 3.92% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,479,219 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,197,784 | 2.46% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 10,103,111 | 2.44% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,931,992 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,901,117 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,947,829 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 7,006,837 | 1.69% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,438,151 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 81.8 |
| fear greed | 5 |
| momentum | 38.1 |
| news | 58 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 81.82% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,452 |
| Raydium AMM v4 | 494 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 16,946 |
| Coinbase (hot) | 125,343 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9560 ms |
| solana_rpc_validators | OK | 320 ms |
| coingecko | OK | 1684 ms |
| defillama_tvl | OK | 862 ms |
| defillama_dex | OK | 1105 ms |
| defillama_fees | OK | 1197 ms |
| defillama_stablecoins | OK | 834 ms |
| defillama_xstocks | FAILED | 35 ms |
| jito_kobe | OK | 166 ms |
| stakewiz | OK | 1275 ms |
| github | OK | 656 ms |
| solana_com_news | FAILED | 76 ms |
| sentiment | OK | 2247 ms |
| solana_status_page | OK | 305 ms |
| solana_rpc_whales | OK | 1106 ms |
| solana_rpc_programs | OK | 1961 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*