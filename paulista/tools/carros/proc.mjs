// Prepara um carro da biblioteca pedrosoandre/carros para o trânsito: tira emblemas e placas pelo nome das peças,
// junta tudo em quatro grupos (pintura, vidro, luz, resto) com a cor por vértice, reduz os triângulos e põe na escala real.
import fs from 'node:fs'; import { execFileSync } from 'node:child_process';
import { NodeIO, Document } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder, MeshoptEncoder, MeshoptSimplifier } from 'meshoptimizer';
const [src, dst, lenStr, flipStr, paintJson, trisStr, rulesJson] = process.argv.slice(2); const DBG = process.env.DBG;
const RULES = JSON.parse(rulesJson || '{}'), rx = (k) => RULES[k] ? new RegExp(RULES[k], 'i') : null, DROP = rx('drop'), PNEU = rx('pneu'), NPAINT = rx('paint'), NGLASS = rx('glass'), NLIGHT = rx('light'), NDARK = rx('dark'), NMETAL = rx('metal');
const LEN = +lenStr, FLIP = flipStr === '1', PAINT = JSON.parse(paintJson || '[]'), TRIS = +(trisStr || 12000);
await MeshoptDecoder.ready; await MeshoptEncoder.ready; await MeshoptSimplifier.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
const doc = await io.read(src), root = doc.getRoot();
const RX = /logo|emblem|badge|placa|plate|licen|brand|marca|decal|sticker|adesivo|lettering|letreiro/i, removed = [];
for (const n of root.listNodes()) if ((RX.test(n.getName()) || (DROP && DROP.test(n.getName()))) && n.getMesh()){ removed.push(n.getName()); n.setMesh(null); }
for (const m of root.listMeshes()) if (RX.test(m.getName())){ removed.push('malha ' + m.getName()); for (const p of m.listPrimitives()) m.removePrimitive(p); }
// texturas -> 48x48 RGBA cru, para amostrar a cor em cada vértice
const texPix = new Map();
for (const t of root.listTextures()){ const img = t.getImage(); if (!img) continue; const f = `/home/claude/cars/tmp/t.${(t.getMimeType() || 'image/png').split('/')[1]}`; fs.writeFileSync(f, img);
  try { execFileSync('python3', ['-I', '-c', `from PIL import Image; import sys; im=Image.open(sys.argv[1]).convert('RGBA').resize((48,48)); open(sys.argv[1]+'.raw','wb').write(im.tobytes())`, f]); texPix.set(t, fs.readFileSync(f + '.raw')); } catch (e) { /* formato não lido: fica a cor do material */ } }
const s2l = (c) => c <= .04045 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4);
const groups = { pintura: [], vidro: [], luz: [], resto: [] }, stats = { tris: 0, mats: new Set() }, all = [], dropped = [];
const mat3n = (m) => { const a = m[0], b = m[1], c = m[2], d = m[4], e = m[5], f = m[6], g = m[8], h = m[9], i = m[10]; return [a, b, c, d, e, f, g, h, i]; };
for (const node of root.listNodes()){
  const mesh = node.getMesh(); if (!mesh) continue; const W = node.getWorldMatrix(), R3 = mat3n(W);
  for (const prim of mesh.listPrimitives()){
    if (prim.getMode() !== 4) continue; const P = prim.getAttribute('POSITION'); if (!P) continue;
    const N = prim.getAttribute('NORMAL'), UV = prim.getAttribute('TEXCOORD_0'), C0 = prim.getAttribute('COLOR_0'), I = prim.getIndices(), mat = prim.getMaterial();
    const name = mat ? mat.getName() : '', base = mat ? mat.getBaseColorFactor() : [1, 1, 1, 1], em = mat ? mat.getEmissiveFactor() : [0, 0, 0], tex = mat ? mat.getBaseColorTexture() : null, pix = tex ? texPix.get(tex) : null;
    stats.mats.add(name);
    const tr = mat && mat.getExtension('KHR_materials_transmission');
    let cls = 'resto', force = null; const nn = node.getName() + ' ' + name;
    if (DROP && DROP.test(nn)) continue;
    if (NGLASS && NGLASS.test(nn)) cls = 'vidro'; else if (NLIGHT && NLIGHT.test(nn)) cls = 'luz'; else if (NDARK && NDARK.test(nn)){ cls = 'resto'; force = [.012, .012, .013]; } else if (NMETAL && NMETAL.test(nn)){ cls = 'resto'; force = [.55, .56, .58]; } else if (NPAINT && NPAINT.test(nn)) cls = 'pintura';
    else if (NPAINT) cls = RULES.rest || 'resto';
    else if (PAINT.includes(name)) cls = 'pintura';
    else if ((mat && mat.getAlphaMode() === 'BLEND' && base[3] < .9) || tr || /glass|vidro|window|windscreen|windshield|janela|parabrisa/i.test(name)) cls = 'vidro';
    else if (em[0] + em[1] + em[2] > .3 || /light|farol|lamp|lantern|refletor|seta|led|brake|freio|signal|pisca/i.test(name)) cls = 'luz';
    const n = P.getCount(), v = [0, 0, 0], g = groups[cls], off = g.length ? g.count : 0;
    const pos = new Float32Array(n * 3), nor = new Float32Array(n * 3), col = new Float32Array(n * 3);
    for (let k = 0; k < n; k++){
      P.getElement(k, v); const x = v[0], y = v[1], z = v[2];
      pos[k * 3] = W[0] * x + W[4] * y + W[8] * z + W[12]; pos[k * 3 + 1] = W[1] * x + W[5] * y + W[9] * z + W[13]; pos[k * 3 + 2] = W[2] * x + W[6] * y + W[10] * z + W[14];
      if (N){ N.getElement(k, v); const a = R3[0] * v[0] + R3[3] * v[1] + R3[6] * v[2], b = R3[1] * v[0] + R3[4] * v[1] + R3[7] * v[2], c = R3[2] * v[0] + R3[5] * v[1] + R3[8] * v[2], l = Math.hypot(a, b, c) || 1; nor[k * 3] = a / l; nor[k * 3 + 1] = b / l; nor[k * 3 + 2] = c / l; }
      let r = base[0], gg = base[1], b2 = base[2];
      if (pix && UV){ const uv = [0, 0]; UV.getElement(k, uv); const tx = Math.min(47, Math.max(0, Math.floor((uv[0] - Math.floor(uv[0])) * 48))), ty = Math.min(47, Math.max(0, Math.floor((uv[1] - Math.floor(uv[1])) * 48))), o = (ty * 48 + tx) * 4; r *= s2l(pix[o] / 255); gg *= s2l(pix[o + 1] / 255); b2 *= s2l(pix[o + 2] / 255); }
      if (C0){ const c = [1, 1, 1, 1]; C0.getElement(k, c); r *= c[0]; gg *= c[1]; b2 *= c[2]; }
      if (force){ r = force[0]; gg = force[1]; b2 = force[2]; }
      if (cls === 'pintura'){ r = gg = b2 = 1; }
      col[k * 3] = r; col[k * 3 + 1] = gg; col[k * 3 + 2] = b2;
    }
    const idx = I ? Array.from(I.getArray()) : Array.from({ length: n }, (_, k) => k);
    const det = W[0] * (W[5] * W[10] - W[6] * W[9]) - W[4] * (W[1] * W[10] - W[2] * W[9]) + W[8] * (W[1] * W[6] - W[2] * W[5]);
    if (det < 0) for (let k = 0; k < idx.length; k += 3){ const t = idx[k + 1]; idx[k + 1] = idx[k + 2]; idx[k + 2] = t; }
    let b = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]; for (let k = 0; k < n; k++) for (let a = 0; a < 3; a++){ b[a] = Math.min(b[a], pos[k * 3 + a]); b[a + 3] = Math.max(b[a + 3], pos[k * 3 + a]); }
    all.push({ cls, pos, nor, col, idx, b, nn });
  }
}
{ // caixa robusta: mediana ponderada dos centros; sai o que é plano e enorme (chão, sombra) e o que fica longe do corpo
  const cs = [0, 1, 2].map((a) => all.flatMap((p) => Array(Math.max(1, Math.round(Math.sqrt(p.idx.length)))).fill((p.b[a] + p.b[a + 3]) / 2)).sort((x, y) => x - y));
  const med = cs.map((c) => c[c.length >> 1]), ext = [0, 1, 2].map((a) => { const d = all.flatMap((p) => Array(Math.max(1, Math.round(Math.sqrt(p.idx.length)))).fill(Math.max(Math.abs(p.b[a] - med[a]), Math.abs(p.b[a + 3] - med[a])))).sort((x, y) => x - y); return d[Math.floor(d.length * .9)]; });
  const R0 = Math.max(...ext) * 1.6;
  for (const p of all){
    const d = [p.b[3] - p.b[0], p.b[4] - p.b[1], p.b[5] - p.b[2]], mx = Math.max(...d), mn = Math.min(...d), far = [0, 1, 2].some((a) => Math.abs((p.b[a] + p.b[a + 3]) / 2 - med[a]) > R0 || d[a] > R0 * 2.2);
    if (DBG && mx > R0 * 1.2) console.error('grande', p.nn, d.map((x) => +x.toFixed(2)), 'R0', +R0.toFixed(2), 'tris', p.idx.length / 3);
    if (far || (mn < mx * .004 && mx > R0 * 1.1 && p.idx.length <= 24)){ dropped.push(p.nn); continue; }
    groups[p.cls].push(p); stats.tris += p.idx.length / 3;
  }
}
// junta cada grupo, solda vértices iguais e mede a caixa do carro inteiro
let bb = [1e9, 1e9, 1e9, -1e9, -1e9, -1e9];
const merged = {};
for (const [cls, parts] of Object.entries(groups)){
  if (!parts.length) continue; const map = new Map(), P = [], N = [], C = [], I = [], T = [];
  for (const p of parts) for (const k of p.idx){
    const x = p.pos[k * 3], y = p.pos[k * 3 + 1], z = p.pos[k * 3 + 2];
    const tp = PNEU && PNEU.test(p.nn) ? 1 : 0;
    const key = `${tp}|${Math.round(x * 2000)},${Math.round(y * 2000)},${Math.round(z * 2000)},${Math.round(p.nor[k * 3] * 40)},${Math.round(p.nor[k * 3 + 1] * 40)},${Math.round(p.nor[k * 3 + 2] * 40)},${Math.round(p.col[k * 3] * 64)},${Math.round(p.col[k * 3 + 1] * 64)},${Math.round(p.col[k * 3 + 2] * 64)}`;
    let id = map.get(key); if (id === undefined){ id = P.length / 3; map.set(key, id); P.push(x, y, z); N.push(p.nor[k * 3], p.nor[k * 3 + 1], p.nor[k * 3 + 2]); C.push(p.col[k * 3], p.col[k * 3 + 1], p.col[k * 3 + 2]); T.push(tp);
      bb = [Math.min(bb[0], x), Math.min(bb[1], y), Math.min(bb[2], z), Math.max(bb[3], x), Math.max(bb[4], y), Math.max(bb[5], z)]; }
    I.push(id);
  }
  merged[cls] = { P: new Float32Array(P), N: new Float32Array(N), C: new Float32Array(C), I: new Uint32Array(I), T };
}
// escala real: o comprimento (maior lado no chão) vira LEN metros no eixo x; rodas no chão; centro na origem
const dx = bb[3] - bb[0], dz = bb[5] - bb[2], alongX = dx >= dz, s = LEN / Math.max(dx, dz), cx = (bb[0] + bb[3]) / 2, cz = (bb[2] + bb[5]) / 2, sg = FLIP ? -1 : 1;
const total = Object.values(merged).reduce((a, m) => a + m.I.length / 3, 0), out = new Document(), buf = out.createBuffer(), sloppy = [];
for (const m of Object.values(merged)) for (let k = 0; k < m.P.length; k += 3){
  const x = (m.P[k] - cx) * s, y = (m.P[k + 1] - bb[1]) * s, z = (m.P[k + 2] - cz) * s, nx = m.N[k], nz = m.N[k + 2];
  if (alongX){ m.P[k] = sg * x; m.P[k + 2] = sg * z; m.N[k] = sg * nx; m.N[k + 2] = sg * nz; } else { m.P[k] = sg * z; m.P[k + 2] = -sg * x; m.N[k] = sg * nz; m.N[k + 2] = -sg * nx; }
  m.P[k + 1] = y;
}
const EMB = RULES.emb || [], apag = { n: 0 }, HUB = RULES.hub ? new RegExp(RULES.hub.rx, 'i') : null, hubs = [];
if (HUB) for (const p of all){ if (!HUB.test(p.nn)) continue; const rx0 = (p.b[0] + p.b[3]) / 2, ry0 = (p.b[1] + p.b[4]) / 2, rz0 = (p.b[2] + p.b[5]) / 2, X = (rx0 - cx) * s, Y = (ry0 - bb[1]) * s, Z = (rz0 - cz) * s; hubs.push(alongX ? [sg * X, Y] : [sg * Z, Y]); }
const halfW = (alongX ? dz : dx) * s / 2;
for (const [cls, m] of Object.entries(merged)){
  if (cls === 'pintura' || cls === 'luz' || cls === 'vidro' || (!EMB.length && !hubs.length)) continue; const keep = [];
  for (let k = 0; k < m.I.length; k += 3){
    const a = m.I[k] * 3, b = m.I[k + 1] * 3, c = m.I[k + 2] * 3, x = (m.P[a] + m.P[b] + m.P[c]) / 3, y = (m.P[a + 1] + m.P[b + 1] + m.P[c + 1]) / 3, z = (m.P[a + 2] + m.P[b + 2] + m.P[c + 2]) / 3;
    const lum = (m.C[a] + m.C[a + 1] + m.C[a + 2]) / 3, hit = EMB.some(([x0, x1, y0, y1, zh, lmin]) => x > x0 && x < x1 && y > y0 && y < y1 && Math.abs(z) < zh && lum > (lmin ?? .06));
    const hubHit = Math.abs(z) > halfW * .62 && hubs.some(([hx, hy]) => Math.hypot(x - hx, y - hy) < RULES.hub.r);
    if (hit || hubHit) apag.n++; else keep.push(m.I[k], m.I[k + 1], m.I[k + 2]);
  }
  m.I = new Uint32Array(keep);
}
const rodas = [];
if (PNEU){
  const pts = []; for (const m of Object.values(merged)) for (let k = 0; k < m.T.length; k++) if (m.T[k]) pts.push([m.P[k * 3], m.P[k * 3 + 1], m.P[k * 3 + 2]]);
  const moto = halfW < .6;                                             // moto: as duas rodas ficam no meio
  for (const lado of (moto ? [0] : [1, -1])){
    const ps = pts.filter((p) => moto || Math.sign(p[2]) === lado).sort((a, b) => a[0] - b[0]); let g = [];
    const fecha = () => { if (g.length < 12){ g = []; return; } const xs = g.map((p) => p[0]), ys = g.map((p) => p[1]), zs = g.map((p) => p[2]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
      rodas.push({ cx: (x0 + x1) / 2, cy: (y0 + y1) / 2, r: Math.max(x1 - x0, y1 - y0) / 2, z0: Math.min(...zs), z1: Math.max(...zs) }); g = []; };
    for (const p of ps){ if (g.length && p[0] - g[g.length - 1][0] > .3) fecha(); g.push(p); } fecha();
  }
  for (const [cls, m] of Object.entries(merged)){
    const nv = m.P.length / 3, de = new Int8Array(nv).fill(-1);
    if (cls !== 'pintura' && cls !== 'vidro') for (let k = 0; k < nv; k++){ const x = m.P[k * 3], y = m.P[k * 3 + 1], z = m.P[k * 3 + 2];
      for (let w = 0; w < rodas.length; w++){ const R = rodas[w]; if (z > R.z0 - .05 && z < R.z1 + .05 && Math.hypot(x - R.cx, y - R.cy) <= R.r * 1.01){ de[k] = w; break; } } }
    // só gira o triângulo que está inteiro numa roda; vértice dividido entre roda e carroceria é duplicado
    const P = Array.from(m.P), Nn = Array.from(m.N), Cc = Array.from(m.C), Rr = new Array(nv * 4).fill(0), dup = new Map(), I = Array.from(m.I), usadoFora = new Uint8Array(nv);
    const triRoda = new Int8Array(I.length / 3);
    for (let t = 0; t < I.length; t += 3){ const a = de[I[t]], b = de[I[t + 1]], c = de[I[t + 2]]; triRoda[t / 3] = (a >= 0 && a === b && b === c) ? a : -1; if (triRoda[t / 3] < 0){ usadoFora[I[t]] = usadoFora[I[t + 1]] = usadoFora[I[t + 2]] = 1; } }
    for (let t = 0; t < I.length; t += 3){ const w = triRoda[t / 3]; if (w < 0) continue; const R = rodas[w];
      for (let c = 0; c < 3; c++){ let v = I[t + c]; if (usadoFora[v]){ let d = dup.get(v); if (d === undefined){ d = P.length / 3; dup.set(v, d); P.push(P[v * 3], P[v * 3 + 1], P[v * 3 + 2]); Nn.push(Nn[v * 3], Nn[v * 3 + 1], Nn[v * 3 + 2]); Cc.push(Cc[v * 3], Cc[v * 3 + 1], Cc[v * 3 + 2]); Rr.push(0, 0, 0, 0); } v = d; I[t + c] = d; }
        Rr[v * 4] = R.cx; Rr[v * 4 + 1] = R.cy; Rr[v * 4 + 2] = R.r; Rr[v * 4 + 3] = (R.z0 + R.z1) / 2; } }
    m.P = new Float32Array(P); m.N = new Float32Array(Nn); m.C = new Float32Array(Cc); m.R = new Float32Array(Rr); m.I = new Uint32Array(I);
  }
}
for (const m of Object.values(merged)) if (!m.R) m.R = new Float32Array(m.P.length / 3 * 4);
const outTris = {}, node = out.createNode('carro'); out.createScene().addChild(node);
// perto: reducao cuidadosa (erro de ate 2% do tamanho, nunca a grosseira). longe: reducao grosseira, para carros a mais de 40 m.
for (const [lod, alvo] of [['perto', TRIS], ['longe', 3600]]){
  const mesh = out.createMesh(lod); outTris[lod] = 0;
  for (const [cls, m] of Object.entries(merged)){
    const target = Math.max(lod === 'perto' ? 600 : 150, Math.floor(alvo * (m.I.length / 3) / total)) * 3;
    let I = m.I;
    if (I.length > target){
      if (lod === 'perto'){ if (cls === 'pintura' && I.length / 3 > 45000){ const [res] = MeshoptSimplifier.simplifyWithAttributes(I, m.P, 3, m.N, 3, [.8, .8, .8], null, 45000 * 3, 0.003); I = res; }
      if (cls !== 'pintura' && cls !== 'vidro'){ let [res] = MeshoptSimplifier.simplifyWithAttributes(I, m.P, 3, m.N, 3, [.6, .6, .6], null, target, 0.01); I = res; } }
      else { let [res] = MeshoptSimplifier.simplify(I, m.P, 3, target, 0.06); if (res.length > target * 1.8){ [res] = MeshoptSimplifier.simplifySloppy(I, m.P, 3, null, target, 0.05); sloppy.push(cls); } I = res; }
    }
    const remap = new Int32Array(m.P.length / 3).fill(-1), P = [], N = [], C = [], RD = [], J = new Uint32Array(I.length);
    for (let k = 0; k < I.length; k++){ let id = remap[I[k]]; if (id < 0){ id = P.length / 3; remap[I[k]] = id; const o = I[k] * 3; P.push(m.P[o], m.P[o + 1], m.P[o + 2]); N.push(m.N[o], m.N[o + 1], m.N[o + 2]); C.push(m.C[o], m.C[o + 1], m.C[o + 2]); const o4 = I[k] * 4; RD.push(m.R[o4], m.R[o4 + 1], m.R[o4 + 2], m.R[o4 + 3]); } J[k] = id; }
    if (!J.length) continue;
    mesh.addPrimitive(out.createPrimitive().setAttribute('POSITION', out.createAccessor().setType('VEC3').setArray(new Float32Array(P)).setBuffer(buf)).setAttribute('NORMAL', out.createAccessor().setType('VEC3').setArray(new Float32Array(N)).setBuffer(buf))
      .setAttribute('COLOR_0', out.createAccessor().setType('VEC3').setArray(new Float32Array(C)).setBuffer(buf)).setAttribute('_RODA', out.createAccessor().setType('VEC4').setArray(new Float32Array(RD)).setBuffer(buf)).setIndices(out.createAccessor().setType('SCALAR').setArray(J).setBuffer(buf)).setMaterial(out.createMaterial(cls)));
    outTris[lod] += I.length / 3;
  }
  node.addChild(out.createNode(lod).setMesh(mesh));
}
await new NodeIO().write(dst, out);
const w = (alongX ? dz : dx) * s, h = (bb[4] - bb[1]) * s;
console.log(JSON.stringify({ arquivo: dst.split('/').pop(), materiais: stats.mats.size, tris_antes: Math.round(stats.tris), tris_perto: Math.round(outTris.perto), tris_longe: Math.round(outTris.longe), grupos: Object.fromEntries(Object.entries(merged).map(([k, m]) => [k, Math.round(m.I.length / 3)])), largura: +w.toFixed(2), altura: +h.toFixed(2), emblemas_apagados: apag.n, rodas: rodas.map((r) => [+r.cx.toFixed(2), +r.cy.toFixed(2), +r.r.toFixed(3), +((r.z0 + r.z1) / 2).toFixed(2)]), removidos: removed.filter((x) => !x.startsWith('malha ')), fora: dropped.slice(0, 8), grosseiro: sloppy, kb: Math.round(fs.statSync(dst).size / 1024) }));
