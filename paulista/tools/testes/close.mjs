import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8781);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 720 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8781')) return route.continue(); return route.abort(); });
await page.addInitScript(() => { window.__STILL__ = true; });
await page.goto('http://localhost:8781/index.html?hud=0');
await page.waitForFunction(() => window.__ready === true, null, { timeout: 150000 });
await page.evaluate((m) => { document.getElementById('start').style.display = 'none'; document.body.classList.add('nohud'); document.querySelector('#tools [data-q="ultra"]').click(); window.__dbg.env.setMode(m); }, process.argv[2] || 'nublado');
for (const i of [8, 9, 10, 11, 12, 13, 14, 15]){
  await page.evaluate((i) => { const p = window.__dbg.life.peds[i]; window.__frame(7, [p.x + p.dir * 4, 1.6, p.z + .35, p.dir > 0 ? Math.PI / 2 : -Math.PI / 2, -.04]); const q = window.__dbg.life.peds[i]; window.__frame(7.05, [q.x + q.dir * 1.25, 1.58, q.z + .12, q.dir > 0 ? Math.PI / 2 : -Math.PI / 2, -.03]); }, i);
  await page.screenshot({ path: `out/close_${i}.png` });
}
await browser.close(); srv.close();
