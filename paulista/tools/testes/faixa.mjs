// Conta as mudanças de faixa no laço real e fotografa um carro no meio de uma, de cima
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8772);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 960, height: 540 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8772')) return route.continue(); return route.abort(); });
await page.addInitScript(() => { window.__STILL__ = true; });
await page.goto('http://localhost:8772/index.html');
await page.waitForFunction(() => window.__ready === true, null, { timeout: 240000 });
await page.evaluate(() => { document.querySelector('#tools [data-q="ultra"]').click(); document.getElementById('start').style.display = 'none'; document.body.classList.add('in'); window.__dbg.env.setMode('sol'); });
// simula 90 s de trânsito em passos de 1/30 s (sem desenhar) e registra
const r = await page.evaluate(() => { const L = window.__dbg.life, cam = { position: { x: 0, y: 5, z: 0 } }; const det = []; let mud = 0, maxRumo = 0, maxEst = 0, colis = 0, foto = null; const antes = new Map(L.vehicles.map((v) => [v, v.lane]));
  for (let k = 0; k < 2700; k++){ L.update(1 / 30, 20 + k / 30, window.__dbg.scene.getObjectByProperty('isCamera', true) || { position: new window.__dbg.THREE.Vector3(0, 5, 0), projectionMatrix: new window.__dbg.THREE.Matrix4(), matrixWorldInverse: new window.__dbg.THREE.Matrix4() });
    for (const v of L.vehicles){ if (v.lane !== antes.get(v)){ mud++; antes.set(v, v.lane); } maxRumo = Math.max(maxRumo, Math.abs(v.rumo || 0)); maxEst = Math.max(maxEst, Math.abs(v.steer || 0)); }
    if (k % 30 === 0){ const vs = L.vehicles; for (let i = 0; i < vs.length; i++) for (let j = i + 1; j < vs.length; j++){ const a = vs[i], b = vs[j]; if (a.type !== 4 && b.type !== 4 && a.dir === b.dir && Math.abs(a.z - b.z) < 1.5 && Math.abs(a.x - b.x) < (a.len + b.len) / 2 - .3){ colis++; if (det.length < 4) det.push([k, a.type, b.type, a.lane, b.lane, +a.z.toFixed(2), +b.z.toFixed(2), +(a.x - b.x).toFixed(2), a.zAlvo !== undefined, b.zAlvo !== undefined, +a.v.toFixed(1), +b.v.toFixed(1)]); } } } }
  for (let k = 2700; k < 6000 && !foto; k++){ L.update(1 / 30, 20 + k / 30, { position: new window.__dbg.THREE.Vector3(0, 5, 0), projectionMatrix: new window.__dbg.THREE.Matrix4(), matrixWorldInverse: new window.__dbg.THREE.Matrix4() }); for (const v of L.vehicles) if (v.zAlvo !== undefined && Math.abs(v.vlat || 0) > .9 && v.type < 3 && v.v < 9){ foto = { x: v.x, z: v.z, dir: v.dir, t: 20 + k / 30 }; break; } }
  return { mudancas: mud, rumoMaxGraus: +(maxRumo * 57.3).toFixed(1), estercoMaxGraus: +(maxEst * 57.3).toFixed(1), sobreposicoesEm90s: colis, det, foto }; });
console.log(JSON.stringify(r));
if (r.foto){ const f = r.foto; await page.evaluate((f) => { window.__dbg.life.congela = true; const ps = [f.x + f.dir * 5.5, 2.6, f.z - 2.2, Math.atan2(f.dir * 5.5, -2.2), -.32]; for (let i = 0; i < 3; i++) window.__frame(f.t, ps); }, f); await page.screenshot({ path: path.join(dir, 'out', 'faixa.png') }); }
await browser.close(); srv.close();
