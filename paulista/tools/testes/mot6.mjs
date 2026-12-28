// closes de frente e de trás de um modelo, para conferir emblemas: [modelo]
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', nomes = process.argv.slice(2);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8776);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 800, height: 500 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8776')) return route.continue(); return route.abort(); });
await page.addInitScript(() => { window.__STILL__ = true; });
await page.goto('http://localhost:8776/index.html'); await page.waitForFunction(() => window.__ready === true, null, { timeout: 240000 });
await page.evaluate(() => { document.querySelector('#tools [data-q="ultra"]').click(); document.getElementById('start').style.display = 'none'; document.body.classList.add('in', 'nohud'); window.__dbg.env.setMode('nublado'); window.__dbg.life.congela = true; });
const VISTAS = process.env.SO_LADO ? [['lado', .4, 1.2, -4.2]] : [['frente', 3.6, 1.15, -.5], ['tras', -3.6, 1.25, .5], ['lado', .4, 1.2, -4.2]];
for (const nome of nomes) for (const [rot, df, alt, lat] of VISTAS){
  await page.evaluate(([nome, df, alt, lat]) => { const L = window.__dbg.life, k = L.cars.modelos.findIndex((m) => m.id.includes(nome)); window.__frame(20, [0, 5, 0, 0, 0]); const c = L.vehicles.find((v) => v.model === k); c.col = 0xb9bdc2;
    if (Math.abs(lat) > 3){ lat = -(c.len * .78 + 1.6); df = c.len * .28; alt = .9 + c.len * .09; } const px = c.x + c.dir * df, pz = c.z + lat * c.dir, dx = c.x - px, dz = c.z - pz; const ps = [px, alt, pz, Math.atan2(-dx, -dz), Math.atan2(.85 - alt, Math.hypot(dx, dz))]; for (let i = 0; i < 3; i++) window.__frame(20, ps); }, [nome, df, alt, lat]);
  await page.screenshot({ path: path.join(dir, 'out', 'car_' + nome + '_' + rot + '.png') }); }
await browser.close(); srv.close();
