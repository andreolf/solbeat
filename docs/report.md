# Solbeat — State of the Solana Network

> Generated 2026-12-08T18:33:14Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1109 is 1% complete (~25h remaining), with the cluster processing ~2,196 TPS (2,196 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $408.6K of Real Economic Value over the last 24h ($284/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.67 (+0.2% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 479,094,298 |
| Block height | 457,102,977 |
| Epoch | 1109 (1.46% complete, ~25.2h left) |
| TPS (10 min avg) | 2,196 |
| Non-vote TPS | 2,196 |
| Slot time (measured) | 213.3 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 167,996,826 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.0-rc.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.67 (+0.2%/24h) |
| Market cap | $36.0B |
| **REV (24h)** | **$408.6K** (fees $326.2K + Jito tips $82.3K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $1.4B (19.6%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 593,866,564 SOL |
| Inflation | 3.52% |

Top DEXs by 24h volume: Orca DEX ($185.5M), BisonFi ($165.2M), PumpSwap ($158.1M), Raydium AMM ($146.1M), Meteora DLMM ($143.8M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 39 |
| Delinquent stake | 0.08% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 13.4% / 5% |
| Alpenglow BLS-key readiness | 667 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,257,790 | 3.94% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 16,202,296 | 3.93% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,349,123 | 2.75% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,218,770 | 2.48% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 10,157,192 | 2.46% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,023,233 | 2.19% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,889,433 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 7,941,890 | 1.92% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 7,033,699 | 1.7% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,421,685 | 1.56% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Solana TVL contraction (z=-2.0 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.4 |
| fear greed | 7 |
| momentum | 32.7 |
| news | 66 |

Crypto Fear & Greed: 7 (Extreme Fear) · CoinGecko votes bullish: 68.42% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,274 |
| Raydium AMM v4 | 689 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 29 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 37,183 |
| Coinbase (hot) | 20,264 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.5.0-rc.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8654 ms |
| solana_rpc_validators | OK | 260 ms |
| coingecko | OK | 1756 ms |
| defillama_tvl | OK | 91 ms |
| defillama_dex | OK | 1158 ms |
| defillama_fees | OK | 5231 ms |
| defillama_stablecoins | OK | 188 ms |
| defillama_xstocks | FAILED | 782 ms |
| jito_kobe | OK | 177 ms |
| stakewiz | OK | 1357 ms |
| github | OK | 1103 ms |
| solana_com_news | FAILED | 118 ms |
| sentiment | OK | 2345 ms |
| solana_status_page | OK | 331 ms |
| solana_rpc_whales | OK | 953 ms |
| solana_rpc_programs | OK | 1605 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*