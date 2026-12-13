# Solbeat — State of the Solana Network

> Generated 2026-12-13T16:40:51Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1113 is 61% complete (~10h remaining), with the cluster processing ~1,857 TPS (1,857 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $331.5K of Real Economic Value over the last 24h ($230/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.26 (-1.1% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 481,078,337 |
| Block height | 459,085,429 |
| Epoch | 1113 (60.73% complete, ~10.1h left) |
| TPS (10 min avg) | 1,857 |
| Non-vote TPS | 1,857 |
| Slot time (measured) | 213.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 110,728,829 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0023 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.26 (-1.1%/24h) |
| Market cap | $34.0B |
| **REV (24h)** | **$331.5K** (fees $256.3K + Jito tips $75.2K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $684.1M (-38.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,326,896 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: PumpSwap ($109.9M), Raydium AMM ($91.2M), Orca DEX ($90.3M), pump.fun ($82.8M), BisonFi ($77.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 45 |
| Delinquent stake | 0.14% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.9% / 5% |
| Alpenglow BLS-key readiness | 670 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,370,083 | 3.95% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,344,582 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,392,762 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,265,394 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,970,399 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,975,460 | 2.16% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,932,297 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,971,463 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,641 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,768 | 1.56% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 1,857 vs 12h mean 1,268 (z=+2.5)

## Solana Pulse — sentiment (experimental)

**28/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| momentum | 28.0 |
## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 890 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 42 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,405 |
| Coinbase (hot) | 16,007 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10197 ms |
| solana_rpc_validators | OK | 328 ms |
| coingecko | OK | 1723 ms |
| defillama_tvl | OK | 1141 ms |
| defillama_dex | OK | 918 ms |
| defillama_fees | OK | 1509 ms |
| defillama_stablecoins | OK | 667 ms |
| defillama_xstocks | FAILED | 599 ms |
| jito_kobe | OK | 252 ms |
| stakewiz | OK | 1061 ms |
| github | OK | 725 ms |
| solana_com_news | FAILED | 81 ms |
| sentiment | FAILED | 2333 ms |
| solana_status_page | OK | 333 ms |
| solana_rpc_whales | OK | 1123 ms |
| solana_rpc_programs | OK | 1839 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*