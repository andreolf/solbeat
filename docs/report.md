# Solbeat — State of the Solana Network

> Generated 2026-11-29T11:39:09Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1100 is 33% complete (~17h remaining), with the cluster processing ~1,211 TPS (1,211 non-vote). Measured slot time is 213ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $369.1K of Real Economic Value over the last 24h ($256/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $70.13 (-1.0% / 24h). Decentralization: Nakamoto coefficient 18, 652 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 475,344,355 |
| Block height | 453,356,682 |
| Epoch | 1100 (33.42% complete, ~17.1h left) |
| TPS (10 min avg) | 1,211 |
| Non-vote TPS | 1,211 |
| Slot time (measured) | 213.4 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 98,708,151 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0030 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $70.13 (-1.0%/24h) |
| Market cap | $41.5B |
| **REV (24h)** | **$369.1K** (fees $291.3K + Jito tips $77.7K) |
| Chain TVL | $4.5B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $914.7M (-11.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,485,521 SOL |
| Inflation | 3.54% |

Top DEXs by 24h volume: PumpSwap ($192.1M), BisonFi ($111.4M), Orca DEX ($103.0M), pump.fun ($85.5M), Raydium AMM ($79.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 652 / 18 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.0% / 5.0% |
| Alpenglow BLS-key readiness | 665 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,823,496 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,950,856 | 3.76% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 12,438,404 | 2.93% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,241,092 | 2.41% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,932,550 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,634,649 | 2.27% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,309,263 | 2.19% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,050,098 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,973,945 | 1.64% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,347,251 | 1.5% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Stablecoin supply contraction (z=-2.4 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**42/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| momentum | 42.2 |
## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 349 |
| Orca Whirlpool | 1,155 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 24 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,502 |
| Coinbase (hot) | 49,648 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 213ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 8861 ms |
| solana_rpc_validators | OK | 259 ms |
| coingecko | OK | 1688 ms |
| defillama_tvl | OK | 44 ms |
| defillama_dex | OK | 1196 ms |
| defillama_fees | OK | 2034 ms |
| defillama_stablecoins | OK | 806 ms |
| defillama_xstocks | FAILED | 231 ms |
| jito_kobe | OK | 125 ms |
| stakewiz | OK | 1058 ms |
| github | FAILED | 6142 ms |
| solana_com_news | FAILED | 66 ms |
| sentiment | FAILED | 9055 ms |
| solana_status_page | OK | 154 ms |
| solana_rpc_whales | OK | 1034 ms |
| solana_rpc_programs | OK | 1786 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*