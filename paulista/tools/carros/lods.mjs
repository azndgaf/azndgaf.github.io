// Quatro degraus de distância por carro (recado DR 1), todos saídos da MESMA malha de perto (rodas já alinhadas), com normal e cor copiadas dela:
// perto (até 30 mil triângulos), medio (11 mil), longe (4 mil) e minimo (900). Uso: node lods.mjs entrada.glb saida.glb
import { NodeIO, Document } from '@gltf-transform/core';
import { MeshoptSimplifier } from 'meshoptimizer';
await MeshoptSimplifier.ready;
const [, , src, dst] = process.argv, io = new NodeIO(), doc = await io.read(src), perto = doc.getRoot().listNodes().find((n) => n.getName() === 'perto');
const partes = perto.getMesh().listPrimitives().map((p) => { const a = (n) => { const x = p.getAttribute(n); return x ? new Float32Array(x.getArray()) : null; }; return { cls: p.getMaterial().getName(), P: a('POSITION'), N: a('NORMAL'), C: a('COLOR_0'), R: a('_RODA'), I: new Uint32Array(p.getIndices().getArray()) }; });
for (const m of partes) if (!m.R) m.R = new Float32Array(m.P.length / 3 * 4);
// solda vértices de mesma posição, normal parecida, cor e roda, para a redução enxergar superfície contínua
function solda(m, ang){ const mapa = new Map(), rem = new Uint32Array(m.P.length / 3), P = [], N = [], C = [], R = []; const q = (v, k) => Math.round(v * k);
  for (let i = 0; i < rem.length; i++){ const k = [q(m.P[i * 3], 2000), q(m.P[i * 3 + 1], 2000), q(m.P[i * 3 + 2], 2000), q(m.N[i * 3], ang), q(m.N[i * 3 + 1], ang), q(m.N[i * 3 + 2], ang), q(m.C[i * 3], 12), q(m.C[i * 3 + 1], 12), q(m.C[i * 3 + 2], 12), q(m.R[i * 4], 50), q(m.R[i * 4 + 3], 50)].join(); let id = mapa.get(k);
    if (id === undefined){ id = P.length / 3; mapa.set(k, id); for (let c = 0; c < 3; c++){ P.push(m.P[i * 3 + c]); N.push(m.N[i * 3 + c]); C.push(m.C[i * 3 + c]); } for (let c = 0; c < 4; c++) R.push(m.R[i * 4 + c]); } rem[i] = id; }
  const I = []; for (let t = 0; t < m.I.length; t += 3){ const a = rem[m.I[t]], b = rem[m.I[t + 1]], c = rem[m.I[t + 2]]; if (a !== b && b !== c && a !== c) I.push(a, b, c); }
  return { cls: m.cls, P: new Float32Array(P), N: new Float32Array(N), C: new Float32Array(C), R: new Float32Array(R), I: new Uint32Array(I) }; }
// roda e corpo separados: a roda nunca se funde com a carroceria
const sep = []; for (const m of partes.map((x) => solda(x, 6))){ const c = [], r = []; for (let t = 0; t < m.I.length; t += 3) (m.R[m.I[t] * 4 + 2] > 0 ? r : c).push(m.I[t], m.I[t + 1], m.I[t + 2]); if (c.length) sep.push({ ...m, roda: false, I: new Uint32Array(c) }); if (r.length) sep.push({ ...m, roda: true, I: new Uint32Array(r) }); }
// triângulos que aparecem de fora com o vidro opaco: projeta de 34 direções num buffer de profundidade; o que nunca aparece (bancos, forro, mecânica) sai dos degraus de longe
{ const L = 420, dirs = []; for (const el of [-8, 12, 40, 75]) for (let k = 0; k < (el > 70 ? 4 : 10); k++){ const a = k * Math.PI * 2 / (el > 70 ? 4 : 10) + .13, e = el * Math.PI / 180; dirs.push([Math.cos(e) * Math.cos(a), Math.sin(e), Math.cos(e) * Math.sin(a)]); }
  let ext = 0; for (const m of sep) for (let i = 0; i < m.P.length; i++) ext = Math.max(ext, Math.abs(m.P[i])); const T = sep.map((m) => new Uint8Array(m.I.length / 3));
  for (const d of dirs){ const u0 = Math.abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0], cr = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], nu = (a) => { const l = Math.hypot(...a); return a.map((x) => x / l); }, r = nu(cr(u0, d)), u = cr(d, r), Z = new Float32Array(L * L).fill(-1e9), ID = new Int32Array(L * L).fill(-1), k = L / (2.1 * ext); let base = 0;
    for (const m of sep){ for (let t = 0; t < m.I.length; t += 3){ const q = []; for (let c = 0; c < 3; c++){ const o = m.I[t + c] * 3, x = m.P[o], y = m.P[o + 1], z = m.P[o + 2]; q.push([(x * r[0] + y * r[1] + z * r[2]) * k + L / 2, (x * u[0] + y * u[1] + z * u[2]) * k + L / 2, x * d[0] + y * d[1] + z * d[2]]); }
        const [a, b, c] = q, ar = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]); if (Math.abs(ar) < 1e-4) continue; const x0 = Math.max(0, Math.floor(Math.min(a[0], b[0], c[0]))), x1 = Math.min(L - 1, Math.ceil(Math.max(a[0], b[0], c[0]))), y0 = Math.max(0, Math.floor(Math.min(a[1], b[1], c[1]))), y1 = Math.min(L - 1, Math.ceil(Math.max(a[1], b[1], c[1])));
        for (let y = y0; y <= y1; y++) for (let x = x0; x <= x1; x++){ const w1 = ((x - a[0]) * (c[1] - a[1]) - (y - a[1]) * (c[0] - a[0])) / ar, w2 = ((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])) / ar; if (w1 < -.02 || w2 < -.02 || w1 + w2 > 1.02) continue; const z = a[2] + w1 * (b[2] - a[2]) + w2 * (c[2] - a[2]), i = y * L + x; if (z > Z[i]){ Z[i] = z; ID[i] = base + t / 3; } } } base += m.I.length / 3; }
    for (const id of ID){ if (id < 0) continue; let k = id, n = 0; while (k >= T[n].length){ k -= T[n].length; n++; } T[n][k] = 1; } }
  sep.forEach((m, n) => { const F = []; for (let t = 0; t < T[n].length; t++) if (T[n][t]) F.push(m.I[t * 3], m.I[t * 3 + 1], m.I[t * 3 + 2]); m.fora = new Uint32Array(F); }); }
const total = sep.reduce((a, m) => a + m.I.length / 3, 0), out = new Document(), buf = out.createBuffer(), no = out.createNode('carro'); out.createScene().addChild(no); const conta = {};
const PESO = { pintura: 1.5, vidro: 1.3, luz: 1, resto: .9 };
for (const [nome, alvo, erro] of [['perto', 30000, .004], ['medio', 11000, .012], ['longe', 4000, .035], ['minimo', 900, .12]]){
  const mesh = out.createMesh(nome), so = nome === 'longe' || nome === 'minimo', src3 = (m) => so ? m.fora : m.I, peso = (m) => m.roda ? 1 : PESO[m.cls] || 1, area = (m) => Math.sqrt(src3(m).length / 3) * peso(m), somaP = sep.reduce((a, m) => a + (so ? area(m) : src3(m).length / 3 * peso(m)), 0); conta[nome] = 0; const porCls = new Map();
  for (const m of sep){ const parte = Math.max(nome === 'minimo' ? 20 : 60, Math.floor(alvo * (so ? area(m) : src3(m).length / 3 * peso(m)) / somaP)) * 3, S = src3(m); let I = S;
    if (total > alvo && I.length > parte){ const at = new Float32Array(m.P.length * 2); for (let i = 0; i < m.P.length / 3; i++) for (let c = 0; c < 3; c++){ at[i * 6 + c] = m.N[i * 3 + c]; at[i * 6 + 3 + c] = m.C[i * 3 + c]; } const w = nome === 'minimo' ? .08 : .3;
      [I] = MeshoptSimplifier.simplifyWithAttributes(S, m.P, 3, at, 6, [w, w, w, w * 3, w * 3, w * 3], null, parte, erro);
      if (so && I.length > parte * 1.5){ const [J] = MeshoptSimplifier.simplifyWithAttributes(S, m.P, 3, at, 6, [w * .3, w * .3, w * .3, w * 2, w * 2, w * 2], null, parte, erro * 5, ['Permissive']); if (J.length && J.length < I.length) I = J; }
      if ((nome === 'longe' || nome === 'minimo') && I.length > parte * 1.6){ const [J] = MeshoptSimplifier.simplifySloppy(S, m.P, 3, null, Math.floor(parte * 1.2 / 3) * 3, erro * 2); if (J.length > 30 && J.length < I.length) I = J; } }
    if (!I.length) continue; const g = porCls.get(m.cls) || { P: [], N: [], C: [], R: [], I: [] }, rem = new Map();
    for (const v of I){ let id = rem.get(v); if (id === undefined){ id = g.P.length / 3; rem.set(v, id); for (let c = 0; c < 3; c++){ g.P.push(m.P[v * 3 + c]); g.N.push(m.N[v * 3 + c]); g.C.push(m.C[v * 3 + c]); } for (let c = 0; c < 4; c++) g.R.push(m.R[v * 4 + c]); } g.I.push(id); } porCls.set(m.cls, g); }
  for (const [cls, g] of porCls){ const ac = (t, arr) => out.createAccessor().setType(t).setArray(arr).setBuffer(buf), nv = g.P.length / 3;
    mesh.addPrimitive(out.createPrimitive().setAttribute('POSITION', ac('VEC3', new Float32Array(g.P))).setAttribute('NORMAL', ac('VEC3', new Float32Array(g.N))).setAttribute('COLOR_0', ac('VEC3', new Float32Array(g.C))).setAttribute('_RODA', ac('VEC4', new Float32Array(g.R))).setIndices(ac('SCALAR', nv < 65536 ? new Uint16Array(g.I) : new Uint32Array(g.I))).setMaterial(out.createMaterial(cls))); conta[nome] += g.I.length / 3; }
  no.addChild(out.createNode(nome).setMesh(mesh)); }
await io.write(dst, out); console.log(JSON.stringify({ arq: dst.split('/').pop(), origem: Math.round(partes.reduce((a, m) => a + m.I.length / 3, 0)), ...conta }));
