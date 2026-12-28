// Sombra do sol em cascatas que não tremem, com borda macia conforme a distância de quem faz a sombra.
// O que está parado (prédio, poste, árvore) é desenhado uma vez e guardado; o que anda (carro, gente) vai num mapa à parte, refeito a cada quadro.
// Mapa parado se refaz em fatias, num sexto lugar da folha, e só troca quando fica pronto: nenhum quadro paga um mapa inteiro. Malha grande é repartida por quadrícula, para o mapa de 12 m não desenhar a cidade.
// Por que não treme: cada mapa é preso à grade dos próprios pontos no espaço do sol, então redesenhar dá exatamente os mesmos pontos; e o centro não depende de para onde a câmera olha.
import { THREE, alvo } from './base.js?v=2612282233';

const FUNDO = 900, ATRAS = 620, RAIOS = [12, 40, 130, 480], RVIVO = 42;       // metros
const QUADRA = 48, FATIA = 260000, ESPERA = [.35, .5, 1.2, 2.5];      // quadrícula (m), triângulos por quadro nos mapas parados, de quanto em quanto tempo cada mapa aceita refazer por troca de detalhe (s)
const QUEM_ANDA = new Set(['carros', 'pedestres', 'jogador']), FORA = new Set(['ceu', 'halos', 'chuva', 'folhas', 'semsombra']);

export const uniformesSombra = () => ({
  tSombra: { value: null }, uSM: { value: Array.from({ length: 5 }, () => new THREE.Matrix4()) }, uSR: { value: Array.from({ length: 5 }, () => new THREE.Vector4(0, 0, 1, 1)) },
  uSP: { value: new THREE.Vector4(0, 0, 0, 1) },          // força, cascatas prontas, mapa dos vivos ligado, núcleo largo ligado
});

export const GLSL_SOMBRA = /* glsl */`
uniform highp sampler2D tSombra; uniform mat4 uSM[5]; uniform vec4 uSR[5]; uniform vec4 uSP;
float sLe(int k, vec2 q){ vec4 r = uSR[k]; return texelFetch(tSombra, ivec2(r.xy + clamp(q, vec2(0.), vec2(r.z - 1.))), 0).r; }
vec3 sPos(int k, vec3 w){ return (uSM[k]*vec4(w, 1.)).xyz; }
// média com peso contínuo em volta do ponto: sem sorteio, então não há grão nem cintilação
float sFiltro(int k, vec3 p, float raio){
  vec2 t = p.xy*uSR[k].z - .5, b = floor(t), f = t - b; float s = 0., n = 0.; int a = raio > 1.15 ? 2 : 1;
  for(int y = -a; y <= a + 1; y++) for(int x = -a; x <= a + 1; x++){ vec2 d = vec2(float(x), float(y)); vec2 q = d - f; float g = max(0., 1. - dot(q, q)/((raio + .6)*(raio + .6))); if(g <= 0.) continue; s += g*step(p.z, sLe(k, b + d)); n += g; }
  return s/max(n, 1e-4); }
// procura quem tapa o sol em 16 pontos de uma grade fixa, com peso que chega a zero na beira: x = quanto tapa (0 a 1), y = distância média vezes x. Alcança 2 passos
vec2 sBusca(int k, vec3 p, float passo){ vec2 t = p.xy*uSR[k].z/passo - .5, b = floor(t), f = t - b, r = vec2(0.); float n = 0.; for(int y = -1; y <= 2; y++) for(int x = -1; x <= 2; x++){ vec2 d = vec2(float(x), float(y)), q = d - f; float g = max(0., 1. - dot(q, q)*.25); if(g <= 0.) continue; n += g; float e = p.z - sLe(k, floor((b + d + .5)*passo)); if(e > 0.) r += vec2(g, g*e); } return r/max(n, 1e-4); }
// quanto afastar o ponto da própria superfície: pouco no chão com sol alto, bastante em parede com sol de raspão (é o que evita listra)
float sFolga(int k, vec3 N){ vec3 l = normalize(vec3(uSM[k][0][2], uSM[k][1][2], uSM[k][2][2])); float c = dot(N, l); return uSR[k].w*(1.1 + 2.5*sqrt(max(1. - c*c, 0.))); }
float sNo(int k, vec3 w, vec3 N, float raio){ vec3 p = sPos(k, w + N*sFolga(k, N)); p.z -= (uSR[k].w*1.7 + .012)/${FUNDO.toFixed(1)}; return sFiltro(k, p, clamp(raio/uSR[k].w, .8, 2.4)); }
float sCascata(int c, int n, vec3 w, vec3 N){
  vec3 p = sPos(c, w + N*sFolga(c, N)); p.z -= (uSR[c].w*1.6 + .012)/${FUNDO.toFixed(1)};
  if(uSP.w < .5) return sFiltro(c, p, .9);
  vec2 b = sBusca(c, p, 1.5); float m = 1., alc = uSR[c].w*3.; int kl = max(c, min(2, n - 1));
  if(kl > c){ vec3 q = sPos(kl, w + N*sFolga(kl, N)); q.z -= uSR[kl].w*1.7/${FUNDO.toFixed(1)}; b += sBusca(kl, q, 2.5); m = 2.; alc = uSR[kl].w*5.; }
  if(b.x < .0005) return 1.; if(b.x > m - .0005) return 0.;
  // o sol tem meio grau: a borda abre cerca de 1 cm por metro de distância. Nunca mais larga que a busca: senão a sombra acaba seca no contorno grosso do mapa (era o losango na parede do Trianon)
  float raio = clamp(b.y/b.x*${FUNDO.toFixed(1)}*.00625, uSR[c].w*.8, alc); int k = c; for(int i = 0; i < 3; i++) if(k < n - 1 && raio > uSR[k].w*2.4) k++;
  float s = sNo(k, w, N, raio), u = raio/(uSR[k].w*2.4); return k < n - 1 && u > .8 ? mix(s, sNo(k + 1, w, N, raio), (u - .8)*5.) : s; }
float sombraSol(vec3 w, vec3 N){
  if(uSP.x < .01) return 1.; int n = int(uSP.y + .5); float s = 1.;
  for(int c = 0; c < n; c++){ vec3 p = sPos(c, w); vec2 e2 = abs(p.xy - .5)*2.; float e = max(e2.x, e2.y); if(e > .97 || p.z > 1. || p.z < 0.) continue;
    s = sCascata(c, n, w, N); float m = smoothstep(.84, .97, e); if(m > 0.) s = mix(s, c < n - 1 ? sCascata(c + 1, n, w, N) : 1., m); break; }
  if(uSP.z > .5 && s > 0.){ vec3 p = sPos(4, w + N*sFolga(4, N)); vec2 e2 = abs(p.xy - .5)*2.; float e = max(e2.x, e2.y); if(e < .97){ p.z -= (uSR[4].w*2.4 + .02)/${FUNDO.toFixed(1)}; s = min(s, mix(sFiltro(4, p, 1.3), 1., smoothstep(.82, .97, e))); } }
  return mix(1., s, uSP.x); }
`;

export class SombraSol {
  constructor({ renderer, scene, uniforms, qualidade }){
    this.r = renderer; this.scene = scene; this.u = uniforms; this.palco = new THREE.Scene(); this.vivos = new THREE.Scene(); for (const s of [this.palco, this.vivos]) s.matrixWorldAutoUpdate = false;
    this.prof = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false, polygonOffset: true, polygonOffsetFactor: 1.2, polygonOffsetUnits: 2 }); this.pares = []; this.vistos = new WeakSet(); this.desenhos = 0; this.total = 0; this.fila = []; this.job = null; this.tri = { parado: 0, vivo: 0 }; this.fr = new THREE.Frustum(); this.mf = new THREE.Matrix4(); this.es = new THREE.Sphere();
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, FUNDO); this.cam.layers.enableAll(); this.cam.matrixAutoUpdate = false; this.casc = []; this.tVarre = -1e9; this.b = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()]; this.v = new THREE.Vector3(); this.qualidade(qualidade);
  }
  qualidade(q){
    this.q = q; const T = q.sombra; if (this.rt) this.rt.dispose();
    this.rt = alvo(T * 3, T * 2, { type: THREE.UnsignedByteType, format: THREE.RedFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: true });
    const d = this.rt.depthTexture = new THREE.DepthTexture(T * 3, T * 2, THREE.UnsignedIntType); d.minFilter = d.magFilter = THREE.NearestFilter; this.u.tSombra.value = d; this.rt.scissorTest = true;
    const raios = q.cascatas === 3 ? [22, 90, 420] : RAIOS;
    this.job = null; this.livre = 5; this.casc = raios.map((R, i) => ({ i, R, lugar: i, tem: false, ult: -1e9, pronto: false, sol: new THREE.Vector3(), cx: 1e9, cy: 1e9 })); this.casc.push({ i: 4, R: RVIVO, lugar: 4, vivo: true, sol: new THREE.Vector3() });
    for (const c of this.casc){ c.texel = 2 * c.R / T; this.u.uSR.value[c.i].set((c.lugar % 3) * T, Math.floor(c.lugar / 3) * T, T, c.texel); }
    this.u.uSP.value.set(0, q.cascatas, q.vivos ? 1 : 0, q.nucleo);
  }
  // dublês: malhas de sombra que dividem geometria e posição com as da cena. Ninguém precisa esconder nem trocar material a cada passada.
  varre(){
    const f = this.scene.userData.folhasSombra;
    if (f && !this.folhas){ const m = new THREE.InstancedMesh(f.geo, new THREE.MeshBasicMaterial({ map: f.mapa, alphaTest: .4, side: THREE.DoubleSide, colorWrite: false }), f.M.length); f.M.forEach((x, i) => m.setMatrixAt(i, x)); m.frustumCulled = false; m.updateMatrixWorld(true); this.folhas = m; this.palco.add(m); this.fila.push({ o: m, p: m, anda: false, proprio: true }); this.pares.push(this.fila[this.fila.length - 1]); }
    this.scene.traverse((o) => {
      if (!o.isMesh || this.vistos.has(o)) return; const m = Array.isArray(o.material) ? o.material[0] : o.material, part = o.userData.part;
      if (!m || FORA.has(part) || o.type === 'Reflector' || o.isReflector || (m.transparent && !m.alphaTest) || m.depthWrite === false || m.colorWrite === false || m.blending === THREE.AdditiveBlending || o.userData.semSombra) { this.vistos.add(o); return; }
      if (part === 'pedestres' && m.isShaderMaterial && !o.userData.matSombra){ this.vistos.add(o); return; }
      // tronco: a cena troca a lista a cada 2 m andados; a sombra usa as árvores todas, que não mudam
      if (part === 'troncos' && f && o.isInstancedMesh){ this.vistos.add(o); const q = new THREE.InstancedMesh(o.geometry, this.prof, f.M.length); f.M.forEach((x, i) => q.setMatrixAt(i, x)); q.frustumCulled = false; q.matrixAutoUpdate = false; this.palco.add(q); const e = { o: q, p: q, anda: false, proprio: true }; this.pares.push(e); this.fila.push(e); return; }
      this.vistos.add(o); const anda = QUEM_ANDA.has(part) || !!o.userData.vivo || !!o.isSkinnedMesh; let p, mat = o.userData.matSombra || (m.alphaTest > 0 && m.map ? new THREE.MeshBasicMaterial({ map: m.map, alphaTest: m.alphaTest, side: THREE.DoubleSide, colorWrite: false }) : this.prof);
      if (o.isSkinnedMesh){ p = new THREE.SkinnedMesh(o.geometry, mat); p.skeleton = o.skeleton; p.bindMatrix = o.bindMatrix; p.bindMatrixInverse = o.bindMatrixInverse; p.updateMatrixWorld = () => {}; if (o.isInstancedMesh){ p.isInstancedMesh = true; p.instanceMatrix = o.instanceMatrix; p.instanceColor = null; p.count = o.count; } }
      else if (o.isInstancedMesh){ p = new THREE.InstancedMesh(o.geometry, mat, 1); p.instanceMatrix = o.instanceMatrix; p.count = o.count; } else p = new THREE.Mesh(o.geometry, mat);
      p.matrixAutoUpdate = false; p.matrixWorld = o.matrixWorld; p.frustumCulled = !o.isInstancedMesh && !o.isSkinnedMesh && !m.isShaderMaterial; (anda ? this.vivos : this.palco).add(p); const e = { o, p, anda, simples: mat === this.prof }; this.pares.push(e); if (!anda) this.fila.push(e); });
    // quem saiu da cena sai da sombra
    for (let i = this.pares.length - 1; i >= 0; i--){ const e = this.pares[i]; if (e.proprio) continue; let a = e.o; while (a.parent) a = a.parent; if (a !== this.scene){ e.p.removeFromParent(); this.junta(e); if (e.perto) e.perto.removeFromParent(); this.pares.splice(i, 1); this.vistos.delete(e.o); } }
  }
  // malha de um quilômetro (cidade, troncos, folhas) vira pedaços de 48 m que dividem os mesmos vértices: cada mapa só desenha os que alcança
  junta(e){ if (!e.partes) return; for (const m of e.partes){ m.removeFromParent(); if (m.isInstancedMesh) m.dispose(); else { const g = m.geometry; for (const k of Object.keys(g.attributes)) g.deleteAttribute(k); g.dispose(); } } e.partes = null; }
  chave(o){ const g = o.geometry; return o.isInstancedMesh ? g.id + ':' + o.count + ':' + o.instanceMatrix.version : g.id + ':' + (g.index ? g.index.version + ':' + g.index.count : 0) + ':' + g.attributes.position.version; }
  reparte(e){ const { o, p } = e; this.junta(e); if (o.isSkinnedMesh || (!o.parent && !e.proprio)) return; const g = o.geometry, P = g.attributes.position; if (!P || P.isInterleavedBufferAttribute) return; e.ch = this.chave(o); const M = o.matrixWorld.elements, cel = new Map(), nova = (i, x, z) => { const X = M[0] * x + M[8] * z + M[12], Z = M[2] * x + M[10] * z + M[14], k = Math.floor(X / QUADRA) * 4096 + Math.floor(Z / QUADRA); let L = cel.get(k); if (!L) cel.set(k, L = []); L.push(i); };
    const poe = (m) => { m.matrixAutoUpdate = false; m.matrixWorld = o.matrixWorld; m.frustumCulled = true; m.visible = false; this.palco.add(m); (e.partes ||= []).push(m); };
    if (o.isInstancedMesh){ if (o.count < 24 || !(e.simples || e.proprio)) return; const A = o.instanceMatrix.array, n = o.count, B = this.es, m4 = this.mf, F = new Float32Array(n * 4); g.boundingSphere || g.computeBoundingSphere(); for (let i = 0; i < n; i++){ B.copy(g.boundingSphere).applyMatrix4(m4.fromArray(A, i * 16).premultiply(o.matrixWorld)); F.set([B.center.x, B.center.y, B.center.z, B.radius], i * 4); } const m = new THREE.InstancedMesh(g, p.material, n); m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); m.userData.filtra = { F, A: A.slice(0, n * 16), n }; poe(m); m.frustumCulled = false; }
    else { const n = g.index ? g.index.count : P.count; if (n < 9000 || g.drawRange.count !== Infinity || g.drawRange.start || o.userData.prof || (g.index && g.index.usage !== THREE.StaticDrawUsage) || Object.keys(g.morphAttributes || {}).length) return; g.boundingBox || g.computeBoundingBox(); const b = g.boundingBox; if (Math.max(b.max.x - b.min.x, b.max.z - b.min.z) < QUADRA * 2) return;
      const I = g.index ? g.index.array : null, a = P.array, st = P.itemSize; for (let i = 0; i < n; i += 3){ const u = (I ? I[i] : i) * st, v = (I ? I[i + 1] : i + 1) * st, w = (I ? I[i + 2] : i + 2) * st; nova(i, (a[u] + a[v] + a[w]) / 3, (a[u + 2] + a[v + 2] + a[w + 2]) / 3); } if (cel.size < 3 || n / 3 / cel.size < 60) return;
      const T = P.count > 65535 ? Uint32Array : Uint16Array; for (const L of cel.values()){ const ix = new T(L.length * 3), q = new THREE.BufferGeometry(), lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; L.forEach((i, k) => { for (let e2 = 0; e2 < 3; e2++){ const v = I ? I[i + e2] : i + e2; ix[k * 3 + e2] = v; for (let c = 0; c < 3; c++){ const x = a[v * st + c]; if (x < lo[c]) lo[c] = x; if (x > hi[c]) hi[c] = x; } } }); for (const k in g.attributes) q.setAttribute(k, g.attributes[k]); q.setIndex(new THREE.BufferAttribute(ix, 1)); q.boundingSphere = new THREE.Sphere(new THREE.Vector3((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2), Math.hypot(hi[0] - lo[0], hi[1] - lo[1], hi[2] - lo[2]) / 2); const m = new THREE.Mesh(q, p.material); m.userData.cx = new THREE.Box3(new THREE.Vector3(...lo), new THREE.Vector3(...hi)).applyMatrix4(o.matrixWorld); poe(m); } } }
  // inteiro: malha grande sem repartir (o mapa mais largo alcança quase tudo, e pedaço demais é chamada demais)
  sincroniza(anda, cam, inteiro){ for (const e of this.pares) if (e.anda === anda){ if (e.proprio){ const q = e.partes && !inteiro; e.p.visible = !q; if (e.partes) for (const m of e.partes) m.visible = q; continue; } let v = e.o.visible && e.o.layers.mask !== 0, a = e.o; while (a.parent){ a = a.parent; v = v && a.visible; } v = v && a === this.scene /* saiu da cena, sai da sombra já */ && (!e.o.isInstancedMesh || e.o.count > 0);
      if (e.partes && this.chave(e.o) !== e.ch){ this.junta(e); if (!this.fila.includes(e)) this.fila.push(e); }
      { const q = e.partes && !inteiro; if (e.partes) for (const m of e.partes) m.visible = v && q; e.p.visible = v && !q; } if (e.partes) continue;
      const gs = e.o.userData.geoSombra || e.o.geometry; if (e.p.geometry !== gs) e.p.geometry = gs; if (!e.o.isInstancedMesh) continue; e.p.count = e.o.count; e.p.instanceMatrix = e.o.instanceMatrix;
      // carro: a lista tem os do quilômetro inteiro; na sombra só entram os que caem dentro do mapa
      if (anda && v && e.simples && cam && e.o.count > 1){ const n = e.o.count, A = e.o.instanceMatrix.array, W = e.o.matrixWorld.elements, d = RVIVO + 9; if (W[0] !== 1 || W[10] !== 1) continue; if (!e.perto || e.perto.instanceMatrix.count < n){ if (e.perto){ e.perto.removeFromParent(); e.perto.dispose(); } const q = e.perto = new THREE.InstancedMesh(gs, this.prof, Math.max(8, n)); q.instanceMatrix.setUsage(THREE.DynamicDrawUsage); q.matrixAutoUpdate = false; q.matrixWorld = e.o.matrixWorld; q.frustumCulled = false; this.vivos.add(q); }
        const q = e.perto, B = q.instanceMatrix.array; let k = 0; for (let i = 0; i < n; i++){ const o = i * 16; if (Math.abs(A[o + 12] + W[12] - cam.x) > d || Math.abs(A[o + 14] + W[14] - cam.z) > d) continue; for (let j = 0; j < 16; j++) B[k * 16 + j] = A[o + j]; k++; } e.p.visible = false; q.geometry = gs; q.count = k; q.visible = k > 0; if (k) q.instanceMatrix.needsUpdate = true; } else if (e.perto) e.perto.visible = false; } }
  // olhar do sol. O "para cima" é o eixo da avenida: nunca vira de repente, nem com o sol a pino (em dezembro ele passa no zênite de São Paulo)
  base(sol){ const [x, y, z] = this.b; z.copy(sol).normalize(); y.set(1, 0, 0); if (Math.abs(z.x) > .995) y.set(0, 1, 0); x.crossVectors(y, z).normalize(); y.crossVectors(z, x); return this.b; }
  // onde o mapa fica no mundo. Devolve a matriz que leva ponto do mundo a ponto do mapa
  mira(c, P, sol){ const [x, y, z] = this.base(sol), t = c.texel, cx = Math.round(x.dot(P) / t) * t, cy = Math.round(y.dot(P) / t) * t, cz = Math.round(z.dot(P) / 8) * 8, k = this.cam; k.left = k.bottom = -c.R; k.right = k.top = c.R; k.near = 0; k.far = FUNDO; k.updateProjectionMatrix(); const o = this.v.set(0, 0, 0).addScaledVector(x, cx).addScaledVector(y, cy).addScaledVector(z, cz + ATRAS);
    k.matrixWorld.makeBasis(x, y, z).setPosition(o); k.matrixWorldInverse.copy(k.matrixWorld).invert(); k.matrix.copy(k.matrixWorld); k.matrixWorldAutoUpdate = false; return { cx, cy, M: new THREE.Matrix4().set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(k.projectionMatrix).multiply(k.matrixWorldInverse) }; }
  // desenha uma lista (ou a cena toda) num lugar da folha
  passa(cena, lugar, limpa, lista){ const r = this.r, T = this.q.sombra, antes = r.getRenderTarget(), auto = r.autoClear, X = (lugar % 3) * T, Y = Math.floor(lugar / 3) * T, todos = cena.children; this.rt.viewport.set(X, Y, T, T); this.rt.scissor.set(X, Y, T, T); r.autoClear = false; r.setRenderTarget(this.rt); if (limpa) r.clear(true, true, false); if (lista) cena.children = lista; const a = r.info.autoReset ? 0 : r.info.render.triangles; try { r.render(cena, this.cam); } finally { cena.children = todos; r.setRenderTarget(antes); r.autoClear = auto; } this.desenhos++; return r.info.render.triangles - a; }
  troca(c, j){ const T = this.q.sombra; if (j.lugar !== c.lugar){ this.livre = c.lugar; c.lugar = j.lugar; } this.u.uSM.value[c.i].copy(j.M); this.u.uSR.value[c.i].set((c.lugar % 3) * T, Math.floor(c.lugar / 3) * T, T, c.texel); c.cx = j.cx; c.cy = j.cy; c.sol.copy(j.sol); c.tem = c.pronto = true; }
  // um mapa inteiro, agora
  desenha(c, cam, sol){ const P = cam.position || cam, m = this.mira(c, P, sol); if (this.job && this.job.c === c) this.job = null; this.sincroniza(!!c.vivo, P, true); const n = this.passa(c.vivo ? this.vivos : this.palco, c.lugar, true); this.tri[c.vivo ? 'vivo' : 'parado'] += n; if (c.vivo){ this.u.uSM.value[4].copy(m.M); c.pronto = true; } else this.troca(c, { ...m, sol, lugar: c.lugar }); }
  comeca(c, cam, sol, t){ const s = sol.clone(), m = this.mira(c, cam.position, s); c.pronto = true; c.ult = t; this.job = { c, ...m, P: cam.position.clone(), sol: s, lugar: this.livre, i: 0, L: null }; }
  // das cópias de uma peça (árvore, grade, floreira), só as que caem no mapa
  filtra(m, j){ const { F, A, n } = m.userData.filtra, [x, y] = this.base(j.sol), R = j.c.R, B = m.instanceMatrix.array; let k = 0; for (let i = 0; i < n; i++){ const a = F[i * 4], b = F[i * 4 + 1], c = F[i * 4 + 2], r = F[i * 4 + 3] + R; if (Math.abs(x.x * a + x.y * b + x.z * c - j.cx) > r || Math.abs(y.x * a + y.y * b + y.z * c - j.cy) > r) continue; if (k !== i) B.set(A.subarray(i * 16, i * 16 + 16), k * 16); else for (let q = 0; q < 16; q++) B[i * 16 + q] = A[i * 16 + q]; k++; } m.count = k; if (k) m.instanceMatrix.needsUpdate = true; return k > 0; }
  // a caixa encosta no quadrado do mapa, visto do sol?
  toca(b, j){ const [x, y] = this.base(j.sol), c = j.c, mx = (b.min.x + b.max.x) / 2, my = (b.min.y + b.max.y) / 2, mz = (b.min.z + b.max.z) / 2, hx = b.max.x - mx, hy = b.max.y - my, hz = b.max.z - mz; return Math.abs(x.x * mx + x.y * my + x.z * mz - j.cx) <= c.R + Math.abs(x.x) * hx + Math.abs(x.y) * hy + Math.abs(x.z) * hz && Math.abs(y.x * mx + y.y * my + y.z * mz - j.cy) <= c.R + Math.abs(y.x) * hx + Math.abs(y.y) * hy + Math.abs(y.z) * hz; }
  // mais uma fatia do mapa que está sendo refeito no lugar livre
  anda(){ const j = this.job, c = j.c; this.mira(c, j.P, j.sol); if (!j.L){ this.sincroniza(false, null, c.i === 3); this.fr.setFromProjectionMatrix(this.mf.multiplyMatrices(this.cam.projectionMatrix, this.cam.matrixWorldInverse)); j.L = []; for (const m of this.palco.children){ if (!m.visible) continue; if (m.userData.filtra){ if (!this.filtra(m, j)) continue; } else if (m.userData.cx){ if (!this.toca(m.userData.cx, j)) continue; } else if (m.frustumCulled){ if (m.isInstancedMesh){ m.boundingSphere || m.computeBoundingSphere(); this.es.copy(m.boundingSphere); } else { m.geometry.boundingSphere || m.geometry.computeBoundingSphere(); this.es.copy(m.geometry.boundingSphere); } if (!this.fr.intersectsSphere(this.es.applyMatrix4(m.matrixWorld))) continue; } j.L.push(m); } }
    const peso = (m) => { const g = m.geometry, n = g.index ? g.index.count : g.attributes.position ? g.attributes.position.count : 0; return Math.min(n, g.drawRange.count) / 3 * (m.isInstancedMesh ? m.count : 1); }, lista = []; let n = 0; const ini = j.i === 0; while (j.i < j.L.length && lista.length < 220 && (n < FATIA || !lista.length)){ const m = j.L[j.i++]; if (!m.parent) continue; const w = peso(m); if (lista.length && n + w > FATIA * 1.4){ j.i--; break; } lista.push(m); n += w; }
    this.tri.parado += this.passa(this.palco, j.lugar, ini, lista); if (j.i >= j.L.length){ this.job = null; this.troca(c, j); } }
  // tudo = refaz todas agora (primeiro quadro, teleporte, teste)
  update(cam, sol, forca, t = 0, tudo = false){ this.tri.parado = this.tri.vivo = 0;
    this.u.uSP.value.x = forca; if (forca < .01){ this.dorme = true; this.job = null; return; } if (this.dorme){ this.dorme = false; for (const c of this.casc){ c.pronto = false; c.ult = -1e9; } }
    if (!isFinite(cam.position.x + cam.position.y + cam.position.z)) return; if (tudo || t - this.tVarre > 1 || t < this.tVarre){ this.tVarre = t; this.varre(); }
    // repartir custa processador: uma malha por quadro, e só as que valem
    if (this.fila.length && !this.job){ const a = performance.now(); while (this.fila.length && (tudo || performance.now() - a < 1.5)) this.reparte(this.fila.shift()); }
    const st = this.casc.filter((c) => !c.vivo), v = this.casc[this.casc.length - 1]; if (tudo || st.some((c) => !c.tem)){ this.job = null; for (const c of st) this.desenha(c, cam, sol); if (this.q.vivos) this.desenha(v, cam, sol); return; }
    if (!this.job){ const [x, y] = this.base(sol), P = cam.position; let m = null, nota = 1; for (const c of st){ if (t < c.ult) c.ult = -1e9; const fora = Math.max(Math.abs(x.dot(P) - c.cx), Math.abs(y.dot(P) - c.cy)) / c.R, giro = Math.acos(Math.min(1, c.sol.dot(sol) / c.sol.length() / sol.length())); let n = Math.max(giro / Math.max(.0004, c.texel / 90), fora / .13); if (!c.pronto && t - c.ult > ESPERA[c.i]) n = Math.max(n, 1.01 + (t - c.ult) * .02); if (n > nota){ nota = n; m = c; } } if (m) this.comeca(m, cam, sol, t); }
    if (this.job) this.anda(); if (this.q.vivos) this.desenha(v, cam, sol);
  }
}
