# Solbeat — State of the Solana Network

> Generated 2026-12-01T14:12:34Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1102 is 30% complete (~18h remaining), with the cluster processing ~1,887 TPS (1,887 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $403.3K of Real Economic Value over the last 24h ($280/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $72.87 (+3.4% / 24h). Decentralization: Nakamoto coefficient 18, 647 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,194,943 |
| Block height | 454,206,782 |
| Epoch | 1102 (30.31% complete, ~18.0h left) |
| TPS (10 min avg) | 1,887 |
| Non-vote TPS | 1,887 |
| Slot time (measured) | 214.8 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 104,048,645 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0029 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $72.87 (+3.4%/24h) |
| Market cap | $43.2B |
| **REV (24h)** | **$403.3K** (fees $304.8K + Jito tips $98.5K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.2B (29.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,595,425 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($206.9M), PumpSwap ($140.9M), BisonFi ($126.3M), Raydium AMM ($125.8M), Meteora DLMM ($121.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 647 / 26 |
| Delinquent stake | 0.1% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.1% / 5% |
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

- **[WARNING]** TPS spike: 1,887 vs 12h mean 1,190 (z=+2.9)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.7 |
| fear greed | 12 |
| momentum | 71.2 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 69.7% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 21 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 16,243 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 21336 ms |
| solana_rpc_validators | OK | 365 ms |
| coingecko | OK | 1736 ms |
| defillama_tvl | OK | 692 ms |
| defillama_dex | OK | 1001 ms |
| defillama_fees | OK | 725 ms |
| defillama_stablecoins | OK | 994 ms |
| defillama_xstocks | FAILED | 218 ms |
| jito_kobe | OK | 648 ms |
| stakewiz | OK | 1125 ms |
| github | OK | 974 ms |
| solana_com_news | FAILED | 103 ms |
| sentiment | OK | 2346 ms |
| solana_status_page | OK | 233 ms |
| solana_rpc_whales | OK | 4040 ms |
| solana_rpc_programs | OK | 6434 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*