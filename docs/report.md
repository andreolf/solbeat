# Solbeat — State of the Solana Network

> Generated 2026-12-30T12:14:32Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 14% complete (~22h remaining), with the cluster processing ~2,067 TPS (2,067 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $405.0K of Real Economic Value over the last 24h ($281/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.43 (+1.6% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,790,479 |
| Block height | 465,789,343 |
| Epoch | 1129 (14.46% complete, ~22.2h left) |
| TPS (10 min avg) | 2,067 |
| Non-vote TPS | 2,067 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 153,593,410 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0021 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.43 (+1.6%/24h) |
| Market cap | $36.1B |
| **REV (24h)** | **$405.0K** (fees $325.0K + Jito tips $80.0K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-5.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,855,794 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($148.1M), Raydium AMM ($136.0M), PumpSwap ($133.2M), BisonFi ($112.7M), Manifest Trade ($93.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 55 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.7% / 5.0% |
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

**45/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 63.0 |
| fear greed | 10 |
| momentum | 50.6 |
| news | 58 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 62.96% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 882 |
| Raydium AMM v4 | 405 |
| Orca Whirlpool | 882 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 405 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 24,484 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11058 ms |
| solana_rpc_validators | OK | 75 ms |
| coingecko | OK | 1626 ms |
| defillama_tvl | OK | 63 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | OK | 59 ms |
| defillama_stablecoins | OK | 72 ms |
| defillama_xstocks | FAILED | 23 ms |
| jito_kobe | OK | 135 ms |
| stakewiz | OK | 682 ms |
| github | OK | 591 ms |
| solana_com_news | FAILED | 58 ms |
| sentiment | OK | 2046 ms |
| solana_status_page | OK | 113 ms |
| solana_rpc_whales | OK | 814 ms |
| solana_rpc_programs | OK | 1379 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*