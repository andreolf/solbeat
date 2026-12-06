# Solbeat — State of the Solana Network

> Generated 2026-12-06T12:56:15Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1106 is 92% complete (~2h remaining), with the cluster processing ~1,621 TPS (1,621 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $569.5K of Real Economic Value over the last 24h ($395/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $61.56 (+13.7% / 24h). Decentralization: Nakamoto coefficient 18, 639 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 5 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 478,189,535 |
| Block height | 456,198,730 |
| Epoch | 1106 (92.02% complete, ~2.0h left) |
| TPS (10 min avg) | 1,621 |
| Non-vote TPS | 1,621 |
| Slot time (measured) | 214.0 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 114,420,559 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0030 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $61.56 (+13.7%/24h) |
| Market cap | $36.5B |
| **REV (24h)** | **$569.5K** (fees $346.8K + Jito tips $222.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.2B |
| DEX volume (24h) | $2.2B (-5.4%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,056,901 SOL |
| Inflation | 3.53% |

Top DEXs by 24h volume: Orca DEX ($348.3M), BisonFi ($327.6M), Meteora DLMM ($220.0M), Scorch ($185.7M), Raydium AMM ($167.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 639 / 35 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.8% |
| Avg / median commission | 13.4% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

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

- **[WARNING]** Solana TVL contraction (z=-2.2 vs its recent baseline)
- **[WARNING]** Stablecoin supply contraction (z=-2.6 vs its recent baseline)
- **[WARNING]** SOL moved +13.7% in 24h
- **[WARNING · market_move]** Market-wide move: SOL price anomaly accompanied by liquidity/volume shifts — an ecosystem-level repricing rather than an isolated metric.
- **[WARNING · liquidity_rotation]** Stablecoin supply and TVL moving together — capital rotating in or out of the chain.

## Solana Pulse — sentiment (experimental)

**33/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.1 |
| fear greed | 8 |
| momentum | 23.1 |
| news | 26 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 68.12% · headline tone (48h): -3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 854 |
| Raydium AMM v4 | 854 |
| Orca Whirlpool | 854 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 24 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 30,821 |
| Coinbase (hot) | 42,016 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10018 ms |
| solana_rpc_validators | OK | 343 ms |
| coingecko | OK | 1685 ms |
| defillama_tvl | OK | 108 ms |
| defillama_dex | OK | 598 ms |
| defillama_fees | OK | 2039 ms |
| defillama_stablecoins | OK | 819 ms |
| defillama_xstocks | FAILED | 41 ms |
| jito_kobe | OK | 363 ms |
| stakewiz | OK | 1329 ms |
| github | OK | 618 ms |
| solana_com_news | FAILED | 107 ms |
| sentiment | OK | 2237 ms |
| solana_status_page | OK | 323 ms |
| solana_rpc_whales | OK | 1192 ms |
| solana_rpc_programs | OK | 2005 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*