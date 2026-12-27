// Teste da entrada (defeito 56): laço real desde o clique em Entrar, com a rede limitada (padrão 8 Mbit/s) para imitar o download de casa.
// A cada meio segundo anota: quadros, pior intervalo entre quadros, tempo de processador por parte (média móvel do jogo) e em que fase da carga está.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = process.argv[2] || '/home/claude/paulista', seg = +(process.argv[3] || 60), mbit = +(process.argv[4] || 8), q = process.argv[5] || 'ultra', porta = 9600 + Math.floor(Math.random() * 90);
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.glb': 'model/gltf-binary', '.json': 'application/json', '.opus': 'audio/ogg' };
const lento = /assets\/(pessoas|carros|veiculos|tex|hdri|acg)\//, porMs = mbit * 125;       // bytes por milissegundo
let fila = Promise.resolve();
const srv = http.createServer((rq, r) => { const u = decodeURIComponent(rq.url.split('?')[0]), f = path.join(dir, u); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream', 'content-length': d.length });
  if (!lento.test(u) || !mbit){ r.end(d); return; }
  if (d.length < 64000){ setTimeout(() => r.end(d), d.length / porMs); return; }       // arquivo pequeno não espera a fila dos grandes (o navegador baixa vários ao mesmo tempo)
  fila = fila.then(() => new Promise((ok) => setTimeout(() => { r.end(d); ok(); }, d.length / porMs))); }); }).listen(porta);       // a banda é uma só: um arquivo depois do outro
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 480, height: 300 } });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.addInitScript(() => { window.__q = { n: 0, pior: 0, ult: 0, longas: 0, somaLonga: 0 }; const f = (t) => { const q = window.__q; if (q.ult){ const d = t - q.ult; if (d > q.pior) q.pior = d; } q.ult = t; q.n++; requestAnimationFrame(f); }; requestAnimationFrame(f);
  try { new PerformanceObserver((l) => { for (const e of l.getEntries()){ window.__q.longas++; window.__q.somaLonga += e.duration; if (e.duration > (window.__q.maiorTarefa || 0)) window.__q.maiorTarefa = e.duration; } }).observe({ entryTypes: ['longtask'] }); } catch (e) {} });
await page.route('**/*', (route) => { const u = route.request().url(); const m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join('/home/claude/paulista/node_modules/three', m[1]), contentType: 'text/javascript' }); if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
await page.goto(`http://localhost:${porta}/index.html?entrar=1&q=${q}&modo=noite&x=-150&z=-16&yaw=90&mouse=livre&res=40${process.argv[7] ? '&semdesenho=1' : ''}`, { waitUntil: 'commit' });
await page.waitForFunction(() => window.__dbg, null, { timeout: 200000 });
const linhas = []; let antes = null;
for (let k = 0; k < seg * 2; k++){ await page.waitForTimeout(500);
  const a = await page.evaluate(() => { const d = window.__dbg, L = d.life, q = window.__q, r = { n: q.n, pior: Math.round(q.pior), tarefa: Math.round(q.maiorTarefa || 0), vida: +d.tp.vida.toFixed(1), refl: +d.tp.refl.toFixed(1), cena: +d.tp.cena.toFixed(1), pos: +d.tp.pos.toFixed(1), fase: (L.people && (L.people.retratos !== undefined ? L.people.retratos : L.people.assado) ? 'figuras planas' : 'bonecos de blocos') + ' | ' + (!L.cars ? 'carros baixando' : !L.people || !L.people.assado ? 'esqueletos chegando' : (window.__ready ? 'pronto' : 'motoristas')), planas: L.people ? L.people.stats.longe : 0, pele: L.people ? L.people.stats.perto : 0, prog: d.renderer.info.programs.length, tex: d.renderer.info.memory.textures, cham: d.renderer.info.render.calls }; q.pior = 0; q.maiorTarefa = 0; return r; });
  linhas.push({ t: (k + 1) / 2, quadros: a.n - (antes ? antes.n : 0), ...a }); antes = a; }
const t1 = linhas.find((l) => l.planas > 0), t2 = linhas.find((l) => l.pele > 0); console.log('primeira figura plana aos', t1 ? t1.t + ' s' : 'nunca', '· primeiro avatar com esqueleto aos', t2 ? t2.t + ' s' : 'nunca', '· programas no fim', linhas[linhas.length - 1].prog);
const porFase = {}; for (const l of linhas){ const f = porFase[l.fase] || (porFase[l.fase] = { s: 0, quadros: 0, pior: 0, cena: 0, vida: 0, tarefa: 0 }); f.s += .5; f.quadros += l.quadros; f.pior = Math.max(f.pior, l.pior); f.cena = Math.max(f.cena, l.cena); f.vida = Math.max(f.vida, l.vida); f.tarefa = Math.max(f.tarefa, l.tarefa); }
{ const q = await page.evaluate(() => window.__q); console.log('tarefas longas (mais de 50 ms) no período:', q.longas, '· soma', Math.round(q.somaLonga), 'ms'); }
for (const [f, v] of Object.entries(porFase)) console.log(f.padEnd(40), `${v.s} s · ${(v.quadros / v.s).toFixed(1)} quadros/s · pior intervalo ${v.pior} ms · maior tarefa ${v.tarefa} ms · cena até ${v.cena} ms · vida até ${v.vida} ms`);
if (process.argv[6]) for (const l of linhas) console.log(JSON.stringify(l));
console.log('tempos da barra de carga (s):', JSON.stringify(await page.evaluate(() => window.__cargaTempos)));
await browser.close(); srv.close();
