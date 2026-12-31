// Cached live-data proxy for the dashboard's browser layer.
//
// Public Solana RPCs reject browser origins (CORS), so the page polls this
// endpoint instead. It is read-only, takes no input, needs no API key, and is
// CDN-cached so upstream sees at most a few requests per minute no matter how
// many people are watching.
const RPC = 'https://api.mainnet-beta.solana.com';

module.exports = async function handler(req, res) {
  res.setHeader('Access-Control-Allow-Origin', '*'); // GitHub Pages mirror
  try {
    const r = await fetch(RPC, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify([
        { jsonrpc: '2.0', id: 0, method: 'getSlot' },
        { jsonrpc: '2.0', id: 1, method: 'getRecentPerformanceSamples', params: [1] },
      ]),
      signal: AbortSignal.timeout(8000),
    });
    if (!r.ok) throw new Error('rpc http ' + r.status);
    const out = await r.json();
    const get = (id) => (out.find((x) => x.id === id) || {}).result;
    const slot = get(0);
    if (!Number.isInteger(slot)) throw new Error('rpc returned no slot');
    res.setHeader('Cache-Control',
      'public, max-age=0, s-maxage=10, stale-while-revalidate=20');
    res.status(200).json({ slot, at: Date.now(), perf: (get(1) || [])[0] || null });
  } catch (e) {
    res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=5');
    res.status(502).json({ error: 'live data unavailable' });
  }
};
