# Solbeat — State of the Solana Network

> Generated 2026-12-15T01:18:25Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1114 is 87% complete (~4h remaining), with the cluster processing ~3,098 TPS (3,098 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $314.9K of Real Economic Value over the last 24h ($219/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.65 (-3.2% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,622,305 |
| Block height | 459,625,247 |
| Epoch | 1114 (86.64% complete, ~3.5h left) |
| TPS (10 min avg) | 3,098 |
| Non-vote TPS | 3,098 |
| Slot time (measured) | 216.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 205,949,275 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0012 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.65 (-3.2%/24h) |
| Market cap | $33.1B |
| **REV (24h)** | **$314.9K** (fees $248.3K + Jito tips $66.6K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $810.7M (22.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,387,034 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($175.3M), Raydium AMM ($121.8M), PumpSwap ($117.4M), BisonFi ($80.4M), pump.fun ($77.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 47 |
| Delinquent stake | 0.25% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5% |
| Alpenglow BLS-key readiness | 671 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,457,490 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,351,297 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,114,374 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,289,150 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,972,248 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,979,716 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,868,352 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,055,889 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,913,854 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,471,853 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.3 |
| fear greed | 5 |
| momentum | 50.0 |
| news | 50 |

Crypto Fear & Greed: 5 (Extreme Fear) · CoinGecko votes bullish: 73.33% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 996 |
| Raydium AMM v4 | 996 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 67 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 32,664 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8927 ms |
| solana_rpc_validators | OK | 78 ms |
| coingecko | OK | 1569 ms |
| defillama_tvl | OK | 85 ms |
| defillama_dex | OK | 786 ms |
| defillama_fees | OK | 1060 ms |
| defillama_stablecoins | OK | 483 ms |
| defillama_xstocks | FAILED | 28 ms |
| jito_kobe | OK | 275 ms |
| stakewiz | OK | 697 ms |
| github | OK | 607 ms |
| solana_com_news | FAILED | 48 ms |
| sentiment | OK | 2095 ms |
| solana_status_page | OK | 310 ms |
| solana_rpc_whales | OK | 768 ms |
| solana_rpc_programs | OK | 1813 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*