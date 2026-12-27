// Ferramenta: gera o retrato de longe de cada avatar (faixa de 4 vistas, 512×256, com transparência) e mede o passo natural das duas caminhadas.
// Usa o próprio jogo, em lotes de 16 (?lote=N), com a mesma montagem que antes rodava na entrada. Saída: out/retratos/<nome>.png e out/retratos/passos.json.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 9700 + Math.floor(Math.random() * 90), de = +(process.argv[2] || 0), ate = +(process.argv[3] || 4);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const passos = fs.existsSync(dir + '/out/retratos/passos.json') ? JSON.parse(fs.readFileSync(dir + '/out/retratos/passos.json', 'utf8')) : {};
for (let lote = de; lote <= ate; lote++){
  const page = await browser.newPage({ viewport: { width: 480, height: 300 } }); page.on('pageerror', (e) => console.log('[pageerror]', e.message));
  await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
    if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
  await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=low&modo=sol&hora=13&mouse=livre&res=30&lote=${lote}`);
  await page.waitForFunction(() => window.__dbg && window.__dbg.life.people && window.__dbg.life.people.assado, null, { timeout: 110000 });
  const r = await page.evaluate(() => { const d = window.__dbg, pp = d.life.people, a = pp.atlas, [cols, lins, cw, ch] = pp.grade, buf = new Uint8Array(a.width * a.height * 4); d.renderer.readRenderTargetPixels(a, 0, 0, a.width, a.height, buf);
    const fora = pp.avatares.map((x, k) => { const cv = document.createElement('canvas'); cv.width = cw * 4; cv.height = ch; const g = cv.getContext('2d'), im = g.createImageData(cw * 4, ch); let cheios = 0;
      for (let v = 0; v < 4; v++){ const cel = k * 4 + v, x0 = (cel % cols) * cw, y0 = a.height - (Math.floor(cel / cols) + 1) * ch;       // no alvo de desenho a linha 0 fica embaixo
        for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++){ const o = ((y0 + ch - 1 - y) * a.width + x0 + x) * 4, t = (y * cw * 4 + v * cw + x) * 4; im.data[t] = buf[o]; im.data[t + 1] = buf[o + 1]; im.data[t + 2] = buf[o + 2]; im.data[t + 3] = buf[o + 3]; if (buf[o + 3] > 127) cheios++; } }
      g.putImageData(im, 0, 0); return { nome: x.nome, png: cv.toDataURL('image/png'), cobertura: +(cheios / (cw * 4 * ch)).toFixed(3) }; });
    return { fora, passos: pp.passos() }; });
  for (const x of r.fora) fs.writeFileSync(`${dir}/out/retratos/${x.nome}.png`, Buffer.from(x.png.split(',')[1], 'base64'));
  for (const x of r.passos) passos[x.nome] = x.passo;
  console.log('lote', lote, r.fora.length, 'avatares · cobertura mínima', Math.min(...r.fora.map((x) => x.cobertura)), '· passos', JSON.stringify(r.passos.slice(0, 2)));
  fs.writeFileSync(dir + '/out/retratos/passos.json', JSON.stringify(passos)); await page.close(); }
await browser.close(); srv.close();
