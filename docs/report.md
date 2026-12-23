# Solbeat — State of the Solana Network

> Generated 2026-12-23T19:08:57Z · zero API keys · Python stdlib + public endpoints

## Analyst commentary

Epoch 1122 is 94% complete (~2h remaining), with the cluster processing ~2,928 TPS (2,928 non-vote). Measured slot time is 216ms — live on-chain evidence that SIMD-0525's first slot-time reduction step (350ms target) is active on mainnet. The network earned $429.8K of Real Economic Value over the last 24h ($298/minute), computed as base + priority fees plus Jito MEV tips. SOL trades at $59.59 (+3.9% / 24h). Decentralization: Nakamoto coefficient 18, 641 active validators, 0.0% of stake delinquent. Alpenglow readiness: validators holding 100% of stake have registered BLS keys ahead of the consensus upgrade. Anomaly scan: 1 signal(s) flagged — see Signals below.

## Network performance

| Metric | Value |
|---|---|
| Health | ok |
| Slot | 485,109,878 |
| Block height | 463,111,106 |
| Epoch | 1122 (93.95% complete, ~1.6h left) |
| TPS (10 min avg) | 2,928 |
| Non-vote TPS | 2,928 |
| Slot time (measured) | 215.7 ms |
| Confirmation time (measured) | 0.22 s |
| Finality time (measured) | 0.22 s — **Alpenglow active** |
| Est. daily transactions | 186,535,312 |
| Median priority fee | 0.0 µ-lamports/CU |
| Avg fee per user tx (24h) | $0.0019 |
| Node version | 4.5.1 |

## Economic indicators

| Metric | Value |
|---|---|
| SOL price | $59.59 (+3.9%/24h) |
| Market cap | $35.5B |
| **REV (24h)** | **$429.8K** (fees $345.1K + Jito tips $84.7K) |
| Chain TVL | $4.0B |
| Stablecoin supply | $12.8B |
| DEX volume (24h) | $1.4B (51.5%/1d) |
| Tokenized equities (xStocks TVL) | n/a |
| Circulating supply | 596,472,530 SOL |
| Inflation | 3.5% |

Top DEXs by 24h volume: Orca DEX ($243.7M), Deriverse ($154.8M), PumpSwap ($148.7M), BisonFi ($143.1M), Raydium AMM ($133.2M)

## Validators

| Metric | Value |
|---|---|
| Active / delinquent | 641 / 49 |
| Delinquent stake | 0.03% |
| Nakamoto coefficient | 18 |
| Top-10 stake share | 25.0% |
| Avg / median commission | 14.1% / 5% |
| Alpenglow BLS-key readiness | 677 validators, 100.0% of stake |

### Top validators by stake

| # | Vote account | Stake (SOL) | Share | Commission |
|---|---|---|---|---|
| 1 | `CcaHc2L43ZWjwCHART3o…` | 16,724,183 | 4.02% | 7% |
| 2 | `he1iusunGwqrNtafDtLd…` | 16,297,727 | 3.92% | 0% |
| 3 | `3N7s9zXMZ4QqvHQR15t5…` | 11,071,957 | 2.66% | 0% |
| 4 | `51JBzSTU5rAM8gLAVQKg…` | 10,439,983 | 2.51% | 10% |
| 5 | `8GbwASqdpw4dVcwbWUxb…` | 9,876,489 | 2.37% | 0% |
| 6 | `26pV97Ce83ZQ6Kz9XT4t…` | 9,256,642 | 2.22% | 7% |
| 7 | `CatzoSMUkTRidT5DwBxA…` | 8,918,133 | 2.14% | 5% |
| 8 | `9QU2QSxhb24FUX3Tu2Fp…` | 8,112,296 | 1.95% | 7% |
| 9 | `DumiCKHVqoCQKD8roLAp…` | 6,942,384 | 1.67% | 0% |
| 10 | `DdCNGDpP7qMgoAy6paFz…` | 6,544,999 | 1.57% | 5% |

## Signals (anomaly detection)

- **[WARNING]** TPS spike: 2,928 vs 12h mean 2,130 (z=+2.4)

## Solana Pulse — sentiment (experimental)

**57/100 — Neutral** · composite of keyless signals (not financial advice)

| Component | Score |
|---|---|
| community | 66.7 |
| fear greed | 10 |
| momentum | 78.5 |
| news | 74 |

Crypto Fear & Greed: 10 (Extreme Fear) · CoinGecko votes bullish: 66.67% · headline tone (48h): +3

## Ecosystem pulse

| Program | Activity (tx/min, sampled) |
|---|---|
| Jupiter v6 | 1,500 |
| Raydium AMM v4 | 917 |
| Orca Whirlpool | 1,500 |
| Pump.fun | 1,500 |
| Tensor | 0 |
| Magic Eden v2 | 54 |
| Marinade | 0 |

| Exchange wallet | Balance (SOL) |
|---|---|
| Binance (hot) | 9,000,003 |
| Binance (cold) | 67 |
| OKX (attributed) | 40,795 |
| Coinbase (hot) | 35,001 |

## Upgrades & news

- **SIMD-0525 (slot-time reduction)**: first step (350ms) confirmed ACTIVE — measured slot time 216ms · proposal merged.
- **Alpenglow (SIMD-0236)**: consensus overhaul (~150ms finality) targeted for activation via Agave v4.3; BLS-key registration at 100.0% of stake.
- **Agave**: latest release v4.5.2 · running 4.5.1 on the polled node.
- **Status page**: All Systems Operational (0 unresolved incidents).

## Data sources & provenance

| Source | Status | Latency |
|---|---|---|
| solana_rpc | OK | 10446 ms |
| solana_rpc_validators | OK | 254 ms |
| coingecko | OK | 1745 ms |
| defillama_tvl | OK | 114 ms |
| defillama_dex | OK | 965 ms |
| defillama_fees | OK | 1561 ms |
| defillama_stablecoins | OK | 101 ms |
| defillama_xstocks | FAILED | 45 ms |
| jito_kobe | OK | 176 ms |
| stakewiz | OK | 1142 ms |
| github | OK | 809 ms |
| solana_com_news | FAILED | 120 ms |
| sentiment | OK | 2258 ms |
| solana_status_page | OK | 354 ms |
| solana_rpc_whales | OK | 1085 ms |
| solana_rpc_programs | OK | 2008 ms |

*REV methodology: chain base+priority fees (DeFiLlama) + Jito MEV tips (Kobe API), following the Blockworks definition. All endpoints keyless.*