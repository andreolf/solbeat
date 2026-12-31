# Solbeat — State of the Solana Network

> Generated 2026-12-31T08:21:34Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 92% complete (~2h remaining), with the cluster processing ~2,204 TPS (2,204 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $430.7K of Real Economic Value over the last 24h ($299/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.72 (+0.8% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,125,226 |
| Block height | 466,123,888 |
| Epoch | 1129 (91.95% complete, ~2.1h left) |
| TPS (10 min avg) | 2,204 |
| Non-vote TPS | 2,204 |
| Slot time (measured) | 216.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 189,664,310 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.72 (+0.8%/24h) |
| Market cap | $36.2B |
| **REV (24h)** | **$430.7K** (fees $350.5K + Jito tips $80.2K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (3.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,851,596 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($185.6M), PumpSwap ($150.8M), Raydium AMM ($143.6M), BisonFi ($112.7M), Manifest Trade ($88.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.9% / 5% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,255,460 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,295,537 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,624,551 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,514,097 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,891,075 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,178,527 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,907,105 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,165,666 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,956,577 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,610,882 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**53/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 79.4 |
| fear greed | 19 |
| momentum | 48.2 |
| news | 66 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 79.41% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 800 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 152 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,287 |
| Coinbase (hot) | 21,162 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11503 ms |
| solana_rpc_validators | OK | 403 ms |
| coingecko | OK | 1765 ms |
| defillama_tvl | OK | 250 ms |
| defillama_dex | OK | 130 ms |
| defillama_fees | OK | 1614 ms |
| defillama_stablecoins | OK | 195 ms |
| defillama_xstocks | FAILED | 654 ms |
| jito_kobe | OK | 252 ms |
| stakewiz | OK | 1169 ms |
| github | OK | 649 ms |
| solana_com_news | FAILED | 136 ms |
| sentiment | OK | 2370 ms |
| solana_status_page | OK | 308 ms |
| solana_rpc_whales | OK | 1234 ms |
| solana_rpc_programs | OK | 2136 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*