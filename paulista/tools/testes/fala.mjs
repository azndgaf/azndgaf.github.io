// Teste da v35: (1) quantas vezes duas pessoas ficam uma dentro da outra na calçada, em 90 s simulados; (2) tecla E: escolha, balão, a pessoa para e vira; (3) o jogador não atravessa ninguém.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', so1 = process.argv[3] === 'so1', porta = 8780 + Math.floor(Math.random() * 100);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 900, height: 560 }, deviceScaleFactor: 1 });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ReadPixels') && !t.includes('ERR_FAILED') && !t.includes('GPU stall')) console.log('[error]', t.slice(0, 300)); });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&modo=sol&hora=15&x=-150&z=19.4&yaw=90&mouse=livre&res=60`); const so3 = process.argv[3] === 'so3';
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 400000 });
await page.waitForTimeout(3000);
// (1) passos de simulação sem desenhar: 90 s a 60 passos por segundo
const r1 = so3 ? null : await page.evaluate(() => { const d = window.__dbg, L = d.life, cam = d.composer.passes[0].camera, P = L.peds; if (L.jogador) L.jogador.on = false; let t = 1000, dentro = 0, amostras = 0, frente = 0, pior = 9, desv = 0; const jaDentro = new Set();
  for (let s = 0; s < 5400; s++){ t += 1 / 60; L.update(1 / 60, t, cam); if (s % 6) continue; amostras++; const n = L.pessoasNaRua; desv += L.desviando || 0;
    const idx = [...Array(n).keys()].sort((a, b) => P[a].x - P[b].x);
    for (let a = 0; a < n; a++){ const p = P[idx[a]]; if (Math.abs(p.x - cam.position.x) > 60) continue; for (let b = a + 1; b < n; b++){ const o = P[idx[b]]; if (o.x - p.x > .3) break; if ((o.z > 0) !== (p.z > 0)) continue; const dz = Math.abs(o.z - p.z); if (dz > .38) continue;
        if (P[idx[a]].lider === idx[b] || P[idx[b]].lider === idx[a]) continue; if (p.v === 0 && o.v === 0) continue; dentro++; const k = idx[a] * 1000 + idx[b]; if (!jaDentro.has(k)){ jaDentro.add(k); frente++; } const dd = Math.hypot(o.x - p.x, dz); if (dd < pior) pior = dd; } } }
  return { pessoasNaRua: L.pessoasNaRua, amostras, vezesUmDentroDoOutro: dentro, paresDiferentes: frente, menorDistanciaM: +pior.toFixed(2), desviandoEmMedia: +(desv / amostras).toFixed(1) }; });
console.log('1 calçada, 90 s simulados:', JSON.stringify(r1));
if (!so1){
  const passos = (n) => page.evaluate((n) => window.__fala.passos(n), n), quadro = () => page.waitForTimeout(1500);
  if (!so3){
  // (2) tecla E: conversar
  const alvo = await page.evaluate(() => { const L = window.__dbg.life, P = L.peds, n = L.pessoasNaRua; let m = -1, md = 1e9; for (let i = 0; i < n; i++){ const p = P[i]; if (p.v === 0 || p.lider !== undefined || p.seg !== undefined || p.z < 0 || p.dir < 0) continue; const d = Math.abs(p.x + 150); if (d < md){ md = d; m = i; } }
    const p = P[m]; window.__fala.vai(p.x + 2.0, p.z + .5, Math.atan2(2.0, .5)); return { i: m, x: +p.x.toFixed(2), z: +p.z.toFixed(2), v: +p.v.toFixed(2) }; });
  await passos(2); await page.keyboard.press('KeyE'); await quadro();
  const menu = await page.evaluate(() => ({ menu: window.__fala.menu, visivel: getComputedStyle(document.getElementById('fala')).display, dica: getComputedStyle(document.getElementById('dica')).display }));
  await page.screenshot({ path: '/home/claude/paulista/out/fala_menu.png' });
  await page.keyboard.press('Digit1'); await passos(60); await quadro();
  const depois = await page.evaluate((i) => { const p = window.__dbg.life.peds[i], f = window.__fala; return { parado: p.parado, x: +p.x.toFixed(2), olhaGraus: p.olha === undefined ? null : Math.round(p.olha * 57.3), anguloAteJogador: Math.round(Math.atan2(f.pos[0] - p.x, f.pos[1] - p.z) * 57.3), legenda: f.legenda, voz: window.__vozes ? window.__vozes.estado : null, menu: f.menu }; }, menu.menu);
  await page.screenshot({ path: '/home/claude/paulista/out/fala_balao.png' });
  await passos(120); const x2 = await page.evaluate((i) => +window.__dbg.life.peds[i].x.toFixed(2), menu.menu);
  await passos(300); const fim = await page.evaluate((i) => { const p = window.__dbg.life.peds[i]; return { parado: p.parado, x: +p.x.toFixed(2), olha: p.olha === undefined ? 'voltou a olhar para a frente' : +p.olha.toFixed(2), legenda: window.__fala.legenda }; }, menu.menu);
  console.log('2 conversar:', JSON.stringify({ alvo, menu, depoisDe1s: depois, xDepoisDe3s: x2, depoisDe8s: fim }));
  // insultar
  await page.evaluate(() => { const L = window.__dbg.life, P = L.peds, n = L.pessoasNaRua, f = window.__fala; let m = -1, md = 1e9; for (let i = 0; i < n; i++){ const p = P[i]; if (p.v === 0 || p.lider !== undefined || p.seg !== undefined || p.z < 0 || p.dir < 0) continue; const d = Math.abs(p.x - f.pos[0] + 40); if (d < md){ md = d; m = i; } }
    const p = P[m]; f.vai(p.x + 2.0, p.z + .5, Math.atan2(2.0, .5)); });
  await passos(2); await page.keyboard.press('KeyE'); await quadro(); const m2 = await page.evaluate(() => { const i = window.__fala.menu; return { i, v: i < 0 ? 0 : +window.__dbg.life.peds[i].v.toFixed(2) }; }); await page.keyboard.press('Digit2'); await passos(30); await quadro();
  const i1 = await page.evaluate((i) => { const p = window.__dbg.life.peds[i]; return { parado: p.parado, pressaS: +(p.pressaT || 0).toFixed(1), legenda: window.__fala.legenda }; }, m2.i);
  await page.screenshot({ path: '/home/claude/paulista/out/fala_insulto.png' });
  await passos(90); const a = await page.evaluate((i) => window.__dbg.life.peds[i].x, m2.i); await passos(180); const b = await page.evaluate((i) => window.__dbg.life.peds[i].x, m2.i);
  console.log('2 insultar:', JSON.stringify({ quem: m2, logo: i1, velocidadeDepois: +((b - a) / 3).toFixed(2) }));
  }
  // (3) o jogador parado no meio da calçada por 30 s e depois andando 30 s contra o fluxo: a menor distância até alguém, medida a cada passo
  const mede = (n) => page.evaluate((n) => { const L = window.__dbg.life, f = window.__fala; let min = 9, perto = 0; for (let k = 0; k < n; k++){ f.passos(1); const q = f.pos, m = L.pessoasNaRua; let mm = 9; for (let i = 0; i < m; i++){ const p = L.peds[i], d = Math.hypot(p.x - q[0], p.z - q[1]); if (d < mm) mm = d; } if (mm < min) min = mm; if (mm < 1) perto++; } return { menorDistanciaM: +min.toFixed(3), passosComAlguemAMenosDe1m: perto, pos: f.pos.map((v) => +v.toFixed(1)) }; }, n);
  await page.evaluate(() => window.__fala.vai(-100, 18.4, -Math.PI / 2)); const parado = await mede(1800);
  await page.keyboard.down('KeyW'); const andando = await mede(1800); await page.keyboard.down('ShiftLeft'); const correndo = await mede(900); await page.keyboard.up('ShiftLeft'); await page.keyboard.up('KeyW');
  await quadro(); await page.screenshot({ path: '/home/claude/paulista/out/fala_esbarra.png' });
  console.log('3 esbarrão:', JSON.stringify({ parado, andando, correndo, voz: await page.evaluate(() => window.__vozes ? window.__vozes.estado : null) }));
  await page.keyboard.press('KeyK'); const desl = await page.evaluate(() => { window.__fala.mostra('Homem', 'teste', 3); return window.__fala.legenda; }); await page.keyboard.press('KeyK'); const lig = await page.evaluate(() => { window.__fala.mostra('Homem', 'teste', 3); return window.__fala.legenda; });
  console.log('4 tecla V:', JSON.stringify({ desligada: desl, ligada: lig }));
}
await browser.close(); srv.close();
