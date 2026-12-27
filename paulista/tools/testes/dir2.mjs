// Fotos de perto do carro do jogador (v40): roda esterçada e suspensão, em qualidade alta, janela 1171x741.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8794, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1171, height: 741 } });
page.on('console', (m) => { const t = m.text(); if (m.type() === 'error' && !t.includes('ERR_FAILED')) console.log('[error]', t.slice(0, 400)); }); page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?teste=dirigir&entrar=1&modo=sol&hora=15&q=med&mouse=livre&res=100&hud=0`);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.cars && window.__dirigir && window.__dirigir.d.ativo, null, { timeout: 100000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 60) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]);
await anda(60); await page.keyboard.press('KeyF'); await anda(10);
// parado, volante todo para a esquerda; câmera girada para o lado esquerdo da frente e mais baixa
await E(() => window.__dirigir.tecla('KeyA', true)); await anda(60);
await E(() => { window.__dirigir.tecla('ArrowLeft', true); window.__dirigir.tecla('ArrowUp', true); }); await anda(52); await E(() => { window.__dirigir.tecla('ArrowLeft', false); window.__dirigir.tecla('ArrowUp', false); }); await anda(2);
await page.waitForTimeout(2500); await page.screenshot({ path: 'out/dir2_esterco.png' });
console.log(await E(() => { const d = window.__dirigir.d; return { esterco: +(d.meu.steer * 57.3).toFixed(1), sus: d.meu.sus4.map((v) => +(v * 100).toFixed(1)) }; }));
// arrancada forte: a frente levanta e a traseira senta (curso das molas), e freada: o contrário
await E(() => { window.__dirigir.tecla('KeyA', false); window.__dirigir.tecla('KeyW', true); }); await anda(40); const arr = await E(() => window.__dirigir.d.meu.sus4.map((v) => +(v * 100).toFixed(1)));
await anda(140); await E(() => { window.__dirigir.tecla('KeyW', false); window.__dirigir.tecla('KeyS', true); }); await anda(20); const fre = await E(() => ({ sus: window.__dirigir.d.meu.sus4.map((v) => +(v * 100).toFixed(1)), kmh: +(window.__dirigir.d.estado.v * 3.6).toFixed(0) })); await E(() => window.__dirigir.tecla('KeyS', false));
console.log('molas na arrancada (cm; + comprime):', arr, '| na freada:', fre);
await browser.close(); srv.close();
