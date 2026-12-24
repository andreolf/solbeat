# Solbeat — State of the Solana Network

> Generated 2026-12-24T03:14:02Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1123 is 25% complete (~19h remaining), with the cluster processing ~1,483 TPS (1,483 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $402.5K of Real Economic Value over the last 24h ($280/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $58.96 (+0.3% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,244,426 |
| Block height | 463,245,643 |
| Epoch | 1123 (25.1% complete, ~19.4h left) |
| TPS (10 min avg) | 1,483 |
| Non-vote TPS | 1,483 |
| Slot time (measured) | 215.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 158,448,713 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0020 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $58.96 (+0.3%/24h) |
| Market cap | $35.2B |
| **REV (24h)** | **$402.5K** (fees $310.7K + Jito tips $91.9K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $1.3B (-8.2%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,527,675 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($168.0M), BisonFi ($143.1M), Deriverse ($136.2M), Raydium AMM ($135.4M), Meteora DLMM ($109.1M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.04% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.1% |
| Avg / median commission | 14.3% / 5% |
| Alpenglow BLS-key readiness | 679 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,735,594 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,308,047 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,091,278 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,473,619 | 2.52% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,878,026 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,039 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,923,483 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,127,460 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,412 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,576,669 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**49/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 64.5 |
| fear greed | 13 |
| momentum | 55.6 |
| news | 66 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 64.52% · headline tone (48h): +2

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,171 |
| Raydium AMM v4 | 1,171 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 50 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,795 |
| Coinbase (hot) | 27,395 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10821 ms |
| solana_rpc_validators | OK | 365 ms |
| coingecko | OK | 1749 ms |
| defillama_tvl | OK | 241 ms |
| defillama_dex | OK | 927 ms |
| defillama_fees | OK | 1577 ms |
| defillama_stablecoins | OK | 699 ms |
| defillama_xstocks | FAILED | 54 ms |
| jito_kobe | OK | 157 ms |
| stakewiz | OK | 849 ms |
| github | OK | 823 ms |
| solana_com_news | FAILED | 129 ms |
| sentiment | OK | 2180 ms |
| solana_status_page | OK | 315 ms |
| solana_rpc_whales | OK | 1308 ms |
| solana_rpc_programs | OK | 2177 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*