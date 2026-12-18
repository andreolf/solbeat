# Solbeat — State of the Solana Network

> Generated 2026-12-18T14:40:31Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1118 is 15% complete (~22h remaining), with the cluster processing ~2,256 TPS (2,256 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $400.5K of Real Economic Value over the last 24h ($278/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.19 (-2.7% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 483,040,575 |
| Block height | 461,042,332 |
| Epoch | 1118 (14.95% complete, ~22.1h left) |
| TPS (10 min avg) | 2,256 |
| Non-vote TPS | 2,256 |
| Slot time (measured) | 216.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 120,684,129 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0027 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.19 (-2.7%/24h) |
| Market cap | $32.9B |
| **REV (24h)** | **$400.5K** (fees $321.1K + Jito tips $79.4K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (-7.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,707,370 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($139.5M), BisonFi ($121.0M), Raydium AMM ($120.6M), Meteora DLMM ($112.1M), PumpSwap ($111.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 44 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.5% / 5.0% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,545,408 | 4.01% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,296,380 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,045,708 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,323,790 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,984,767 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,219,285 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,921,892 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,196 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,650 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,523,885 | 1.58% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 2,256 vs 12h mean 1,375 (z=+4.2)

## Solana Pulse — sentiment (experimental)

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 67.7 |
| fear greed | 10 |
| momentum | 38.3 |
| news | 66 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 67.65% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 871 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 61 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 65,895 |
| Coinbase (hot) | 27,614 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 12003 ms |
| solana_rpc_validators | OK | 384 ms |
| coingecko | OK | 1723 ms |
| defillama_tvl | OK | 136 ms |
| defillama_dex | OK | 110 ms |
| defillama_fees | OK | 1601 ms |
| defillama_stablecoins | OK | 599 ms |
| defillama_xstocks | FAILED | 641 ms |
| jito_kobe | OK | 156 ms |
| stakewiz | OK | 1120 ms |
| github | OK | 910 ms |
| solana_com_news | FAILED | 173 ms |
| sentiment | OK | 2299 ms |
| solana_status_page | OK | 18547 ms |
| solana_rpc_whales | OK | 1348 ms |
| solana_rpc_programs | OK | 2393 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*