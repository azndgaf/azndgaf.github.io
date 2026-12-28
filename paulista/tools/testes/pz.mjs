import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', types = { '.html': 'text/html', '.json': 'application/json', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8766);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
p.on('pageerror', (e) => console.log('[erro]', e.message)); p.on('console', (m) => m.type() === 'error' && !m.text().includes('fonts') && console.log('[console]', m.text().slice(0, 200)));
await p.route('**/*', (r) => r.request().url().startsWith('http://localhost:8766') ? r.continue() : r.abort());
await p.goto('http://localhost:8766/pessoas.html'); await p.waitForSelector('#grade .card'); await p.waitForTimeout(1500);

console.log(await p.evaluate(() => [document.querySelectorAll('#grade .card').length, document.getElementById('total').textContent].join(' | ')));
await p.screenshot({ path: 'out/pessoas.png' }); await b.close(); srv.close();
