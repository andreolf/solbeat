# Solbeat — State of the Solana Network

> Generated 2026-12-16T07:51:02Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1116 is 4% complete (~25h remaining), with the cluster processing ~1,735 TPS (1,735 non-vote). Measured slot time is 218ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $380.5K of Real Economic Value over the last 24h ($264/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.52 (+0.6% / 24h). Decentralization: Nakamoto coefficient 18, 635 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 482,128,513 |
| Block height | 460,131,036 |
| Epoch | 1116 (3.82% complete, ~25.1h left) |
| TPS (10 min avg) | 1,735 |
| Non-vote TPS | 1,735 |
| Slot time (measured) | 217.5 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 133,143,766 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0022 |
| Node version | 4.5.0 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.52 (+0.6%/24h) |
| Market cap | $33.1B |
| **REV (24h)** | **$380.5K** (fees $296.7K + Jito tips $83.8K) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $996.6M (3.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 595,596,582 SOL |
| Inflation | 3.51% |

Top DEXs by 24h volume: Orca DEX ($171.7M), Raydium AMM ($135.0M), Meteora DLMM ($112.4M), BisonFi ($108.4M), PumpSwap ($88.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 635 / 47 |
| Delinquent stake | 0.07% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.6% / 5% |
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

**39/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.1 |
| fear greed | 6 |
| momentum | 34.7 |
| news | 42 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 68.09% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 945 |
| Raydium AMM v4 | 418 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 20 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 39,403 |
| Coinbase (hot) | 25,613 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 218ms.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release None · running 4.5.0 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10465 ms |
| solana_rpc_validators | OK | 270 ms |
| coingecko | OK | 1787 ms |
| defillama_tvl | OK | 48 ms |
| defillama_dex | OK | 1190 ms |
| defillama_fees | OK | 818 ms |
| defillama_stablecoins | OK | 881 ms |
| defillama_xstocks | FAILED | 206 ms |
| jito_kobe | OK | 89 ms |
| stakewiz | OK | 930 ms |
| github | FAILED | 6154 ms |
| solana_com_news | FAILED | 60 ms |
| sentiment | OK | 2293 ms |
| solana_status_page | OK | 227 ms |
| solana_rpc_whales | OK | 1025 ms |
| solana_rpc_programs | OK | 1795 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*