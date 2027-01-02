# Changelog

## v1.8 — 2027-01-02
- Six topic pages for people arriving from search: `/solana-tps`,
  `/solana-slot-time`, `/solana-epoch`, `/solana-validators`, `/solana-tvl`,
  `/solana-fees`. Each has the current number, Solbeat's own daily history or a
  ranking, and a short explanation. They refresh with every run.
- TPS, slot time and epoch pages update live through `/api/live`.
- Pages are linked from the dashboard footer, `sitemap.xml` and `llms.txt`.

## v1.7 — 2026-12-31
- Live mode works again: the browser polls `/api/live`, a small cached proxy,
  because public RPCs now reject browser origins.
- Slot and transaction counters extrapolate from the snapshot time, not page load.
- News now comes from the Helius blog (solana.com retired its RSS feed);
  tokenized equities from CoinGecko (DeFiLlama delisted xStocks). The field is
  now `xstocks_mcap_usd`: market cap across all chains, not Solana TVL.
- Price, TVL and stablecoin anomalies score daily change instead of level.
- SIMD-0525 step is derived from measured slot time; stale upgrade text fixed.
- Priority fee is labeled as the per-slot floor, which is what the RPC returns.
- Analytics on every page, clean sitemap/canonical URLs, daily screenshot.

## v1.6 — 2026-10-22
- **Alpenglow is live — and measured.** New confirmation & finality metrics via
  single-node batched `getSlot` across commitment levels (separate requests hit
  different load-balanced nodes; a JSON-RPC batch pins one node). Measured
  finality ~0.3s vs ~10s under TowerBFT.
- Historical "Confirmation & finality time" chart over the full run history:
  pre-upgrade bars are protocol-implied (TowerBFT ~31.5 slots × each snapshot's
  recorded slot time), post-upgrade bars measured live, with an Alpenglow
  marker at the transition. Click any bar for details.
- Finality stat in the hero; Alpenglow upgrade card now shows ACTIVE with the
  live measurement; new fields in data.json, report.md and history.


## v1.5 — 2026-08-31
- **Solana Pulse**: experimental sentiment composite (0-100) from keyless
  signals — crypto Fear & Greed index, CoinGecko community votes, price/DEX/TVL
  momentum, and keyword tone of fresh Solana headlines (Google News RSS,
  deduped) — with per-component breakdown and headline list
- Status page (status.html) with per-source uptime strips + RSS feed
  (status.xml) and GitHub-watch email subscriptions; status.solbeat.xyz redirect
- Docs restructured with left sidebar + scrollspy (docs.solbeat.xyz)
- UX: anchor scrolling clears the sticky header, scrollable changelog box,
  absolute cross-links between subdomains, header tagline

## v1.3 — 2026-08-31
- Real live mode: the dashboard polls a keyless browser-friendly RPC
  (PublicNode) — slot counter re-syncs every 10s (LIVE badge), TPS/slot time
  update from live performance samples, lifetime tx counter ticks at live TPS
- `python3 solbeat.py verify` — self-audit cross-checking price (vs Binance),
  market cap (vs RPC supply×price), slot time (vs live measurement), TVL
  (vs independent endpoint), REV/stake/epoch arithmetic
- SEO & agents: Open Graph/Twitter cards, JSON-LD Dataset, live llms.txt,
  robots.txt, sitemap.xml
- Hardening: null-safe RPC optional fields; run-history strip now includes
  correlation incidents


## v1.2 — 2026-08-31
- Redesigned Sources & methodology panel (per-source chips with friendly names,
  endpoint domains, live latency)
- Site footer: resources, changelog, credit
- Hero layout fix: slot-performance strip moved to its own full-width row
  (removes a text/strip overlap at narrow widths)

## v1.1 — 2026-08-31
- Ecosystem news via solana.com's official RSS feed
- On-chain clock using `getSlot` + `getBlockTime` (all nine RPC methods from
  the bounty brief now in use)
- Optional Dune Analytics extractor (`DUNE_API_KEY` + `DUNE_QUERY_ID`)
- Configurable refresh interval (`SOLBEAT_REFRESH`)
- Mobile polish (compressing anomaly strips, ≤600px layout)
- Bounty scope-coverage matrix in the README

## v1.0 — 2026-08-31
- Initial release: 14 keyless data sources, computed REV (Blockworks
  methodology), correlation-based anomaly incidents, dark HTML terminal +
  Markdown + JSON outputs, GitHub Actions 30-minute autopilot, Pages hosting
