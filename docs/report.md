# Solbeat — State of the Solana Network

> Generated 2026-12-12T01:00:39Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1112 is 7% complete (~24h remaining), with the cluster processing ~1,592 TPS (1,592 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $422.2K of Real Economic Value over the last 24h ($293/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $57.47 (-1.9% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.2% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 480,412,623 |
| Block height | 458,420,062 |
| Epoch | 1112 (6.63% complete, ~23.9h left) |
| TPS (10 min avg) | 1,592 |
| Non-vote TPS | 1,592 |
| Slot time (measured) | 213.4 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 184,562,267 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $57.47 (-1.9%/24h) |
| Market cap | $34.1B |
| **REV (24h)** | **$422.2K** (fees $311.6K + Jito tips $110.6K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $1.1B (-3.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 594,235,886 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($169.1M), Raydium AMM ($144.9M), Meteora DLMM ($135.7M), PumpSwap ($125.2M), BisonFi ($117.0M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 45 |
| Delinquent stake | 0.2% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,346,658 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,329,427 | 3.94% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,401,710 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,238,975 | 2.47% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,968,109 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 8,988,782 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,928,114 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,985,455 | 1.93% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,910,242 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,461,344 | 1.56% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**40/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 70.7 |
| fear greed | 7 |
| momentum | 38.2 |
| news | 34 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 70.73% · headline tone (48h): -2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,054 |
| Raydium AMM v4 | 438 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 61 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 39,406 |
| Coinbase (hot) | 15,757 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8475 ms |
| solana_rpc_validators | OK | 200 ms |
| coingecko | OK | 1813 ms |
| defillama_tvl | OK | 99 ms |
| defillama_dex | OK | 1147 ms |
| defillama_fees | OK | 1042 ms |
| defillama_stablecoins | OK | 121 ms |
| defillama_xstocks | FAILED | 52 ms |
| jito_kobe | OK | 150 ms |
| stakewiz | OK | 1386 ms |
| github | OK | 966 ms |
| solana_com_news | FAILED | 95 ms |
| sentiment | OK | 2526 ms |
| solana_status_page | OK | 367 ms |
| solana_rpc_whales | OK | 1019 ms |
| solana_rpc_programs | OK | 1684 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*