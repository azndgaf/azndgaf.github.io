// Quantas vezes uma pessoa fica dentro de um obstáculo da calçada (entrada do metrô, abrigo, estação de bicicletas, prédio), em 60 s simulados
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', porta = 9000 + Math.floor(Math.random() * 90);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 400 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&modo=sol&hora=15&x=-150&z=19.4&yaw=90&mouse=livre&res=50`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 400000 }); await page.waitForTimeout(2000);
const r = await page.evaluate(() => { const d = window.__dbg, L = d.life, cam = d.composer.passes[0].camera, P = L.peds, q = P[355]; let t = 2000; const tr = []; for (let s = 0; s < 3600; s++){ t += 1 / 60; L.update(1 / 60, t, cam); if (s % 20 === 0 && q.x > -182 && q.x < -160) tr.push([+q.x.toFixed(1), +q.z.toFixed(2), +(q.vz || 0).toFixed(2), q.espera ? 1 : 0]); } return tr; });
console.log(JSON.stringify(r));
await browser.close(); srv.close();
