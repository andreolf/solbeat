# Solbeat — State of the Solana Network

> Generated 2026-12-02T23:31:26Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1103 is 60% complete (~10h remaining), with the cluster processing ~1,823 TPS (1,823 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $496.6K of Real Economic Value over the last 24h ($345/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $70.59 (-2.8% / 24h). Decentralization: Nakamoto coefficient 18, 644 active validators, 0.5% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,753,832 |
| Block height | 454,765,243 |
| Epoch | 1103 (59.68% complete, ~10.4h left) |
| TPS (10 min avg) | 1,823 |
| Non-vote TPS | 1,823 |
| Slot time (measured) | 215.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 167,445,914 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0024 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $70.59 (-2.8%/24h) |
| Market cap | $41.8B |
| **REV (24h)** | **$496.6K** (fees $402.8K + Jito tips $93.8K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (6.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,650,093 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($167.0M), PumpSwap ($155.6M), Raydium AMM ($154.1M), Meteora DLMM ($139.3M), BisonFi ($131.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 644 / 29 |
| Delinquent stake | 0.52% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.3% / 5.0% |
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

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 60.0 |
| fear greed | 12 |
| momentum | 56.2 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 60.0% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,447 |
| Raydium AMM v4 | 494 |
| Orca Whirlpool | 1,447 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 33 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,499 |
| Coinbase (hot) | 60,574 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10328 ms |
| solana_rpc_validators | OK | 230 ms |
| coingecko | OK | 1701 ms |
| defillama_tvl | OK | 48 ms |
| defillama_dex | OK | 56 ms |
| defillama_fees | OK | 3823 ms |
| defillama_stablecoins | OK | 77 ms |
| defillama_xstocks | FAILED | 229 ms |
| jito_kobe | OK | 134 ms |
| stakewiz | OK | 976 ms |
| github | FAILED | 6142 ms |
| solana_com_news | FAILED | 50 ms |
| sentiment | OK | 2231 ms |
| solana_status_page | OK | 240 ms |
| solana_rpc_whales | OK | 969 ms |
| solana_rpc_programs | OK | 1724 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*