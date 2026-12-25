import { scan } from '../../supabase/functions/scan/index.ts';
const ALLOW = ['https://www.mosesmastery.com', 'https://mosesmastery.com', 'http://localhost', 'http://127.0.0.1'];
const TOTAL_MS = 12000;
// Vercel Node function: POST /api/scan  {url}
module.exports = async (req: any, res: any) => {
  res.setHeader('Content-Type', 'application/json');
  res.setHeader('Cache-Control', 'no-store');
  const origin = String(req.headers.origin || '');
  if (origin && !ALLOW.some(o => origin === o || origin.startsWith(o + ':'))) { res.statusCode = 403; return res.end(JSON.stringify({ ok: false, error: 'forbidden' })); }
  if (req.method !== 'POST') { res.statusCode = 405; return res.end(JSON.stringify({ ok: false, error: 'bad_request' })); }
  try {
    const b = typeof req.body === 'string' ? JSON.parse(req.body) : (req.body || {});
    const r = await Promise.race([scan(String(b.url || '').slice(0, 300)), new Promise(ok => setTimeout(() => ok({ ok: false, error: 'timeout' }), TOTAL_MS))]);
    res.statusCode = 200; return res.end(JSON.stringify(r));
  } catch (_) { res.statusCode = 400; return res.end(JSON.stringify({ ok: false, error: 'bad_request' })); }
};
