// Diagnóstico: de que tipo são os casos de uma pessoa dentro da outra que sobram
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', porta = 8880 + Math.floor(Math.random() * 100), hora = process.argv[3] || '15';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 400 }, deviceScaleFactor: 1 });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&modo=sol&hora=${hora}&x=-150&z=19.4&yaw=90&mouse=livre&res=50`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 400000 });
await page.waitForTimeout(2500);
const r = await page.evaluate(() => { const d = window.__dbg, L = d.life, cam = d.composer.passes[0].camera, P = L.peds; if (L.jogador) L.jogador.on = false; let t = 1000; const tipos = {}, pares = new Set(); let amostras = 0, total = 0, desv = 0; const ex = [];
  for (let s = 0; s < 5400; s++){ t += 1 / 60; L.update(1 / 60, t, cam); if (s % 6 || s < 600) continue; amostras++; const n = L.pessoasNaRua; desv += L.desviando || 0;
    const idx = [...Array(n).keys()].sort((a, b) => P[a].x - P[b].x);
    for (let a = 0; a < n; a++){ const p = P[idx[a]]; if (Math.abs(p.x - cam.position.x) > 60) continue; for (let b = a + 1; b < n; b++){ const o = P[idx[b]]; if (o.x - p.x > .3) break; if ((o.z > 0) !== (p.z > 0)) continue; const dz = Math.abs(o.z - p.z); if (dz > .38) continue;
        if (p.lider === idx[b] || o.lider === idx[a]) continue; if (p.v === 0 && o.v === 0) continue; total++;
        const seg = (q) => q.lider !== undefined, k = (p.v === 0 || o.v === 0) ? 'com parado' : (seg(p) || seg(o)) ? 'com quem anda em dupla (o de trás)' : p.dir !== o.dir ? 'de frente' : 'mesmo sentido';
        tipos[k] = (tipos[k] || 0) + 1; const id = idx[a] * 1000 + idx[b]; if (!pares.has(id)){ pares.add(id); if (ex.length < 6 && k !== 'com parado') ex.push([k, +p.x.toFixed(1), +p.z.toFixed(2), +o.z.toFixed(2), +p.v.toFixed(2), +o.v.toFixed(2)]); } } } }
  return { pessoas: L.pessoasNaRua, amostras, total, pares: pares.size, tipos, desviandoEmMedia: +(desv / amostras).toFixed(1), ex }; });
console.log(JSON.stringify(r));
await browser.close(); srv.close();
