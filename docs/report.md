# Solbeat — State of the Solana Network

> Generated 2026-12-01T04:51:32Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1101 is 94% complete (~2h remaining), with the cluster processing ~1,308 TPS (1,308 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $392.5K of Real Economic Value over the last 24h ($273/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $73.47 (+2.2% / 24h). Decentralization: Nakamoto coefficient 18, 651 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 476,037,529 |
| Block height | 454,049,488 |
| Epoch | 1101 (93.87% complete, ~1.6h left) |
| TPS (10 min avg) | 1,308 |
| Non-vote TPS | 1,308 |
| Slot time (measured) | 213.1 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 154,105,488 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $73.47 (+2.2%/24h) |
| Market cap | $43.5B |
| **REV (24h)** | **$392.5K** (fees $304.8K + Jito tips $87.7K) |
| Chain TVL | $4.7B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (13.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,540,237 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($197.8M), PumpSwap ($140.9M), Raydium AMM ($137.9M), BisonFi ($100.2M), Meteora DLMM ($82.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 651 / 22 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.2% / 5% |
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

- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 67.6 |
| fear greed | 12 |
| momentum | 62.9 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 67.57% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,439 |
| Raydium AMM v4 | 298 |
| Orca Whirlpool | 1,439 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 39 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 18,380 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9116 ms |
| solana_rpc_validators | OK | 118 ms |
| coingecko | OK | 1627 ms |
| defillama_tvl | OK | 27 ms |
| defillama_dex | OK | 409 ms |
| defillama_fees | OK | 687 ms |
| defillama_stablecoins | OK | 50 ms |
| defillama_xstocks | FAILED | 23 ms |
| jito_kobe | OK | 161 ms |
| stakewiz | OK | 669 ms |
| github | FAILED | 6033 ms |
| solana_com_news | FAILED | 26 ms |
| sentiment | OK | 1979 ms |
| solana_status_page | OK | 203 ms |
| solana_rpc_whales | OK | 755 ms |
| solana_rpc_programs | OK | 2330 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*