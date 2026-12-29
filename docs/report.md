# Solbeat — State of the Solana Network

> Generated 2026-12-29T14:41:30Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1128 is 31% complete (~18h remaining), with the cluster processing ~2,899 TPS (2,899 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $362.6K of Real Economic Value over the last 24h ($252/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.74 (+1.5% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,431,737 |
| Block height | 465,430,771 |
| Epoch | 1128 (31.42% complete, ~17.8h left) |
| TPS (10 min avg) | 2,899 |
| Non-vote TPS | 2,899 |
| Slot time (measured) | 215.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 161,576,441 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.74 (+1.5%/24h) |
| Market cap | $35.7B |
| **REV (24h)** | **$362.6K** (fees $292.8K + Jito tips $69.8K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.2B (49.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,801,127 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($175.6M), Raydium AMM ($135.8M), Orca DEX ($128.4M), BisonFi ($106.7M), Deriverse ($88.6M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,226,893 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,290,300 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,608,982 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,514,677 | 2.53% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,888,437 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,174,047 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 9,050,842 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,165,233 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,955,106 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,605,505 | 1.59% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 2,899 vs 12h mean 1,829 (z=+3.5)

## Solana Pulse — sentiment (experimental)

**54/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 71.9 |
| fear greed | 12 |
| momentum | 66.7 |
| news | 66 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 71.88% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,254 |
| Raydium AMM v4 | 683 |
| Orca Whirlpool | 1,254 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 28 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,692 |
| Coinbase (hot) | 35,767 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10714 ms |
| solana_rpc_validators | OK | 375 ms |
| coingecko | OK | 1790 ms |
| defillama_tvl | OK | 258 ms |
| defillama_dex | OK | 997 ms |
| defillama_fees | OK | 210 ms |
| defillama_stablecoins | OK | 177 ms |
| defillama_xstocks | FAILED | 659 ms |
| jito_kobe | OK | 172 ms |
| stakewiz | OK | 1145 ms |
| github | OK | 919 ms |
| solana_com_news | FAILED | 130 ms |
| sentiment | OK | 2311 ms |
| solana_status_page | OK | 323 ms |
| solana_rpc_whales | OK | 1224 ms |
| solana_rpc_programs | OK | 2128 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*