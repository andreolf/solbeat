# Solbeat — State of the Solana Network

> Generated 2026-12-26T16:43:26Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1125 is 62% complete (~10h remaining), with the cluster processing ~2,365 TPS (2,365 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $293.6K of Real Economic Value over the last 24h ($204/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.06 (-1.4% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,267,881 |
| Block height | 464,267,740 |
| Epoch | 1125 (62.01% complete, ~9.9h left) |
| TPS (10 min avg) | 2,365 |
| Non-vote TPS | 2,365 |
| Slot time (measured) | 216.4 ms |
| Confirmation time (measured) | 0.43 s |
| Finality time (measured) | 0.43 s — **Alpenglow active** |
| Est. daily transactions | 144,778,958 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.06 (-1.4%/24h) |
| Market cap | $35.8B |
| **REV (24h)** | **$293.6K** (fees $238.3K + Jito tips $55.2K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $1.2B (-12.0%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,636,942 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: PumpSwap ($229.5M), Orca DEX ($122.8M), BisonFi ($107.9M), Raydium AMM ($98.5M), Manifest Trade ($76.4M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 54 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,201,335 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,294,941 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,146,122 | 2.67% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,434,028 | 2.5% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,883,305 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,060,603 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,942,295 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,147,841 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,949,443 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,595,915 | 1.58% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 2,365 vs 12h mean 1,652 (z=+2.2)

## Solana Pulse — sentiment (experimental)

**44/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.0 |
| fear greed | 15 |
| momentum | 44.6 |
| news | 50 |

Crypto Fear & Greed: 15 (Extreme Fear) · CoinGecko votes bullish: 65.0% · headline tone (48h): +0

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 776 |
| Raydium AMM v4 | 1,500 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 16 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,463 |
| Coinbase (hot) | 30,512 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11304 ms |
| solana_rpc_validators | OK | 77 ms |
| coingecko | OK | 1655 ms |
| defillama_tvl | OK | 60 ms |
| defillama_dex | OK | 413 ms |
| defillama_fees | OK | 670 ms |
| defillama_stablecoins | OK | 149 ms |
| defillama_xstocks | FAILED | 508 ms |
| jito_kobe | OK | 248 ms |
| stakewiz | OK | 676 ms |
| github | OK | 663 ms |
| solana_com_news | FAILED | 32 ms |
| sentiment | OK | 2070 ms |
| solana_status_page | OK | 274 ms |
| solana_rpc_whales | OK | 839 ms |
| solana_rpc_programs | OK | 1560 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*