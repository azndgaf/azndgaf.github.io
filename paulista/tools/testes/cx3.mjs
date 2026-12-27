// Quem fica travado na calçada: pessoas que andam (v > 0) e avançaram menos de 1 m em 15 s simulados
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', porta = 9100 + Math.floor(Math.random() * 90), hora = process.argv[3] || '15';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 400 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&modo=sol&hora=${hora}&x=-150&z=19.4&yaw=90&mouse=livre&res=50`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 400000 }); await page.waitForTimeout(2000);
const r = await page.evaluate(() => { const d = window.__dbg, L = d.life, cam = d.composer.passes[0].camera, P = L.peds; let t = 3000; const saida = [];
  const anda = (x0, x1, dir) => { let dx = (x1 - x0) * dir; if (dx < -300) dx += 600; return dx; };
  for (let rod = 0; rod < 8; rod++){ const n = L.pessoasNaRua, x0 = P.slice(0, n).map((p) => p.x); for (let s = 0; s < 900; s++){ t += 1 / 60; L.update(1 / 60, t, cam); }
    const tr = []; let vm = 0, nv = 0; for (let i = 0; i < n; i++){ const p = P[i]; if (p.v === 0) continue; const a = anda(x0[i], p.x, p.dir); vm += a / 15; nv++; if (a < 1) tr.push([i, +p.x.toFixed(1), +p.z.toFixed(2), p.dir, p.espera ? 'espera' : '', p.lider !== undefined ? 'segue' : '']); }
    saida.push({ aos: (rod + 1) * 15 + ' s', travados: tr.length, velocidadeMedia: +(vm / nv).toFixed(2), ex: tr.slice(0, 5) }); }
  return saida; });
for (const l of r) console.log(JSON.stringify(l));
await browser.close(); srv.close();
