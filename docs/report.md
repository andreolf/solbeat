# Solbeat — State of the Solana Network

> Generated 2026-12-30T08:29:37Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 0% complete (~26h remaining), with the cluster processing ~1,716 TPS (1,716 non-vote). Measured slot time is 215ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $395.5K of Real Economic Value over the last 24h ($275/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $60.21 (+0.7% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,728,007 |
| Block height | 465,726,891 |
| Epoch | 1129 (0.0% complete, ~25.8h left) |
| TPS (10 min avg) | 1,716 |
| Non-vote TPS | 1,716 |
| Slot time (measured) | 214.9 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 190,991,580 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0017 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $60.21 (+0.7%/24h) |
| Market cap | $35.9B |
| **REV (24h)** | **$395.5K** (fees $325.0K + Jito tips $70.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-7.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,817,601 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($140.8M), Raydium AMM ($138.0M), PumpSwap ($133.2M), BisonFi ($106.7M), Manifest Trade ($93.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 56 |
| Delinquent stake | 0.12% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.9% / 5% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,253,641 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,293,484 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,622,887 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,512,750 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,889,910 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,177,434 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,905,932 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,164,666 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,955,719 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,610,173 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 59.3 |
| fear greed | 10 |
| momentum | 49.1 |
| news | 95 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 59.26% · headline tone (48h): +7

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,291 |
| Raydium AMM v4 | 474 |
| Orca Whirlpool | 694 |
| Pump.fun | 1,500 |
| Tensor | 2 |
| Magic Eden v2 | 164 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 27,828 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 215ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10585 ms |
| solana_rpc_validators | OK | 127 ms |
| coingecko | OK | 1687 ms |
| defillama_tvl | OK | 396 ms |
| defillama_dex | OK | 788 ms |
| defillama_fees | OK | 952 ms |
| defillama_stablecoins | OK | 98 ms |
| defillama_xstocks | FAILED | 153 ms |
| jito_kobe | OK | 244 ms |
| stakewiz | OK | 686 ms |
| github | OK | 642 ms |
| solana_com_news | FAILED | 45 ms |
| sentiment | OK | 2206 ms |
| solana_status_page | OK | 277 ms |
| solana_rpc_whales | OK | 811 ms |
| solana_rpc_programs | OK | 1596 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*