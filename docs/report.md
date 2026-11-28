# Solbeat — State of the Solana Network

> Generated 2026-11-28T14:43:51Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1099 is 52% complete (~12h remaining), with the cluster processing ~1,743 TPS (1,743 non-vote). Measured slot time is 212ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $397.3K of Real Economic Value over the last 24h ($276/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $70.65 (-1.1% / 24h). Decentralization: Nakamoto coefficient 18, 654 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 2 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 474,991,279 |
| Block height | 453,003,716 |
| Epoch | 1099 (51.68% complete, ~12.3h left) |
| TPS (10 min avg) | 1,743 |
| Non-vote TPS | 1,743 |
| Slot time (measured) | 212.5 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 97,361,819 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0032 |
| Node version | 4.4.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $70.65 (-1.1%/24h) |
| Market cap | $41.8B |
| **REV (24h)** | **$397.3K** (fees $309.6K + Jito tips $87.6K) |
| Chain TVL | $4.6B |
| Stablecoin supply | $13.3B |
| DEX volume (24h) | $1.0B (18.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 592,430,447 SOL |
| Inflation | 3.54% |

Top DEXs by 24h volume: Orca DEX ($168.6M), PumpSwap ($139.7M), BisonFi ($111.4M), Raydium AMM ($99.8M), pump.fun ($94.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 654 / 11 |
| Delinquent stake | 0.11% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 24.9% |
| Avg / median commission | 13.3% / 5.0% |
| Alpenglow BLS-key readiness | 669 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `he1iusunGwqrNtafDtLd…` | 16,820,639 | 3.97% | 0% |
| 2 | `CcaHc2L43ZWjwCHART3o…` | 15,937,964 | 3.76% | 7% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 12,430,259 | 2.93% | 0% |
| 4 | `8GbwASqdpw4dVcwbWUxb…` | 10,239,621 | 2.42% | 0% |
| 5 | `51JBzSTU5rAM8gLAVQKg…` | 9,920,125 | 2.34% | 10% |
| 6 | `CatzoSMUkTRidT5DwBxA…` | 9,625,966 | 2.27% | 5% |
| 7 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,299,548 | 2.2% | 7% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,045,358 | 1.9% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,973,110 | 1.65% | 0% |
| 10 | `CvSb7wdQAFpHuSpTYTJn…` | 6,346,579 | 1.5% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 1,743 vs 12h mean 1,114 (z=+2.2)
- **[WARNING]** Stablecoin supply contraction (z=-2.2 vs its recent baseline)

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 58.3 |
| fear greed | 10 |
| momentum | 60.0 |
| news | 90 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 58.33% · headline tone (48h): +5

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 701 |
| Raydium AMM v4 | 701 |
| Orca Whirlpool | 1,315 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 27 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,300,003 |
| Binance (cold) | 66 |
| OKX (attributed) | 59,503 |
| Coinbase (hot) | 84,608 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 212ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.4.2 · running 4.4.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10272 ms |
| solana_rpc_validators | OK | 492 ms |
| coingecko | OK | 1781 ms |
| defillama_tvl | OK | 128 ms |
| defillama_dex | OK | 993 ms |
| defillama_fees | OK | 1254 ms |
| defillama_stablecoins | OK | 841 ms |
| defillama_xstocks | FAILED | 688 ms |
| jito_kobe | OK | 266 ms |
| stakewiz | OK | 1296 ms |
| github | OK | 905 ms |
| solana_com_news | FAILED | 131 ms |
| sentiment | OK | 2374 ms |
| solana_status_page | OK | 492 ms |
| solana_rpc_whales | OK | 1322 ms |
| solana_rpc_programs | OK | 2182 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*