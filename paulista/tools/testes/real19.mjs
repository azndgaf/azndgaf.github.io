// mede a versão publicada (v19) no modo real, lendo o painel de depuração da própria página
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2], url = process.argv[3];
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8767);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message)); page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' || m.type() === 'warning') && !t.includes('ReadPixels') && !t.includes('ERR_FAILED') && !t.includes('GPU stall')) console.log('[' + m.type() + ']', t.slice(0, 400)); });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8767')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8767/' + url);
const N = +(process.argv[4] || 12); for (let i = 0; i < N; i++){ await page.waitForTimeout(10000); const t = await page.evaluate(() => { const m = document.body.innerText.match(/draw calls (\d+) · triângulos ([\d.,]+) mi/); const c = document.body.innerText.match(/carregou em [\d,]+ s/); const pp = document.body.innerText.match(/pessoas na rua[^\n]*/); const g = document.getElementById('cargaTxt'); return (m ? m[0] : null) + ' | ' + (c ? c[0] : '') + ' | ' + (g ? g.textContent : '') + ' | ' + (pp ? pp[0] : 'SEM LINHA DE PESSOAS'); }); console.log((i + 1) * 10 + ' s:', t); }
await browser.close(); srv.close();
