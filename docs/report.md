# Solbeat — State of the Solana Network

> Generated 2026-12-28T00:41:20Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1126 is 85% complete (~4h remaining), with the cluster processing ~2,034 TPS (2,034 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. SOL trades at $59.66 (-0.5% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,800,209 |
| Block height | 464,799,406 |
| Epoch | 1126 (85.23% complete, ~3.8h left) |
| TPS (10 min avg) | 2,034 |
| Non-vote TPS | 2,034 |
| Slot time (measured) | 215.9 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 168,614,672 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0000 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.66 (-0.5%/24h) |
| Market cap | $35.6B |
| **REV (24h)** | **n/a** (fees n/a + Jito tips n/a) |
| Chain TVL | n/a |
| Stablecoin supply | $12.7B |
| DEX volume (24h) | $860.1M (-5.3%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,691,473 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($196.4M), Orca DEX ($100.5M), Raydium AMM ($96.4M), pump.fun ($83.0M), BisonFi ($80.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 53 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.6% / 5.0% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,221,211 | 4.14% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,295,510 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,154,319 | 2.68% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,445,423 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,884,768 | 2.38% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,065,285 | 2.18% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,966,481 | 2.16% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,154,256 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,403 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,600,848 | 1.59% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**51/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 73.3 |
| fear greed | 13 |
| momentum | 50.2 |
| news | 74 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 73.33% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 508 |
| Orca Whirlpool | 767 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 14 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 39,830 |
| Coinbase (hot) | 54,168 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11626 ms |
| solana_rpc_validators | OK | 99 ms |
| coingecko | OK | 1628 ms |
| defillama_tvl | FAILED | 66103 ms |
| defillama_dex | OK | 37 ms |
| defillama_fees | FAILED | 66097 ms |
| defillama_stablecoins | OK | 153 ms |
| defillama_xstocks | FAILED | 66097 ms |
| jito_kobe | OK | 159 ms |
| stakewiz | OK | 693 ms |
| github | FAILED | 6044 ms |
| solana_com_news | FAILED | 38 ms |
| sentiment | OK | 2155 ms |
| solana_status_page | OK | 164 ms |
| solana_rpc_whales | OK | 784 ms |
| solana_rpc_programs | OK | 1330 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*