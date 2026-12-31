# Solbeat — State of the Solana Network

> Generated 2026-12-31T07:35:18Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 89% complete (~3h remaining), with the cluster processing ~2,203 TPS (2,203 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $431.4K of Real Economic Value over the last 24h ($300/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.12 (+2.1% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 488,112,372 |
| Block height | 466,111,038 |
| Epoch | 1129 (88.97% complete, ~2.9h left) |
| TPS (10 min avg) | 2,203 |
| Non-vote TPS | 2,203 |
| Slot time (measured) | 216.3 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 197,111,520 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.12 (+2.1%/24h) |
| Market cap | $36.5B |
| **REV (24h)** | **$431.4K** (fees $350.5K + Jito tips $80.8K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (3.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,851,612 SOL |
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

**54/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 83.9 |
| fear greed | 19 |
| momentum | 48.8 |
| news | 66 |

Crypto Fear & Greed: 19 (Extreme Fear) · CoinGecko votes bullish: 83.87% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 825 |
| Raydium AMM v4 | 393 |
| Orca Whirlpool | 825 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 258 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,287 |
| Coinbase (hot) | 21,344 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10253 ms |
| solana_rpc_validators | OK | 314 ms |
| coingecko | OK | 1646 ms |
| defillama_tvl | OK | 185 ms |
| defillama_dex | OK | 493 ms |
| defillama_fees | OK | 982 ms |
| defillama_stablecoins | OK | 212 ms |
| defillama_xstocks | FAILED | 178 ms |
| jito_kobe | OK | 297 ms |
| stakewiz | OK | 1114 ms |
| github | FAILED | 6232 ms |
| solana_com_news | FAILED | 132 ms |
| sentiment | OK | 2220 ms |
| solana_status_page | OK | 210 ms |
| solana_rpc_whales | OK | 1115 ms |
| solana_rpc_programs | OK | 1941 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*