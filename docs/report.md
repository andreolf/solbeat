# Solbeat — State of the Solana Network

> Generated 2026-12-29T04:29:51Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1127 is 92% complete (~2h remaining), with the cluster processing ~2,102 TPS (2,102 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $361.1K of Real Economic Value over the last 24h ($251/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.14 (+1.9% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,262,794 |
| Block height | 465,261,859 |
| Epoch | 1127 (92.31% complete, ~2.0h left) |
| TPS (10 min avg) | 2,102 |
| Non-vote TPS | 2,102 |
| Slot time (measured) | 215.8 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 175,533,488 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.14 (+1.9%/24h) |
| Market cap | $35.9B |
| **REV (24h)** | **$361.1K** (fees $292.8K + Jito tips $68.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.1B (34.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,746,175 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($175.6M), Raydium AMM ($144.1M), Orca DEX ($130.2M), Deriverse ($116.0M), Manifest Trade ($90.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 54 |
| Delinquent stake | 0.01% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,230,478 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,299,722 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,346,919 | 2.72% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,451,857 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,886,366 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,169,867 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,970,865 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,156,652 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,995 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,606,114 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**54/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 78.3 |
| fear greed | 12 |
| momentum | 67.3 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 78.26% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,102 |
| Raydium AMM v4 | 635 |
| Orca Whirlpool | 1,102 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 20 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 70,457 |
| Coinbase (hot) | 42,494 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10238 ms |
| solana_rpc_validators | OK | 297 ms |
| coingecko | OK | 5332 ms |
| defillama_tvl | OK | 914 ms |
| defillama_dex | OK | 922 ms |
| defillama_fees | OK | 1564 ms |
| defillama_stablecoins | OK | 1056 ms |
| defillama_xstocks | FAILED | 635 ms |
| jito_kobe | OK | 297 ms |
| stakewiz | OK | 1138 ms |
| github | OK | 826 ms |
| solana_com_news | FAILED | 111 ms |
| sentiment | OK | 2261 ms |
| solana_status_page | OK | 297 ms |
| solana_rpc_whales | OK | 1152 ms |
| solana_rpc_programs | OK | 1891 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*