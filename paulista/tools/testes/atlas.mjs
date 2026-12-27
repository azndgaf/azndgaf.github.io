// Confere os retratos das pessoas de longe no laço real: quanto de cada célula do atlas está preenchido. Célula vazia = pessoa invisível ao longe.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', dpr = +(process.argv[3] || 1.8);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8770);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const W = +(process.argv[4] || 900), H = +(process.argv[5] || 500); const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: dpr });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8770')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8770/index.html?x=-150&z=-16&modo=sol&hora=15&q=ultra&entrar=1&debug=1');
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado, null, { timeout: 240000 });
await page.waitForTimeout(3000);
console.log(JSON.stringify(await page.evaluate(() => { const d = window.__dbg, r = d.renderer, a = d.life.people.atlas, n = d.life.people.avatares.length * 4, CW = 128, CH = 256, COLS = 8, buf = new Uint8Array(a.width * a.height * 4);
  r.readRenderTargetPixels(a, 0, 0, a.width, a.height, buf); const cheio = [];
  for (let c = 0; c < n; c++){ const x0 = (c % COLS) * CW, y0 = a.height - (Math.floor(c / COLS) + 1) * CH; let k = 0; for (let y = 0; y < CH; y += 4) for (let x = 0; x < CW; x += 4) if (buf[((y0 + y) * a.width + x0 + x) * 4 + 3] > 127) k++; cheio.push(Math.round(k / (CW * CH / 16) * 100)); }
  return { pixelRatio: r.getPixelRatio(), celulas: n, vazias: cheio.filter((v) => v < 5).length, preenchimento: cheio.join(' ') }; })));
await browser.close(); srv.close();
