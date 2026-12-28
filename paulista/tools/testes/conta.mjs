import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8769);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 360 } });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8769')) return route.continue(); return route.abort(); });
await page.goto('http://localhost:8769/index.html?x=-20&z=7&modo=noite&q=ultra&entrar=1&res=30');
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 240000 });
console.log(JSON.stringify(await page.evaluate(() => { const s = window.__dbg.scene; let n = 0, auto = 0, autoW = 0; const tipos = {}, filhos = []; s.traverse((o) => { n++; if (o.matrixAutoUpdate) auto++; if (o.matrixWorldAutoUpdate) autoW++; tipos[o.type] = (tipos[o.type] || 0) + 1; });
  for (const c of s.children){ let k = 0; c.traverse(() => k++); if (k > 20) filhos.push([c.type, c.name, k, c.matrixWorldAutoUpdate]); }
  return { n, auto, autoW, tipos, filhosGrandes: filhos.slice(0, 60), diretos: s.children.length }; })));
await browser.close(); srv.close();
