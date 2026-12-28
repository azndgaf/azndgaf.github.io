import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', types = { '.html': 'text/html', '.json': 'application/json', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8766);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] }); const p = await b.newPage({ viewport: { width: 1280, height: 900 } });
p.on('pageerror', (e) => console.log('[erro]', e.message)); p.on('console', (m) => m.type() === 'error' && !m.text().includes('fonts') && console.log('[console]', m.text().slice(0, 200)));
await p.route('**/*', (r) => r.request().url().startsWith('http://localhost:8766') ? r.continue() : r.abort());
await p.goto('http://localhost:8766/vozes.html'); await p.waitForSelector('#dialogos .card'); await p.waitForSelector('#lote .card');

console.log(await p.evaluate(() => [document.querySelectorAll('#extras .card').length, document.querySelectorAll('#lote .card').length, document.querySelectorAll('#vozes .card').length, document.querySelectorAll('#dialogos .card').length, document.querySelectorAll('#outras .card').length, document.getElementById('resumo').textContent].join(' | ')));
await p.evaluate(() => document.querySelector('#extras').scrollIntoView()); await p.screenshot({ path: 'out/vozes.png' }); await b.close(); srv.close();
