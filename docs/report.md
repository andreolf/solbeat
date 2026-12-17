# Solbeat — State of the Solana Network

> Generated 2026-12-17T03:24:02Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1116 is 79% complete (~5h remaining), with the cluster processing ~1,408 TPS (1,408 non-vote). Measured slot time is 214ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $381.4K of Real Economic Value over the last 24h ($265/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.17 (-1.0% / 24h). Decentralization: Nakamoto coefficient 18, 637 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,453,188 |
| Block height | 460,455,288 |
| Epoch | 1116 (78.98% complete, ~5.4h left) |
| TPS (10 min avg) | 1,408 |
| Non-vote TPS | 1,408 |
| Slot time (measured) | 213.7 ms |
| Confirmation time (measured) | 0.21 s |
| Finality time (measured) | 0.21 s — **Alpenglow active** |
| Est. daily transactions | 162,699,472 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0018 |
| Node version | 4.5.0 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.17 (-1.0%/24h) |
| Market cap | $32.9B |
| **REV (24h)** | **$381.4K** (fees $296.7K + Jito tips $84.8K) |
| Chain TVL | $3.8B |
| Stablecoin supply | $13.0B |
| DEX volume (24h) | $1.1B (1.0%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,597,491 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($167.1M), Raydium AMM ($160.2M), BisonFi ($118.3M), Meteora DLMM ($112.3M), PumpSwap ($88.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 637 / 45 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.8% / 5% |
| Alpenglow BLS-key readiness | 673 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,501,859 | 3.97% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,384,367 | 3.94% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,056,443 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,352,948 | 2.49% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,978,660 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,145,846 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,903,590 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,059,707 | 1.94% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,920,373 | 1.66% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,470,953 | 1.56% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**48/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 76.0 |
| fear greed | 8 |
| momentum | 35.3 |
| news | 82 |

Crypto Fear & Greed: 8 (Extreme Fear) · CoinGecko votes bullish: 76.0% · headline tone (48h): +4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,075 |
| Raydium AMM v4 | 442 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 21 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 31,032 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 214ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running 4.5.0 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 9701 ms |
| solana_rpc_validators | OK | 185 ms |
| coingecko | OK | 1722 ms |
| defillama_tvl | OK | 197 ms |
| defillama_dex | OK | 1102 ms |
| defillama_fees | OK | 2105 ms |
| defillama_stablecoins | OK | 898 ms |
| defillama_xstocks | FAILED | 1183 ms |
| jito_kobe | OK | 343 ms |
| stakewiz | OK | 1372 ms |
| github | OK | 731 ms |
| solana_com_news | FAILED | 97 ms |
| sentiment | OK | 2317 ms |
| solana_status_page | OK | 201 ms |
| solana_rpc_whales | OK | 913 ms |
| solana_rpc_programs | OK | 6767 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*