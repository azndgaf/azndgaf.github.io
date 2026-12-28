// Sombra do sol em cascatas que não tremem, com borda macia conforme a distância de quem faz a sombra.
// O que está parado (prédio, poste, árvore) é desenhado uma vez e guardado; o que anda (carro, gente) vai num mapa à parte, refeito a cada quadro.
// Por que não treme: cada mapa é preso à grade dos próprios pontos no espaço do sol, então redesenhar dá exatamente os mesmos pontos; e o centro não depende de para onde a câmera olha.
import { THREE, alvo } from './base.js?v=69';

const FUNDO = 900, ATRAS = 620, RAIOS = [12, 40, 130, 480], RVIVO = 42;       // metros
const QUEM_ANDA = new Set(['carros', 'pedestres']), FORA = new Set(['ceu', 'halos', 'chuva', 'folhas', 'semsombra']);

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
// procura quem tapa o sol em 3x3 pontos espaçados: x = quantos taparam, y = soma das distâncias (0 a 1)
vec2 sBusca(int k, vec3 p, float passo){ vec2 t = floor(p.xy*uSR[k].z), r = vec2(0.); for(int y = -1; y <= 1; y++) for(int x = -1; x <= 1; x++){ float d = p.z - sLe(k, t + vec2(float(x), float(y))*passo); if(d > 0.) r += vec2(1., d); } return r; }
// quanto afastar o ponto da própria superfície: pouco no chão com sol alto, bastante em parede com sol de raspão (é o que evita listra)
float sFolga(int k, vec3 N){ vec3 l = normalize(vec3(uSM[k][0][2], uSM[k][1][2], uSM[k][2][2])); float c = dot(N, l); return uSR[k].w*(1.1 + 2.5*sqrt(max(1. - c*c, 0.))); }
float sCascata(int c, int n, vec3 w, vec3 N){
  vec3 p = sPos(c, w + N*sFolga(c, N)); p.z -= (uSR[c].w*1.6 + .012)/${FUNDO.toFixed(1)};
  if(uSP.w < .5) return sFiltro(c, p, .9);
  vec2 b = sBusca(c, p, 1.5); float m = 9.; int kl = max(c, min(2, n - 1));
  if(kl > c){ vec3 q = sPos(kl, w + N*sFolga(kl, N)); q.z -= uSR[kl].w*1.7/${FUNDO.toFixed(1)}; b += sBusca(kl, q, 1.6); m = 18.; }
  if(b.x < .5) return 1.; if(b.x > m - .5) return 0.;
  float pen = b.y/b.x*${FUNDO.toFixed(1)}*.0125;          // o sol tem meio grau: a borda abre cerca de 1 cm por metro de distância
  int k = c; for(int i = 0; i < 3; i++) if(k < n - 1 && pen > uSR[k].w*5.) k++;
  if(k > c){ p = sPos(k, w + N*sFolga(k, N)); p.z -= (uSR[k].w*1.7 + .012)/${FUNDO.toFixed(1)}; }
  return sFiltro(k, p, clamp(pen*.5/uSR[k].w, .8, 2.4)); }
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
    this.prof = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide, colorWrite: false, polygonOffset: true, polygonOffsetFactor: 1.2, polygonOffsetUnits: 2 }); this.pares = []; this.vistos = new WeakSet(); this.desenhos = 0; this.total = 0;
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, FUNDO); this.cam.layers.enableAll(); this.cam.matrixAutoUpdate = false; this.casc = []; this.tVarre = -1e9; this.b = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()]; this.v = new THREE.Vector3(); this.qualidade(qualidade);
  }
  qualidade(q){
    this.q = q; const T = q.sombra; if (this.rt) this.rt.dispose();
    this.rt = alvo(T * 3, T * 2, { type: THREE.UnsignedByteType, format: THREE.RedFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: true });
    const d = this.rt.depthTexture = new THREE.DepthTexture(T * 3, T * 2, THREE.UnsignedIntType); d.minFilter = d.magFilter = THREE.NearestFilter; this.u.tSombra.value = d; this.rt.scissorTest = true;
    const raios = q.cascatas === 3 ? [22, 90, 420] : RAIOS;
    this.casc = raios.map((R, i) => ({ i, R, pronto: false, sol: new THREE.Vector3(), cx: 1e9, cy: 1e9 })); this.casc.push({ i: 4, R: RVIVO, vivo: true, sol: new THREE.Vector3() });
    for (const c of this.casc){ c.ox = (c.i % 3) * T; c.oy = Math.floor(c.i / 3) * T; c.texel = 2 * c.R / T; this.u.uSR.value[c.i].set(c.ox, c.oy, T, c.texel); }
    this.u.uSP.value.set(0, q.cascatas, q.vivos ? 1 : 0, q.nucleo);
  }
  // dublês: malhas de sombra que dividem geometria e posição com as da cena. Ninguém precisa esconder nem trocar material a cada passada.
  varre(){
    const f = this.scene.userData.folhasSombra;
    if (f && !this.folhas){ const m = new THREE.InstancedMesh(f.geo, new THREE.MeshBasicMaterial({ map: f.mapa, alphaTest: .4, side: THREE.DoubleSide, colorWrite: false }), f.M.length); f.M.forEach((x, i) => m.setMatrixAt(i, x)); m.frustumCulled = false; m.updateMatrixWorld(true); this.folhas = m; this.palco.add(m); }
    this.scene.traverse((o) => {
      if (!o.isMesh || this.vistos.has(o)) return; const m = Array.isArray(o.material) ? o.material[0] : o.material, part = o.userData.part;
      if (!m || FORA.has(part) || o.type === 'Reflector' || o.isReflector || (m.transparent && !m.alphaTest) || m.depthWrite === false || m.colorWrite === false || m.blending === THREE.AdditiveBlending || o.userData.semSombra) { this.vistos.add(o); return; }
      if (part === 'pedestres' && m.isShaderMaterial && !o.userData.matSombra){ this.vistos.add(o); return; }
      this.vistos.add(o); const anda = QUEM_ANDA.has(part) || o.userData.vivo; let p, mat = o.userData.matSombra || (m.alphaTest > 0 && m.map ? new THREE.MeshBasicMaterial({ map: m.map, alphaTest: m.alphaTest, side: THREE.DoubleSide, colorWrite: false }) : this.prof);
      if (o.isSkinnedMesh){ p = new THREE.SkinnedMesh(o.geometry, mat); p.skeleton = o.skeleton; p.bindMatrix = o.bindMatrix; p.bindMatrixInverse = o.bindMatrixInverse; p.updateMatrixWorld = () => {}; if (o.isInstancedMesh){ p.isInstancedMesh = true; p.instanceMatrix = o.instanceMatrix; p.instanceColor = null; p.count = o.count; } }
      else if (o.isInstancedMesh){ p = new THREE.InstancedMesh(o.geometry, mat, 1); p.instanceMatrix = o.instanceMatrix; p.count = o.count; } else p = new THREE.Mesh(o.geometry, mat);
      p.matrixAutoUpdate = false; p.matrixWorld = o.matrixWorld; p.frustumCulled = !o.isInstancedMesh && !o.isSkinnedMesh && !m.isShaderMaterial; (anda ? this.vivos : this.palco).add(p); this.pares.push({ o, p, anda }); });
    // quem saiu da cena sai da sombra
    for (let i = this.pares.length - 1; i >= 0; i--){ const { o, p } = this.pares[i]; let a = o; while (a.parent) a = a.parent; if (a !== this.scene){ p.removeFromParent(); this.pares.splice(i, 1); this.vistos.delete(o); } }
  }
  sincroniza(anda){ for (const e of this.pares) if (e.anda === anda){ let v = e.o.visible && e.o.layers.mask !== 0, a = e.o; while (a.parent){ a = a.parent; v = v && a.visible; } e.p.visible = v && a === this.scene /* saiu da cena, sai da sombra já */ && (!e.o.isInstancedMesh || e.o.count > 0); if (e.o.isInstancedMesh){ e.p.count = e.o.count; e.p.instanceMatrix = e.o.instanceMatrix; } if (e.p.geometry !== e.o.geometry) e.p.geometry = e.o.geometry; } }
  // olhar do sol. O "para cima" é o eixo da avenida: nunca vira de repente, nem com o sol a pino (em dezembro ele passa no zênite de São Paulo)
  base(sol){ const [x, y, z] = this.b; z.copy(sol).normalize(); y.set(1, 0, 0); if (Math.abs(z.x) > .995) y.set(0, 1, 0); x.crossVectors(y, z).normalize(); y.crossVectors(z, x); return this.b; }
  desenha(c, cam, sol){
    const [x, y, z] = this.base(sol), P = cam.position || cam, t = c.texel, cx = Math.round(x.dot(P) / t) * t, cy = Math.round(y.dot(P) / t) * t, cz = Math.round(z.dot(P) / 8) * 8; c.cx = cx; c.cy = cy; c.sol.copy(sol);
    const k = this.cam; k.left = k.bottom = -c.R; k.right = k.top = c.R; k.near = 0; k.far = FUNDO; k.updateProjectionMatrix(); const o = this.v.set(0, 0, 0).addScaledVector(x, cx).addScaledVector(y, cy).addScaledVector(z, cz + ATRAS);
    k.matrixWorld.makeBasis(x, y, z).setPosition(o); k.matrixWorldInverse.copy(k.matrixWorld).invert(); k.matrix.copy(k.matrixWorld); k.matrixWorldAutoUpdate = false;
    const M = this.u.uSM.value[c.i]; M.set(.5, 0, 0, .5, 0, .5, 0, .5, 0, 0, .5, .5, 0, 0, 0, 1).multiply(k.projectionMatrix).multiply(k.matrixWorldInverse);
    const r = this.r, T = this.q.sombra, antes = r.getRenderTarget(), auto = r.autoClear; this.rt.viewport.set(c.ox, c.oy, T, T); this.rt.scissor.set(c.ox, c.oy, T, T); r.autoClear = false; r.setRenderTarget(this.rt); r.clear(true, true, false);
    this.sincroniza(!!c.vivo); r.render(c.vivo ? this.vivos : this.palco, k); r.setRenderTarget(antes); r.autoClear = auto; c.pronto = true; this.desenhos++;
  }
  // tudo = refaz todas agora (primeiro quadro, teleporte, teste)
  update(cam, sol, forca, t = 0, tudo = false){
    this.u.uSP.value.x = forca; if (forca < .01){ this.dorme = true; return; } if (this.dorme){ this.dorme = false; for (const c of this.casc) c.pronto = false; }
    if (tudo || t - this.tVarre > 1 || t < this.tVarre){ this.tVarre = t; this.varre(); }
    const [x, y] = this.base(sol), P = cam.position, st = this.casc.filter((c) => !c.vivo), falta = [];
    for (const c of st){ const fora = Math.max(Math.abs(x.dot(P) - c.cx), Math.abs(y.dot(P) - c.cy)) / c.R, giro = c.pronto ? Math.acos(Math.min(1, c.sol.dot(sol) / c.sol.length() / sol.length())) : 9; if (tudo || !c.pronto) falta.push([9 - c.i * .1, c]); else if (giro > Math.max(.0004, c.texel / 90) || fora > .13) falta.push([Math.max(giro * 90 / c.texel, fora / .13), c]); }
    // um mapa parado por quadro (dois no susto): é o teto de custo. Enquanto um espera, o seguinte cobre o lugar dele
    falta.sort((a, b) => b[0] - a[0]); const lim = tudo || falta.some((f) => f[0] > 8) ? 9 : 1; for (const [, c] of falta.slice(0, lim)) this.desenha(c, cam, sol);
    if (this.q.vivos) this.desenha(this.casc[this.casc.length - 1], cam, sol);
  }
}
