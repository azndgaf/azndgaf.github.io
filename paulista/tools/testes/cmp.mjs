import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2], port = +process.argv[3];
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(port);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1300, height: 740 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + port)) return route.continue(); return route.abort(); });
await page.addInitScript(() => { window.__STILL__ = true; });
await page.goto(`http://localhost:${port}/index.html`);
await page.waitForFunction(() => window.__ready === true, null, { timeout: 150000 });
await page.evaluate(() => { document.querySelector('#tools [data-q="ultra"]').click(); document.getElementById('start').style.display = 'none'; });
const poses = { masp: [-16, 1.75, -19.5, -2.72, .12], vao: [-30, 1.75, 30, -1.75, .1], fiesp: [-246, 1.75, 19, .35, .5], trianon: [8, 1.75, -19, .35, .1], aerea: [160, 150, -70, 1.2, -.6], lojas: [-88, 1.75, -15.5, .5, .06], mata: [92, 1.75, -15, 0, .05] };
const out = [];
for (const [n, pose] of Object.entries(poses)){ let best = 1e9; for (let i = 0; i < 3; i++){ const t = await page.evaluate((pose) => { const t0 = performance.now(); window.__frame(12.3, pose); const gl = window.__dbg.renderer.getContext(); const b = new Uint8Array(4); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, b); return performance.now() - t0; }, pose); best = Math.min(best, t); } out.push(n + ' ' + Math.round(best)); }
console.log(path.basename(path.dirname(dir + '/x')), out.join(' | '));
await browser.close(); srv.close();
