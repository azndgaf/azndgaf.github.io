// carro.js: abre um .glb do ateliê (um nó por peça, nomes do campo/carros/LEIA.md) e monta o carro articulado:
// portas, capô e tampa na dobradiça, rodas que giram e esterçam, volante, luzes. Serve para qualquer carro no mesmo formato: tudo é medido na malha.
// Eixos: +Y cima, +Z frente, +X esquerda. Origem no chão, no meio dos eixos.
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { cofre } from './cofre.js';
import { TRANSPARENTES, fichaVertice } from './materiais.js';
import { Junta, luzes } from './completo.js';
import { prepara } from './malha.js';

const TX = await import('../texturas/materiais.js').catch(() => null);      // só para o UV certo de pneu e disco (uvDaRoda); sem a pasta, fica o UV do arquivo
// peças que existem dos dois lados e são independentes; as outras com _e/_d são metades de uma peça só
const DE_LADO = /^(paralama|porta_f|porta_t|farol|lanterna|retrovisor|vidro_l\d|roda_f|roda_t|banco_f|banco_t)$/;
// o que é peça móvel; todo o resto vira o "corpo"
const MOVEL = /^(capo|tampa|porta_[ft]_[ed]|parachoque_[ft]|retrovisor_[ed]|paralama_[ed]|farol_[ed]|lanterna_[ed]|grade|placa_[ft]|emblema_[ft]|vidro_l\d_[ed]|vidro_t|parabrisa|roda_[ft]_[ed]|calota_[ft]_[ed]|volante|tampao)$/;

// carga: lê o arquivo e devolve o modelo cru, com float32 e sem transformação de nó. Guarde e reuse: vários carros saem do mesmo modelo
// a ficha do ateliê (<id>.json ao lado dos .glb): pivôs, eixo do volante, olho, medidas, porta-malas
const fichas = new Map(); function ficha0(url){ const u = url.replace(/-l\d\.glb(\?.*)?$/, '.json'); if (u === url || /prova\//.test(u)) return Promise.resolve(null); if (!fichas.has(u)) fichas.set(u, fetch(u).then((r) => r.ok ? r.json() : null).catch(() => null)); return fichas.get(u); }
const ld = new GLTFLoader(); ld.setMeshoptDecoder(MeshoptDecoder); const guardados = new Map();
// L0 enxuto (enxuga.mjs): mesmas peças e mesma cara com menos triângulo. Quem não está na lista abre o arquivo do ateliê. ?inteiro compara
export const LEVES = new Set(['tor-quintal-l0.glb', 'tor-caixote-l0.glb', 'tor-terceirao-l0.glb', 'druida-l0.glb', 'racha-l0.glb', '421-l0.glb', 'bijuteria-l0.glb', 'chaveco-l0.glb', 'grisalho-l0.glb', 'fiasco-um-l0.glb', 'cidadao-l0.glb', '48x-l0.glb']); const leve = (url) => { const n = url.split('?')[0].split('/').pop(); return /prontos\//.test(url) && LEVES.has(n) && !/[?&]inteiro/.test(globalThis.location?.search || '') ? new URL('./leve/' + n, import.meta.url).href : url; };
export function carrega(url){ if (!guardados.has(url)) guardados.set(url, Promise.all([ld.loadAsync(leve(url)), ficha0(url)]).then(([g, j]) => modelo(g.scene, url, j))); return guardados.get(url); }
export async function abre(buffer){ return modelo((await ld.parseAsync(buffer, '')).scene, 'arquivo'); }

function limpa(o){ o.updateWorldMatrix(true, false); const a = o.geometry, g = new THREE.BufferGeometry(), n = a.attributes.position.count, P = new Float32Array(n * 3), N = new Float32Array(n * 3), T = new Float32Array(n * 2), v = new THREE.Vector3(), nm = new THREE.Matrix3().getNormalMatrix(o.matrixWorld), uv = a.attributes.uv;
  for (let i = 0; i < n; i++){ v.fromBufferAttribute(a.attributes.position, i).applyMatrix4(o.matrixWorld).toArray(P, i * 3); v.fromBufferAttribute(a.attributes.normal, i).applyMatrix3(nm).normalize().toArray(N, i * 3); if (uv){ T[i * 2] = uv.getX(i); T[i * 2 + 1] = uv.getY(i); } }
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setAttribute('uv', new THREE.BufferAttribute(T, 2)); g.setIndex(new THREE.BufferAttribute(new Uint32Array(a.index.array), 1)); return g; }

// só os triângulos cujo meio passa no teste, com os vértices enxugados
function fatia(g, f){ const P = g.attributes.position.array, I = g.index.array, m = new Map(), idx = [], vs = []; for (let i = 0; i < I.length; i += 3){ if (!f((P[I[i] * 3 + 2] + P[I[i + 1] * 3 + 2] + P[I[i + 2] * 3 + 2]) / 3)) continue; for (let k = 0; k < 3; k++){ const v = I[i + k]; let w = m.get(v); if (w === undefined){ w = vs.length; m.set(v, w); vs.push(v); } idx.push(w); } } if (!idx.length) return null; const o = new THREE.BufferGeometry(); for (const k in g.attributes){ const a = g.attributes[k], d = new Float32Array(vs.length * a.itemSize); vs.forEach((v, i) => { for (let t = 0; t < a.itemSize; t++) d[i * a.itemSize + t] = a.array[v * a.itemSize + t]; }); o.setAttribute(k, new THREE.BufferAttribute(d, a.itemSize)); } o.setIndex(new THREE.BufferAttribute(new Uint32Array(idx), 1)); return o; }
function modelo(cena, url, J = null){
  const pecas = new Map(); let tri = 0, tri0 = 0; cena.traverse((o) => { if (o.isMesh) tri0 += o.geometry.index.count / 3; }); cena.updateMatrixWorld(true);      // peca -> Map(material -> [geometrias])
  cena.traverse((o) => { if (!o.isMesh) return; let no = o; while (no.parent && no.parent !== cena && !no.name.match(/^[a-z]/)) no = no.parent; let nome = (o.parent && o.parent !== cena && o.parent.type === 'Group' && o.parent.name ? o.parent.name : o.name).replace(/\.\d+$/, '');
    const m = nome.match(/^(.*)_([ed])$/); if (m && !DE_LADO.test(m[1])) nome = m[1]; let mat = o.material.name.replace(/\.\d+$/, ''); tri += o.geometry.index.count / 3;
    if (/^roda_/.test(nome) && mat === 'calota') nome = nome.replace('roda', 'calota');
    const alvo = MOVEL.test(nome) ? nome : /^(tecido2?|couro|painel|painel_claro|forro|carpete|tela|marca|mostrador|ponteiro|cinto)$/.test(mat) ? 'cabine' : 'corpo';      // o que é de dentro quase nunca amassa: fica à parte para não custar na batida
    const poe = (al, g) => { if (!g) return; if (!pecas.has(al)) pecas.set(al, new Map()); const p = pecas.get(al); if (!p.has(mat)) p.set(mat, []); p.get(mat).push(g); };
    if (alvo === 'corpo' && tri0 > 20000){ const g = limpa(o); poe('corpo_f', fatia(g, (z) => z > .8)); poe('corpo', fatia(g, (z) => z <= .8 && z >= -.9)); poe('corpo_t', fatia(g, (z) => z < -.9)); } else poe(alvo, limpa(o)); });      // corpo em três: a batida só mexe no pedaço que tocou
  const out = { url, triangulos: tri, pecas: new Map(), caixa: new THREE.Box3() };
  for (const [nome, mats] of pecas){ const L = []; const caixa = new THREE.Box3();
    for (const [mat, gs] of mats){ const g = gs.length > 1 ? mergeGeometries(gs) : gs[0]; g.computeBoundingBox(); g.computeBoundingSphere(); caixa.union(g.boundingBox); L.push({ mat, g }); } out.pecas.set(nome, { nome, partes: L, caixa }); if (!/retrovisor/.test(nome)) out.caixa.union(caixa); }
  out.ficha = ficha(out, J); { const cx = {}, b = new THREE.Box3(); for (const n of ['motor', 'radiador', 'bateria']){ const o = cena.getObjectByName(n); if (o){ b.setFromObject(o); const c = b.getCenter(new THREE.Vector3()), s = b.getSize(new THREE.Vector3()); cx[n] = { c: c.toArray(), m: s.multiplyScalar(.5).toArray() }; } } out.ficha.caixas = cx; }      // onde a mecânica está de verdade
  if (TX && TX.uvDaRoda) for (const k in out.ficha.rodas){ const R = out.ficha.rodas[k]; for (const q of out.pecas.get('roda_' + k).partes) if (/^(pneu|pneu_lado|banda|disco)$/.test(q.mat)) try { const f = { geometry: q.g, matrixWorld: new THREE.Matrix4() }; TX.uvDaRoda(f, q.mat, new THREE.Matrix4(), new THREE.Vector3(R.x, R.y, R.z)); q.g = f.geometry; } catch (e){ console.warn('uvDaRoda:', e.message); } }
  if (out.pecas.has('corpo_f') && !cena.getObjectByName('motor') && tri > 20000 && out.ficha.rodas.f_e) for (const { mat, gs } of cofre(out.ficha)){ const C = out.pecas.get('corpo_f'), q = C.partes.find((x) => x.mat === mat), G = mergeGeometries([...(q ? [q.g] : []), ...gs.map((g) => { const n = g.clone(); n.setIndex(new THREE.BufferAttribute(new Uint32Array(g.index.array), 1)); return n; })]); G.computeBoundingBox(); G.computeBoundingSphere(); tri += gs.reduce((s, g) => s + g.index.count / 3, 0); if (q) q.g = G; else C.partes.push({ mat, g: G }); }
  out.triangulos = tri; return out;
}

// medidas e dobradiças tiradas da malha. Um arquivo carro.json ao lado pode corrigir qualquer campo (ver LEIA.md)
function ficha(m, J){
  const F = { comp: 0, larg: 0, alt: m.caixa.max.y, frente: m.caixa.max.z, tras: m.caixa.min.z, rodas: {}, dobra: {} }; F.comp = F.frente - F.tras; F.larg = m.caixa.max.x - m.caixa.min.x;
  for (const k of ['f_e', 'f_d', 't_e', 't_d']){ const r = m.pecas.get('roda_' + k); if (!r) continue; const b = r.caixa, c = b.getCenter(new THREE.Vector3()); F.rodas[k] = { x: c.x, y: c.y, z: c.z, raio: (b.max.z - b.min.z) / 2, larg: b.max.x - b.min.x }; }
  for (const [n, p] of m.pecas){ let q; if ((q = n.match(/^porta_[ft]_([ed])$/))){ const s = q[1] === 'e' ? 1 : -1; let z = -9, x = 0; varre(p, (a, b, c) => { if (b > F.alt * .22 && b < F.alt * .55 && c > z) z = c; }); varre(p, (a, b, c) => { if (b > F.alt * .22 && b < F.alt * .55 && c > z - .06) x = Math.max(x, Math.abs(a)); });
      F.dobra[n] = { p: [s * (x - .035), 0, z - .02], eixo: [.03 * -s, 1, 0], abre: -s, max: 1.15, massa: 25 }; }
    if (n === 'capo'){ const b = p.caixa; let y = 0; varre(p, (a, h, c) => { if (c < b.min.z + .06) y = Math.max(y, h); }); F.dobra[n] = { p: [0, y - .03, b.min.z + .03], eixo: [1, 0, 0], abre: -1, max: 1.0, massa: 15 }; }
    if (n === 'tampa'){ const b = p.caixa; let z = -9; varre(p, (a, h, c) => { if (h > b.max.y - .04) z = Math.max(z, c); }); F.dobra[n] = { p: [0, b.max.y - .02, z - .02], eixo: [1, 0, 0], abre: 1, max: 1.35, massa: 14 }; } }
  { const a = m.pecas.get('placa_t'), b = m.pecas.get('tampa'); F.placaNaTampa = !!(a && b && a.caixa.min.y > b.caixa.min.y - .03); }
  const v = m.pecas.get('volante'); if (v){ // eixo da coluna: a direção de menor espalhamento do aro
    const pt = []; for (const q of v.partes) if (q.mat === 'couro') varre({ partes: [q] }, (a, b, c) => pt.push([a, b, c])); if (!pt.length) varre(v, (a, b, c) => pt.push([a, b, c])); const c = [0, 1, 2].map((k) => pt.reduce((s, p) => s + p[k], 0) / pt.length); let n = [0, .35, -.93];
    const C = [0, 1, 2].map((i) => [0, 1, 2].map((j) => pt.reduce((s, p) => s + (p[i] - c[i]) * (p[j] - c[j]), 0) / pt.length)), tr = C[0][0] + C[1][1] + C[2][2]; for (let k = 0; k < 40; k++){ const w = [0, 1, 2].map((i) => tr * n[i] - C[i][0] * n[0] - C[i][1] * n[1] - C[i][2] * n[2]), l = Math.hypot(...w); n = w.map((x) => x / l); }      // potência em (tr·I − C): converge para o menor autovalor
    if (n[2] > 0) n = n.map((x) => -x); F.volante = { p: c, eixo: n }; }
  // olho do motorista: acima do banco dianteiro esquerdo, atrás do volante
  const vx = F.volante ? F.volante.p : [.34, .94, .48]; F.olho = [vx[0], Math.min(F.alt - .24, vx[1] + .27), vx[2] - .52];
  if (J){ // a ficha do ateliê manda; a medida na malha fica para o que ela não disser
    F.id = J.id; F.nome = J.nome; F.alt = J.alt ?? F.alt; F.larg = J.larg ?? F.larg; F.malas = J.malas; F.cores = J.cores; if (J.olho) F.olho = J.olho;
    for (const k in J.rodas || {}){ const q = F.rodas[k.slice(5)], r = J.rodas[k]; if (q) Object.assign(q, { x: r.centro[0], y: r.centro[1], z: r.centro[2], raio: r.raio, larg: r.largura }); }
    const P = J.pivos || {}; for (const n in F.dobra) if (P[n]) F.dobra[n].p = [...P[n]]; for (const n in F.dobra) if (/^porta/.test(n)) F.dobra[n].p[1] = 0;
    if (J.abre?.tampa && F.dobra.tampa) F.dobra.tampa.max = J.abre.tampa * Math.PI / 180; if (F.volante && P.volante) F.volante = { p: P.volante, eixo: J.eixo_volante || F.volante.eixo };
    if (P.tampao && m.pecas.has('tampao')) F.dobra.tampao = { p: [...P.tampao], eixo: [1, 0, 0], abre: 1, max: (J.abre?.tampao ?? 52) * Math.PI / 180, massa: 1.2, segue: 'tampa' }; if (J.sobe_com_a_tampa) F.placaNaTampa = J.sobe_com_a_tampa.includes('placa_t'); }
  return F;
}
export function varre(p, f){ for (const q of p.partes){ const a = q.g.attributes.position.array; for (let i = 0; i < a.length; i += 3) f(a[i], a[i + 1], a[i + 2]); } }

// quem anda junto com quem: vidro, retrovisor e emblema seguem a peça em que estão presos
export const DONO = (n, F) => { let m; if ((m = n.match(/^vidro_l([0123])_([ed])$/))) return 'porta_' + (m[1] < 2 ? 'f' : 't') + '_' + m[2]; if ((m = n.match(/^retrovisor_([ed])$/))) return 'porta_f_' + m[1]; if (n === 'vidro_t' || n === 'emblema_t' || (n === 'placa_t' && F && F.placaNaTampa)) return 'tampa'; if (n === 'placa_f') return 'parachoque_f'; if ((m = n.match(/^calota_(.*)$/))) return 'roda_' + m[1]; return null; };

const _q = new THREE.Quaternion(), _v = new THREE.Vector3();
export class Carro {
  // op: { materiais (de criaMateriais), unico: material único (trânsito batido), dono: { peca: dona } para corrigir quem segue quem }
  // completo: true põe o carro inteiro em três desenhos (o do jogador); bib é a biblioteca() de texturas
  constructor(mod, { materiais, unico = null, dano = false, completo = false, bib = null } = {}){
    this.mod = mod; this.F = mod.ficha; this.mats = materiais; this.unico = unico; this.raiz = new THREE.Group(); this.raiz.name = 'carro'; this.corpo = new THREE.Group(); this.raiz.add(this.corpo); this.p = {}; this.abre = {}; this.giro = [0, 0, 0, 0]; this.luzes = {}; this.lamp = []; this.esterco = 0;
    const F = this.F; for (const [nome, d] of mod.pecas){ const g = new THREE.Group(); g.name = nome; g.userData = { nome, malhas: [] }; this.p[nome] = g;
      if (completo) continue;
      if (unico){ const G = junta1(d); const me = new THREE.Mesh(G, unico); me.name = nome; me.castShadow = me.receiveShadow = true; g.add(me); g.userData.malhas.push(me); }
      else for (const { mat, g: geo } of d.partes){ const luz = /^(farol|lanterna)_/.test(nome) || (nome === 'parachoque_f' && /lente|refletor/.test(mat)) || /^(vidro_|parabrisa)/.test(nome); const M = materiais.get(mat, { peca: nome, dano, proprio: luz }), me = new THREE.Mesh(geo, M); me.name = nome + ':' + mat; me.castShadow = !TRANSPARENTES.includes(mat) || mat === 'lanterna'; me.receiveShadow = true;
        if (TRANSPARENTES.includes(mat)) me.renderOrder = /^(vidro|parabrisa)/.test(nome) ? 3 : 2; g.add(me); g.userData.malhas.push(me); if (luz) this.lamp.push({ peca: nome, mat, M }); } }
    // articulações: cada peça móvel ganha um grupo no ponto da dobradiça, e a malha entra deslocada para ficar no lugar
    for (const nome in this.p){ const g = this.p[nome], dono = DONO(nome, F), pai = dono && this.p[dono] ? this.p[dono] : this.corpo; let piv = [0, 0, 0]; const D = F.dobra[nome]; if (D) piv = D.p; const r = nome.match(/^roda_(.*)$/); if (r){ const R = F.rodas[r[1]]; piv = [R.x, R.y, R.z]; } if (nome === 'volante' && F.volante) piv = F.volante.p;
      g.userData.piv = new THREE.Vector3(...piv); g.userData.dono = pai === this.corpo ? null : dono; g.userData.pai = pai; }
    for (const nome in this.p){ const g = this.p[nome], u = g.userData, pp = u.dono ? this.p[u.dono].userData.piv : new THREE.Vector3(); if (u.dono && !F.dobra[nome]) u.piv.copy(pp); g.position.copy(u.piv).sub(pp); for (const m of u.malhas) m.position.copy(u.piv).negate(); u.pos0 = g.position.clone(); u.pai.add(g); }
    // a pinça do freio não gira com a roda: sai do nó e vai para o cubo, que só esterça
    this.rodas = ['f_e', 'f_d', 't_e', 't_d'].map((k) => { const g = this.p['roda_' + k]; if (!g) return null; const cubo = new THREE.Group(); cubo.name = 'cubo_' + k; cubo.position.copy(g.position); this.corpo.add(cubo); g.position.set(0, 0, 0); g.userData.pos0.set(0, 0, 0); cubo.add(g); for (const m of [...g.userData.malhas]) if (/:pinca$/.test(m.name)){ g.remove(m); cubo.add(m); } return { k, g, cubo, base: cubo.position.clone(), raio: F.rodas[k].raio, camber: 0, toe: 0, desloca: new THREE.Vector3(), sus: 0 }; });
    if (completo){ this.completo = true; this.junta = new Junta(this, prepara(mod), { materiais, bib }); }
  }
  // uma vez por quadro, depois de mexer em qualquer peça (só faz algo no carro completo)
  atualiza(){ if (this.junta) this.junta.atualiza(); }
  // t de 0 a 1; vale para porta, capô e tampa
  abrir(nome, t){ const D = this.F.dobra[nome], g = this.p[nome]; if (!D || !g || g.userData.solta) return; this.puxa(nome, D.max * t); this.abre[nome] = t; g.quaternion.setFromAxisAngle(_v.set(...D.eixo).normalize(), D.abre * D.max * t); }
  angulo(nome, rad){ const D = this.F.dobra[nome], g = this.p[nome]; if (!D || !g) return; this.puxa(nome, rad); this.abre[nome] = rad / D.max; g.quaternion.setFromAxisAngle(_v.set(...D.eixo).normalize(), D.abre * rad); }
  // o tampão sobe pendurado nos cordões da tampa, e para antes dela
  puxa(nome, rad){ if (nome !== 'tampa') return; const D = this.F.dobra.tampao, g = this.p.tampao; if (D && g && !g.userData.solta) g.quaternion.setFromAxisAngle(_v.set(1, 0, 0), Math.min(D.max, rad * .92)); }
  // esterço em radianos na roda (+ = esquerda). A roda de dentro vira mais (Ackermann). O volante gira 15 vezes isso
  dirige(a){ this.esterco = a; const F = this.F, L = F.rodas.f_e.z - F.rodas.t_e.z, w = F.rodas.f_e.x; for (const r of this.rodas) if (r && r.k[0] === 'f'){ const t = Math.tan(a), s = r.k === 'f_e' ? 1 : -1; r.est = Math.abs(a) < 1e-4 ? 0 : Math.atan(t / (1 - s * w * t / L)); } this.poeRodas(); if (this.p.volante && F.volante) this.p.volante.quaternion.setFromAxisAngle(_v.set(...F.volante.eixo), a * 15); }
  roda(i, giro, sus = 0){ this.giro[i] = giro; if (this.rodas[i]) this.rodas[i].sus = sus; }
  poeRodas(){ this.rodas.forEach((r, i) => { if (!r) return; const s = r.k[2] === 'e' ? 1 : -1; r.cubo.position.copy(r.base).add(r.desloca); r.cubo.position.y += r.sus; r.cubo.rotation.set(0, (r.est || 0) + r.toe, r.camber * -s, 'YZX'); r.g.quaternion.setFromAxisAngle(_v.set(1, 0, 0), this.giro[i]); if (r.empeno) r.g.quaternion.premultiply(_q.setFromAxisAngle(_v.set(0, 0, 1), 0)); }); }
  // luzes: { farol: 0|1|2 (alto), freio, re, seta: -1 dir | 0 | 1 esq | 2 alerta, milha }. O pisca sai do relógio de quem chama (t em s)
  acende(L, t = 0){ Object.assign(this.luzes, L); const l = this.luzes, pisca = (t * 1.5) % 1 < .5, q = this.quebradas || {}; if (this.junta) luzes(this.junta.mc.U, l, pisca, this.bateria ?? 1);
    for (const a of this.lamp){ const s = a.peca.endsWith('_e') ? 1 : -1, ok = q[a.peca] ? 0 : (this.bateria ?? 1), seta = l.seta && pisca && (l.seta === 2 || l.seta === s) ? 1 : 0; let v = 0;
      if (/^farol/.test(a.peca)){ if (a.mat === 'bulbo') v = l.farol ? (l.farol > 1 ? 26 : 14) : 0; else if (a.mat === 'refletor' || a.mat === 'cromado'){ a.M.emissive.setRGB(1, .93, .82); v = l.farol ? (l.farol > 1 ? 1.5 : .8) : 0; } else if (a.mat === 'lente'){ a.M.emissive.setRGB(1, .95, .88); v = l.farol ? .10 : 0; } else if (a.mat === 'ambar') v = seta * 5; }
      else if (/^lanterna/.test(a.peca)){ if (a.mat === 'lanterna'){ a.M.emissive.setRGB(1, 0, 0); v = (l.farol ? .22 : 0) + (l.freio ? .75 : 0); } else if (a.mat === 'bulbo'){ a.M.emissive.setRGB(1, .05, .03); v = l.freio ? 3 : l.farol ? .7 : 0; } else if (a.mat === 'refletor'){ a.M.emissive.setRGB(1, .008, .004); v = l.freio ? .5 : l.farol ? .12 : 0; } else if (a.mat === 'ambar') v = seta * 5; else if (a.mat === 'lente_re'){ const am = seta > .5; a.M.emissive.setRGB(1, l.re ? .95 : .32, l.re ? .88 : .02); v = l.re ? 2.2 : am ? 1.8 : 0; } }
      else if (/^parachoque/.test(a.peca)){ a.M.emissive.setRGB(1, .93, .8); v = l.milha ? (a.mat === 'lente' ? .25 : 2) : 0; }
      if (a.M.emissiveIntensity !== undefined && a.M.emissive) a.M.emissiveIntensity = v * ok; }
    if (this.fachos) for (const f of this.fachos){ const ok = q['farol_' + f.lado] ? 0 : (this.bateria ?? 1); f.luz.visible = !!l.farol && ok > .05; f.luz.intensity = (l.farol > 1 ? 900 : 420) * ok; f.luz.target.position.y = l.farol > 1 ? .1 : -.6; } }
  // fachos de verdade (dois focos). Só no carro do jogador: cada foco custa em toda a cena
  poeFachos(){ this.fachos = ['e', 'd'].map((lado) => { const b = this.mod.pecas.get('farol_' + lado); const c = b ? b.caixa.getCenter(new THREE.Vector3()) : new THREE.Vector3(lado === 'e' ? .6 : -.6, .66, this.F.frente - .1), l = new THREE.SpotLight(0xfff0dc, 0, 60, .52, .75, 1.7); l.position.set(c.x, c.y, b ? b.caixa.max.z - .02 : c.z); l.target.position.set(c.x * 1.4, -.6, c.z + 16); this.corpo.add(l, l.target); l.visible = false; return { lado, luz: l }; }); return this; }
  conta(){ let t = 0, d = 0; this.raiz.traverse((o) => { if (o.isMesh && o.visible){ t += o.geometry.index.count / 3; d++; } }); return { triangulos: t, desenhos: d }; }
}
// junta os materiais de uma peça numa malha só, com a ficha de cada um no vértice (para o material único)
export function junta1(d){ if (d.unida) return d.unida; const gs = d.partes.map(({ mat, g }) => { const n = g.attributes.position.count, f = fichaVertice(mat, d.nome), C = new Float32Array(n * 3), M = new Float32Array(n * 4); for (let i = 0; i < n; i++){ C.set(f.cor, i * 3); M.set(f.mat, i * 4); } const o = new THREE.BufferGeometry(); o.setIndex(g.index); for (const k of ['position', 'normal']) o.setAttribute(k, g.attributes[k]); o.setAttribute('color', new THREE.BufferAttribute(C, 3)); o.setAttribute('aMat', new THREE.BufferAttribute(M, 4)); return o; }); d.unida = mergeGeometries(gs); d.unida.computeBoundingSphere(); return d.unida; }
// o carro inteiro numa malha (trânsito sem dano), para InstancedMesh com materialUnico()
export function inteiro(mod){ if (mod.inteira) return mod.inteira; return mod.inteira = mergeGeometries([...mod.pecas.values()].map(junta1)); }
