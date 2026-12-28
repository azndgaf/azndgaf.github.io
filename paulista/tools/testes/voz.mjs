// Confere as vozes na rua no laço real: entra no jogo com um clique, fica perto de um ambulante e conta quantas falas tocaram e se houve erro. (Não dá para ouvir; só conferir que tocam.)
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json', '.opus': 'audio/ogg' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8775);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED') && !t.includes('ReadPixels')) console.log('[erro]', t.slice(0, 300)); });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8775')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8775/index.html?abertura=0&x=-103&z=-19.5&yaw=0&modo=sol&hora=13&q=low&res=30');
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado, null, { timeout: 300000 });
await page.click('#go', { force: true }); 
for (let k = 0; k < 6; k++){ await page.waitForTimeout(10000); console.log((k + 1) * 10 + ' s:', JSON.stringify(await page.evaluate(() => window.__vozes ? { ...window.__vozes.estado, duplas: window.__dbg.life.peds.filter((p) => p.lider !== undefined).length } : 'sem vozes ainda'))); }
console.log('ganho a 2,2 / 5 / 10 / 20 m:', await page.evaluate(() => [2.2, 5, 10, 20].map((d) => +window.__vozes.ganhoA(d).toFixed(2)).join(' / ')));
await browser.close(); srv.close();
