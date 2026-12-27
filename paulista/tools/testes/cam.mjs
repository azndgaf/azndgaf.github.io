// Teste da v41: batida entre carros com peso, motorista que freia e volta para a faixa, amassado, trânsito que contorna, pessoas que fogem e caem.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8795, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 960, height: 540 } }); const erros = [];
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED')){ erros.push(t.slice(0, 300)); console.log('[error]', t.slice(0, 500)); } });
page.on('pageerror', (e) => { erros.push(e.message); console.log('[pageerror]', e.message); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
const R = {}, ok = (nome, cond, det) => { R[nome] = { passou: !!cond, ...det }; console.log(cond ? 'OK  ' : 'FALHOU', nome, JSON.stringify(det)); };
await page.goto(`http://localhost:${porta}/index.html?teste=dirigir&modo=sol&hora=15&q=med&mouse=livre&res=80&hud=0`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.cars && window.__dirigir && window.__dirigir.d.pronto && window.__dirigir.d.ativo, null, { timeout: 100000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 60) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]), tecla = (k, on) => E(([k, on]) => window.__dirigir.tecla(k, on), [k, on]);
ok('o endereço de teste entra direto, sem a tela inicial', await E(() => getComputedStyle(document.getElementById('start')).display === 'none'), {});
await anda(30); await page.keyboard.press('KeyF'); await anda(5);

const fora = () => E(() => { const cam = window.__dbg.camera || window.__cam, d = window.__dirigir.d; return null; });
const mede = () => E(async () => { const { boxes, trees } = await import(document.querySelector('script[src*="main.js"]') ? './js/shared.js' : './js/shared.js'); const c = window.__camPos(); let dentro = 0; for (const b of boxes) if (b[4] > .9 && c.x > b[0] && c.x < b[1] && c.z > b[2] && c.z < b[3] && c.y < b[4] && c.y > (b[5] || 0)) dentro++; for (const t of trees) if (Math.hypot(c.x - t[0], c.z - t[1]) < .24) dentro++; return { dentro, curta: window.__dirigir.d.camCurta, finita: Number.isFinite(c.x + c.y + c.z) }; });
const casos = await E(async () => { const { boxes, trees } = await import('./js/shared.js'); const out = [], livre = (x, z) => !boxes.some((b) => (b[5] || 0) < 3 && b[4] > .5 && x > b[0] - 2.6 && x < b[1] + 2.6 && z > b[2] - 2.6 && z < b[3] + 2.6) && !trees.some((t) => Math.hypot(x - t[0], z - t[1]) < 2.7), conta = {};
  const poe = (tipo, x, z, y) => { if (livre(x, z) && Math.abs(x) < 300 && z > -105 && z < 55 && (conta[tipo] = (conta[tipo] || 0) + 1) <= 6) out.push([tipo, x, z, y]); };
  for (const b of boxes){ if (b[4] < 8 || (b[5] || 0) > 1 || b[1] - b[0] < 6) continue; const x = (b[0] + b[1]) / 2; poe('predio', x, b[2] - 2.9, Math.PI / 2); poe('predio', x, b[3] + 2.9, -Math.PI / 2); }
  for (const t of trees){ poe('tronco', t[0], t[1] - 3, Math.PI / 2); poe('tronco', t[0], t[1] + 3, -Math.PI / 2); } window.__arv = [trees.length, trees.filter((t) => Math.abs(t[1]) < 21).length]; return out; });
console.log('OK   árvores [todas, a menos de 21 m do eixo]', JSON.stringify(await E(() => window.__arv)));
let dentroT = 0, n = 0, curtos = 0, finita = true; const minimos = {};
for (const [tipo, x, z, y] of casos){ await E(([x, z, y]) => { const d = window.__dirigir.d; d.estaciona(d.meu, x, z, y); }, [x, z, y]); let mn = 1; for (let k = 0; k < 12; k++){ await anda(6); const r = await mede(); n++; dentroT += r.dentro; finita = finita && r.finita; mn = Math.min(mn, r.curta); } if (mn < .95) curtos++; (minimos[tipo] = minimos[tipo] || []).push(+mn.toFixed(2)); if (tipo === 'predio' && minimos.predio.length === 1){ await page.waitForTimeout(1500); await page.screenshot({ path: 'out/cam_predio.png' }); } if (tipo === 'tronco' && minimos.tronco.length === 1){ await page.waitForTimeout(1500); await page.screenshot({ path: 'out/cam_tronco.png' }); } }
ok('câmera de trás nunca dentro de prédio nem tronco', dentroT === 0 && finita && curtos >= 6, { casos: casos.length, amostras: n, dentro: dentroT, encurtouEm: curtos, fracaoMinima: minimos });
// volta ao comprimento normal em pista livre
await E(() => { const d = window.__dirigir.d; d.estaciona(d.meu, 0, 6.4, 0); }); await anda(150); const liv = await mede(); ok('em pista livre a câmera volta à distância normal', liv.curta > .97, liv);
ok('nenhum erro na página', erros.length === 0, { erros }); await browser.close(); srv.close();
