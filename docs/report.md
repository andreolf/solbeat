# Solbeat — State of the Solana Network

> Generated 2026-12-02T11:47:56Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1103 is 14% complete (~22h remaining), with the cluster processing ~1,206 TPS (1,206 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $499.2K of Real Economic Value over the last 24h ($347/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $72.32 (-1.8% / 24h). Decentralization: Nakamoto coefficient 18, 645 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,557,212 |
| Block height | 454,568,719 |
| Epoch | 1103 (14.17% complete, ~22.1h left) |
| TPS (10 min avg) | 1,206 |
| Non-vote TPS | 1,206 |
| Slot time (measured) | 215.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 108,645,417 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0037 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $72.32 (-1.8%/24h) |
| Market cap | $42.9B |
| **REV (24h)** | **$499.2K** (fees $402.8K + Jito tips $96.4K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (6.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,650,521 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($194.2M), PumpSwap ($155.6M), Raydium AMM ($150.8M), Meteora DLMM ($139.3M), BisonFi ($131.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 645 / 28 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.1% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,834,059 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,049,455 | 3.78% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,641,380 | 2.74% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,145,838 | 2.39% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,932,152 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,623,223 | 2.27% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,175,403 | 2.16% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,077,603 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,977,214 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,744,355 | 1.59% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.5 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 12 |
| momentum | 58.8 |
| news | 74 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,008 |
| Raydium AMM v4 | 430 |
| Orca Whirlpool | 1,008 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 45 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,499 |
| Coinbase (hot) | 70,463 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10983 ms |
| solana_rpc_validators | OK | 320 ms |
| coingecko | OK | 1651 ms |
| defillama_tvl | OK | 677 ms |
| defillama_dex | OK | 952 ms |
| defillama_fees | OK | 1572 ms |
| defillama_stablecoins | OK | 767 ms |
| defillama_xstocks | FAILED | 652 ms |
| jito_kobe | OK | 732 ms |
| stakewiz | OK | 1090 ms |
| github | OK | 844 ms |
| solana_com_news | FAILED | 96 ms |
| sentiment | OK | 2181 ms |
| solana_status_page | OK | 242 ms |
| solana_rpc_whales | OK | 1225 ms |
| solana_rpc_programs | OK | 1996 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*