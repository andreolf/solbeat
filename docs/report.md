# Solbeat — State of the Solana Network

> Generated 2026-12-28T04:59:19Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1127 is 2% complete (~26h remaining), with the cluster processing ~1,920 TPS (1,920 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $326.5K of Real Economic Value over the last 24h ($227/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.22 (-1.1% / 24h). Decentralization: Nakamoto coefficient 18, 638 active validators, 0.1% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: all clear across every monitored metric.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 486,871,746 |
| Block height | 464,870,899 |
| Epoch | 1127 (1.79% complete, ~25.5h left) |
| TPS (10 min avg) | 1,920 |
| Non-vote TPS | 1,920 |
| Slot time (measured) | 216.1 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 173,719,993 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0015 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.22 (-1.1%/24h) |
| Market cap | $35.3B |
| **REV (24h)** | **$326.5K** (fees $256.6K + Jito tips $69.9K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.6B |
| DEX volume (24h) | $864.6M (-4.8%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,746,771 SOL |
| Inflation | 3.49% |

Top DEXs by 24h volume: PumpSwap ($196.4M), Orca DEX ($125.6M), Raydium AMM ($98.2M), pump.fun ($83.0M), BisonFi ($80.9M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 638 / 55 |
| Delinquent stake | 0.06% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.2% |
| Avg / median commission | 13.4% / 5.0% |
| Alpenglow BLS-key readiness | 676 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 17,230,478 | 4.13% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,299,722 | 3.91% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,346,919 | 2.72% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,451,857 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,886,366 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,169,867 | 2.2% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,970,865 | 2.15% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,156,652 | 1.96% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,950,995 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,606,114 | 1.58% | 5% |

## Signals (anomaly detection)

All clear — no anomalies across monitored metrics.

## Solana Pulse — sentiment (experimental)

**50/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 65.4 |
| fear greed | 13 |
| momentum | 49.9 |
| news | 82 |

Crypto Fear & Greed: 13 (Extreme Fear) · CoinGecko votes bullish: 65.38% · headline tone (48h): +4

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 797 |
| Raydium AMM v4 | 520 |
| Orca Whirlpool | 386 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 17 |
| Marinade | 1 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 68 |
| OKX (attributed) | 39,830 |
| Coinbase (hot) | 51,584 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 11784 ms |
| solana_rpc_validators | OK | 70 ms |
| coingecko | OK | 1701 ms |
| defillama_tvl | OK | 137 ms |
| defillama_dex | OK | 797 ms |
| defillama_fees | OK | 74 ms |
| defillama_stablecoins | OK | 54 ms |
| defillama_xstocks | FAILED | 27 ms |
| jito_kobe | OK | 136 ms |
| stakewiz | OK | 682 ms |
| github | OK | 586 ms |
| solana_com_news | FAILED | 62 ms |
| sentiment | OK | 2087 ms |
| solana_status_page | OK | 199 ms |
| solana_rpc_whales | OK | 742 ms |
| solana_rpc_programs | OK | 1350 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*