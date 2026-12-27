// Perfil do processador no laço real: quanto tempo de JavaScript cada função gasta por quadro (CDP Profiler). Serve para achar custo fora das chamadas de desenho.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', url = process.argv[2] || 'index.html?x=-20&z=7&modo=noite&q=ultra&entrar=1&res=30';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8768);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8768')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8768/' + url);
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 240000 });
await page.waitForTimeout(6000);
const cdp = await page.context().newCDPSession(page); await cdp.send('Profiler.enable'); await cdp.send('Profiler.setSamplingInterval', { interval: 200 });
await page.evaluate(() => { window.__nq = 0; const f = () => { window.__nq++; requestAnimationFrame(f); }; requestAnimationFrame(f); });
await cdp.send('Profiler.start'); await page.waitForTimeout(12000); const { profile } = await cdp.send('Profiler.stop'); const nq = await page.evaluate(() => window.__nq);
const dt = profile.timeDeltas, ids = profile.samples, self = new Map(); for (let i = 0; i < ids.length; i++) self.set(ids[i], (self.get(ids[i]) || 0) + dt[i]);
const porFn = new Map(); let total = 0;
for (const n of profile.nodes){ const t = (self.get(n.id) || 0) / 1000; const k = n.callFrame.functionName || '(anônima)'; const arq = (n.callFrame.url.split('/').pop() || '').split('?')[0]; const kk = k + ' · ' + arq; if (k === '(idle)' || k === '(program)' || k === '(root)') continue; porFn.set(kk, (porFn.get(kk) || 0) + t); total += t; }
console.log('quadros no período:', nq, '· JavaScript por quadro:', (total / nq).toFixed(2), 'ms');
for (const [k, t] of [...porFn].sort((a, b) => b[1] - a[1]).slice(0, 28)) console.log((t / nq).toFixed(3).padStart(7), 'ms', k);
await browser.close(); srv.close();
