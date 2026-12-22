# Solbeat — State of the Solana Network

> Generated 2026-12-22T00:31:20Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1121 is 30% complete (~18h remaining), with the cluster processing ~2,119 TPS (2,119 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. SOL trades at $58.11 (-1.9% / 24h). Decentralization: Nakamoto coefficient 18, 640 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 484,401,171 |
| Block height | 462,402,571 |
| Epoch | 1121 (29.9% complete, ~18.2h left) |
| TPS (10 min avg) | 2,119 |
| Non-vote TPS | 2,119 |
| Slot time (measured) | 216.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 193,596,113 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0000 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.11 (-1.9%/24h) |
| Market cap | $34.6B |
| **REV (24h)** | **n/a** (fees n/a + Jito tips n/a) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | n/a (None%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,968,135 SOL |
| Inflation | 3.5% |

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 640 / 48 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.7% / 5.0% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,705,804 | 4.04% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,659 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,068,164 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,432,151 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,988,496 | 2.41% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,239,145 | 2.23% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,400 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,104,879 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,939,401 | 1.68% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,563,335 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.8 |
| fear greed | 12 |
| momentum | 56.8 |
| news | 50 |

Crypto Fear & Greed: 12 (Extreme Fear) · CoinGecko votes bullish: 68.75% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,027 |
| Raydium AMM v4 | 433 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 34 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,573 |
| Coinbase (hot) | 28,926 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10254 ms |
| solana_rpc_validators | OK | 188 ms |
| coingecko | OK | 1684 ms |
| defillama_tvl | OK | 37 ms |
| defillama_dex | FAILED | 66070 ms |
| defillama_fees | FAILED | 66128 ms |
| defillama_stablecoins | OK | 117 ms |
| defillama_xstocks | FAILED | 66096 ms |
| jito_kobe | OK | 126 ms |
| stakewiz | OK | 1079 ms |
| github | OK | 788 ms |
| solana_com_news | FAILED | 26 ms |
| sentiment | OK | 2304 ms |
| solana_status_page | OK | 356 ms |
| solana_rpc_whales | OK | 908 ms |
| solana_rpc_programs | OK | 1648 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*