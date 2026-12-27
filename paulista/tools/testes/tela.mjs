// Reproduz o teste do PC do Victor: janela 1171×741, dpr 1,8, laço real. Depois dos retratos prontos, tira a foto da tela e diz quanto dela está preto e quantas células do atlas estão vazias.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', saida = process.argv[3] || 'tela.png', W = +(process.argv[4] || 1171), H = +(process.argv[5] || 741), dpr = +(process.argv[6] || 1.8);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(8771);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: dpr });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' || m.type() === 'warning') && !t.includes('ReadPixels') && !t.includes('ERR_FAILED') && !t.includes('GPU stall')) console.log('[' + m.type() + ']', t.slice(0, 300)); });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:8771')) return route.continue(); return route.abort(); });
// res=100 trava a resolução: sem isso a máquina de teste, que é lenta, mudaria o tamanho da imagem e esconderia o defeito
await page.goto('http://localhost:8771/index.html?entrar=1&q=ultra&modo=sol&hora=15&x=-150&z=-16&yaw=90&mouse=livre&hud=0&res=100');
await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado && window.__dbg.life.cars, null, { timeout: 400000 });
await page.waitForTimeout(+(process.argv[7] || 60000));
const info = await page.evaluate(() => { const d = window.__dbg, r = d.renderer, pp = d.life.people, n = pp.avatares.length * 4; let vazias;
  if (pp.celulasVazias) vazias = pp.celulasVazias(r); else { const a = pp.atlas, buf = new Uint8Array(a.width * a.height * 4); r.readRenderTargetPixels(a, 0, 0, a.width, a.height, buf); vazias = 0;
    for (let k = 0; k < n; k++){ const x0 = (k % 8) * 128, y0 = a.height - (Math.floor(k / 8) + 1) * 256; let q = 0; for (let y = 0; y < 256; y += 8) for (let x = 0; x < 128; x += 8) if (buf[((y0 + y) * a.width + x0 + x) * 4 + 3] > 127) q++; if (q < 26) vazias++; } }
  const v = r.getViewport(new d.THREE.Vector4()); return { pixelRatio: +r.getPixelRatio().toFixed(3), areaDeDesenho: v.toArray(), tela: [r.domElement.clientWidth, r.domElement.clientHeight], celulasVazias: vazias + ' de ' + n, pessoas: { naRua: d.life.pessoasNaRua, ...d.life.people.stats }, chamadas: r.info.render.calls, triangulos: r.info.render.triangles }; });
console.log(JSON.stringify(info));
await page.screenshot({ path: path.join('/home/claude/paulista/out', saida) });
await browser.close(); srv.close();
