# Solbeat — State of the Solana Network

> Generated 2026-12-11T01:28:41Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1111 is 15% complete (~22h remaining), with the cluster processing ~1,874 TPS (1,874 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $438.9K of Real Economic Value over the last 24h ($305/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.46 (-4.2% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,017,808 |
| Block height | 458,025,577 |
| Epoch | 1111 (15.23% complete, ~21.8h left) |
| TPS (10 min avg) | 1,874 |
| Non-vote TPS | 1,874 |
| Slot time (measured) | 214.7 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 174,426,708 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.46 (-4.2%/24h) |
| Market cap | $34.7B |
| **REV (24h)** | **$438.9K** (fees $353.5K + Jito tips $85.4K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $1.3B (27.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,180,883 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($194.7M), PumpSwap ($188.9M), Meteora DLMM ($154.7M), Raydium AMM ($152.4M), BisonFi ($135.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 42 |
| Delinquent stake | 0.02% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.4% / 5.0% |
| Alpenglow BLS-key readiness | 666 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,336,394 | 3.96% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,316,860 | 3.96% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,404,734 | 2.77% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,173,284 | 2.47% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,966,167 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,978,085 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,949,201 | 2.17% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,984,247 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,909,490 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,449,307 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.5 |
| fear greed | 5 |
| momentum | 52.1 |
| news | 58 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 76.47% · headline tone (48h): +1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 871 |
| Raydium AMM v4 | 403 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 69 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 53,106 |
| Coinbase (hot) | 52,477 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9205 ms |
| solana_rpc_validators | OK | 254 ms |
| coingecko | OK | 1716 ms |
| defillama_tvl | OK | 49 ms |
| defillama_dex | OK | 1107 ms |
| defillama_fees | OK | 1844 ms |
| defillama_stablecoins | OK | 798 ms |
| defillama_xstocks | FAILED | 758 ms |
| jito_kobe | OK | 104 ms |
| stakewiz | OK | 1057 ms |
| github | OK | 730 ms |
| solana_com_news | FAILED | 56 ms |
| sentiment | OK | 2276 ms |
| solana_status_page | OK | 311 ms |
| solana_rpc_whales | OK | 973 ms |
| solana_rpc_programs | OK | 1765 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*