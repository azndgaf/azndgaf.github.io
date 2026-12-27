// Teste da página do esqueleto físico (fisica.html) no navegador sem tela: carrega, confere erros, tira a sequência de fotos da queda e roda os testes rápidos da tecla T
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 9900 + Math.floor(Math.random() * 90), cena = process.argv[2] || '';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 760, height: 520 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message)); page.on('console', (m) => { if (m.type() === 'error' && !/ERR_FAILED|favicon/.test(m.text())) console.log('[erro]', m.text().slice(0, 200)); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/@dimforge\/rapier3d-compat@0\.14\.0\/(.*)$/); if (m) return route.fulfill({ path: path.join(dir, 'node_modules/@dimforge/rapier3d-compat', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/fisica.html${cena}`);
if (cena){ await page.waitForFunction(() => window.__fisica, null, { timeout: 60000 }); console.log('laboratório antigo abriu:', await page.innerText('#estado')); await browser.close(); srv.close(); process.exit(0); }
await page.waitForFunction(() => window.__boneco, null, { timeout: 90000 });
const foto = async (nome) => { await page.evaluate(() => window.__boneco.desenha()); await page.screenshot({ path: `${dir}/out/${nome}.png` }); };
await page.evaluate(() => { const b = window.__boneco; b.pausa(true); b.olha(.5, .16, 4.3); b.escolhe(0); });
await page.addStyleTag({ content: '#painel,#saida{display:none!important}' });
await foto('queda_0'); const tempos = [0];
await page.evaluate(() => { const b = window.__boneco; b.passo(12); for (const x of b.bonecos()) x.b.empurra('torax', [0, 0, 22]); });
for (const [k, n] of [[1, 60], [2, 48], [3, 48], [4, 60], [5, 240]]){ await page.evaluate((n) => window.__boneco.passo(n), n); tempos.push(+(await page.evaluate(() => window.__boneco.mundo.t)).toFixed(2)); await foto('queda_' + k); }
await page.evaluate(() => window.__boneco.pecas(true)); await foto('queda_pecas');
console.log('tempos das fotos (s):', tempos.join(', '), '· estado:', await page.innerText('#estado'));
console.log('ossos ligados por pessoa:', JSON.stringify(await page.evaluate(() => window.__boneco.bonecos().map((x) => x.liga.length))));
// a pele acompanha as peças? distância entre o osso da mão e a peça da mão, e entre o pé e a peça do pé, em cada pessoa
console.log('distância osso-peça (m):', JSON.stringify(await page.evaluate(() => window.__boneco.bonecos().map((x) => Object.fromEntries(['maoE', 'peD', 'cabeca'].map((n) => { const l = x.liga.find((q) => q.p.nome === n), t = l.p.body.GetPosition(), e = l.o.matrixWorld.elements; return [n, +Math.hypot(e[12] - t.GetX(), e[13] - t.GetY(), e[14] - t.GetZ()).toFixed(3)]; }))))));
if (process.argv[3] === 't'){ const r = await page.evaluate(() => window.__boneco.testes(true)); for (const x of r) console.log((x.ok ? 'PASSOU ' : 'FALHOU ') + x.nome); }
await browser.close(); srv.close();
