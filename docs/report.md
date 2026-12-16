# Solbeat — State of the Solana Network

> Generated 2026-12-16T20:51:52Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1116 is 54% complete (~12h remaining), with the cluster processing ~1,762 TPS (1,762 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $378.7K of Real Economic Value over the last 24h ($263/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $53.96 (-3.6% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,343,628 |
| Block height | 460,345,918 |
| Epoch | 1116 (53.62% complete, ~12.0h left) |
| TPS (10 min avg) | 1,762 |
| Non-vote TPS | 1,762 |
| Slot time (measured) | 216.0 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 189,546,760 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.0 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $53.96 (-3.6%/24h) |
| Market cap | $32.1B |
| **REV (24h)** | **$378.7K** (fees $296.7K + Jito tips $82.0K) |
| Chain TVL | $3.8B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $1.1B (10.0%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,596,266 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($165.0M), Raydium AMM ($156.7M), BisonFi ($118.3M), Meteora DLMM ($112.3M), PumpSwap ($88.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 45 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.9% / 5% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,501,859 | 3.97% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,384,367 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,056,443 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,352,948 | 2.49% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,978,660 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,145,846 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,903,590 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,059,707 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,920,373 | 1.66% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,953 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**40/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 79.1 |
| fear greed | 6 |
| momentum | 32.6 |
| news | 34 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 79.07% · headline tone (48h): -2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 32 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 28,981 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11112 ms |
| solana_rpc_validators | OK | 317 ms |
| coingecko | OK | 1758 ms |
| defillama_tvl | OK | 1189 ms |
| defillama_dex | OK | 907 ms |
| defillama_fees | OK | 1109 ms |
| defillama_stablecoins | OK | 796 ms |
| defillama_xstocks | FAILED | 604 ms |
| jito_kobe | OK | 1520 ms |
| stakewiz | OK | 1084 ms |
| github | OK | 860 ms |
| solana_com_news | FAILED | 119 ms |
| sentiment | OK | 2517 ms |
| solana_status_page | OK | 389 ms |
| solana_rpc_whales | OK | 1106 ms |
| solana_rpc_programs | OK | 3247 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*