// Abre o laboratório de física, roda os testes de aceitação (tecla T) e fotografa a cena
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8773);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1171, height: 741 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message, (e.stack || '').split('\n').slice(0, 3).join(' | ')));
page.on('console', (m) => { if (m.type() === 'error' && !m.text().includes('ERR_FAILED')) console.log('[erro]', m.text().slice(0, 300)); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/@dimforge\/rapier3d-compat@0\.14\.0\/(.*)$/); if (m) return route.fulfill({ path: path.join(dir, 'node_modules/@dimforge/rapier3d-compat', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:8773')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8773/fisica.html');
await page.waitForFunction(() => window.__fisica, null, { timeout: 120000 });
await page.waitForTimeout(2500); await page.screenshot({ path: path.join(dir, 'out', 'fisica1.png') });
const r = await page.evaluate(() => window.__fisica.testes());
for (const x of r) console.log((x.ok ? 'PASSOU ' : 'FALHOU ') + JSON.stringify(x));
// conversa e insulto pela tecla E, com o jogador posto ao lado de uma pessoa
const fala = await page.evaluate(async () => { const m = window.__fisica.mundo, p = m.pessoas[1], c = p.body.translation(); m.jogador.body.setTranslation({ x: c.x - 1.2, y: 1.05, z: c.z }, true); return m.perto() ? m.perto().nome : null; });
await page.keyboard.press('KeyE'); await page.waitForTimeout(300); await page.keyboard.press('Digit1'); await page.waitForTimeout(900);
console.log('E perto de:', fala, '· balão:', await page.evaluate(() => { const b = [...document.querySelectorAll('.balao')].find((d) => d.style.display === 'block'); return b ? b.textContent : null; }));
await page.screenshot({ path: path.join(dir, 'out', 'fisica2.png') });
await browser.close(); srv.close();
