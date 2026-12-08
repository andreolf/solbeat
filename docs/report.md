# Solbeat — State of the Solana Network

> Generated 2026-12-08T02:11:44Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1108 is 38% complete (~16h remaining), with the cluster processing ~1,961 TPS (1,961 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $362.2K of Real Economic Value over the last 24h ($252/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.45 (-3.4% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,818,431 |
| Block height | 456,827,225 |
| Epoch | 1108 (37.6% complete, ~16.0h left) |
| TPS (10 min avg) | 1,961 |
| Non-vote TPS | 1,961 |
| Slot time (measured) | 214.2 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 172,748,912 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.45 (-3.4%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$362.2K** (fees $281.9K + Jito tips $80.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $1.3B (10.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,811,415 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($240.0M), Raydium AMM ($174.8M), BisonFi ($171.6M), Meteora DLMM ($122.7M), PumpSwap ($117.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 38 |
| Delinquent stake | 0.09% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.4% / 5.0% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,274,243 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,182,802 | 3.9% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,051,685 | 2.67% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,154,923 | 2.45% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,081,223 | 2.43% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,027,323 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,860,043 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,932,068 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,931,308 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,409,411 | 1.55% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**39/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.0 |
| fear greed | 7 |
| momentum | 28.5 |
| news | 42 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 75.0% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 904 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 85 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 42,251 |
| Coinbase (hot) | 23,054 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9118 ms |
| solana_rpc_validators | OK | 219 ms |
| coingecko | OK | 1685 ms |
| defillama_tvl | OK | 46 ms |
| defillama_dex | OK | 1164 ms |
| defillama_fees | OK | 970 ms |
| defillama_stablecoins | OK | 787 ms |
| defillama_xstocks | FAILED | 798 ms |
| jito_kobe | OK | 140 ms |
| stakewiz | OK | 1360 ms |
| github | FAILED | 6140 ms |
| solana_com_news | FAILED | 51 ms |
| sentiment | OK | 2383 ms |
| solana_status_page | OK | 210 ms |
| solana_rpc_whales | OK | 962 ms |
| solana_rpc_programs | OK | 4637 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*