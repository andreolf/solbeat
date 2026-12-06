# Solbeat — State of the Solana Network

> Generated 2026-12-06T14:43:50Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1106 is 99% complete (~0h remaining), with the cluster processing ~1,925 TPS (1,925 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $567.6K of Real Economic Value over the last 24h ($394/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.02 (+9.3% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 3 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,219,660 |
| Block height | 456,228,823 |
| Epoch | 1106 (99.0% complete, ~0.3h left) |
| TPS (10 min avg) | 1,925 |
| Non-vote TPS | 1,925 |
| Slot time (measured) | 213.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 123,859,348 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0028 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.02 (+9.3%/24h) |
| Market cap | $36.2B |
| **REV (24h)** | **$567.6K** (fees $346.8K + Jito tips $220.8K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.2B |
| DEX volume (24h) | $2.2B (-5.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,056,871 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: BisonFi ($327.6M), Orca DEX ($289.9M), Meteora DLMM ($220.0M), Scorch ($185.7M), Raydium AMM ($164.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 35 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.4% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,348,281 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,113,945 | 3.87% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,313,499 | 2.72% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,150,719 | 2.44% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,001,630 | 2.4% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,016,646 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,863,798 | 2.13% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,924,552 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,929,095 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,367,830 | 1.53% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.1 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**35/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 8 |
| momentum | 23.1 |
| news | 26 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): -3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 686 |
| Raydium AMM v4 | 358 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 23 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 28,843 |
| Coinbase (hot) | 41,366 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8720 ms |
| solana_rpc_validators | OK | 194 ms |
| coingecko | OK | 1688 ms |
| defillama_tvl | OK | 94 ms |
| defillama_dex | OK | 1109 ms |
| defillama_fees | OK | 935 ms |
| defillama_stablecoins | OK | 131 ms |
| defillama_xstocks | FAILED | 749 ms |
| jito_kobe | OK | 193 ms |
| stakewiz | OK | 1330 ms |
| github | OK | 1753 ms |
| solana_com_news | FAILED | 44 ms |
| sentiment | OK | 2206 ms |
| solana_status_page | OK | 354 ms |
| solana_rpc_whales | OK | 929 ms |
| solana_rpc_programs | OK | 1674 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*