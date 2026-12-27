// Medição no modo real (sem __STILL__): o laço do jogo rodando, como no PC do testador. Conta chamadas e triângulos por passada.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', url = process.argv[2] || 'index.html?x=-20&z=7&modo=noite', W = +(process.argv[3] || 1280), H = +(process.argv[4] || 720), espera = +(process.argv[5] || 6000);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8766);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: W, height: H } });
page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' || m.type() === 'warning') && !t.includes('ReadPixels') && !t.includes('ERR_FAILED') && !t.includes('GPU stall')) console.log('[' + m.type() + ']', t.slice(0, 600)); });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8766')) return route.continue(); return route.abort(); });
const t0 = Date.now(); await page.goto('http://localhost:8766/' + url);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 240000 }); console.log('pronto em', Date.now() - t0, 'ms');
await page.evaluate(() => { document.querySelector('#tools [data-q="ultra"]').click(); const g = document.getElementById('go'); if (g) g.click(); });
await page.waitForTimeout(espera);
await page.evaluate(() => { const r = window.__dbg.renderer, base = r.render.bind(r); window.__pass = []; r.render = function (s, c){ const a = r.info.render.calls, t = r.info.render.triangles; const nivel = (window.__niv = (window.__niv || 0) + 1); const idx = window.__pass.push(null) - 1; base(s, c); window.__niv--; window.__pass[idx] = [nivel, r.info.render.calls - a, r.info.render.triangles - t, c.isOrthographicCamera ? 'orto' : 'persp']; }; });
await page.waitForTimeout(1500);
const passes = await page.evaluate(() => new Promise((ok) => requestAnimationFrame(() => { window.__pass = []; requestAnimationFrame(() => ok(window.__pass.slice())); })));
const det = await page.evaluate(() => new Promise((ok) => { const d = window.__dbg, r = d.renderer, gl = r.getContext(), sai = {}; let atual = null, niv = 0;
  const rb = r.renderBufferDirect.bind(r); r.renderBufferDirect = function (cam, sc, geo, mat, obj, grp){ const a = r.info.render.calls, t = r.info.render.triangles; rb(cam, sc, geo, mat, obj, grp); const k = (window.__niv >= 2 ? 'reflexo/' : 'principal/') + (obj.userData.part || (obj.isSkinnedMesh ? 'pele' : obj.isInstancedMesh ? 'instancias' : 'outros')); const e = sai[k] || (sai[k] = [0, 0]); e[0] += r.info.render.calls - a; e[1] += r.info.render.triangles - t; };
  requestAnimationFrame(() => { for (const k in sai) delete sai[k]; requestAnimationFrame(() => { r.renderBufferDirect = rb; ok(sai); }); }); }));
console.log('por parte [chamadas, triângulos]:', JSON.stringify(det));
console.log('passadas [nível, chamadas, triângulos]:', JSON.stringify(passes.filter((p) => p && p[1] > 2)));
console.log(JSON.stringify(await page.evaluate(() => { const d = window.__dbg, r = d.renderer, P = d.life.people;
  // separa as passadas: conta as chamadas de cada renderer.render do quadro
  const o = { total: [r.info.render.calls, r.info.render.triangles], pessoas: P ? { ...P.stats, retratos: P.assado } : null, grupos: P ? P.groups.filter((g) => g.n).length + ' de ' + P.groups.length : null, malhasPele: 0, trisPele: 0 };
  if (P) for (const g of P.groups) for (const m of g.meshes){ if (m.count){ o.malhasPele++; o.trisPele += m.count * (m.geometry.index ? m.geometry.index.count : m.geometry.attributes.position.count) / 3; } }
  o.carros = d.life.cars ? d.life.cars.stats() : null; o.cam = [d.renderer.domElement.width, d.renderer.domElement.height]; return o; })));
if (process.argv[6]) await page.screenshot({ path: path.join(dir, 'out', process.argv[6]) });
await browser.close(); srv.close();
