// Quais 16 avatares o jogo sorteou, com o uso da roupa de cada um, em três cenários de hora (modo Ao vivo com o relógio simulado pelo endereço)
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 9500 + Math.floor(Math.random() * 90);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
for (const q of ['modo=noite', 'modo=sol&hora=13', 'modo=vivo&hora=7']){
  const page = await browser.newPage({ viewport: { width: 640, height: 400 } }); page.on('pageerror', (e) => console.log('[pageerror]', e.message));
  await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
    if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
  await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&${q}&mouse=livre&res=40`);
  await page.waitForFunction(() => window.__dbg && window.__dbg.life.people, null, { timeout: 100000 });
  console.log(q, JSON.stringify(await page.evaluate(() => { const p = window.__dbg.life.people, u = {}; for (const a of p.avatares) u[a.uso] = (u[a.uso] || 0) + 1; return { contexto: p.contexto, usos: u, proibidos: p.avatares.filter((a) => a.uso === 'fora' || a.uso === 'reservado').map((a) => a.nome) }; })));
  await page.close(); }
await browser.close(); srv.close();
