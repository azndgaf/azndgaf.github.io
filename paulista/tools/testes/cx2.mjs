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
const r = await page.evaluate(async () => { const src = [...document.querySelectorAll('script[type=module]')].map((s) => s.src)[0] || '', v = (src.match(/\?v=\d+/) || [''])[0]; const S = await import('/js/shared.js' + v); const d = window.__dbg, L = d.life, cam = d.composer.passes[0].camera, P = L.peds;
  const bs = S.boxes.filter((b) => (b[5] || 0) <= 2 && b[4] >= .8); let t = 2000, dentro = 0, am = 0; const quem = {}, zs = [1e9, -1e9];
  for (let s = 0; s < 3600; s++){ t += 1 / 60; L.update(1 / 60, t, cam); if (s % 30 || s < 600) continue; am++; const n = L.pessoasNaRua;
    for (let i = 0; i < n; i++){ const p = P[i], a = Math.abs(p.z); if (p.v > 0){ if (a < zs[0]) zs[0] = a; if (a > zs[1]) zs[1] = a; } for (const b of bs) if (p.x > b[0] + .1 && p.x < b[1] - .1 && p.z > b[2] + .1 && p.z < b[3] - .1){ dentro++; const k = b.slice(0, 4).map((v) => Math.round(v)).join(','); quem[k] = (quem[k] || 0) + 1; break; } } }
  const c = L.corredor, est = c ? [0, 1].map((l) => { let lo = 0, hi = 99, ilhas = 0, menor = 99; for (let k = 50; k < 650; k++){ lo = Math.max(lo, c.cLo[l][k]); hi = Math.min(hi, c.zMax[l][k]); if (c.iB[l][k]) ilhas++; const larg = c.zMax[l][k] - Math.max(c.cLo[l][k], 16.2) - (c.iB[l][k] ? c.iB[l][k] - c.iA[l][k] : 0); if (larg < menor) menor = larg; } return { maiorChao: +lo.toFixed(1), menorTeto: +hi.toFixed(1), metrosComIlha: ilhas, menorLarguraLivre: +menor.toFixed(1) }; }) : null;
  const fim = []; { const n = L.pessoasNaRua; for (let i = 0; i < n; i++){ const p = P[i]; for (const b of bs) if (p.x > b[0] + .1 && p.x < b[1] - .1 && p.z > b[2] + .1 && p.z < b[3] - .1){ fim.push([i, +p.x.toFixed(1), +p.z.toFixed(2), +p.v.toFixed(2), p.z0 === undefined ? null : +p.z0.toFixed(2), p.vendedor ? 'ambulante' : '', p.espera ? 'espera' : '', p.lider !== undefined ? 'segue' : '']); break; } } }
  const dbg = fim.filter((f) => f[7] === 'segue').map((f) => { const q = P[P[f[0]].lider], k = Math.round(q.x) + 350, l = q.z > 0 ? 1 : 0; return { lider: P[f[0]].lider, x: +q.x.toFixed(1), z: +q.z.toFixed(2), z0: +q.z0.toFixed(2), dir: q.dir, seg: q.seg, zMax: [c.zMax[l][k], c.zMax[l][k + 2 * q.dir], c.zMax[l][k + 4 * q.dir]].map((v) => +v.toFixed(2)), cLo: +c.cLo[l][k].toFixed(2), iA: +c.iA[l][k].toFixed(2), iB: +c.iB[l][k].toFixed(2) }; });
  return { dbg, noFim: fim, pessoas: L.pessoasNaRua, amostras: am, vezesDentroDeObstaculo: dentro, onde: quem, faixaUsada: zs.map((v) => +v.toFixed(2)), corredor: est }; });
console.log(JSON.stringify(r));
await browser.close(); srv.close();
