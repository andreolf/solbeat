# Solbeat — State of the Solana Network

> Generated 2026-12-30T16:47:59Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 32% complete (~18h remaining), with the cluster processing ~3,291 TPS (3,291 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $403.6K of Real Economic Value over the last 24h ($280/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.48 (-0.3% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,866,274 |
| Block height | 465,865,105 |
| Epoch | 1129 (32.01% complete, ~17.6h left) |
| TPS (10 min avg) | 3,291 |
| Non-vote TPS | 3,291 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 238,491,327 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0014 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.48 (-0.3%/24h) |
| Market cap | $35.5B |
| **REV (24h)** | **$403.6K** (fees $325.0K + Jito tips $78.7K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-5.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,855,685 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($154.9M), PumpSwap ($133.2M), Raydium AMM ($124.5M), BisonFi ($112.7M), Manifest Trade ($90.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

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

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.9 |
| fear greed | 10 |
| momentum | 49.3 |
| news | 58 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 73.91% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 810 |
| Raydium AMM v4 | 810 |
| Orca Whirlpool | 810 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 191 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 21,050 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11081 ms |
| solana_rpc_validators | OK | 117 ms |
| coingecko | OK | 1658 ms |
| defillama_tvl | OK | 138 ms |
| defillama_dex | OK | 40 ms |
| defillama_fees | OK | 672 ms |
| defillama_stablecoins | OK | 259 ms |
| defillama_xstocks | FAILED | 31 ms |
| jito_kobe | OK | 141 ms |
| stakewiz | OK | 693 ms |
| github | OK | 596 ms |
| solana_com_news | FAILED | 36 ms |
| sentiment | OK | 2066 ms |
| solana_status_page | OK | 92 ms |
| solana_rpc_whales | OK | 795 ms |
| solana_rpc_programs | OK | 1565 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*