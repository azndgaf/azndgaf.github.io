// Encaixe do trecho do MASP na avenida que já existe, sem mexer no city.js: tira da cena pronta o que cai dentro do trecho e deixa o resto igual.
//   import { limpa, recorta, AREA } from '../obra/js/encaixe.js';
//   depois de buildCity e makeGround, ANTES de makeAtmosphere e makeLife:   limpa({ THREE, scene, boxes, trees, halos, lamps, caixas });
//   depois, sem pressa:   criaObra({ THREE, scene, base, dados: recorta(dados), lit })
export const AREA = { x0: -112, x1: 200, z0: -60, z1: 62 };
// prédio que o trecho substitui: até onde vai a troca nos fundos. A mata do Trianon do jogo, atrás dos 46 m, continua: é o fundo da nossa.
const FUNDO = { z0: -200, z1: 1500 }, MATA = { x0: -45, x1: 118, z: -46 };
// tira dos dados o que ficaria em cima do que o jogo mantém. travessa: true fecha a rua do museu com balizador, como na rua de verdade; o trânsito do jogo ainda passa por ela
export function recorta(D, { travessa = false } = {}){ const d = { ...D }; d.fundos = (D.fundos || []).filter((f) => { const x = f.contorno.map((p) => p[0]), c = (Math.min(...x) + Math.max(...x)) / 2; return c > AREA.x0 && c < AREA.x1; }); if (!travessa) d.marcos = D.marcos.filter((m) => m.tipo !== 'boca_fechada'); return d; }
const naFaixa = (x) => x > AREA.x0 && x < AREA.x1;
const mata = (x, z) => x > MATA.x0 && x < MATA.x1 && z < MATA.z && z > -140;
const cai = (x, y, z) => naFaixa(x) && z > FUNDO.z0 && z < FUNDO.z1 && !(mata(x, z) && y < 16);
const vale = (x, y, z) => Math.abs(x) < 520 && z > 62 && z < FUNDO.z1 && (naFaixa(x) || z > 190);      // o vale atrás do museu é nosso: as torres e o chão distantes do jogo tapariam a vista
const sai = (x, y, z) => cai(x, y, z) || vale(x, y, z);
const chaoSai = (x, y, z) => naFaixa(x) && z > AREA.z0 && z < FUNDO.z1 || Math.abs(x) < 1150 && z > 70;
export function limpa({ THREE, scene, boxes, trees, halos, lamps, caixas = [] }){
  const conta = { malhas: 0, triangulos: 0, copias: 0 }, v = new THREE.Vector3(), M = new THREE.Matrix4(); scene.updateMatrixWorld(true);
  const tira = (a, fora) => { if (a) for (let i = a.length - 1; i >= 0; i--) if (fora(a[i])) a.splice(i, 1); };
  scene.traverse((o) => { if (!o.isMesh || !o.geometry?.attributes?.position || o.isSkinnedMesh || o.material?.transparent && o.renderOrder > 20) return;
    if (o.isInstancedMesh){ // cópia dentro do trecho encolhe até sumir; as árvores são reescritas a cada passo, por isso a troca é no próprio setMatrixAt
      const base = o.setMatrixAt.bind(o), zero = new THREE.Matrix4().makeScale(0, 0, 0), copa = o.userData.part === 'folhas' || o.userData.part === 'troncos', fora = (m) => { v.setFromMatrixPosition(m).applyMatrix4(o.matrixWorld); return copa ? cai(v.x, 0, v.z) : sai(v.x, v.y, v.z); }; for (let i = 0; i < o.count; i++){ o.getMatrixAt(i, M); if (fora(M)){ base(i, zero); conta.copias++; } } o.instanceMatrix.needsUpdate = true; if (copa) o.setMatrixAt = (i, m) => base(i, fora(m) ? zero : m); return; }
    const g = o.geometry, P = g.attributes.position, I = g.index, n = I ? I.count : P.count, chao = o.isReflector || o.layers.mask === 4, idx = [], W = []; let mexeu = 0, novos = null; if (n < 3 || g.isInstancedBufferGeometry) return;
    { if (!g.boundingBox) g.computeBoundingBox(); const b = g.boundingBox.clone().applyMatrix4(o.matrixWorld); if (b.max.x < -1150 || b.min.x > 1150 || b.max.z < FUNDO.z0) return; }
    for (let i = 0; i < P.count; i++){ v.fromBufferAttribute(P, i).applyMatrix4(o.matrixWorld); W.push(v.x, v.y, v.z); }
    const nomes = Object.keys(g.attributes), le = (i) => { const q = { w: [W[i * 3], W[i * 3 + 1], W[i * 3 + 2]] }; for (const k of nomes){ const a = g.attributes[k]; q[k] = Array.from({ length: a.itemSize }, (_, c) => a.getComponent(i, c)); } return q; }, meio = (a, b, t) => { const q = {}; for (const k in a) q[k] = a[k].map((x, i) => x + (b[k][i] - x) * t); return q; };
    const parte = (T, e, c) => { const A = [], B = []; for (let i = 0; i < T.length; i++){ const a = T[i], b = T[(i + 1) % T.length], da = a.w[e] - c, db = b.w[e] - c; (da <= 0 ? A : B).push(a); if (da * db < 0){ const m = meio(a, b, da / (da - db)); A.push(m); B.push(m); } } return [A, B]; };
    const poe = (grupo) => { const ini = idx.length; for (let k = grupo.start; k < grupo.start + grupo.count; k += 3){ const t = [0, 1, 2].map((q) => I ? I.getX(k + q) : k + q), X = t.map((i) => W[i * 3]), Y = t.map((i) => W[i * 3 + 1]), Z = t.map((i) => W[i * 3 + 2]), lo = Math.min(...X), hi = Math.max(...X), zl = Math.min(...Z), zh = Math.max(...Z), raso = Math.max(...Y) - Math.min(...Y) < 1, teste = chao || raso && Y[0] < .3 && Math.max(hi - lo, zh - zl) > 200 ? chaoSai : sai;
        if (Math.max(hi - lo, zh - zl) > 40 && (raso && Y[0] < .5 || chao)){ // triângulo grande de chão: corta certo na linha, em vez de decidir pelo meio
          let L = [t.map(le)]; for (const [e, c] of [[0, -1150], [0, AREA.x0], [0, AREA.x1], [0, 1150], [2, AREA.z0], [2, AREA.z1], [2, 70]]) L = L.flatMap((T) => parte(T, e, c)).filter((T) => T.length > 2); novos ||= []; let f = 0; for (const T of L){ const c = [0, 1, 2].map((e) => T.reduce((s, q) => s + q.w[e], 0) / T.length); if (teste(...c)){ f = 1; continue; } for (let i = 1; i < T.length - 1; i++) for (const q of [T[0], T[i], T[i + 1]]){ idx.push(P.count + novos.length); novos.push(q); } } mexeu += f; continue; }
        if (teste((X[0] + X[1] + X[2]) / 3, (Y[0] + Y[1] + Y[2]) / 3, (Z[0] + Z[1] + Z[2]) / 3)) mexeu++; else idx.push(...t); } return { start: ini, count: idx.length - ini, materialIndex: grupo.materialIndex }; };
    const gr = g.groups.length ? g.groups.map((q) => poe({ ...q, count: Math.min(q.count, n - q.start) })) : (poe({ start: 0, count: n }), null); if (!mexeu) return; conta.malhas++; conta.triangulos += mexeu;
    if (!idx.length){ o.visible = false; o.userData.tirada = true; o.geometry = new THREE.BufferGeometry(); o.geometry.setAttribute('position', new THREE.BufferAttribute(new Float32Array(9), 3)); return; }
    const h = novos?.length ? new THREE.BufferGeometry() : g; if (novos?.length) for (const k of nomes){ const a = g.attributes[k], z = a.itemSize, F = a.normalized || !(a.array instanceof Float32Array) ? Float32Array : a.array.constructor, B = new F((P.count + novos.length) * z); for (let i = 0; i < P.count; i++) for (let c = 0; c < z; c++) B[i * z + c] = a.getComponent(i, c); novos.forEach((q, i) => B.set(q[k], (P.count + i) * z)); h.setAttribute(k, new THREE.BufferAttribute(B, z)); }
    h.setIndex(new THREE.BufferAttribute(new Uint32Array(idx), 1)); if (gr){ h.clearGroups(); for (const q of gr) if (q.count) h.addGroup(q.start, q.count, q.materialIndex); } if (h !== g){ h.computeBoundingSphere(); h.computeBoundingBox(); o.geometry = h; g.dispose(); } });
  // colisão, copa e luz: as listas do jogo perdem o que saiu e ganham as paredes novas
  tira(boxes, (b) => cai((b[0] + b[1]) / 2, 0, (b[2] + b[3]) / 2)); boxes?.push(...caixas); tira(trees, (t) => cai(t[0], 0, t[1])); tira(halos, (h) => sai(h.x ?? h[0], h.y ?? h[1], h.z ?? h[2])); void lamps; return conta; }
