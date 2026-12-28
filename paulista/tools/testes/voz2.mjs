// Teste da voz da v35: silêncio na rua por 40 s; depois tecla E com a gravação tocando e a legenda vindo dela; a mesma pessoa não responde duas vezes; esbarrão com voz
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', porta = 9400 + Math.floor(Math.random() * 90);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json', '.opus': 'audio/ogg' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox', '--autoplay-policy=no-user-gesture-required'] });
const page = await browser.newPage({ viewport: { width: 900, height: 560 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?abertura=0&x=-103&z=-19.5&yaw=0&modo=sol&hora=15&q=low&res=40&mouse=livre`);
await page.waitForFunction(() => window.__dbg, null, { timeout: 100000 }); await page.click('#go', { force: true });
await page.waitForFunction(() => window.__vozes && window.__vozes.estado.pronto && window.__dbg.life.people && window.__dbg.life.people.assado, null, { timeout: 100000 });
await page.evaluate(() => window.__fala.passos(2400)); await page.waitForTimeout(4000);        // 40 s de jogo ao lado de um ambulante, com duplas passando
console.log('silêncio na rua (40 s simulados + 4 s reais):', JSON.stringify(await page.evaluate(() => window.__vozes.estado)));
const r = await page.evaluate(async () => { const f = window.__fala, L = window.__dbg.life, P = L.peds, n = L.pessoasNaRua; let m = -1, md = 1e9; for (let i = 0; i < n; i++){ const p = P[i]; if (p.v === 0 || p.lider !== undefined || p.seg !== undefined || p.z > 0) continue; const d = Math.abs(p.x + 60); if (d < md){ md = d; m = i; } }
  const p = P[m]; f.vai(p.x + p.dir * 1.6, p.z, p.dir > 0 ? Math.PI / 2 : -Math.PI / 2); f.passos(2); const i = f.abre(); const a = f.escolhe(1); await new Promise((r) => setTimeout(r, 2500)); const leg = f.legenda, est = { ...window.__vozes.estado };
  f.passos(400); f.vai(P[i].x + P[i].dir * 1.6, P[i].z, P[i].dir > 0 ? Math.PI / 2 : -Math.PI / 2); f.passos(2); const i2 = f.abre(); const b = i2 === i ? f.escolhe(2) : 'outra pessoa ficou na frente (' + i2 + ')';
  return { quem: i, sexo: L.people.sexo(i), primeira: a, legenda: leg, voz: est, segundaVezComAMesmaPessoa: b }; });
console.log('tecla E com som:', JSON.stringify(r));
await page.keyboard.down('KeyW'); await page.keyboard.down('ShiftLeft'); await page.evaluate(() => window.__fala.passos(600)); await page.keyboard.up('KeyW'); await page.keyboard.up('ShiftLeft'); await page.waitForTimeout(2500);
console.log('depois de correr 10 s pela calçada:', JSON.stringify(await page.evaluate(() => ({ voz: window.__vozes.estado, legenda: window.__fala.legenda }))));
await browser.close(); srv.close();
