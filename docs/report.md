# Solbeat — State of the Solana Network

> Generated 2026-12-31T13:26:11Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1130 is 12% complete (~23h remaining), with the cluster processing ~1,902 TPS (1,902 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $435.1K of Real Economic Value over the last 24h ($302/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $62.24 (+3.4% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,209,783 |
| Block height | 466,208,411 |
| Epoch | 1130 (11.52% complete, ~22.9h left) |
| TPS (10 min avg) | 1,902 |
| Non-vote TPS | 1,902 |
| Slot time (measured) | 215.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 192,624,765 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $62.24 (+3.4%/24h) |
| Market cap | $37.2B |
| **REV (24h)** | **$435.1K** (fees $350.5K + Jito tips $84.6K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (9.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,906,473 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($184.9M), PumpSwap ($150.8M), Raydium AMM ($141.9M), BisonFi ($131.8M), pump.fun ($101.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,295,942 | 4.15% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,157,164 | 3.88% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,533,974 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,440,317 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,892,609 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,207,546 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,909,570 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,202,424 | 1.97% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,957,718 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,614,213 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 70.3 |
| fear greed | 19 |
| momentum | 53.9 |
| news | 74 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 70.27% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 538 |
| Raydium AMM v4 | 840 |
| Orca Whirlpool | 538 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 56 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 2,286 |
| Coinbase (hot) | 53,937 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11428 ms |
| solana_rpc_validators | OK | 396 ms |
| coingecko | OK | 1752 ms |
| defillama_tvl | OK | 852 ms |
| defillama_dex | OK | 144 ms |
| defillama_fees | OK | 1681 ms |
| defillama_stablecoins | OK | 321 ms |
| defillama_xstocks | FAILED | 640 ms |
| jito_kobe | OK | 176 ms |
| stakewiz | OK | 1154 ms |
| github | OK | 838 ms |
| solana_com_news | FAILED | 161 ms |
| sentiment | OK | 2374 ms |
| solana_status_page | OK | 300 ms |
| solana_rpc_whales | OK | 1194 ms |
| solana_rpc_programs | OK | 2197 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*