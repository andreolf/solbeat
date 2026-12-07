# Solbeat — State of the Solana Network

> Generated 2026-12-07T15:30:41Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1107 is 96% complete (~1h remaining), with the cluster processing ~2,663 TPS (2,663 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $354.4K of Real Economic Value over the last 24h ($246/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.06 (-1.2% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 4 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,638,191 |
| Block height | 456,647,110 |
| Epoch | 1107 (95.88% complete, ~1.1h left) |
| TPS (10 min avg) | 2,663 |
| Non-vote TPS | 2,663 |
| Slot time (measured) | 214.7 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 131,438,549 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.06 (-1.2%/24h) |
| Market cap | $36.3B |
| **REV (24h)** | **$354.4K** (fees $281.9K + Jito tips $72.5K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.4B |
| DEX volume (24h) | $1.2B (-46.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,756,404 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($221.3M), BisonFi ($171.6M), Raydium AMM ($157.1M), Meteora DLMM ($122.7M), PumpSwap ($117.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 35 |
| Delinquent stake | 0.05% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,274,084 | 3.92% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,122,930 | 3.88% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,313,098 | 2.72% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,151,958 | 2.44% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,030,194 | 2.41% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,023,172 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,846,835 | 2.13% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,926,475 | 1.91% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,930,094 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,389,601 | 1.54% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 2,663 vs 12h mean 1,492 (z=+2.5)
- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.4 vs its recent baseline)
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**37/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.5 |
| fear greed | 6 |
| momentum | 10.3 |
| news | 66 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 75.47% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 761 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 137 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 2,566 |
| Coinbase (hot) | 22,368 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10510 ms |
| solana_rpc_validators | OK | 328 ms |
| coingecko | OK | 1763 ms |
| defillama_tvl | OK | 701 ms |
| defillama_dex | OK | 798 ms |
| defillama_fees | OK | 1033 ms |
| defillama_stablecoins | OK | 859 ms |
| defillama_xstocks | FAILED | 2314 ms |
| jito_kobe | OK | 340 ms |
| stakewiz | OK | 916 ms |
| github | OK | 913 ms |
| solana_com_news | FAILED | 73 ms |
| sentiment | OK | 2298 ms |
| solana_status_page | OK | 287 ms |
| solana_rpc_whales | OK | 1109 ms |
| solana_rpc_programs | OK | 1989 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*