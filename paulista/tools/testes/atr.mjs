// Teste da v43: boneco físico na avenida. ?teste=atropelo: um carro vem sozinho e atinge um adulto parado; a pessoa vira o boneco de 15 peças com tônus.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8798, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1171, height: 741 } }); const erros = [];
page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' && !t.includes('ERR_FAILED')) || /boneco físico não nasceu/.test(t)){ erros.push(t.slice(0, 300)); console.log('[error]', t.slice(0, 500)); } });
page.on('pageerror', (e) => { erros.push(e.message); console.log('[pageerror]', e.message); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
const R = {}, ok = (nome, cond, det) => { R[nome] = { passou: !!cond, ...det }; console.log(cond ? 'OK  ' : 'FALHOU', nome, JSON.stringify(det)); };
await page.goto(`http://localhost:${porta}/index.html?teste=atropelo&modo=sol&hora=15&q=med&mouse=livre&res=80&hud=0`);
await page.waitForFunction(() => window.__atropelo && window.__dirigir && window.__dirigir.d.ativo, null, { timeout: 110000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 60) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]);
await E(() => window.__dirigir.d.demo(3.4));
let nasceu = null; for (let k = 0; k < 80 && nasceu === null; k++){ await anda(6); const q = await E(() => ({ n: window.__dirigir.d.bonecosFeitos, kmh: window.__dirigir.d.estado.v * 3.6 })); if (q.n > 0) nasceu = { aosS: +(k * .1 + .1).toFixed(1), carroKmh: +q.kmh.toFixed(0) }; }
const b0 = await E(() => { const d = window.__dirigir.d, b = d.bonecos[0], L = window.__dbg.life; return b ? { pessoa: b.i, esperada: window.__atropelo.quem, marcada: !!L.peds[b.i].boneco, kmhDaBatida: +b.kmh.toFixed(0), forte: b.forte } : null; });
ok('a pessoa parada na frente do carro virou boneco físico', nasceu && b0 && b0.pessoa === b0.esperada && b0.marcada, { ...nasceu, ...b0 });
await anda(8); await page.waitForTimeout(700); await page.screenshot({ path: 'out/atr_1_voando.png' });
let vMax = 0, parouEm = null, pior = 0, qual = ''; for (let k = 0; k < 90; k++){ await anda(6); const q = await E(() => { const b = window.__dirigir.d.bonecos[0]; return b ? { v: b.v, parado: b.parado, ex: b.excesso } : null; }); if (!q){ if (parouEm === null) parouEm = +(k * .1 + .4).toFixed(1); break; } vMax = Math.max(vMax, q.v); if (q.ex && q.ex.pior > pior){ pior = q.ex.pior; qual = q.ex.qual; } if (q.parado && parouEm === null) parouEm = +(k * .1 + .4).toFixed(1); }
const b1 = await E(() => { const d = window.__dirigir.d; return { menorAlturaDePecaM: +d.piorY.toFixed(3), fisicaMs: +d.passoMs.toFixed(2), peleMs: +d.bonecoMs.toFixed(3), bonecosAgora: d.bonecos.length }; });
ok('não atravessa o chão (menor altura do centro de uma peça, em m)', b1.menorAlturaDePecaM > -.02, b1);
ok('para em menos de 9 s', parouEm !== null && parouEm <= 9, { parouEmS: parouEm, maiorVelocidadeDePecaMs: +vMax.toFixed(1) });
ok('juntas: pior excesso além do limite, em graus', pior <= 25, { piorGraus: +pior.toFixed(1), junta: qual });
await page.waitForTimeout(2500); await page.screenshot({ path: 'out/atr_2_parado.png' });
await anda(60 * 9); const fim = await E(() => { const L = window.__dbg.life, p = L.peds[window.__atropelo.quem], d = window.__dirigir.d; return { boneco: !!p.boneco, deitado: +(p.cai || 0).toFixed(2), noChaoAinda: p.caiT > 0, bonecosAgora: d.bonecos.length, x: +p.x.toFixed(1), z: +p.z.toFixed(1) }; });
ok('depois: a pessoa levantou (pancada fraca) ou continua no chão como boneco (pancada forte)', (!fim.boneco && fim.deitado < .05) || (b0 && b0.forte), { ...fim, forte: b0 && b0.forte });
ok('nenhum erro na página', erros.length === 0, { erros });
fs.writeFileSync('out/atr.json', JSON.stringify(R, null, 1)); console.log(Object.values(R).filter((r) => r.passou).length + ' de ' + Object.keys(R).length + ' passaram');
await browser.close(); srv.close();
