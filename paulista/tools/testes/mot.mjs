import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista';
const poses = JSON.parse(process.argv[2] || '[]'), quality = process.argv[3] || 'med', W = +(process.argv[4] || 1280), H = +(process.argv[5] || 720);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8765);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: W, height: H } });
page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' || m.type() === 'warning') && !t.includes('ReadPixels') && !t.includes('ERR_FAILED')) console.log('[' + m.type() + ']', t.slice(0, 2500)); });
page.on('pageerror', (e) => console.log('[pageerror]', e.message, (e.stack || '').split('\n').slice(0, 4).join(' | ')));
await page.route('**/*', (route) => {
  const u = route.request().url();
  const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:8765')) return route.continue();
  return route.abort();
});
await page.addInitScript(() => { window.__STILL__ = true; });
const t0 = Date.now();
await page.goto('http://localhost:8765/index.html');
try { await page.waitForFunction(() => window.__ready === true, null, { timeout: 150000 }); } catch (e) { console.log('NOT READY'); await browser.close(); srv.close(); process.exit(1); }
console.log('build', (Date.now() - t0) + 'ms');
await page.evaluate((q) => { document.querySelector(`#tools [data-q="${q}"]`).click(); }, quality);
await page.evaluate(() => { document.getElementById('start').style.display = 'none'; document.body.classList.add('in'); });
await page.evaluate(() => { window.__dbg.env.setMode('sol'); });
const alvos = JSON.parse(process.argv[6] || '[["moto",4,1.6,0]]');
// câmera na frente do veículo (ou de lado), olhando para ele: [modelo, distância à frente, altura, deslocamento lateral]
for (const [nome, df, alt, lat] of alvos){
  const ok = await page.evaluate(([nome, df, alt, lat]) => { const L = window.__dbg.life, k = L.cars.modelos.findIndex((m) => m.id.includes(nome)); L.congela = true; window.__frame(20, [0, 5, 0, 0, 0]);
    const c = L.vehicles.find((v) => v.model === k); if (!c) return 'sem veículo ' + nome; const px = c.x + c.dir * df, pz = c.z + lat, dx = c.x - px, dz = c.z - pz, d = Math.hypot(dx, dz), alvoY = nome === 'onibus' || nome === 'micro' ? 1.9 : 1.0;
    const ps = [px, alt, pz, Math.atan2(-dx, -dz), Math.atan2(alvoY - alt, d)]; for (let i = 0; i < 3; i++) window.__frame(20, ps); return 'ok dir ' + c.dir; }, [nome, df, alt, lat]);
  console.log(nome, ok); await page.screenshot({ path: path.join(dir, 'out', 'mot_' + nome + '_' + df + '_' + lat + '.png') });
}
await browser.close(); srv.close();
