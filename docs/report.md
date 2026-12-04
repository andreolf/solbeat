# Solbeat — State of the Solana Network

> Generated 2026-12-04T14:19:56Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1105 is 10% complete (~23h remaining), with the cluster processing ~1,838 TPS (1,838 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $545.6K of Real Economic Value over the last 24h ($379/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $65.39 (-1.4% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,405,099 |
| Block height | 455,415,690 |
| Epoch | 1105 (10.44% complete, ~23.0h left) |
| TPS (10 min avg) | 1,838 |
| Non-vote TPS | 1,838 |
| Slot time (measured) | 213.7 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 131,926,530 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0033 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $65.39 (-1.4%/24h) |
| Market cap | $38.8B |
| **REV (24h)** | **$545.6K** (fees $441.0K + Jito tips $104.6K) |
| Chain TVL | $4.4B |
| Stablecoin supply | $12.1B |
| DEX volume (24h) | $2.5B (117.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,002,463 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($509.8M), BisonFi ($347.2M), Meteora DLMM ($257.8M), Raydium AMM ($204.9M), PumpSwap ($160.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 35 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.7% |
| Avg / median commission | 13.1% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,534,505 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,961,737 | 3.8% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,618,887 | 2.76% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,148,858 | 2.41% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,955,170 | 2.37% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,122,522 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,883,102 | 2.11% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,082,522 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,725 | 1.65% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,473,754 | 1.54% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** Stablecoin supply contraction (z=-3.1 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 60.5 |
| fear greed | 6 |
| momentum | 50.8 |
| news | 74 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 60.47% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 562 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 52 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,281 |
| Coinbase (hot) | 103,763 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10356 ms |
| solana_rpc_validators | OK | 162 ms |
| coingecko | OK | 1635 ms |
| defillama_tvl | OK | 72 ms |
| defillama_dex | OK | 773 ms |
| defillama_fees | OK | 683 ms |
| defillama_stablecoins | OK | 166 ms |
| defillama_xstocks | FAILED | 38 ms |
| jito_kobe | OK | 193 ms |
| stakewiz | OK | 717 ms |
| github | OK | 760 ms |
| solana_com_news | FAILED | 37 ms |
| sentiment | OK | 2031 ms |
| solana_status_page | OK | 187 ms |
| solana_rpc_whales | OK | 774 ms |
| solana_rpc_programs | OK | 1447 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*