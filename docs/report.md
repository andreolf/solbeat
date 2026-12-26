# Solbeat — State of the Solana Network

> Generated 2026-12-26T00:45:21Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1125 is 0% complete (~26h remaining), with the cluster processing ~1,787 TPS (1,787 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $368.0K of Real Economic Value over the last 24h ($256/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.29 (+0.0% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,001,715 |
| Block height | 464,001,802 |
| Epoch | 1125 (0.4% complete, ~25.7h left) |
| TPS (10 min avg) | 1,787 |
| Non-vote TPS | 1,787 |
| Slot time (measured) | 215.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 151,487,875 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.29 (+0.0%/24h) |
| Market cap | $36.6B |
| **REV (24h)** | **$368.0K** (fees $294.3K + Jito tips $73.8K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.3B (-5.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,637,303 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: PumpSwap ($170.4M), Manifest Trade ($148.8M), Orca DEX ($141.5M), Raydium AMM ($133.1M), BisonFi ($127.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 54 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,201,335 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,294,941 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,146,122 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,434,028 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,883,305 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,060,603 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,942,295 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,147,841 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,949,443 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,595,915 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 75.0 |
| fear greed | 15 |
| momentum | 54.0 |
| news | 66 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 75.0% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 800 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 22 |
| Marinade | 26 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 54,302 |
| Coinbase (hot) | 37,348 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10837 ms |
| solana_rpc_validators | OK | 413 ms |
| coingecko | OK | 1759 ms |
| defillama_tvl | OK | 112 ms |
| defillama_dex | OK | 1175 ms |
| defillama_fees | OK | 12119 ms |
| defillama_stablecoins | OK | 157 ms |
| defillama_xstocks | FAILED | 7066 ms |
| jito_kobe | OK | 149 ms |
| stakewiz | OK | 1111 ms |
| github | OK | 816 ms |
| solana_com_news | FAILED | 174 ms |
| sentiment | OK | 2232 ms |
| solana_status_page | OK | 299 ms |
| solana_rpc_whales | OK | 1421 ms |
| solana_rpc_programs | OK | 2223 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*