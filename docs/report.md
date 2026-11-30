# Solbeat — State of the Solana Network

> Generated 2026-11-30T04:31:24Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1100 is 99% complete (~0h remaining), with the cluster processing ~1,331 TPS (1,331 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $384.8K of Real Economic Value over the last 24h ($267/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $71.78 (+2.2% / 24h). Decentralization: Nakamoto coefficient 18, 652 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 475,628,323 |
| Block height | 453,640,586 |
| Epoch | 1100 (99.15% complete, ~0.2h left) |
| TPS (10 min avg) | 1,331 |
| Non-vote TPS | 1,331 |
| Slot time (measured) | 212.3 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 148,194,216 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $71.78 (+2.2%/24h) |
| Market cap | $42.5B |
| **REV (24h)** | **$384.8K** (fees $304.8K + Jito tips $80.0K) |
| Chain TVL | $4.6B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $862.4M (6.9%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,485,239 SOL |
| Inflation | 3.54% |

Top DEXs by 24h volume: PumpSwap ($169.3M), Orca DEX ($157.5M), Raydium AMM ($101.1M), pump.fun ($85.5M), BisonFi ($66.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 652 / 18 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.2% / 5.0% |
| Alpenglow BLS-key readiness | 665 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,823,496 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,950,856 | 3.76% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 12,438,404 | 2.93% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,241,092 | 2.41% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,932,550 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,634,649 | 2.27% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,309,263 | 2.19% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,050,098 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,973,945 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,347,251 | 1.5% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.7 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 19 |
| momentum | 52.8 |
| news | 50 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 670 |
| Raydium AMM v4 | 286 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 62 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,501 |
| Coinbase (hot) | 36,200 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9331 ms |
| solana_rpc_validators | OK | 303 ms |
| coingecko | OK | 1758 ms |
| defillama_tvl | OK | 775 ms |
| defillama_dex | OK | 50 ms |
| defillama_fees | OK | 1073 ms |
| defillama_stablecoins | OK | 1484 ms |
| defillama_xstocks | FAILED | 779 ms |
| jito_kobe | OK | 238 ms |
| stakewiz | OK | 1318 ms |
| github | OK | 750 ms |
| solana_com_news | FAILED | 99 ms |
| sentiment | OK | 2141 ms |
| solana_status_page | OK | 322 ms |
| solana_rpc_whales | OK | 1190 ms |
| solana_rpc_programs | OK | 2164 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*