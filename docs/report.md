# Solbeat — State of the Solana Network

> Generated 2026-12-01T06:53:19Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1102 is 2% complete (~25h remaining), with the cluster processing ~1,181 TPS (1,181 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $391.0K of Real Economic Value over the last 24h ($272/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $73.05 (+1.5% / 24h). Decentralization: Nakamoto coefficient 18, 648 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,071,640 |
| Block height | 454,083,579 |
| Epoch | 1102 (1.77% complete, ~25.4h left) |
| TPS (10 min avg) | 1,181 |
| Non-vote TPS | 1,181 |
| Slot time (measured) | 215.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 136,487,773 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $73.05 (+1.5%/24h) |
| Market cap | $43.3B |
| **REV (24h)** | **$391.0K** (fees $304.8K + Jito tips $86.2K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (13.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,595,687 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($197.8M), PumpSwap ($140.9M), Raydium AMM ($137.9M), BisonFi ($100.2M), Meteora DLMM ($82.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 648 / 25 |
| Delinquent stake | 0.15% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.1% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,824,278 | 3.98% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,023,997 | 3.79% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,718,694 | 2.77% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,144,356 | 2.4% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,949,988 | 2.35% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,630,848 | 2.28% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,171,707 | 2.17% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,054,971 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,976,304 | 1.65% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,743,436 | 1.59% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.4 |
| fear greed | 12 |
| momentum | 62.4 |
| news | 58 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 68.42% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 842 |
| Raydium AMM v4 | 221 |
| Orca Whirlpool | 842 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 32 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 17,962 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9131 ms |
| solana_rpc_validators | OK | 81 ms |
| coingecko | OK | 1669 ms |
| defillama_tvl | OK | 516 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | OK | 51 ms |
| defillama_stablecoins | OK | 43 ms |
| defillama_xstocks | FAILED | 22 ms |
| jito_kobe | OK | 68 ms |
| stakewiz | OK | 658 ms |
| github | OK | 582 ms |
| solana_com_news | FAILED | 27 ms |
| sentiment | OK | 1972 ms |
| solana_status_page | OK | 112 ms |
| solana_rpc_whales | OK | 1472 ms |
| solana_rpc_programs | OK | 2299 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*