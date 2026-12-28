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
// arrancada com o passo de 45 quadros por segundo (recado DE): 4 s de W na travessa livre
await E(() => { const L = window.__dbg.life; L.congela = true; for (const c of L.vehicles) if (!c.fora && Math.abs(c.x + 54) < 60) c.x += c.dir > 0 ? 130 : -130; });      // cruzamento livre: aqui se mede a arrancada
await tecla('KeyW', true); await anda(180, 1 / 45); let a = await E(() => { const d = window.__dirigir.d; return { kmh: +(d.estado.v * 3.6).toFixed(1), z: +d.meu.z.toFixed(1), marcha: d.estado.marcha }; }); await tecla('KeyW', false); await E(() => { window.__dbg.life.congela = false; });
ok('arrancada com quadros de 1/45 s: 4 s de W', a.kmh > 25, { kmh: a.kmh, andouM: +(a.z + 27).toFixed(1), marcha: a.marcha, batidas: await E(() => window.__dirigir.d.batidas) });
// batida por trás: põe o meu carro 22 m atrás de um carro do trânsito, na mesma faixa, e acelera
const prep = await E(() => { const L = window.__dbg.life, d = window.__dirigir.d, me = d.meu, o = L.vehicles.filter((c) => !c.fora && L.cars.modelos[c.model].tipo < 3 && c.zAlvo === undefined && Math.abs(c.x) < 150 && c.v > 2).sort((p, q) => q.v - p.v).pop(); if (!o) return null;
  window.__o = o; o.espera = 99; d.estaciona(me, o.x - o.dir * 22, o.z, o.dir > 0 ? 0 : Math.PI); return { alvo: L.cars.modelos[o.model].id, vAlvoKmh: +(o.v * 3.6).toFixed(0), x: +o.x.toFixed(1), z: +o.z.toFixed(1) }; });
await tecla('KeyW', true); let conv = null, vAntes = null; for (let k = 0; k < 90 && !conv; k++){ await anda(6); const q = await E(() => ({ din: !!window.__o.din, v: window.__o.v, bat: window.__dirigir.d.batidas })); if (vAntes === null) vAntes = q.v; if (q.din) conv = { aosS: +(k * .1).toFixed(1) }; }
await anda(45); const b1 = await E(() => { const d = window.__dirigir.d, o = window.__o; return { batidas: d.batidas, maior: +d.maiorBatida.toFixed(1), vAlvoKmh: +(o.v * 3.6).toFixed(1), danoAlvo: o.dano && o.dano.map((v) => +v.toFixed(2)), danoMeu: d.meu.dano && d.meu.dano.map((v) => +v.toFixed(2)), pisca: !!o.pisca, estado: (d.batidos.find((m) => m.c === o) || {}).estado, meuKmh: +(d.estado.v * 3.6).toFixed(1) }; });
ok('o carro da frente vira corpo com peso antes do toque e a batida acontece', conv && b1.batidas >= 1, { ...prep, ...conv, ...b1 });
ok('amassado marcado nos dois carros (ponto x, z, fundura, raio)', b1.danoAlvo && b1.danoMeu && b1.danoAlvo[0] < 0 && b1.danoMeu[0] > 0, { atingidoAtras: b1.danoAlvo, meuNaFrente: b1.danoMeu });
await tecla('KeyW', false); await page.waitForTimeout(1500); await page.screenshot({ path: 'out/dir3_batida.png' });
// freia, e deixa passar 14 s: o atingido para, pisca e volta para a faixa (ou fica parado se saiu torto)
await tecla('Space', true); await anda(120); await tecla('Space', false); await E(() => { const d = window.__dirigir.d; d.estaciona(d.meu, d.meu.x - 30 * (window.__o.dir || 1), d.meu.z, d.meu.yawF); }); await anda(60 * 14);
const b2 = await E(() => { const o = window.__o, d = window.__dirigir.d; return { fora: !!o.fora, din: !!o.din, kmh: +(o.v * 3.6).toFixed(1), z: +o.z.toFixed(1), y: o.yF, batidosAgora: d.batidos.length, estado: (d.batidos.find((m) => m.c === o) || {}).estado }; });
ok('depois de 14 s o atingido voltou para o trânsito ou ficou parado de pisca-alerta', (!b2.fora && !b2.din) || b2.estado === 'batido', b2);
// carro largado na faixa: o trânsito contorna
await page.keyboard.press('KeyF'); await anda(60 * 60); const tr = await E(() => { const L = window.__dbg.life, me = window.__dirigir.d.meu, v = L.vehicles.filter((c) => !c.fora); return { contornaram: L.desvios, andando: v.filter((c) => c.v > 2).length, de: v.length, presosAtras: v.filter((c) => c.atrasDe === me && c.v < .5).length, meuZ: +me.z.toFixed(1) }; });
ok('60 s (um ciclo inteiro do semáforo) com o meu carro largado na faixa: o trânsito segue contornando', tr.contornaram >= 1 && tr.presosAtras <= 2, tr);
// pessoas: carro na calçada, no meio de quem anda
await page.keyboard.press('KeyF'); await anda(3);
const pp = await E(() => { const L = window.__dbg.life, d = window.__dirigir.d; if (!d.dirigindo) window.__dirigir.entra(d.meu); d.estaciona(d.meu, -150, 19.4, 0); return { dirigindo: d.dirigindo, antes: [L.atropelados, L.fugas] }; });
await tecla('KeyW', true); await anda(60 * 7); await tecla('KeyW', false); await page.waitForTimeout(1500); await page.screenshot({ path: 'out/dir3_calcada.png' });
const p1 = await E(() => { const L = window.__dbg.life, d = window.__dirigir.d; return { derrubadas: L.atropelados, fugiram: L.fugas, noChao: L.caidos, x: +d.meu.x.toFixed(0), kmh: +(d.estado.v * 3.6).toFixed(0), crianca: L.peds.filter((p) => p.crianca && p.caiT > 0).length }; });
ok('na calçada: gente foge do carro e quem é atingido cai; nenhuma criança no chão', p1.fugiram > 0 && p1.derrubadas > 0 && p1.crianca === 0, { ...pp, ...p1 });
await tecla('Space', true); await anda(60 * 3); await tecla('ArrowLeft', true); await anda(126); await tecla('ArrowLeft', false); await anda(2); await page.setViewportSize({ width: 1171, height: 741 }); await page.waitForTimeout(2500); await page.screenshot({ path: 'out/dir3_caidos.png' }); await page.setViewportSize({ width: 960, height: 540 });
await anda(60 * 19); await tecla('Space', false); const p2 = await E(() => { const L = window.__dbg.life; return { noChao: L.caidos, derrubadas: L.atropelados }; });
ok('22 s depois: quem levou pancada fraca levantou (só fica no chão quem foi atingido acima de 32 km/h)', p2.noChao < p1.noChao || p1.noChao === 0, p2);
// recado DG: nenhum carro do trânsito anda contra a própria frente (30 amostras de 0,5 s)
{ let contra = 0, vistos = 0; for (let k = 0; k < 30; k++){ const x0 = await E(() => window.__dbg.life.vehicles.map((c) => c.fora ? null : c.x)); await anda(30); const r = await E((x0) => { const L = window.__dbg.life; let contra = 0, n = 0; L.vehicles.forEach((c, i) => { if (c.fora || x0[i] === null) return; const d = c.x - x0[i]; if (Math.abs(d) > 100) return; n++; if (d * c.dir < -.02) contra++; }); return [contra, n]; }, x0); contra += r[0]; vistos += r[1]; }
  ok('nenhum carro do trânsito anda de ré (deslocamento contra a própria frente)', contra === 0 && vistos > 300, { amostras: vistos, contra }); }
ok('nenhum erro na página', erros.length === 0, { erros });
fs.writeFileSync('out/dir3.json', JSON.stringify(R, null, 1)); console.log(Object.values(R).filter((r) => r.passou).length + ' de ' + Object.keys(R).length + ' passaram');
await browser.close(); srv.close();
