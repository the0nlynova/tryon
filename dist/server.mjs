// Try-on mirror local server. Node 18+, no dependencies.
// Run:  DECART_API_KEY=your_key node server.mjs   then open http://localhost:8080
// Your permanent key stays here; the page only gets a 60 second token.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const dir = path.dirname(fileURLToPath(import.meta.url));
const PORT = Number(process.env.PORT || 8080);
const KEY = process.env.DECART_API_KEY || '';
const files = { '/': 'try-on-mirror.html', '/index.html': 'try-on-mirror.html', '/try-on-mirror.html': 'try-on-mirror.html', '/decart-sdk.js': 'decart-sdk.js' };
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript' };

http.createServer(async (req, res) => {
  const url = new URL(req.url, 'http://x');
  if (req.method === 'POST' && url.pathname === '/api/token') {
    if (!KEY) { res.writeHead(503, { 'Content-Type': 'application/json' }); return res.end('{"error":"DECART_API_KEY not set"}'); }
    try {
      const r = await fetch('https://api.decart.ai/v1/client/tokens', {
        method: 'POST',
        headers: { 'X-API-KEY': KEY, 'Content-Type': 'application/json' },
        body: JSON.stringify({ expiresIn: 60, allowedModels: ['lucy-vton-latest', 'lucy-vton-3.6'], constraints: { realtime: { maxSessionDuration: 600 } } }),
      });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) { res.writeHead(r.status, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ error: j.message || j.error || 'token request failed' })); }
      res.writeHead(200, { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' });
      return res.end(JSON.stringify({ apiKey: j.apiKey || j.token, expiresAt: j.expiresAt }));
    } catch (e) { res.writeHead(502, { 'Content-Type': 'application/json' }); return res.end(JSON.stringify({ error: String(e.message || e) })); }
  }
  const f = files[url.pathname];
  if (req.method !== 'GET' || !f) { res.writeHead(404); return res.end('not found'); }
  fs.readFile(path.join(dir, f), (err, data) => {
    if (err) { res.writeHead(404); return res.end('missing ' + f); }
    res.writeHead(200, { 'Content-Type': types[path.extname(f)] });
    res.end(data);
  });
}).listen(PORT, '127.0.0.1', () => {
  console.log(`Try-on mirror: http://localhost:${PORT}`);
  console.log(KEY ? 'AI realistic mode: ready (key loaded from DECART_API_KEY)' : 'AI realistic mode: no DECART_API_KEY set, you can paste a key in the page instead');
});
