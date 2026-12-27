// Teste da v42: pessoas pensando. Roda 90 s de rua ao meio-dia e confere intenções, compras no ambulante, encontros, chuva, batida e a tecla I.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8797, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1171, height: 741 } }); const erros = [];
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED')){ erros.push(t.slice(0, 300)); console.log('[error]', t.slice(0, 500)); } });
page.on('pageerror', (e) => { erros.push(e.message); console.log('[pageerror]', e.message); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
const R = {}, ok = (nome, cond, det) => { R[nome] = { passou: !!cond, ...det }; console.log(cond ? 'OK  ' : 'FALHOU', nome, JSON.stringify(det)); };
await page.goto(`http://localhost:${porta}/index.html?entrar=1&modo=sol&hora=12&q=med&mouse=livre&res=80&hud=0&x=-150&z=19.6&yaw=90`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.cars && window.__fala, null, { timeout: 100000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 30) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]);
await anda(30 * 90);
const a = await E(() => { const L = window.__dbg.life; return { ...L.cerebro, intencoes: L.intencoes(), pessoas: L.pessoasNaRua }; });
ok('todo mundo tem intenção, e elas variam (meio-dia de dia útil ou fim de semana)', Object.keys(a.intencoes).length >= 5 && Object.values(a.intencoes).reduce((x, y) => x + y, 0) >= a.pessoas * .98, a.intencoes);
ok('em 90 s, gente com fome parou no ambulante', a.compras > 0, { compras: a.compras });
ok('em 90 s, conhecidos se encontraram e pararam para conversar', a.encontros > 0, { encontros: a.encontros });
await page.keyboard.press('KeyI'); await anda(4); await page.waitForTimeout(2500); const vis = await E(() => window.__pensa.visiveis); await page.screenshot({ path: 'out/pensa_1.png' });
ok('tecla I: pensamentos em cima das pessoas perto da câmera', vis.length >= 5, { visiveis: vis.length, exemplos: [...new Set(vis)].slice(0, 8) });
// chuva: quem não tem guarda-chuva aperta o passo
await E(() => { const e = document.getElementById('teste'); e.value = 'temporal'; e.dispatchEvent(new Event('change')); }); await anda(30 * 14);
const ch = await E(() => { const L = window.__dbg.life; let n = 0, t = 0; for (const p of L.peds.slice(0, L.pessoasNaRua)){ if (p.v > 0 && p.lider === undefined && !p.crianca){ t++; if (p.pressaT > 0) n++; } } return { apertandoOPasso: n, deQuantos: t, chuva: +window.__dbg.env.rain?.toFixed?.(2) }; });
ok('na chuva, parte das pessoas aperta o passo (quem está sem guarda-chuva, 60% da ficha)', ch.apertandoOPasso > ch.deQuantos * .3, ch);
// batida a 12 m da câmera: os curiosos param e olham, os medrosos se afastam
const o0 = await E(() => window.__dbg.life.cerebro.olharam); await E(() => { window.__dbg.life.batida = { x: -150, z: 8 }; }); await anda(30 * 3); await page.waitForTimeout(2500); await page.screenshot({ path: 'out/pensa_2.png' });
const o1 = await E(() => ({ olharam: window.__dbg.life.cerebro.olharam, textos: [...new Set(window.__pensa.visiveis)].filter((t) => /batida/.test(t)).slice(0, 4) }));
ok('batida por perto: gente para para olhar', o1.olharam > o0, { pararam: o1.olharam - o0, ...o1 });
ok('nenhum erro na página', erros.length === 0, { erros });
fs.writeFileSync('out/pensa.json', JSON.stringify(R, null, 1)); console.log(Object.values(R).filter((r) => r.passou).length + ' de ' + Object.keys(R).length + ' passaram');
await browser.close(); srv.close();
