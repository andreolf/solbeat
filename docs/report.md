# Solbeat — State of the Solana Network

> Generated 2026-12-16T02:43:53Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1115 is 84% complete (~4h remaining), with the cluster processing ~1,806 TPS (1,806 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $381.6K of Real Economic Value over the last 24h ($265/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.51 (+0.1% / 24h). Decentralization: Nakamoto coefficient 18, 633 active validators, 0.3% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,043,572 |
| Block height | 460,046,183 |
| Epoch | 1115 (84.16% complete, ~4.1h left) |
| TPS (10 min avg) | 1,806 |
| Non-vote TPS | 1,806 |
| Slot time (measured) | 217.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 165,309,712 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.51 (+0.1%/24h) |
| Market cap | $33.0B |
| **REV (24h)** | **$381.6K** (fees $296.7K + Jito tips $85.0K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $997.2M (3.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,541,270 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($170.5M), Raydium AMM ($145.5M), Meteora DLMM ($112.4M), BisonFi ($108.4M), PumpSwap ($88.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 633 / 49 |
| Delinquent stake | 0.26% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5% |
| Alpenglow BLS-key readiness | 672 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,495,182 | 3.98% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,378,457 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,161,811 | 2.69% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,337,340 | 2.49% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,973,181 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,154,687 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,879,307 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,071,577 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,919,730 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,454,112 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**39/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.9 |
| fear greed | 6 |
| momentum | 34.2 |
| news | 50 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 65.91% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 810 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 28 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 22,981 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9379 ms |
| solana_rpc_validators | OK | 101 ms |
| coingecko | OK | 1650 ms |
| defillama_tvl | OK | 73 ms |
| defillama_dex | OK | 762 ms |
| defillama_fees | OK | 317 ms |
| defillama_stablecoins | OK | 78 ms |
| defillama_xstocks | FAILED | 30 ms |
| jito_kobe | OK | 89 ms |
| stakewiz | OK | 990 ms |
| github | OK | 639 ms |
| solana_com_news | FAILED | 37 ms |
| sentiment | OK | 2098 ms |
| solana_status_page | OK | 210 ms |
| solana_rpc_whales | OK | 774 ms |
| solana_rpc_programs | OK | 1781 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*