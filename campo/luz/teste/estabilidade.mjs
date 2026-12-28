// Teste que não deixa a luz bugar. Compara quadros seguidos e REPROVA (sai com código 1) quando passa do limite.
//   node campo/luz/teste/estabilidade.mjs --dir=/caminho/do/repo [--pagina=paulista/index.html] [--q=med] [--rapido] [--so=dirigindo] [--fotos=pasta]
//   --sabota=tremor|pisca|nan|preto|estouro estraga a luz de propósito: serve para provar que o teste reprova
// Roda sem placa de vídeo (SwiftShader). Precisa do playwright e, sem internet, do three e do jolt em --npm=pasta/node_modules.
// O que mede: tremor e piscada (pixel que vai e volta em 3 quadros), estalo (quadro muito mais diferente que os vizinhos),
// pulo de brilho, preto total, pixel estourado e NaN/infinito na imagem em ponto flutuante.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const A = Object.fromEntries(process.argv.slice(2).map((a) => { const [k, ...v] = a.replace(/^--/, '').split('='); return [k, v.length ? v.join('=') : true]; }));
const DIR = path.resolve(A.dir || '.'), PAG = A.pagina || 'paulista/index.html', NPM = A.npm || path.join(DIR, 'node_modules'), W = +(A.w || 480), H = +(A.h || 270);
let pw; for (const b of [DIR + '/', process.cwd() + '/', '/opt/npm-tools/node_modules/']) try { pw = createRequire(b)('playwright'); break; } catch (_) { /* tenta o próximo */ }
if (!pw){ console.error('Falta o playwright: npm i playwright'); process.exit(2); }
export const LIMITE = {
  pisca: .005,      // fração da imagem que vai e volta mais de 9/255 em três quadros, com a câmera parada ou andando 2 cm
  piscaGira: .006,  // idem girando, já descontado o giro da câmera (a v60 sem a luz nova dá .0073)
  piscaMov: .015,   // idem no carro, onde o serrilhado normal também conta (a v60 dá .022 a .030)
  estalo: 2.6,      // diferença de um quadro dividida pela mediana dos vizinhos
  brilho: .06,      // pulo de brilho médio (0 a 1) entre dois quadros seguidos do mesmo minuto
  cintila: .001,    // brilho médio que sobe e desce de um quadro para o outro: é a luz piscando inteira
  brilho24: .12,    // idem entre dois passos de 15 min nas 24 h
  preto: .72,       // fração de pixels abaixo de 4/255 (à noite, com a rua inteira à vista)
  pretoDia: .12,    // idem com o sol acima do horizonte
  estouro: .06,     // fração de pixels com os três canais acima de 236 (a curva de cinema encosta aí)
  nan: 0,
};
const MT = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.wasm': 'application/wasm', '.webp': 'image/webp', '.jpg': 'image/jpeg', '.png': 'image/png' };
const srv = http.createServer((q, r) => { let f = path.join(DIR, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, b) => { if (e){ r.writeHead(404); r.end(); } else { r.writeHead(200, { 'content-type': MT[path.extname(f)] || 'application/octet-stream' }); r.end(b); } }); });
await new Promise((ok) => srv.listen(0, ok)); const porta = srv.address().port;
const br = await pw.chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-watchdog'] });
const cx = await br.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await cx.route(/cdn\.jsdelivr\.net\/npm\/([^@/]+)@[^/]+\/(.*)/, (r) => { const m = r.request().url().match(/npm\/([^@/]+)@[^/]+\/([^?]*)/), f = path.join(NPM, m[1], m[2]); return fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: MT[path.extname(f)] || 'application/octet-stream', headers: { 'access-control-allow-origin': '*' } }) : r.continue(); });
await cx.addInitScript(() => { window.__STILL__ = true; window.__MODE__ = 'sol'; });
const p = await cx.newPage(), erros = []; p.on('pageerror', (e) => erros.push(e.message)); p.on('console', (m) => { if (m.type() === 'error' && /shader|WebGL|GL_/i.test(m.text())) erros.push(m.text().slice(0, 400)); });
await p.goto(`http://localhost:${porta}/${PAG}?entrar=1&auto=0&q=${A.q || 'med'}&res=100&hud=0&mouse=livre${A.extra ? "&" + A.extra : ""}`); if (/masp=novo/.test(A.extra || "")) { await p.waitForFunction(() => window.__obra, null, { timeout: 200000 }); await p.evaluate(async () => { for (let i = 0; i < 400 && !window.__obraFirme; i++){ window.__frame(50); await new Promise((r) => setTimeout(r, 8)); } for (let i = 0; i < 40; i++) window.__frame(50); }); };
await p.waitForFunction(() => (window.__tudoPronto && window.__frame) || window.__luzTeste, null, { timeout: 400000, polling: 1000 }); await p.waitForTimeout(2000);

// ---- dentro da página: desenha n quadros e devolve só os números
const roda = (c) => p.evaluate(async (c) => {
  const D = window.__dbg, T = window.__luzTeste, W = c.W, H = c.H, cv = (window.__cvT ||= document.createElement('canvas')); cv.width = W; cv.height = H; const g = cv.getContext('2d', { willReadFrequently: true }), alvo = document.getElementById('c') || document.querySelector('canvas');
  if (D && c.semVida) D.scene.traverse((o) => { if (['pedestres', 'carros', 'chuva'].includes(o.userData.part) || o.isPoints){ if (o.userData.mT === undefined) o.userData.mT = o.layers.mask; o.layers.mask = 0; } });
  if (D && D.life) D.life.congela = true;
  const poe = (q) => { if (T) return T.quadro(q); if (q.muda){ D.env.setClock(q.hora); D.env.setMode(q.modo); D.env.update(0, q.t, true); window.__luz?.agora(); for (let k = 0; k < 2; k++) window.__frame(q.t - .1 + k * .05, q.pose); } if (c.sabota){ const L = window.__luz, U = D.U, k = Math.round(q.t * 60) % 2; if (c.sabota === 'pisca') q.f = () => { U.lampOn.value = k ? 1 : .8; U.sunCol.value.multiplyScalar(k ? 1 : .8); }; if (c.sabota === 'nan') q.f = () => U.amb.value.setRGB(NaN, 0, 0); if (c.sabota === 'preto') q.f = () => { D.renderer.domElement; U.amb.value.setRGB(0, 0, 0); U.sunCol.value.setRGB(0, 0, 0); U.lampOn.value = 0; if (L) L.revela.tom = { ...L.revela.tom, chave: 1e-6, min: 1e-6, max: 1e-6 }; }; if (c.sabota === 'tremor') q.f = () => { if (L) for (const m of L.ceu.ur.uSM.value){ m.elements[12] += k * .004; m.elements[13] += k * .004; } }; if (c.sabota === 'estouro') q.f = () => { if (L) L.revela.tom = { ...L.revela.tom, chave: 9, min: 60, max: 90 }; };
      if (q.f && !D.ganchoT){ const r0 = D.composer.render.bind(D.composer); D.ganchoT = true; D.composer.render = (...a) => { if (D.f) D.f(); r0(...a); }; } D.f = q.f; } window.__frame(q.t, q.pose); };
  const nan = () => { const rt = T ? T.hdr() : D.composer.readBuffer; if (!rt) return 0; const w = Math.min(rt.width, 512), h = Math.min(rt.height, 512), b = new Uint16Array(w * h * 4); D.renderer.readRenderTargetPixels(rt, 0, 0, w, h, b); let n = 0; for (let i = 0; i < b.length; i++) if (i % 4 < 3 && (b[i] & 0x7c00) === 0x7c00) n++; return n; };
  const Q = []; const R = { lum: [], preto: [], estouro: [], dif: [], pisca: [], nan: 0, foto: null };
  for (let i = 0; i < c.quadros.length; i++){
    poe(c.quadros[i]); g.drawImage(alvo, 0, 0, W, H); const d = g.getImageData(0, 0, W, H).data, L = new Uint8Array(W * H); let s = 0, pr = 0, es = 0;
    for (let k = 0, j = 0; j < L.length; j++, k += 4){ const l = (d[k] * 54 + d[k + 1] * 183 + d[k + 2] * 19) >> 8; L[j] = l; s += l; if (l < 4) pr++; if (d[k] > 236 && d[k + 1] > 236 && d[k + 2] > 236) es++; }
    R.lum.push(s / L.length / 255); R.preto.push(pr / L.length); R.estouro.push(es / L.length); if (i % 6 === 0) R.nan += nan(); Q.push(L); if (Q.length > 3) Q.shift();
    if (Q.length > 1){ const a = Q[Q.length - 2], b = L; let m = 0; for (let j = 0; j < b.length; j++) m += Math.abs(a[j] - b[j]); R.dif.push(m / b.length / 255); }
    // girando: os vizinhos são levados para o ponto de vista do quadro do meio (giro puro tem conta exata), então o que sobra é defeito de verdade: rastro, tremor ou reflexo solto
    const leva = (S, dy) => { const o = new Uint8Array(W * H), th = Math.tan(31 * Math.PI / 180), pc = c.quadros[i].pose[4], cp = Math.cos(pc), sp = Math.sin(pc), cy = Math.cos(dy), sy = Math.sin(dy); for (let v = 0; v < H; v++) for (let u = 0; u < W; u++){ let X = ((u + .5) / W * 2 - 1) * th * W / H, Y = (1 - (v + .5) / H * 2) * th, Z = -1; const y1 = Y * cp - Z * sp, z1 = Y * sp + Z * cp, x2 = X * cy + z1 * sy, z2 = -X * sy + z1 * cy, y3 = y1 * cp + z2 * sp, z3 = -y1 * sp + z2 * cp; const px = (x2 / -z3 / (th * W / H) * .5 + .5) * W - .5, py = (.5 - y3 / -z3 / th * .5) * H - .5, x0 = Math.floor(px), y0 = Math.floor(py); if (x0 < 0 || y0 < 0 || x0 >= W - 1 || y0 >= H - 1){ o[v * W + u] = 255; continue; } const f = px - x0, g2 = py - y0, k = y0 * W + x0; o[v * W + u] = Math.min(254, (S[k] * (1 - f) + S[k + 1] * f) * (1 - g2) + (S[k + W] * (1 - f) + S[k + W + 1] * f) * g2); } return o; };
    if (Q.length === 3 && c.giro){ const a = leva(Q[0], c.giro), e = leva(Q[2], -c.giro), b = Q[1]; let n = 0; for (let j = 0; j < b.length; j++) if (a[j] !== 255 && e[j] !== 255 && Math.abs(2 * b[j] - a[j] - e[j]) > 56 && Math.abs(a[j] - e[j]) < 10) n++; R.pisca.push(n / b.length); }
    else if (Q.length === 3){ const [a, b, e] = Q; let n = 0; for (let j = 0; j < b.length; j++) if (Math.abs(2 * b[j] - a[j] - e[j]) > (c.fino ? 18 : 40) && Math.abs(a[j] - e[j]) < 8) n++; R.pisca.push(n / b.length); }
    if (i === c.quadros.length - 1) R.foto = cv.toDataURL('image/jpeg', .85);
    if (i % 8 === 7) await new Promise((r) => setTimeout(r, 0));
  }
  if (D && c.semVida) D.scene.traverse((o) => { if (o.userData.mT !== undefined){ o.layers.mask = o.userData.mT; delete o.userData.mT; } });
  return R; }, { ...c, W, H });

const med = (a) => { const s = [...a].sort((x, y) => x - y); return s[s.length >> 1] || 0; }, mx = (a) => Math.max(0, ...a);
// estalo: quadro cuja diferença passa muito da mediana dos 8 vizinhos (e não é ruído de fundo)
const estalo = (d) => { let r = 0, onde = -1; d.forEach((v, i) => { const viz = d.slice(Math.max(0, i - 4), i).concat(d.slice(i + 1, i + 5)), m = Math.max(med(viz), .004); if (v / m > r){ r = v / m; onde = i + 1; } }); return { r, onde }; };
const N = A.rapido ? .5 : 1, n = (k) => Math.max(8, Math.round(k * N)), hh = (h) => String(Math.floor(h)).padStart(2, '0') + ':' + String(Math.round(h % 1 * 60)).padStart(2, '0');
const AV = [-60, 1.8, 0, -1.5708, .03], CAL = [-16, 1.75, -19.5, -2.72, .06], TR = [-52.5, 1.6, -30, 0, .08], CENAS = [];
{ const passo = A.rapido ? .5 : .25, qs = []; for (let h = 0; h < 24; h += passo) qs.push({ t: 50, hora: hh(h), modo: 'sol', muda: true, pose: AV }); CENAS.push({ nome: '24 h, câmera parada', tipo: 'dia', quadros: qs }); }
for (const [hora, modo] of [['12:00', 'sol'], ['17:30', 'sol'], ['00:00', 'seca'], ['21:00', 'noite']]){
  const q0 = (i) => ({ hora, modo, muda: i === 0 }), rot = `${hora.slice(0, 5)} ${modo}`;
  CENAS.push({ nome: `parada ${rot}`, tipo: 'fino', quadros: Array.from({ length: n(12) }, (_, i) => ({ ...q0(i), t: 50 + i / 60, pose: CAL })) });
  if (/sol/.test(modo)) CENAS.push({ nome: `sombra a 2 cm ${rot}`, tipo: 'fino', quadros: Array.from({ length: n(24) }, (_, i) => ({ ...q0(i), hora: hora === '12:00' ? '10:00' : '16:00', t: 60 + i / 60, pose: [150 + i * .02, 1.75, -19, 1.45, -.12] })) });
  CENAS.push({ nome: `andando 2 cm ${rot}`, tipo: 'fino', quadros: Array.from({ length: n(24) }, (_, i) => ({ ...q0(i), t: 60 + i / 60, pose: [CAL[0] + i * .02, CAL[1], CAL[2] + i * .006, CAL[3], CAL[4]] })) });
  CENAS.push({ nome: `girando ${rot}`, tipo: 'mov', giro: .035, quadros: Array.from({ length: n(40) }, (_, i) => ({ ...q0(i), t: 70 + i / 60, pose: [AV[0], AV[1], AV[2], AV[3] + i * .035, AV[4]] })) });
  CENAS.push({ nome: `dirigindo ${rot}`, tipo: 'mov', quadros: Array.from({ length: n(70) }, (_, i) => ({ ...q0(i), t: 80 + i / 60, pose: [AV[0] + i * .28, 1.25, 6.4, AV[3], .02] })) });
}
let ruins = 0; const tab = []; const t0 = Date.now();
for (const c of CENAS){ if (A.so && !new RegExp(A.so).test(c.nome)) continue;
  const r = await roda({ quadros: c.quadros, giro: c.giro || 0, sabota: A.sabota || '', fino: c.tipo === 'fino', semVida: true }), e = estalo(r.dif), db = r.lum.slice(1).map((v, i) => Math.abs(v - r.lum[i])), falhas = [], ci = mx(r.lum.slice(2).map((v, i) => Math.abs(2 * r.lum[i + 1] - r.lum[i] - v)));
  const F = (nome, v, lim) => { if (v > lim) falhas.push(`${nome} ${v.toFixed(4)} > ${lim}`); };
  const noite = c.tipo === 'dia' || /seca|noite/.test(c.nome);
  F('nan', r.nan, LIMITE.nan); F('estouro', mx(r.estouro), LIMITE.estouro); F('preto', c.tipo === 'dia' ? mx(r.preto.filter((_, i) => { const h = i * 24 / r.preto.length; return h > 6.5 && h < 17.5; })) : mx(r.preto), noite && c.tipo !== 'dia' ? LIMITE.preto : LIMITE.pretoDia); F('preto total', mx(r.preto), .97);
  if (c.tipo === 'dia'){ F('pulo de brilho', mx(db), LIMITE.brilho24); const k = db.indexOf(mx(db)); c.obs = `maior pulo às ${c.quadros[k + 1].hora}`; }
  else { F('pulo de brilho', mx(db), LIMITE.brilho); F('cintila', c.tipo === 'fino' ? ci : 0, LIMITE.cintila); F('pisca', mx(r.pisca), c.tipo === 'fino' ? LIMITE.pisca : c.giro ? LIMITE.piscaGira : LIMITE.piscaMov); if (c.tipo === 'mov'){ F('estalo', e.r, LIMITE.estalo); c.obs = `maior estalo no quadro ${e.onde}`; } }
  if (falhas.length) ruins++; tab.push({ cena: c.nome, ok: !falhas.length, pisca: +mx(r.pisca).toFixed(4), estalo: +e.r.toFixed(2), brilho: +mx(db).toFixed(4), preto: +mx(r.preto).toFixed(3), estouro: +mx(r.estouro).toFixed(4), nan: r.nan, lum: [Math.min(...r.lum), mx(r.lum)].map((v) => +v.toFixed(3)) });
  console.log(falhas.length ? 'REPROVOU' : 'ok      ', c.nome.padEnd(30), `pisca ${(mx(r.pisca) * 100).toFixed(2)}%  cintila ${ci.toFixed(4)}  estalo ${e.r.toFixed(1)}  brilho ${mx(db).toFixed(3)}  preto ${(mx(r.preto) * 100).toFixed(0)}%  estouro ${(mx(r.estouro) * 100).toFixed(1)}%  nan ${r.nan}`, falhas.length ? '← ' + falhas.join('; ') : '', c.obs || '');
  if (A.fotos){ fs.mkdirSync(A.fotos, { recursive: true }); fs.writeFileSync(path.join(A.fotos, c.nome.replace(/[^\w]+/g, '-') + '.jpg'), Buffer.from(r.foto.split(',')[1], 'base64')); } }
if (erros.length){ ruins++; console.log('REPROVOU  erros na página:', [...new Set(erros)].slice(0, 4).join(' | ')); }
if (A.json) fs.writeFileSync(A.json, JSON.stringify(tab, null, 1));
console.log(ruins ? `\n${ruins} REPROVADAS` : '\nLUZ APROVADA', `· ${CENAS.length} cenas em ${((Date.now() - t0) / 1000).toFixed(0)} s`); await br.close(); srv.close(); process.exit(ruins ? 1 : 0);
