# Solbeat — State of the Solana Network

> Generated 2026-12-16T06:49:04Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

The network earned $296.7K of Real Economic Value over the last 24h ($206/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $55.27 (+0.8% / 24h). Decentralization: Nakamoto coefficient 18, 633 active validators, 0.3% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | n/a |
| Slot | 0 |
| Block height | 0 |
| Epoch | None (None% complete, ~?h left) |
| TPS (10 min avg) | 0 |
| Non-vote TPS | 0 |
| Slot time (measured) | None ms |
| Est. daily transactions | 0 |
| Median priority fee | None µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0000 |
| Node version | None |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $55.27 (+0.8%/24h) |
| Market cap | $32.9B |
| **REV (24h)** | **$296.7K** (fees $296.7K + Jito tips n/a) |
| Chain TVL | $3.9B |
| Stablecoin supply | $13.1B |
| DEX volume (24h) | $996.6M (3.7%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 0 SOL |
| Inflation | None% |

Top DEXs by 24h volume: Orca DEX ($171.7M), Raydium AMM ($131.8M), Meteora DLMM ($112.4M), BisonFi ($108.4M), PumpSwap ($88.5M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 633 / 49 |
| Delinquent stake | 0.26% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 13.7% / 5% |
| Alpenglow BLS-key readiness | 672 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,495,182 | 3.98% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,378,457 | 3.95% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,161,811 | 2.69% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,337,340 | 2.49% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,973,181 | 2.4% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,154,687 | 2.21% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,879,307 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,071,577 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,919,730 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,454,112 | 1.56% | 5% |

## Signals (anomaly detection)

- **[WARNING]** Real Economic Value deviating from its run-history baseline (z=-2.0)

## Solana Pulse — sentiment (experimental)

**39/100 — Bearish** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 68.9 |
| fear greed | 6 |
| momentum | 34.3 |
| news | 42 |

Crypto Fear & Greed: 6 (Extreme Fear) · CoinGecko votes bullish: 68.89% · headline tone (48h): -1

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,030 |
| Raydium AMM v4 | 337 |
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
| Coinbase (hot) | 25,251 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: tracking · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.0 · running None on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | FAILED | 69463 ms |
| solana_rpc_validators | OK | 275 ms |
| coingecko | OK | 1738 ms |
| defillama_tvl | OK | 44 ms |
| defillama_dex | OK | 1142 ms |
| defillama_fees | OK | 91 ms |
| defillama_stablecoins | OK | 773 ms |
| defillama_xstocks | FAILED | 761 ms |
| jito_kobe | OK | 131 ms |
| stakewiz | OK | 903 ms |
| github | OK | 740 ms |
| solana_com_news | FAILED | 63 ms |
| sentiment | OK | 2270 ms |
| solana_status_page | OK | 233 ms |
| solana_rpc_whales | OK | 1063 ms |
| solana_rpc_programs | OK | 1806 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*