# Solbeat — State of the Solana Network

> Generated 2026-12-22T18:57:14Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 1% complete (~26h remaining), with the cluster processing ~2,011 TPS (2,011 non-vote). Measured slot time is 217ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $377.9K of Real Economic Value over the last 24h ($262/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.23 (-0.1% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.5% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,707,460 |
| Block height | 462,708,782 |
| Epoch | 1122 (0.8% complete, ~25.9h left) |
| TPS (10 min avg) | 2,011 |
| Non-vote TPS | 2,011 |
| Slot time (measured) | 217.4 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 188,030,102 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.23 (-0.1%/24h) |
| Market cap | $34.1B |
| **REV (24h)** | **$377.9K** (fees $297.6K + Jito tips $80.3K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $956.1M (11.1%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,023,143 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Raydium AMM ($142.5M), Orca DEX ($137.4M), PumpSwap ($109.6M), BisonFi ($102.2M), Deriverse ($100.3M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 50 |
| Delinquent stake | 0.49% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.4% / 5.0% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,724,183 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,297,727 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,071,957 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,439,983 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,876,489 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,642 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,918,133 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,112,296 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,942,384 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,544,999 | 1.57% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**52/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 69.6 |
| fear greed | 12 |
| momentum | 60.8 |
| news | 66 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 69.57% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 770 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 65 |
| Marinade | 10 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,796 |
| Coinbase (hot) | 23,811 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 217ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10478 ms |
| solana_rpc_validators | OK | 305 ms |
| coingecko | OK | 1737 ms |
| defillama_tvl | OK | 66 ms |
| defillama_dex | OK | 1088 ms |
| defillama_fees | OK | 101 ms |
| defillama_stablecoins | OK | 999 ms |
| defillama_xstocks | FAILED | 32 ms |
| jito_kobe | OK | 219 ms |
| stakewiz | OK | 1365 ms |
| github | OK | 1065 ms |
| solana_com_news | FAILED | 60 ms |
| sentiment | OK | 2332 ms |
| solana_status_page | OK | 707 ms |
| solana_rpc_whales | OK | 1088 ms |
| solana_rpc_programs | OK | 1972 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*