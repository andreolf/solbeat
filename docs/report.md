# Solbeat — State of the Solana Network

> Generated 2026-12-30T06:27:57Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1128 is 92% complete (~2h remaining), with the cluster processing ~2,189 TPS (2,189 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $395.1K of Real Economic Value over the last 24h ($274/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.26 (+0.2% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,694,147 |
| Block height | 465,693,035 |
| Epoch | 1128 (92.16% complete, ~2.0h left) |
| TPS (10 min avg) | 2,189 |
| Non-vote TPS | 2,189 |
| Slot time (measured) | 216.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 212,106,594 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0015 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.26 (+0.2%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$395.1K** (fees $325.0K + Jito tips $70.1K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-7.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,800,772 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($140.8M), Raydium AMM ($135.9M), PumpSwap ($133.2M), BisonFi ($106.7M), Manifest Trade ($93.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 57 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.6% / 5.0% |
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

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 60.7 |
| fear greed | 10 |
| momentum | 48.8 |
| news | 95 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 60.71% · headline tone (48h): +7

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,085 |
| Raydium AMM v4 | 444 |
| Orca Whirlpool | 1,085 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 24 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 28,523 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9694 ms |
| solana_rpc_validators | OK | 174 ms |
| coingecko | OK | 1670 ms |
| defillama_tvl | OK | 76 ms |
| defillama_dex | OK | 52 ms |
| defillama_fees | OK | 325 ms |
| defillama_stablecoins | OK | 75 ms |
| defillama_xstocks | FAILED | 159 ms |
| jito_kobe | OK | 111 ms |
| stakewiz | OK | 900 ms |
| github | OK | 617 ms |
| solana_com_news | FAILED | 59 ms |
| sentiment | OK | 2035 ms |
| solana_status_page | OK | 190 ms |
| solana_rpc_whales | OK | 867 ms |
| solana_rpc_programs | OK | 4084 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*