# Solbeat — State of the Solana Network

> Generated 2026-12-17T19:39:25Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1117 is 42% complete (~15h remaining), with the cluster processing ~2,204 TPS (2,204 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $381.0K of Real Economic Value over the last 24h ($265/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.71 (+7.7% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,725,954 |
| Block height | 460,727,787 |
| Epoch | 1117 (42.12% complete, ~15.0h left) |
| TPS (10 min avg) | 2,204 |
| Non-vote TPS | 2,204 |
| Slot time (measured) | 215.8 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 223,726,456 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0013 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.71 (+7.7%/24h) |
| Market cap | $34.4B |
| **REV (24h)** | **$381.0K** (fees $301.3K + Jito tips $79.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (6.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,652,406 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($166.2M), Raydium AMM ($139.1M), BisonFi ($130.0M), PumpSwap ($127.5M), Meteora DLMM ($110.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 44 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.5% / 5% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,516,919 | 4.0% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,375,158 | 3.96% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,059,286 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,366,289 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,980,527 | 2.42% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,151,826 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,907,483 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,073,209 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,932,691 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,498,498 | 1.57% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**47/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| momentum | 46.8 |
## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,284 |
| Raydium AMM v4 | 1,284 |
| Orca Whirlpool | 1,284 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,402 |
| Coinbase (hot) | 28,135 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9303 ms |
| solana_rpc_validators | OK | 59 ms |
| coingecko | OK | 1632 ms |
| defillama_tvl | OK | 32 ms |
| defillama_dex | OK | 43 ms |
| defillama_fees | OK | 69 ms |
| defillama_stablecoins | OK | 45 ms |
| defillama_xstocks | FAILED | 144 ms |
| jito_kobe | OK | 179 ms |
| stakewiz | OK | 679 ms |
| github | OK | 648 ms |
| solana_com_news | FAILED | 31 ms |
| sentiment | FAILED | 7702 ms |
| solana_status_page | OK | 1043 ms |
| solana_rpc_whales | OK | 715 ms |
| solana_rpc_programs | OK | 6256 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*