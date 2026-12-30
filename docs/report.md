# Solbeat — State of the Solana Network

> Generated 2026-12-30T15:47:13Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1129 is 28% complete (~19h remaining), with the cluster processing ~3,663 TPS (3,663 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $403.6K of Real Economic Value over the last 24h ($280/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.78 (+0.7% / 24h). Decentralization: Nakamoto coefficient 18, 636 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 487,849,484 |
| Block height | 465,848,324 |
| Epoch | 1129 (28.12% complete, ~18.8h left) |
| TPS (10 min avg) | 3,663 |
| Non-vote TPS | 3,663 |
| Slot time (measured) | 217.6 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 208,928,485 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0016 |
| Node version | 4.5.2 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.78 (+0.7%/24h) |
| Market cap | $35.7B |
| **REV (24h)** | **$403.6K** (fees $325.0K + Jito tips $78.6K) |
| Chain TVL | $4.1B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.1B (-5.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,855,714 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: Orca DEX ($154.9M), PumpSwap ($133.2M), Raydium AMM ($130.3M), BisonFi ($112.7M), Manifest Trade ($93.7M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 636 / 57 |
| Delinquent stake | 0.12% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.3% |
| Avg / median commission | 13.8% / 5.0% |
| Alpenglow BLS-key readiness | 674 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,255,460 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,295,537 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,624,551 | 2.79% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,514,097 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,891,075 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,178,527 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,907,105 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,165,666 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,956,577 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,610,882 | 1.58% | 5% |

## Signals (anomaly detection)

- **[SERIOUS]** TPS spike: 3,663 vs 12h mean 2,352 (z=+3.4)

## Solana Pulse — sentiment (experimental)

**46/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 72.7 |
| fear greed | 10 |
| momentum | 49.9 |
| news | 42 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 72.73% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,454 |
| Raydium AMM v4 | 738 |
| Orca Whirlpool | 1,454 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 213 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 8,690,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 52,288 |
| Coinbase (hot) | 22,601 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.2 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10737 ms |
| solana_rpc_validators | OK | 70 ms |
| coingecko | OK | 1663 ms |
| defillama_tvl | OK | 132 ms |
| defillama_dex | OK | 38 ms |
| defillama_fees | OK | 686 ms |
| defillama_stablecoins | OK | 588 ms |
| defillama_xstocks | FAILED | 22 ms |
| jito_kobe | OK | 138 ms |
| stakewiz | OK | 688 ms |
| github | OK | 695 ms |
| solana_com_news | FAILED | 66 ms |
| sentiment | OK | 2166 ms |
| solana_status_page | OK | 114 ms |
| solana_rpc_whales | OK | 830 ms |
| solana_rpc_programs | OK | 1462 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*