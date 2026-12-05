# Solbeat — State of the Solana Network

> Generated 2026-12-05T23:31:50Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1106 is 40% complete (~15h remaining), with the cluster processing ~1,677 TPS (1,677 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $590.1K of Real Economic Value over the last 24h ($410/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.92 (-2.2% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 5 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,963,323 |
| Block height | 455,972,965 |
| Epoch | 1106 (39.66% complete, ~15.4h left) |
| TPS (10 min avg) | 1,677 |
| Non-vote TPS | 1,677 |
| Slot time (measured) | 213.3 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 184,837,854 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.92 (-2.2%/24h) |
| Market cap | $33.2B |
| **REV (24h)** | **$590.1K** (fees $387.2K + Jito tips $202.9K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.3B |
| DEX volume (24h) | $2.4B (-7.0%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,057,087 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($569.1M), BisonFi ($289.2M), Meteora DLMM ($258.1M), Raydium AMM ($215.2M), Scorch ($204.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 36 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.2% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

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

- **[WARNING]** SOL price contraction (z=-2.1 vs its recent baseline)
- **[WARNING]** Solana TVL contraction (z=-2.4 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**33/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.0 |
| fear greed | 9 |
| momentum | 17.8 |
| news | 34 |

Crypto Fear & Greed: 9 (Extreme Fear) · CoinGecko votes bullish: 69.0% · headline tone (48h): -2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,175 |
| Raydium AMM v4 | 458 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 70 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,279 |
| Coinbase (hot) | 17,053 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10551 ms |
| solana_rpc_validators | OK | 304 ms |
| coingecko | OK | 1712 ms |
| defillama_tvl | OK | 279 ms |
| defillama_dex | OK | 879 ms |
| defillama_fees | OK | 1456 ms |
| defillama_stablecoins | OK | 129 ms |
| defillama_xstocks | FAILED | 603 ms |
| jito_kobe | OK | 340 ms |
| stakewiz | OK | 1071 ms |
| github | OK | 808 ms |
| solana_com_news | FAILED | 110 ms |
| sentiment | OK | 2363 ms |
| solana_status_page | OK | 276 ms |
| solana_rpc_whales | OK | 1095 ms |
| solana_rpc_programs | OK | 1881 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*