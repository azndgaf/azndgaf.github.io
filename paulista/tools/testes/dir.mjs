// Teste do dirigir (v40): abre ?teste=dirigir, entra no carro, acelera, vira, freia, bate, sai, pega um carro do trânsito. Fotos em out/dir_*.png.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', porta = 8793, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 960, height: 540 } }); const erros = [];
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED')){ erros.push(t.slice(0, 300)); console.log('[error]', t.slice(0, 400)); } });
page.on('pageerror', (e) => { erros.push(e.message); console.log('[pageerror]', e.message); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
const out = path.join('/home/claude/paulista', 'out'); fs.mkdirSync(out, { recursive: true });
const R = {}, ok = (nome, cond, det) => { R[nome] = { passou: !!cond, ...det }; console.log(cond ? 'OK  ' : 'FALHOU', nome, JSON.stringify(det)); };
await page.goto(`http://localhost:${porta}/index.html?teste=dirigir&entrar=1&modo=sol&hora=15&q=low&mouse=livre&res=60`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.cars && window.__dirigir && window.__dirigir.d.pronto && window.__dirigir.d.ativo, null, { timeout: 100000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 60) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]);
const est = () => E(() => { const d = window.__dirigir.d, e = d.estado, c = d.meu; return { dirigindo: d.dirigindo, x: +c.x.toFixed(2), y: +c.yF.toFixed(3), z: +c.z.toFixed(2), kmh: +(e.v * 3.6).toFixed(1), marcha: e.marcha, rpm: Math.round(e.rpm), rumo: +(c.yawF * 57.2958).toFixed(1), giro: c.rod4.map((v) => +v.toFixed(2)), sus: c.sus4.map((v) => +(v * 100).toFixed(1)), esterco: +(c.steer * 57.2958).toFixed(1), chao: e.rodas.filter((r) => r.chao).length, cima: +e.cima.toFixed(3), P: window.__dirigir.P.map((v) => +v.toFixed(2)), modo: document.getElementById('stats').textContent.split(' · ')[0], veloc: getComputedStyle(document.getElementById('veloc')).display, dica: getComputedStyle(document.getElementById('dicaCarro')).display, ms: +d.passoMs.toFixed(3), parados: d.corposParados }; });
await anda(90); await page.waitForTimeout(1500); let e = await est();
ok('abre ao lado do carro parado, a pé, com a dica F', !e.dirigindo && e.dica === 'block' && Math.abs(e.kmh) < .5 && e.chao === 4, { carro: [e.x, e.z], jogador: e.P.slice(0, 3), dica: e.dica, kmh: e.kmh, rodasNoChao: e.chao, molasCm: e.sus, corposParados: e.parados });
await page.screenshot({ path: path.join(out, 'dir_1_ape.png') });
await page.keyboard.press('KeyF'); await anda(30); await page.waitForTimeout(1500); e = await est();
ok('F entra: modo Dirigindo, velocímetro na tela', e.dirigindo && e.modo === 'Dirigindo' && e.veloc === 'block', { modo: e.modo, veloc: e.veloc });
await page.screenshot({ path: path.join(out, 'dir_2_atras.png') });
// acelera 4 s reto (a travessa leva para a avenida, +z)
// cruzamento livre: aqui se mede acelerador e volante, não a batida (que tem teste próprio, dir3.mjs). O trânsito fica parado longe até o fim da curva
await E(() => { const L = window.__dbg.life; L.congela = true; for (const c of L.vehicles) if (!c.fora && Math.abs(c.x + 54) < 60) c.x += c.dir > 0 ? 130 : -130; });
const z0 = e.z; await E(() => window.__dirigir.tecla('KeyW', true)); await anda(240); let a = await est();
ok('W acelera para a frente', a.z - z0 > 8 && a.kmh > 20, { andouM: +(a.z - z0).toFixed(1), kmh: a.kmh, marcha: a.marcha, rpm: a.rpm, giroDasRodas: a.giro });
await page.waitForTimeout(1200); await page.screenshot({ path: path.join(out, 'dir_3_andando.png') });
// vira à direita (para +x? o carro aponta para +z; direita dele é -x) e confere o esterço e o rumo
await E(() => window.__dirigir.tecla('KeyD', true)); await anda(50); const b = await est(); await page.waitForTimeout(1200); await page.screenshot({ path: path.join(out, 'dir_4_curva.png') });
ok('D vira o volante para a direita e o carro muda de rumo para a direita', b.esterco < -3 && b.x < a.x, { estercoGraus: b.esterco, rumoAntes: a.rumo, rumoDepois: b.rumo, x: [a.x, b.x], z: [a.z, b.z], kmh: [a.kmh, b.kmh], batidas: await E(() => window.__dirigir.d.batidas) });
await E(() => { window.__dbg.life.congela = false; });
await E(() => { window.__dirigir.tecla('KeyD', false); window.__dirigir.tecla('KeyW', false); }); await anda(30); const v1 = (await est()).kmh; await E(() => window.__dirigir.tecla('KeyS', true)); let nq = 0, f = await est(); while (f.kmh > 2 && nq < 60){ await anda(6); nq++; f = await est(); }
ok('S freia até parar', f.kmh <= 2, { deKmh: v1, segundos: +(nq * .1).toFixed(1), kmh: f.kmh });
await anda(110); f = await est(); ok('S com o carro parado engata a ré', f.kmh < -3 && f.marcha < 0, { kmh: f.kmh, marcha: f.marcha });
await E(() => { window.__dirigir.tecla('KeyS', false); window.__dirigir.tecla('Space', true); }); await anda(150); f = await est(); await E(() => window.__dirigir.tecla('Space', false));
ok('Espaço (freio de mão) para o carro', Math.abs(f.kmh) < 1, { kmh: f.kmh });
// câmera do banco
await page.keyboard.press('KeyV'); await anda(20); await page.waitForTimeout(1500); await page.screenshot({ path: path.join(out, 'dir_5_banco.png') }); const cm = await E(() => window.__dirigir.d.camModo); ok('V leva a câmera para o banco', cm === 1, { camModo: cm }); await page.keyboard.press('KeyV');
// sair: só parado; o jogador aparece do lado esquerdo do carro, a pé
await page.keyboard.press('KeyF'); await anda(20); let s = await est(); const dx = s.P[0] - s.x, dz = s.P[2] - s.z, dist = Math.hypot(dx, dz);
ok('F sai: a pé, ao lado do carro', !s.dirigindo && s.modo === 'A pé' && dist > .9 && dist < 3.2, { modo: s.modo, distDoCarroM: +dist.toFixed(2), veloc: s.veloc });
await page.waitForTimeout(1200); await page.screenshot({ path: path.join(out, 'dir_6_saiu.png') });
// o carro largado fica parado e continua no mundo
await anda(240); let l = await est(); ok('carro largado fica onde está', Math.hypot(l.x - s.x, l.z - s.z) < .3, { moveuM: +Math.hypot(l.x - s.x, l.z - s.z).toFixed(2) });
// parede: volta para o carro, leva para a travessa e joga contra o prédio a 50 km/h
await page.keyboard.press('KeyF'); await anda(10);
const bate = await E(() => { const d = window.__dirigir.d, J = null; return d.dirigindo; }); 
await E(() => { window.__dirigir.tecla('KeyW', true); }); let pico = 0, xa = 0; for (let k = 0; k < 14; k++){ await anda(60); const q = await est(); pico = Math.max(pico, Math.abs(q.kmh)); if (!Number.isFinite(q.x) || q.y < -1 || q.y > 3){ xa = 1; break; } } await E(() => window.__dirigir.tecla('KeyW', false)); let w = await est();
ok('14 s de pé embaixo sem volante: o carro não atravessa nada, não afunda nem sai voando', !xa && Math.abs(w.x) < 341 && w.z > -113 && w.z < 64 && w.y > -.3 && w.y < 1.5, { pos: [w.x, w.y, w.z], picoKmh: +pico.toFixed(0), kmhNoFim: w.kmh, deRodasParaCima: w.cima });
await page.waitForTimeout(1200); await page.screenshot({ path: path.join(out, 'dir_7_depois.png') });
// trânsito: os outros carros continuam andando e o custo da física
// num ciclo inteiro do semáforo (50 s): uma amostra só podia cair no vermelho, com quase todos parados de propósito
const tr = await E(() => { const v = window.__dbg.life.vehicles, serie = []; let fora = 0; for (let k = 0; k < 10; k++){ window.__fala.passos(300); serie.push(v.filter((c) => !c.fora && c.v > 1).length); fora = Math.max(fora, v.filter((c) => c.fora).length); } return { total: v.length, andandoNoPico: Math.max(...serie), serie, fora }; }); ok('trânsito continua', tr.andandoNoPico > 20 && tr.fora >= 1, tr);
ok('custo da física por quadro (ms, nesta máquina sem placa)', w.ms < 4, { ms: w.ms, corposParados: w.parados });
// pegar um carro do trânsito na avenida: sai deste, vai até um carro de passeio que esteja andando e aperta F
await E(() => { window.__dirigir.tecla('KeyS', true); }); await anda(200); await E(() => window.__dirigir.tecla('KeyS', false)); await E(() => window.__dirigir.tecla('Space', true)); await anda(120); await E(() => window.__dirigir.tecla('Space', false)); await page.keyboard.press('KeyF'); await anda(5);
const alvo = await E(() => { const L = window.__dbg.life, meu = window.__dirigir.d.meu, v = L.vehicles.filter((c) => !c.fora && L.cars.modelos[c.model].tipo < 3 && c.v > 3 && Math.abs(c.x - meu.x) > 40); const c = v[0]; if (!c) return null; window.__fala.vai(c.x, c.z + (c.z > 0 ? 2.4 : -2.4), 0); window.__alvo = c; return { x: c.x, z: c.z, v: c.v, id: L.cars.modelos[c.model].id }; });
await page.keyboard.press('KeyF'); await anda(3); let t = await est(); const mesmo = await E(() => window.__dirigir.d.meu === window.__alvo);
ok('F ao lado de um carro andando no trânsito: assume o carro, na velocidade em que ele vinha', t.dirigindo && Math.abs(t.kmh) > 5, { modelo: alvo && alvo.id, kmhDoCarroAntes: alvo && +(alvo.v * 3.6).toFixed(0), kmhDepois: t.kmh });
// 3 s de W na avenida. Se o carro bater em outro no caminho, isso é trânsito, não defeito: anota e tenta com outro carro. Perder velocidade SEM batida reprova.
const tent = []; for (let k = 0; k < 4; k++){
  const b0 = await E(() => window.__dirigir.d.batidas), v0 = (await est()).kmh; await E(() => window.__dirigir.tecla('KeyW', true)); await anda(180); await E(() => window.__dirigir.tecla('KeyW', false)); t = await est();
  const bat = await E(() => window.__dirigir.d.batidas) - b0; tent.push({ de: v0, para: t.kmh, batidas: bat, y: t.y, pos: [t.x, t.z] }); if (!bat) break;
  await E(() => { const D = window.__dirigir, L = window.__dbg.life; D.sai(); window.__fala.passos(30); const meu = window.__alvo, v = L.vehicles.filter((c) => c !== meu && !c.fora && L.cars.modelos[c.model].tipo < 3 && c.v > 3 && Math.abs(c.x - meu.x) > 40)[0]; if (v){ window.__alvo = v; window.__fala.vai(v.x, v.z + (v.z > 0 ? 2.4 : -2.4), 0); D.entra(v); } }); await anda(3); }
await page.waitForTimeout(1500); await page.screenshot({ path: path.join(out, 'dir_8_avenida.png') }); const ult = tent[tent.length - 1];
ok('segue pela avenida', ult.batidas === 0 && Math.abs(ult.para) > 15 && ult.y > -.2 && ult.y < .6, tent);
ok('nenhum erro na página', erros.length === 0, { erros });
fs.writeFileSync(path.join(out, 'dir.json'), JSON.stringify(R, null, 1)); console.log(Object.values(R).filter((r) => r.passou).length + ' de ' + Object.keys(R).length + ' passaram');
await browser.close(); srv.close();
