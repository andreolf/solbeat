# Solbeat — State of the Solana Network

> Generated 2026-12-05T17:31:45Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1106 is 16% complete (~21h remaining), with the cluster processing ~3,521 TPS (3,521 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $594.5K of Real Economic Value over the last 24h ($413/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $56.88 (-11.7% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 2.8% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 7 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 477,862,232 |
| Block height | 455,872,282 |
| Epoch | 1106 (16.26% complete, ~21.3h left) |
| TPS (10 min avg) | 3,521 |
| Non-vote TPS | 3,521 |
| Slot time (measured) | 212.4 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 202,978,327 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $56.88 (-11.7%/24h) |
| Market cap | $33.8B |
| **REV (24h)** | **$594.5K** (fees $387.2K + Jito tips $207.3K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $12.3B |
| DEX volume (24h) | $2.4B (-6.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,057,208 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($612.8M), BisonFi ($289.2M), Meteora DLMM ($258.1M), Raydium AMM ($236.0M), Scorch ($204.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 37 |
| Delinquent stake | 2.78% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.2% / 5% |
| Alpenglow BLS-key readiness | 668 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,348,281 | 3.93% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,113,945 | 3.87% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,313,499 | 2.72% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,150,719 | 2.44% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 10,001,630 | 2.4% | 10% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,016,646 | 2.17% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,863,798 | 2.13% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,924,552 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,929,095 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,367,830 | 1.53% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 3,521 vs 12h mean 2,308 (z=+2.8)
- **[WARNING]** SOL price contraction (z=-2.0 vs its recent baseline)
- **[WARNING]** Solana TVL contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved -11.7% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**17/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| momentum | 16.8 |
## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,206 |
| Raydium AMM v4 | 1,206 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 50 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 32,279 |
| Coinbase (hot) | 31,192 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10263 ms |
| solana_rpc_validators | OK | 80 ms |
| coingecko | OK | 1649 ms |
| defillama_tvl | OK | 72 ms |
| defillama_dex | OK | 408 ms |
| defillama_fees | OK | 60 ms |
| defillama_stablecoins | OK | 95 ms |
| defillama_xstocks | FAILED | 146 ms |
| jito_kobe | OK | 170 ms |
| stakewiz | OK | 687 ms |
| github | OK | 598 ms |
| solana_com_news | FAILED | 36 ms |
| sentiment | FAILED | 1977 ms |
| solana_status_page | OK | 167 ms |
| solana_rpc_whales | OK | 815 ms |
| solana_rpc_programs | OK | 1364 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*