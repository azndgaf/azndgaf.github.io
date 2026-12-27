import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8796, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
for (const id of process.argv.slice(2)){ const page = await browser.newPage({ viewport: { width: 760, height: 430 } }); page.on('pageerror', (e) => console.log('[pageerror]', e.message));
  await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/); if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
  await page.goto(`http://localhost:${porta}/index.html?carro=${id}&parte=geral&estado=limpo&entrar=1&modo=sol&hora=15&q=med&hud=0&mouse=livre&res=100`); await page.waitForFunction(() => window.__dbg && window.__dbg.life.cars, null, { timeout: 90000 }); await page.waitForTimeout(6000);
  console.log(id, await page.evaluate((id) => { const L = window.__dbg.life, k = L.cars.modelos.findIndex((m) => m.id.includes(id)), c = L.vehicles.find((v) => v.model === k && Math.abs(v.x) < 260) || L.vehicles.find((v) => v.model === k); return c ? { dir: c.dir, x: +c.x.toFixed(1), z: +c.z.toFixed(1) } : null; }, id));
  await page.screenshot({ path: `out/foto_${id}.png` }); await page.close(); }
await browser.close(); srv.close();
