"""Topic pages: one page per question people search for ("Solana TPS",
"Solana epoch"...), rendered from the same snapshot as the dashboard.

Each page leads with the current number, then our own daily history, then a
short explanation. Stdlib only.
"""

import json
from collections import OrderedDict
from datetime import datetime, timedelta
from pathlib import Path

from solbeat_html import (ANALYTICS_JS, BASE_URL, FAVICON, LOGO_SVG, TOPICS,
                          esc, fmt_usd)

TS = "%Y-%m-%dT%H:%M:%SZ"
TABLE_DAYS = 14


def daily_averages(history, field):
    """[(YYYY-MM-DD, mean)] of a history field, oldest first, gaps skipped."""
    days = OrderedDict()
    for h in history:
        if h.get(field) is not None:
            days.setdefault(h["ts"][:10], []).append(h[field])
    return [(d, sum(v) / len(v)) for d, v in days.items()]


def num(v, digits=0, unit=""):
    return "n/a" if v is None else f"{v:,.{digits}f}{unit}"


def chart(points, fmt, label):
    """Daily line chart with min/max gridlines and first/last dates."""
    if len(points) < 2:
        return ""
    w, h, left, right, top, bottom = 720, 210, 64, 16, 14, 30
    vals = [v for _, v in points]
    lo, hi = min(vals), max(vals)
    span = (hi - lo) or 1
    xy = [(left + i * (w - left - right) / (len(vals) - 1),
           h - bottom - (v - lo) / span * (h - top - bottom))
          for i, v in enumerate(vals)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    grid = "".join(
        f'<line class="grid" x1="{left}" x2="{w - right}" y1="{y}" y2="{y}"/>'
        f'<text x="{left - 8}" y="{y + 4}" text-anchor="end">{esc(fmt(v))}</text>'
        for y, v in ((top, hi), (h - bottom, lo)))
    return (
        f'<div class="scroll"><svg class="chart" viewBox="0 0 {w} {h}" role="img" '
        f'aria-label="{esc(label)}">{grid}'
        f'<polyline class="line" points="{line}"/>'
        f'<circle class="end" cx="{xy[-1][0]:.1f}" cy="{xy[-1][1]:.1f}" r="4"/>'
        f'<text x="{left}" y="{h - 8}">{points[0][0]}</text>'
        f'<text x="{w - right}" y="{h - 8}" text-anchor="end">{points[-1][0]}</text>'
        f'</svg></div>')


def table(head, rows):
    if not rows:
        return ""
    ths = "".join(f"<th>{esc(c)}</th>" for c in head)
    trs = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>"
                  for r in rows)
    return f'<div class="scroll"><table><tr>{ths}</tr>{trs}</table></div>'


def history_block(history, fields, title):
    """Chart of the first field plus a daily table of all of them.
    fields: [(history key, column name, formatter)]."""
    series = [dict(daily_averages(history, key)) for key, _, _ in fields]
    days = sorted(series[0])
    if len(days) < 2:
        return ""
    fmt = fields[0][2]
    last = days[-1]
    rows = [[d + (" (so far)" if d == last else "")]
            + [f(s[d]) if d in s else "n/a" for s, (_, _, f) in zip(series, fields)]
            for d in reversed(days[-TABLE_DAYS:])]
    return (f'<section class="card"><h2>{esc(title)}</h2>'
            + chart([(d, series[0][d]) for d in days], fmt,
                    f"{title}, {days[0]} to {last}")
            + table(["Day (UTC)"] + [name for _, name, _ in fields], rows)
            + '<p class="note">Each row is the average of Solbeat\'s own '
              'snapshots that day, taken about every 30 minutes. Full data: '
              '<a href="history.csv">history.csv</a>.</p></section>')


def build_topics(snap, history):
    """{slug: page content}. Missing metrics show as n/a, never raise."""
    net = snap.get("network") or {}
    val = snap.get("validators") or {}
    mkt = snap.get("market") or {}
    tvl = snap.get("tvl") or {}
    dex = snap.get("dex") or {}
    fee = snap.get("fees") or {}
    stb = snap.get("stablecoins") or {}
    der = snap.get("derived") or {}
    gen = datetime.strptime(snap["generated_at"], TS)

    tps, slot_ms = net.get("tps"), net.get("slot_time_ms")
    price = mkt.get("sol_price_usd")
    usd = fmt_usd
    usd2 = lambda v: fmt_usd(v, 2)  # noqa: E731
    pages = {}

    # ---- TPS
    day_tps = [p["tps"] for p in net.get("perf_series") or [] if p.get("tps") is not None]
    pages["solana-tps"] = {
        "h1": "Solana TPS right now",
        "title": "Solana TPS Right Now: Live Transactions Per Second",
        "desc": f"Solana is processing about {num(tps)} transactions per second. "
                "Live TPS, recent high and low, and daily history.",
        "label": "Transactions per second", "value": num(tps), "live": "tps",
        "answer": f"Solana averaged {num(tps)} transactions per second over the ten "
                  "minutes before this snapshot, or roughly "
                  f"{num(net.get('est_daily_txs'))} transactions a day at the recent pace.",
        "tiles": [("Recent high", num(max(day_tps, default=None)), "busiest minute sampled"),
                  ("Recent low", num(min(day_tps, default=None)), "quietest minute sampled"),
                  ("Transactions per day", num(net.get("est_daily_txs")), "estimate from recent samples"),
                  ("Lifetime transactions", num(net.get("tx_count_total")), "since genesis")],
        "history": history_block(history, [("tps", "Average TPS", num)],
                                 "Solana TPS by day"),
        "faq": [
            ("How is Solana TPS measured?",
             "Solana nodes report how many transactions they processed in each "
             "60-second window. Solbeat reads those samples from the public "
             "mainnet RPC and divides by the time. Failed transactions are included, "
             "because they use block space too."),
            ("Does this include vote transactions?",
             "Solana used to record validator votes as transactions, which inflated "
             "the headline number. Since the Alpenglow upgrade, validators exchange "
             "votes directly instead, so the total and the non-vote figure now match."),
            ("Is this Solana's maximum TPS?",
             "No. This is how much the network is being used, not how much it could "
             "handle. Real usage rises and falls with trading activity.")],
        "source": "Solana mainnet RPC, getRecentPerformanceSamples",
    }

    # ---- Slot time and finality
    target = der.get("simd525_target_ms")
    pages["solana-slot-time"] = {
        "h1": "Solana slot time and finality",
        "title": "Solana Block Time, Slot Time and Finality (Live)",
        "desc": f"Solana's slot time is {num(slot_ms)} ms and finality takes about "
                f"{num(net.get('finality_s'), 2)} seconds. Live values and daily history.",
        "label": "Current slot time", "value": num(slot_ms, 0, " ms"), "live": "slotms",
        "answer": f"Solana produces a slot every {num(slot_ms)} milliseconds on average, "
                  f"and a transaction is final about {num(net.get('finality_s'), 2)} "
                  "seconds after it is processed.",
        "tiles": [("Finality", num(net.get("finality_s"), 2, " s"), "processed to finalized"),
                  ("Confirmation", num(net.get("confirmation_s"), 2, " s"), "processed to confirmed"),
                  ("Target slot time", num(target, 0, " ms"), "nearest SIMD-0525 step"),
                  ("Current slot", num(net.get("slot")), "at the last snapshot")],
        "history": history_block(
            history, [("slot_ms", "Slot time", lambda v: num(v, 1, " ms")),
                      ("final_s", "Finality", lambda v: num(v, 2, " s"))],
            "Solana slot time by day"),
        "faq": [
            ("What is the difference between slot time and block time?",
             "A slot is a short window in which one validator may produce a block. "
             "Most slots contain a block, so the two are close, but a skipped slot "
             "has no block. Solbeat measures slots."),
            ("Why is Solana's slot time no longer 400 ms?",
             "400 ms was the original target. A proposal called SIMD-0525 lowers it "
             "to 200 ms in four steps of 50 ms. The measured value normally sits a "
             "little above the target."),
            ("How fast is finality on Solana?",
             "Under the older TowerBFT system, finality took around ten seconds or "
             "more. The Alpenglow upgrade brought it below one second. Solbeat "
             "measures it by comparing the newest processed and finalized slots on "
             "the same node, so the result is rounded to whole slots.")],
        "source": "Solana mainnet RPC, getRecentPerformanceSamples and getSlot",
    }

    # ---- Epoch
    epoch, idx, total = net.get("epoch"), net.get("epoch_slot_index"), net.get("epoch_slots_total")
    known = None not in (epoch, idx, total) and slot_ms
    ends = gen + timedelta(milliseconds=(total - idx) * slot_ms) if known else None
    length_h = total * slot_ms / 3.6e6 if known else None
    when = lambda d: d.strftime("%b %d, %Y %H:%M UTC")  # noqa: E731
    upcoming = [[num(epoch + 1 + i), when(ends + timedelta(hours=length_h * i))]
                for i in range(6)] if known else []
    pages["solana-epoch"] = {
        "h1": "Current Solana epoch",
        "title": "Current Solana Epoch: Progress and Time Remaining",
        "desc": f"Solana is in epoch {num(epoch)}. See live progress, when the epoch "
                "ends and estimated start times for the next ones.",
        "label": "Current epoch", "value": num(epoch), "live": "epoch",
        "answer": f"Solana is in epoch {num(epoch)}. At the last snapshot it was "
                  f"{num(net.get('epoch_progress_pct'), 1)}% complete"
                  + (f" and due to end around {when(ends)}." if known else "."),
        "tiles": [("Progress", num(net.get("epoch_progress_pct"), 1, "%"), "of this epoch", "epochpct"),
                  ("Time remaining", num(der.get("epoch_eta_hours"), 1, " h"), "at the current slot time", "epochleft"),
                  ("Slots in an epoch", num(total), ""),
                  ("Epoch length", num(length_h, 1, " h"), "at the current slot time")],
        "history": ('<section class="card"><h2>Upcoming Solana epochs</h2>'
                    + table(["Epoch", "Estimated start"], upcoming)
                    + '<p class="note">Estimates assume the current slot time holds. '
                      'Later epochs can drift by an hour or more.</p></section>'
                    if known else ""),
        "faq": [
            ("What is a Solana epoch?",
             f"An epoch is a fixed stretch of {num(total)} slots. Solana uses it "
             "as a calendar for staking and for choosing which validators "
             "produce blocks."),
            ("How long does an epoch last?",
             f"About {num(length_h)} hours at today's slot time. Epochs lasted "
             "about two days when slots took 400 ms, and they get shorter as slots "
             "get faster."),
            ("What happens when an epoch ends?",
             "Staking rewards for the finished epoch are paid out, and stake that "
             "was waiting to activate or deactivate moves forward. That is why "
             "newly staked SOL does not earn rewards immediately.")],
        "source": "Solana mainnet RPC, getEpochInfo",
    }

    # ---- Validators
    top = val.get("top_validators") or []
    names = (snap.get("stakewiz") or {}).get("names") or {}
    rows = [[i + 1, names.get(v["vote_pubkey"]) or v["vote_pubkey"][:8] + "…",
             num(v["stake_sol"]), num(v["stake_pct"], 2, "%"),
             num(v["commission_pct"], 0, "%")] for i, v in enumerate(top)]
    nak = val.get("nakamoto_coefficient")
    pages["solana-validators"] = {
        "h1": "How many validators does Solana have?",
        "title": "How Many Solana Validators Are There? Live Count and Stake",
        "desc": f"Solana has {num(val.get('active_count'))} active validators and a "
                f"Nakamoto coefficient of {num(nak)}. Live count, stake and the largest validators.",
        "label": "Active validators", "value": num(val.get("active_count")),
        "answer": f"Solana has {num(val.get('active_count'))} active validators securing "
                  f"{num(val.get('total_stake_sol'))} staked SOL. The ten largest hold "
                  f"{num(val.get('top10_stake_pct'), 1, '%')} of all stake.",
        "tiles": [("Nakamoto coefficient", num(nak), "validators holding over 1/3 of stake"),
                  ("Total staked", num(val.get("total_stake_sol")) + " SOL",
                   usd(val["total_stake_sol"] * price) if price and val.get("total_stake_sol") else ""),
                  ("Offline stake", num(val.get("delinquent_stake_pct"), 2, "%"),
                   f"{num(val.get('delinquent_count'))} delinquent validators"),
                  ("Median commission", num(val.get("median_commission_pct"), 0, "%"), "cut of staking rewards")],
        "history": ('<section class="card"><h2>Largest Solana validators by stake</h2>'
                    + table(["#", "Validator", "Stake (SOL)", "Share", "Commission"], rows)
                    + '<p class="note">A ranking by size, not a recommendation of '
                      'where to stake.</p></section>' if rows else ""),
        "faq": [
            ("What is Solana's Nakamoto coefficient?",
             "It is the smallest number of validators that together hold more than "
             f"one third of all stake. Today that is {num(nak)}. One third is "
             "the traditional point at which a group could disrupt a "
             "proof-of-stake network, so the number is widely used to compare "
             "chains. A higher number means stake is more spread out."),
            ("What is a delinquent validator?",
             "One that has staked SOL but has fallen behind and stopped voting. What "
             "matters most is how much stake is offline, not how many machines are."),
            ("Does this count every Solana node?",
             "No. It counts validators that vote and have stake. Nodes that only "
             "serve data to apps, known as RPC nodes, are not included.")],
        "source": "Solana mainnet RPC, getVoteAccounts; validator names from Stakewiz",
    }

    # ---- TVL
    ts = tvl.get("tvl_series") or []
    change = lambda n: (100 * (ts[-1] / ts[-1 - n] - 1)  # noqa: E731
                        if len(ts) > n and ts[-1 - n] else None)
    signed = lambda v: "n/a" if v is None else f"{v:+.1f}%"  # noqa: E731
    dexes = [[p["name"], usd(p["vol24h_usd"])] for p in dex.get("dex_top_protocols") or []]
    pages["solana-tvl"] = {
        "h1": "Solana TVL today",
        "title": "Solana TVL Today: Total Value Locked in DeFi",
        "desc": f"Solana's TVL is {usd2(tvl.get('tvl_usd'))}. See daily history, DEX "
                "volume, stablecoin supply and the largest exchanges on Solana.",
        "label": "Total value locked", "value": usd2(tvl.get("tvl_usd")),
        "answer": f"{usd2(tvl.get('tvl_usd'))} is locked in Solana DeFi apps. That is "
                  f"{signed(change(7))} over 7 days and {signed(change(30))} over 30 days, in US dollars.",
        "tiles": [("DEX volume, 24h", usd2(dex.get("dex_vol24h_usd")), "traded on Solana exchanges"),
                  ("DEX volume, 7 days", usd2(dex.get("dex_vol7d_usd")), ""),
                  ("Stablecoins", usd2(stb.get("stablecoin_supply_usd")), "supply on Solana"),
                  ("SOL price", "n/a" if price is None else f"${price:,.2f}", "")],
        "history": history_block(
            history, [("tvl", "TVL", usd2),
                      ("price", "SOL price", lambda v: f"${v:,.2f}")], "Solana TVL by day")
            + ('<section class="card"><h2>Largest Solana exchanges by volume</h2>'
               + table(["Exchange", "24h volume"], dexes) + "</section>" if dexes else ""),
        "faq": [
            ("What does TVL mean?",
             "Total value locked is the dollar value of assets deposited in a "
             "chain's DeFi apps, such as lending markets and exchanges."),
            ("Why does Solana's TVL move with the SOL price?",
             "Much of what is deposited is SOL or tokens tied to it, and TVL is "
             "counted in dollars. When SOL falls, TVL can fall even if nobody "
             "withdraws. Compare the two columns in the table above."),
            ("Does TVL include stablecoins?",
             "Only stablecoins deposited in DeFi apps. The stablecoin figure above is "
             "the whole supply on Solana, including what sits in wallets.")],
        "source": "DeFiLlama; SOL price from CoinGecko",
    }

    # ---- REV / fees
    avg_fee = der.get("avg_fee_per_tx_usd")
    fee_txt = "n/a" if avg_fee is None else f"${avg_fee:.4f}"
    pages["solana-fees"] = {
        "h1": "Solana fees and REV",
        "title": "Solana Fees and REV: What Users Pay Per Day",
        "desc": f"Solana users pay about {usd(der.get('rev24h_usd'))} a day in fees and "
                f"tips, an average fee of {fee_txt} per transaction. Updated every 30 minutes.",
        "label": "REV, last 24 hours", "value": usd(der.get("rev24h_usd")),
        "answer": f"Solana users paid about {usd(der.get('rev24h_usd'))} in the last day: "
                  f"{usd(fee.get('chain_fees24h_usd'))} in network fees and "
                  f"{usd(der.get('jito_tips24h_usd'))} in Jito tips. The average network "
                  f"fee was {fee_txt} per transaction.",
        "tiles": [("Average fee", fee_txt, "per transaction"),
                  ("Network fees, 24h", usd(fee.get("chain_fees24h_usd")), "base and priority fees"),
                  ("Jito tips, 24h", usd(der.get("jito_tips24h_usd")), "estimated from the last epoch"),
                  ("Burned, 24h", usd(fee.get("chain_burn24h_usd")), "fees removed from supply")],
        "history": history_block(history, [("rev_usd", "REV (24h)", usd)],
                                 "Solana REV by day"),
        "faq": [
            ("What is REV?",
             "Real Economic Value is everything users pay to get transactions "
             "processed: base fees, priority fees and tips to validators. Blockworks "
             "popularized the term as a way to compare real demand between chains."),
            ("How much does a Solana transaction cost?",
             "The base fee is 0.000005 SOL per signature"
             + (f", about ${price * 0.000005:.5f} at today's price" if price else "")
             + ". Many transactions add a priority fee to get in faster, so the "
               "average is higher than the minimum."),
            ("What are Jito tips?",
             "Extra payments to validators, sent through Jito's software, to have "
             "transactions placed in a particular order. Traders use them when "
             "timing matters. Solbeat converts Jito's total for an epoch into a "
             "daily rate, so this part is an estimate.")],
        "source": "DeFiLlama (fees), Jito Kobe (tips), CoinGecko (SOL price)",
    }
    return pages


CSS = """
:root { --page:#0d0d0d; --surface:#1a1a19; --border:rgba(255,255,255,.10);
  --ink:#fff; --ink2:#c3c2b7; --muted:#989689; --grid:#2c2c2a; --accent:#3987e5; }
* { box-sizing:border-box; margin:0; padding:0; }
body { background:var(--page); color:var(--ink2); padding:20px;
  font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif; }
.wrap { max-width:820px; margin:0 auto; display:flex; flex-direction:column; gap:14px; }
main.wrap { width:100%; }  /* auto margins would size it to the widest table */
a { color:#6aa7f0; }
.card { background:var(--surface); border:1px solid var(--border);
  border-radius:10px; padding:20px 22px; }
.top { display:flex; align-items:center; gap:12px; flex-wrap:wrap; padding:14px 20px; }
.wordmark { font:700 20px ui-monospace,Menlo,monospace; color:var(--ink); text-decoration:none; }
.wordmark b { color:var(--accent); }
.toplinks { margin-left:auto; display:flex; gap:16px; font-size:14px; }
h1 { font-size:28px; line-height:1.25; color:var(--ink); }
h2 { font-size:18px; color:var(--ink); margin-bottom:12px; }
h3 { font-size:16px; color:var(--ink); margin:18px 0 4px; }
.label { color:var(--muted); font-size:14px; margin-top:16px; }
.value { font-size:56px; line-height:1.15; font-weight:650; color:var(--ink);
  font-variant-numeric:tabular-nums; }
.stamp, .note { color:var(--muted); font-size:13px; }
.stamp.on { color:#35c135; }
.answer { margin-top:12px; }
.note { margin-top:10px; }
.tiles { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; }
.tile b { display:block; font-size:22px; color:var(--ink); font-variant-numeric:tabular-nums;
  overflow-wrap:anywhere; }
.scroll { overflow-x:auto; }
.chart { display:block; width:100%; min-width:520px; margin-bottom:14px; }
.chart text { fill:var(--muted); font-size:12px; }
.grid { stroke:var(--grid); }
.line { fill:none; stroke:var(--accent); stroke-width:2; stroke-linejoin:round; }
.end { fill:var(--accent); }
table { width:100%; border-collapse:collapse; font-size:14px; font-variant-numeric:tabular-nums; }
th, td { text-align:left; padding:7px 10px 7px 0; border-bottom:1px solid var(--border); white-space:nowrap; }
th { color:var(--muted); font-weight:600; }
.related { display:flex; flex-wrap:wrap; gap:8px 18px; }
footer { text-align:center; color:var(--muted); font-size:13px; padding:8px 0 18px; }
@media (max-width:600px) { body { padding:10px; } .card { padding:16px; }
  h1 { font-size:24px; } .value { font-size:42px; } .tile b { font-size:18px; } }
"""

# Live layer for the pages whose number moves by the second. On any failure the
# snapshot values simply stay in place.
LIVE_JS = """
const S = __STATE__;
const LIVE_URL = location.hostname.endsWith('solbeat.xyz') || location.hostname.endsWith('.vercel.app')
  ? '/api/live' : '__BASE__api/live';
const set = (k, v) => document.querySelectorAll('[data-live="' + k + '"]').forEach(e => e.textContent = v);
const fmt = n => Math.round(n).toLocaleString('en-US');
const stamp = document.getElementById('stamp'), snapText = stamp.textContent;
let base = null;
function tick() {
  if (!base || S.epochStart == null) return;
  const slot = base.slot + (Date.now() - base.t) / S.slotMs - S.epochStart;
  const n = Math.floor(slot / S.epochSlots), into = slot - n * S.epochSlots;
  const mins = Math.round((S.epochSlots - into) * S.slotMs / 60000);
  set('epoch', fmt(S.epoch + n));
  set('epochpct', (100 * into / S.epochSlots).toFixed(1) + '%');
  set('epochleft', Math.floor(mins / 60) + ' h ' + mins % 60 + ' min');
}
async function poll() {
  if (document.hidden) return;
  try {
    const r = await fetch(LIVE_URL);
    if (!r.ok) throw new Error(r.status);
    const d = await r.json(), p = d.perf, age = Date.now() - d.at;
    if (!d.slot) throw new Error('no slot');
    base = { slot: d.slot, t: age > 0 && age < 120000 ? d.at : Date.now() };
    if (p && p.numSlots) {
      const secs = p.samplePeriodSecs || 60;
      S.slotMs = 1000 * secs / p.numSlots;
      set('tps', fmt(p.numTransactions / secs));
      set('slotms', fmt(S.slotMs) + ' ms');
    }
    stamp.textContent = '● Live from Solana mainnet'; stamp.classList.add('on');
    tick();
  } catch (e) { stamp.textContent = snapText; stamp.classList.remove('on'); }
}
poll(); setInterval(poll, 15000); setInterval(tick, 1000);
document.addEventListener('visibilitychange', poll);
"""


def script_json(obj):
    return json.dumps(obj).replace("<", "\\u003c")


def render_page(slug, p, snap):
    gen = snap["generated_at"]
    url = BASE_URL + slug
    net = snap.get("network") or {}
    stamp = "Updated " + datetime.strptime(gen, TS).strftime("%b %d, %Y at %H:%M UTC")

    def tile(label, value, sub, live=""):
        attr = f' data-live="{live}"' if live else ""
        return (f'<div class="card tile"><span class="note">{esc(label)}</span>'
                f'<b{attr}>{esc(value)}</b><span class="note">{esc(sub)}</span></div>')

    faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in p["faq"])
    related = "".join(f'<a href="{s}">{esc(name)}</a>'
                      for s, name in TOPICS if s != slug)
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": p["title"],
           "description": p["desc"], "url": url, "dateModified": gen,
           "isPartOf": {"@type": "WebSite", "name": "Solbeat", "url": BASE_URL}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q,
               "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]}]
    live = ""
    if p.get("live"):
        idx, slot = net.get("epoch_slot_index"), net.get("slot")
        # The epoch's first slot, from values read in the same RPC pass.
        start = slot - idx if None not in (slot, idx, net.get("epoch")) else None
        state = {"slotMs": net.get("slot_time_ms") or 400, "epoch": net.get("epoch"),
                 "epochSlots": net.get("epoch_slots_total"), "epochStart": start}
        live = ("<script>" + LIVE_JS.replace("__STATE__", script_json(state))
                .replace("__BASE__", BASE_URL) + "</script>")
    attr = f' data-live="{p["live"]}"' if p.get("live") else ""
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])} | Solbeat</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<link rel="icon" href='{FAVICON}'>
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}screenshot.png">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{script_json(ld)}</script>
<style>{CSS}</style></head>
<body><div class="wrap">
<header class="top card">{LOGO_SVG}
  <a class="wordmark" href="./">SOL<b>BEAT</b></a>
  <nav class="toplinks"><a href="./">Dashboard</a><a href="pulse">Pulse</a><a href="docs">Docs</a></nav>
</header>
<main class="wrap">
<section class="card">
  <h1>{esc(p['h1'])}</h1>
  <p class="label">{esc(p['label'])}</p>
  <p class="value"{attr}>{esc(p['value'])}</p>
  <p class="stamp" id="stamp">{stamp}</p>
  <p class="answer">{esc(p['answer'])}</p>
</section>
<section class="tiles">{''.join(tile(*t) for t in p['tiles'])}</section>
{p['history']}
<section class="card"><h2>Questions and answers</h2>{faq}</section>
<section class="card"><h2>More live Solana data</h2>
  <p class="related"><a href="./">Full dashboard</a>{related}</p></section>
</main>
<footer>Source: {esc(p['source'])}. Snapshot refreshes about every 30 minutes.<br>
Solbeat is an independent, open-source project. Not financial advice.</footer>
</div>{live}
{ANALYTICS_JS}
</body></html>"""


def render_topics(snap, history, out="docs"):
    pages = build_topics(snap, history)
    for slug, _ in TOPICS:
        (Path(out) / f"{slug}.html").write_text(render_page(slug, pages[slug], snap))
