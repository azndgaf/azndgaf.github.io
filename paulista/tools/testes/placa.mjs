// Teste da detecção de placa: abre o jogo como se a placa fosse integrada e como se fosse dedicada, e lê o preset de entrada, a resolução e a linha do painel G
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 9800 + Math.floor(Math.random() * 90);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
for (const q of ['placa=integrada', 'placa=dedicada', '']){
  const page = await browser.newPage({ viewport: { width: 640, height: 400 } }); page.on('pageerror', (e) => console.log('[pageerror]', e.message));
  await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
    if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
  await page.goto(`http://localhost:${porta}/index.html?entrar=1&modo=noite&mouse=livre&${q}`);
  await page.waitForFunction(() => window.__dbg, null, { timeout: 100000 }); await page.waitForTimeout(2500); await page.keyboard.press('KeyG'); await page.waitForTimeout(1500);
  console.log((q || '(sem forçar)').padEnd(16), JSON.stringify(await page.evaluate(() => ({ tipo: window.__placa.tipo, nome: window.__placa.curto, stats: document.getElementById('stats').textContent.split(' · ').slice(2, 4).join(' · '), painel: document.getElementById('dbg').textContent.split('\n')[0] }))));
  await page.close(); }
await browser.close(); srv.close();
