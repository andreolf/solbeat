# Solbeat — State of the Solana Network

> Generated 2026-11-30T07:05:05Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1101 is 9% complete (~23h remaining), with the cluster processing ~1,265 TPS (1,265 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $390.3K of Real Economic Value over the last 24h ($271/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $71.89 (+1.8% / 24h). Decentralization: Nakamoto coefficient 18, 651 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 475,671,381 |
| Block height | 453,683,633 |
| Epoch | 1101 (9.12% complete, ~23.3h left) |
| TPS (10 min avg) | 1,265 |
| Non-vote TPS | 1,265 |
| Slot time (measured) | 213.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 133,859,233 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $71.89 (+1.8%/24h) |
| Market cap | $42.6B |
| **REV (24h)** | **$390.3K** (fees $304.8K + Jito tips $85.5K) |
| Chain TVL | $4.6B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $862.4M (6.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,540,639 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($173.0M), PumpSwap ($169.3M), Raydium AMM ($90.9M), pump.fun ($85.5M), BisonFi ($66.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 651 / 22 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 12.9% / 5% |
| Alpenglow BLS-key readiness | 666 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 17,113,555 | 4.03% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,968,005 | 3.76% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 12,444,055 | 2.93% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,242,632 | 2.41% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,942,748 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,665,748 | 2.28% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,227,821 | 2.17% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,053,542 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,974,931 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,742,340 | 1.59% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.7 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 64.7 |
| fear greed | 19 |
| momentum | 53.1 |
| news | 58 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 64.71% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 580 |
| Raydium AMM v4 | 580 |
| Orca Whirlpool | 947 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 26 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 34,438 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9347 ms |
| solana_rpc_validators | OK | 231 ms |
| coingecko | OK | 1695 ms |
| defillama_tvl | OK | 43 ms |
| defillama_dex | OK | 642 ms |
| defillama_fees | OK | 2001 ms |
| defillama_stablecoins | OK | 67 ms |
| defillama_xstocks | FAILED | 29 ms |
| jito_kobe | OK | 205 ms |
| stakewiz | OK | 1454 ms |
| github | OK | 775 ms |
| solana_com_news | FAILED | 49 ms |
| sentiment | OK | 2140 ms |
| solana_status_page | OK | 376 ms |
| solana_rpc_whales | OK | 1033 ms |
| solana_rpc_programs | OK | 2221 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*