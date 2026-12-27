// Teste da v44 (trava da v43): derruba um, espera ele levantar e o boneco ser removido, derruba outro, e outro; depois 9 seguidos, para passar do limite de 8; depois mais um.
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http';
const dir = '/home/claude/paulista', porta = 8801, types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary' };
const srv = http.createServer((q, r) => { const f = path.join(dir, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); r.end(d); } }); }).listen(porta);
const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 640, height: 400 } }); const erros = [];
page.on('console', (m) => { const t = m.text(); if ((m.type() === 'error' && !t.includes('ERR_FAILED')) || /Física parou|não nasceu/.test(t)){ erros.push(t.slice(0, 200)); console.log('[error]', t.slice(0, 300)); } });
page.on('pageerror', (e) => { erros.push(e.message); console.log('[pageerror]', e.message); });
await page.route('**/*', (route) => { const u = route.request().url(); let m = u.match(/cdn\.jsdelivr\.net\/npm\/three@0\.160\.0\/(.*)$/);
  if (m) return route.fulfill({ path: path.join(dir, 'node_modules/three', m[1]), contentType: 'text/javascript' });
  m = u.match(/cdn\.jsdelivr\.net\/npm\/jolt-physics@1\.1\.2\/(.*)$/); if (m) return route.fulfill({ path: path.join('/home/claude/fis/node_modules/jolt-physics', m[1]), contentType: 'text/javascript' });
  if (u.startsWith('http://localhost:' + porta)) return route.continue(); return route.abort(); });
const ok = (nome, cond, det) => console.log(cond ? 'OK  ' : 'FALHOU', nome, JSON.stringify(det));
await page.goto(`http://localhost:${porta}/index.html?teste=atropelo&modo=sol&hora=15&q=low&mouse=livre&res=50&hud=0`);
await page.waitForFunction(() => window.__atropelo && window.__dirigir && window.__dirigir.d.ativo, null, { timeout: 150000 });
const E = (f, a) => page.evaluate(f, a), anda = (n, dt = 1 / 60) => E(([n, dt]) => window.__fala.passos(n, dt), [n, dt]);
// uma rodada: carro volta para o começo da travessa, n pessoas plantadas em fila na frente, carro vem sozinho; espera todos os bonecos acabarem
async function rodada(n, seg){
  const antes = await E(([n]) => { const d = window.__dirigir.d, L = window.__dbg.life; d.estaciona(d.meu, -54, -60, -Math.PI / 2); let de = 0; const quem = []; for (let k = 0; k < n; k++){ const i = L.plantar(-54 + (k % 3 - 1) * .5, -50 + k * 1.3, 60, de); if (i < 0) break; quem.push(i); de = i + 1; } window.__quem = quem; return { feitos: d.bonecosFeitos, derrubadas: L.atropelados, plantadas: quem.length }; }, [n]);
  await E((seg) => window.__dirigir.d.demo(seg), seg); let pico = 0, falha = ''; for (let k = 0; k < 220; k++){ await anda(12); const q = await E(() => { const d = window.__dirigir.d; return { b: d.bonecos.length, falha: d.falha, v: d.estado ? d.estado.v : 0 }; }); pico = Math.max(pico, q.b); if (q.falha){ falha = q.falha; break; } if (k > 25 && q.b === 0 && Math.abs(q.v) < .5) break; }
  const dep = await E(() => { const d = window.__dirigir.d, L = window.__dbg.life; return { feitos: d.bonecosFeitos, derrubadas: L.atropelados, agora: d.bonecos.length, noChao: window.__quem.filter((i) => L.peds[i].caiT > 0).length, comoBoneco: window.__quem.filter((i) => L.peds[i].boneco).length, piorY: +d.piorY.toFixed(3) }; });
  return { plantadas: antes.plantadas, bonecosNovos: dep.feitos - antes.feitos, derrubadas: dep.derrubadas - antes.derrubadas, picoAoMesmoTempo: pico, sobraram: dep.agora, aindaNoChao: dep.noChao, falha, menorAltura: dep.piorY };
}
await anda(60 * 12);
for (let r = 1; r <= 3; r++){ const x = await rodada(1, 2.2); ok(`rodada ${r}: derruba um, espera o boneco acabar`, !x.falha && x.bonecosNovos >= 1 && x.sobraram === 0, x); }
const nove = await rodada(9, 3.2); ok('nove pessoas em fila: no máximo 8 bonecos ao mesmo tempo, o resto na queda simples, sem erro', !nove.falha && nove.picoAoMesmoTempo <= 8 && nove.derrubadas >= 6, nove);
await anda(60 * 12); const mais = await rodada(1, 2.2); ok('mais um depois dos nove', !mais.falha && mais.bonecosNovos >= 1, mais);
ok('nenhum erro na página e a física continua viva', erros.length === 0 && !(await E(() => window.__dirigir.d.falha)), { erros });
await browser.close(); srv.close();
