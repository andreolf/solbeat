# Solbeat — State of the Solana Network

> Generated 2026-12-01T23:24:35Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1102 is 66% complete (~9h remaining), with the cluster processing ~3,273 TPS (3,273 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $492.0K of Real Economic Value over the last 24h ($342/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $72.46 (+0.4% / 24h). Decentralization: Nakamoto coefficient 18, 648 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,349,187 |
| Block height | 454,360,882 |
| Epoch | 1102 (66.02% complete, ~8.8h left) |
| TPS (10 min avg) | 3,273 |
| Non-vote TPS | 3,273 |
| Slot time (measured) | 215.9 ms |
| Confirmation time (measured) | 0.0 s |
| Finality time (measured) | 0.0 s — **Alpenglow active** |
| Est. daily transactions | 178,872,229 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $72.46 (+0.4%/24h) |
| Market cap | $42.9B |
| **REV (24h)** | **$492.0K** (fees $394.5K + Jito tips $97.5K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.2B (29.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,595,229 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($215.6M), Raydium AMM ($157.4M), PumpSwap ($140.9M), BisonFi ($126.3M), Meteora DLMM ($121.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 648 / 25 |
| Delinquent stake | 0.1% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.3% / 5.0% |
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

- **[WARNING]** TPS spike: 3,273 vs 12h mean 2,025 (z=+2.5)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**56/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.9 |
| fear greed | 12 |
| momentum | 70.2 |
| news | 66 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 73.91% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 23 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,500 |
| Coinbase (hot) | 22,675 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9137 ms |
| solana_rpc_validators | OK | 228 ms |
| coingecko | OK | 1748 ms |
| defillama_tvl | OK | 67 ms |
| defillama_dex | OK | 88 ms |
| defillama_fees | OK | 104 ms |
| defillama_stablecoins | OK | 87 ms |
| defillama_xstocks | FAILED | 227 ms |
| jito_kobe | OK | 183 ms |
| stakewiz | OK | 1353 ms |
| github | FAILED | 6153 ms |
| solana_com_news | FAILED | 55 ms |
| sentiment | OK | 2204 ms |
| solana_status_page | OK | 149 ms |
| solana_rpc_whales | OK | 1008 ms |
| solana_rpc_programs | OK | 1814 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*