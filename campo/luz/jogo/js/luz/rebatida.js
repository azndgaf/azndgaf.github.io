// Luz indireta em duas partes.
// 1) Sondas: uma grade de pontos na cidade sabe quanto céu enxerga em cada direção e quanta luz rebate do chão e das paredes em volta. Traçado de raio de verdade, feito na CPU, aos poucos,
//    contra o mapa de alturas da cidade (não usa a parte de traçado de raio da placa: o navegador não dá acesso a ela).
// 2) Tela (médias para cima): oclusão, rebatida curta, sombra de contato e reflexo calculados só com o que está na imagem do próprio quadro. Nada vem do quadro anterior, então não existe fantasma;
//    em troca, o que está fora da tela não rebate nem reflete.
import { THREE, passe } from './base.js?v=2612281937';
import { GLSL_SOMBRA } from './sombra.js?v=2612281937';

const vazio3 = () => { const t = new THREE.Data3DTexture(new Uint16Array(4), 1, 1, 1); t.type = THREE.HalfFloatType; t.format = THREE.RGBAFormat; t.needsUpdate = true; return t; };
const PX = 6, NY = 8, RAIOS = 48, yDe = (k) => 3 * (2 ** (k * .65) - 1) + .4;
export const uniformesSonda = () => ({ tSonda: { value: null }, uSo: { value: new THREE.Vector4(-360, -160, 220, 40) }, uSol2: { value: new THREE.Color(0, 0, 0) }, uRua: { value: new THREE.Color(1, .9, .75) }, uSoOn: { value: 0 },
  tAssa: { value: vazio3() }, uAs0: { value: new THREE.Vector4(0, 0, 0, 0) }, uAs1: { value: new THREE.Vector4(1, 1, 1, 1) } });      // luz rebatida assada: canto e força · tamanho em metros e pontos na altura
export const GLSL_SONDA = /* glsl */`
uniform highp sampler3D tSonda, tAssa; uniform vec4 uAs0, uAs1; uniform vec4 uSo; uniform vec3 uSol2, uRua; uniform float uSoOn;
vec4 sonda(vec3 P, float bloco){ vec2 q = clamp((P.xz - uSo.xy)/(uSo.zw*${PX}.), vec2(0.), vec2(1.)); float k = clamp(log2(1. + max(P.y - .4, 0.)/3.)/.65, 0., ${NY - 1}.); return textureLod(tSonda, vec3(q, (bloco*${NY}. + k + .5)/${NY * 3}.), 0.); }
// luz que chega de todos os lados: céu visto daqui + sol rebatido na rua + luz da rua rebatida
vec3 ambienteLeve(vec3 P, vec3 N);
// onde há luz assada (prova/assa.py), ela manda: céu e rebatidas com a cor de cada superfície, traçados fora do jogo. Na borda da área passa suave para as sondas
vec3 ambienteRua(vec3 P, vec3 N);
vec3 ambiente(vec3 P, vec3 N){ vec3 a = ambienteRua(P, N); return uCabP.w > .5 && naCabine(P) > .5 ? a*(.10 + .22*max(N.y, 0.)) : a; }
vec3 ambienteRua(vec3 P, vec3 N){
  if(uAs0.w < .004 || uSoOn > 1.5) return ambienteLeve(P, N);
  vec3 q = (P + N*vec3(.95, .12, .95) - uAs0.xyz)/uAs1.xyz; vec3 b = min(q, 1. - q)*uAs1.xyz; float w = uAs0.w*smoothstep(0., 3.5, min(b.x, b.z))*smoothstep(-.8, .2, b.y); if(w <= .001) return ambienteLeve(P, N);
  float k = clamp(q.y*uAs1.w - .5, 0., uAs1.w - 1.) + .5; vec4 n = vec4(1., N); vec3 e = vec3(dot(textureLod(tAssa, vec3(q.xz, k/uAs1.w/3.), 0.), n), dot(textureLod(tAssa, vec3(q.xz, (k + uAs1.w)/uAs1.w/3.), 0.), n), dot(textureLod(tAssa, vec3(q.xz, (k + 2.*uAs1.w)/uAs1.w/3.), 0.), n));
  e = max(e, vec3(0.)); return w > .999 ? e : mix(ambienteLeve(P, N), e, w); }
vec3 ambienteLeve(vec3 P, vec3 N){
  if(uSoOn < .5) return uAmb*mix(.35, 1., N.y*.5 + .5); if(uSoOn > 1.5) return uAmb;          // 2: modo de medir cor (prova/exporta.mjs)
  vec3 Q = P + N*1.6; vec4 a = sonda(Q, 0.), b = sonda(Q, 1.);
  float ceu = max(a.x + dot(a.yzw, N), .02)*.86 + a.x*.7 + .1, reb = max(b.x + dot(b.yzw, N), 0.) + b.x*.6;          // a segunda parcela faz as vezes dos rebatimentos seguintes
  return uAmb*ceu + uSol2*reb + uRua*sonda(Q, 2.).rgb*(.75 - .25*N.y)*uLampOn; }
`;

export class Sondas {
  constructor({ uniforms, mapa }){
    this.u = uniforms; this.m = mapa; const nx = this.nx = Math.ceil(mapa.w / PX), nz = this.nz = Math.ceil(mapa.h / PX); this.n = nx * nz * NY; this.ny = NY; const D = THREE.DataUtils, zero = new Uint16Array(this.n * 3 * 4);
    this.d = zero; this.t = new THREE.Data3DTexture(zero, nx, nz, NY * 3); Object.assign(this.t, { format: THREE.RGBAFormat, type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.ClampToEdgeWrapping, wrapT: THREE.ClampToEdgeWrapping, wrapR: THREE.ClampToEdgeWrapping, generateMipmaps: false, unpackAlignment: 1 }); this.t.needsUpdate = true;
    uniforms.tSonda.value = this.t; uniforms.uSo.value.set(mapa.x0, mapa.z0, nx, nz); this.meio = D.toHalfFloat; this.ceu = new Float32Array(this.n * 4); this.sol = new Float32Array(this.n * 4); this.solNovo = new Float32Array(this.n * 4); this.rua = new Float32Array(this.n * 4); this.hit = new Uint32Array(this.n * RAIOS); this.alt = new Float32Array(mapa.w * mapa.h); this.solFeito = new THREE.Vector3(); this.tarefa = null; this.fase = 0;
    this.dir = new Float32Array(RAIOS * 3); for (let i = 0; i < RAIOS; i++){ const y = 1 - 2 * (i + .5) / RAIOS, r = Math.sqrt(1 - y * y), a = i * 2.399963; this.dir.set([Math.cos(a) * r, y, Math.sin(a) * r], i * 3); }
  }
  // raio contra o mapa de alturas, com passo que cresce com a distância
  *raios(){
    const m = this.m, D = this.dir; let p = 0;
    for (let k = 0; k < NY; k++){ const y0 = yDe(k); for (let j = 0; j < this.nz; j++){ for (let i = 0; i < this.nx; i++, p++){
      let x0 = m.x0 + (i + .5) * PX, z0 = m.z0 + (j + .5) * PX;
      // sonda que nasceu dentro de um prédio vai para o ponto livre mais próximo: é o que evita mancha preta vazando pela parede
      if (m.cheio(m.idx(x0, z0), y0)){ let ok = false; for (let r = 2; r <= 10 && !ok; r += 2) for (let a = 0; a < 8 && !ok; a++){ const x = x0 + Math.cos(a * .7854) * r, z = z0 + Math.sin(a * .7854) * r, q = m.idx(x, z); if (q >= 0 && !m.cheio(q, y0)){ x0 = x; z0 = z; ok = true; } } }
      let s0 = 0, sx = 0, sy = 0, sz = 0; for (let r = 0; r < RAIOS; r++){ const dx = D[r * 3], dy = D[r * 3 + 1], dz = D[r * 3 + 2]; let t = .6, h = 0;
        for (; t < 150; t = t * 1.13 + .35){ const y = y0 + dy * t; if (y > 170) break; const q = m.idx(x0 + dx * t, z0 + dz * t); if (q < 0){ if (y < 0) break; continue; } if (y <= .2){ h = 1 + q * 4 + 0; break; } if (m.cheio(q, y)){ const teto = y > m.topo[q] - 1.2 && dy < 0; h = 1 + q * 4 + (teto ? 1 : Math.abs(dx) > Math.abs(dz) ? 2 : 3); break; } }
        const o = p * RAIOS + r; if (h){ this.hit[o] = h; } else { this.hit[o] = 0; if (dy > 0){ const l = .75 + .5 * dy * 0 + .25; s0 += l; sx += dx * l; sy += dy * l; sz += dz * l; } }
        this.hy ||= new Uint8Array(this.n * RAIOS); this.hy[o] = h ? Math.max(0, Math.min(255, y0 + dy * t)) : 0; }
      this.ceu[p * 4] = s0 / RAIOS; this.ceu[p * 4 + 1] = 2 * sx / RAIOS; this.ceu[p * 4 + 2] = 2 * sy / RAIOS; this.ceu[p * 4 + 3] = 2 * sz / RAIOS; }
      yield; } }
    this.grava(0, this.ceu); this.t.needsUpdate = true;
  }
  grava(bloco, a){ const o = bloco * this.n * 4, f = this.meio; for (let i = 0; i < a.length; i++) this.d[o + i] = f(a[i]); }
  // altura da sombra do sol em cada metro quadrado: o que estiver acima dela pega sol
  *sombra(sol){ const m = this.m, A = this.alt, l = Math.hypot(sol.x, sol.z), W = m.w, H = m.h; if (l < .02){ A.set(m.topo); return; } const maior = Math.abs(sol.x) > Math.abs(sol.z), px = maior ? Math.sign(sol.x) : sol.x / Math.abs(sol.z), pz = maior ? sol.z / Math.abs(sol.x) : Math.sign(sol.z), cai = sol.y / l * Math.hypot(px, pz);
    const n1 = maior ? W : H, n2 = maior ? H : W; for (let a = 0; a < n1; a++){ const u = (maior ? sol.x : sol.z) > 0 ? n1 - 1 - a : a; for (let b = 0; b < n2; b++){ const i = maior ? u : b, j = maior ? b : u, k = j * W + i, fi = i + px, fj = j + pz; let s = 0; if (maior){ const jj = Math.floor(fj), f = fj - jj; if (fi >= 0 && fi < W && jj >= 0 && jj < H - 1) s = A[jj * W + fi] * (1 - f) + A[(jj + 1) * W + fi] * f; } else { const ii = Math.floor(fi), f = fi - ii; if (fj >= 0 && fj < H && ii >= 0 && ii < W - 1) s = A[fj * W + ii] * (1 - f) + A[fj * W + ii + 1] * f; } A[k] = Math.max(m.topo[k], s - cai); } if (a % 60 === 59) yield; } }
  soma(alvoA, f, p0, p1){ const D = this.dir; for (let p = p0; p < p1; p++){ let s0 = 0, sx = 0, sy = 0, sz = 0; for (let r = 0; r < RAIOS; r++){ const h = this.hit[p * RAIOS + r]; if (!h) continue; const l = f(((h - 1) / 4) | 0, (h - 1) & 3, this.hy[p * RAIOS + r], D, r * 3); if (l <= 0) continue; s0 += l; sx += D[r * 3] * l; sy += D[r * 3 + 1] * l; sz += D[r * 3 + 2] * l; } alvoA[p * 4] = s0 / RAIOS; alvoA[p * 4 + 1] = 2 * sx / RAIOS; alvoA[p * 4 + 2] = 2 * sy / RAIOS; alvoA[p * 4 + 3] = 2 * sz / RAIOS; } }
  *bateSol(sol){ yield* this.sombra(sol); const A = this.alt, m = this.m, fonte = (q, tipo, y, D, o) => { if (tipo === 0) return m.vao[q] > 0 && A[q] > .6 ? 0 : A[q] < .6 ? .17 * sol.y : 0; if (tipo === 1) return A[q] <= m.topo[q] + .5 ? .22 * sol.y : 0; const n = tipo === 2 ? -Math.sign(D[o]) * sol.x : -Math.sign(D[o + 2]) * sol.z; if (n <= 0) return 0; const viz = tipo === 2 ? q - 2 * Math.sign(D[o]) : q - 2 * m.w * Math.sign(D[o + 2]); return (A[viz] ?? 0) < y ? .36 * n : 0; };
    for (let p = 0; p < this.n; p += 1500){ this.soma(this.solNovo, fonte, p, Math.min(this.n, p + 1500)); yield; }
    // passa do antigo para o novo em 12 quadros: a rebatida nunca dá salto
    const de = this.sol.slice(), N = this.jaTeveSol ? 12 : 1; this.jaTeveSol = true; for (let k = 1; k <= N; k++){ const t = k / N; for (let i = 0; i < de.length; i++) this.sol[i] = de[i] + (this.solNovo[i] - de[i]) * t; this.grava(1, this.sol); this.t.needsUpdate = true; yield; } }
  // luz da rua à noite: cada poste e vitrine clareia o chão, e o chão devolve
  *bateRua(luzes){ const m = this.m, W = m.w, H = m.h, I = new Float32Array(W * H * 3); let c = 0;
    for (const l of luzes){ const a = Math.ceil(l.alc), ci = Math.floor(l.x - m.x0), cj = Math.floor(l.z - m.z0); for (let j = Math.max(0, cj - a); j < Math.min(H, cj + a); j++) for (let i = Math.max(0, ci - a); i < Math.min(W, ci + a); i++){ const dx = i - ci, dz = j - cj, d2 = dx * dx + dz * dz + l.y * l.y, r2 = l.alc * l.alc; if (d2 > r2) continue; const k = (j * W + i) * 3, w = (1 - d2 / r2) ** 2 / (d2 + l.mole) * l.y / Math.sqrt(d2 + .01); I[k] += l.cor[0] * w; I[k + 1] += l.cor[1] * w; I[k + 2] += l.cor[2] * w; } if (++c % 6 === 0) yield; }
    for (let p = 0; p < this.n; p++){ let r0 = 0, g0 = 0, b0 = 0; for (let r = 0; r < RAIOS; r++){ const h = this.hit[p * RAIOS + r]; if (!h) continue; const q = ((h - 1) / 4) | 0, tp = (h - 1) & 3, y = this.hy[p * RAIOS + r]; if (tp === 1 && m.topo[q] > 6) continue; const al = tp === 0 ? .16 : tp === 1 ? .1 : .2 * Math.exp(-y / 9), k = q * 3; let e = k; if (tp > 1){ const D = this.dir, o = r * 3, v = tp === 2 ? q - 2 * Math.sign(D[o]) : q - 2 * W * Math.sign(D[o + 2]); if (v >= 0 && v < W * H) e = v * 3; } r0 += I[e] * al; g0 += I[e + 1] * al; b0 += I[e + 2] * al; } this.rua[p * 4] = r0 / RAIOS; this.rua[p * 4 + 1] = g0 / RAIOS; this.rua[p * 4 + 2] = b0 / RAIOS; if (p % 3000 === 0) yield; }
    this.grava(2, this.rua); this.t.needsUpdate = true; this.u.uSoOn.value = 1; }
  // trabalha no máximo ms por quadro. ms = Infinity faz tudo agora (teste)
  passo(sol, dia, luzes, ms = 1.2){
    const fim = performance.now() + ms; do {
      if (!this.tarefa){ if (!this.m.pronto) return; if (this.fase === 0){ this.tarefa = this.raios(); this.fase = 1; } else if (this.fase === 1){ this.tarefa = this.bateRua(luzes); this.fase = 2; } else if (dia > .01 && (this.solFeito.lengthSq() < .5 || this.solFeito.dot(sol) < .99985)){ this.solFeito.copy(sol); this.tarefa = this.bateSol(sol.clone()); } else return; }
      if (this.tarefa.next().done) this.tarefa = null;
    } while (performance.now() < fim); }
}

// ---------- parte de tela: um só passe em meia resolução. rgb = luz rebatida de perto, a = oclusão x contato
export const matTela = (uniformsLuz) => passe({ ...uniformsLuz, uCam: { value: new THREE.Matrix4() }, tCor: { value: null }, tProf: { value: null }, uPI: { value: new THREE.Matrix4() }, uP: { value: new THREE.Matrix4() }, uPx: { value: new THREE.Vector2() }, uSolV: { value: new THREE.Vector3(0, 1, 0) }, uCima: { value: new THREE.Vector3(0, 1, 0) }, uSolF: { value: 0 }, uAlt: { value: 0 }, uPeN: { value: 0 }, uPe: { value: Array.from({ length: 28 }, () => new THREE.Vector4()) }, uCaN: { value: 0 }, uCa: { value: Array.from({ length: 24 }, () => new THREE.Vector4()) }, uCb: { value: Array.from({ length: 24 }, () => new THREE.Vector4()) }, uCc: { value: Array.from({ length: 24 }, () => new THREE.Vector2()) } }, /* glsl */`
${GLSL_SOMBRA} uniform mat4 uCam; varying vec2 vUv;
bool noSol(vec3 w){ int n = int(uSP.y + .5); for(int c = 0; c < n; c++){ vec3 p = sPos(c, w); vec2 e = abs(p.xy - .5); if(max(e.x, e.y) > .48) continue; return p.z - .0002 < sLe(c, floor(p.xy*uSR[c].z)); } return true; } uniform sampler2D tCor; uniform highp sampler2D tProf; uniform mat4 uPI, uP; uniform vec2 uPx; uniform vec3 uSolV, uCima; uniform float uSolF, uAlt; uniform int uPeN; uniform vec4 uPe[28]; uniform int uCaN; uniform vec4 uCa[24], uCb[24]; uniform vec2 uCc[24];
// quanto do céu (pesado pelo cosseno) um retângulo deitado na altura h tapa para um ponto do chão: conta exata, sem amostra e sem grão
float canto(vec2 a){ vec2 k = sqrt(1. + a*a); return (a.x/k.x*atan(a.y/k.x) + a.y/k.y*atan(a.x/k.y))/6.2831853; }
float placa(vec2 p, vec2 m, float h){ vec2 a = (p + m)/h, b = (p - m)/h; return max(canto(a) - canto(vec2(a.x, b.y)) - canto(vec2(b.x, a.y)) + canto(b), 0.); }
vec3 pos(vec2 uv){ vec2 tm = vec2(textureSize(tProf, 0)); uv = (floor(uv*tm + .03) + .5)/tm; float z = textureLod(tProf, uv, 0.).r; vec4 p = uPI*vec4(vec3(uv, z)*2. - 1., 1.); return p.xyz/p.w; }
void main(){
  float z0 = textureLod(tProf, vUv + .03/vec2(textureSize(tProf, 0)), 0.).r; if(z0 >= .999999){ gl_FragColor = vec4(0., 0., 0., 1.); return; }
  vec3 P = pos(vUv); vec3 l = pos(vUv - vec2(uPx.x, 0.)), r = pos(vUv + vec2(uPx.x, 0.)), b = pos(vUv - vec2(0., uPx.y)), t = pos(vUv + vec2(0., uPx.y));
  vec3 dx = abs(l.z - P.z) < abs(r.z - P.z) ? P - l : r - P, dy = abs(b.z - P.z) < abs(t.z - P.z) ? P - b : t - P; vec3 N = normalize(cross(dx, dy));
  float dist = -P.z; vec2 c = mod(floor(gl_FragCoord.xy), 4.); float jit = (c.x*4. + mod(c.y*7. + c.x*5., 16.))/16.; jit = fract(jit + (c.y*4. + c.x)/16.);      // desenho fixo de 4x4 na tela, desfeito pelo borrão 4x4: sem grão e sem depender do tempo
  float raio = clamp(1.1/dist, .004, .22), ac = 0.; vec3 gi = vec3(0.); float ng = 0.; vec2 asp = vec2(uPx.x/uPx.y, 1.);
  for(int i = 0; i < TAPS; i++){ float f = (float(i) + .5 + jit*.5)/float(TAPS), an = (float(i) + jit)*2.39996; vec2 uv = vUv + vec2(cos(an), sin(an))*asp*raio*f; if(uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) continue;
    vec3 v = pos(uv) - P; float d2 = dot(v, v), d = sqrt(d2) + 1e-4, nd = dot(N, v)/d, alc = 1. - smoothstep(.5, 2.2, d); ac += max(nd - .12, 0.)*alc;
    if(nd > .05){ gi += min(textureLod(tCor, uv, 0.).rgb, vec3(3.))*nd*(1. - smoothstep(.8, 3.5, d)); } ng += 1.; }
  float ao = clamp(1. - 1.9*ac/max(ng, 1.), 0., 1.); ao = mix(ao, 1., smoothstep(60., 110., dist)); gi *= 1.3/max(ng, 1.);
  // sombra de contato: um raio curto (45 cm) em direção ao sol, para nada parecer flutuar
  float ct = 1.; float nl = dot(N, uSolV); if(uSolF > .02 && dist < 40. && nl > .12 && noSol((uCam*vec4(P + N*.05, 1.)).xyz)){ float comp = .45*clamp(dist/6., .35, 1.6); for(int i = 0; i < 14; i++){ float s = (float(i) + .4 + jit*.6)/14.; vec3 q = P + N*.012*(1. + dist*.15) + uSolV*comp*s; vec4 h = uP*vec4(q, 1.); vec2 uv = h.xy/h.w*.5 + .5; float dz = pos(uv).z - q.z; if(dz > .02 + dist*.003 + s*comp*.06 && dz < .35){ ct = min(ct, smoothstep(.5, 1., s)*.6); break; } } ct = mix(1., ct, uSolF*smoothstep(40., 25., dist)*smoothstep(.12, .4, nl)*.75); }
  // gente no chão: o corpo tapa o céu em volta dos pés, com ou sem sol. xyz = pé, w = meia largura
  if(uPeN > 0 && dist < 45.){ vec3 w = (uCam*vec4(P, 1.)).xyz, nw = mat3(uCam)*N; float s = 0.; if(nw.y > .7) for(int i = 0; i < 28; i++){ if(i >= uPeN) break; vec3 e = w - uPe[i].xyz; if(abs(e.y) > .45) continue; float q = dot(e.xz, e.xz)/(uPe[i].w*uPe[i].w); if(q > 14.) continue; s += .5*exp(-q*1.1) + .24*exp(-q*.28); } ao *= 1. - min(s, .72)*smoothstep(45., 30., dist); }
  // carro no chão: a barriga e o corpo tapam o céu. uCa = centro e altura do chão, vão livre; uCb = meio comprimento, meia largura, cos, sen; uCc = caída da rua no eixo do carro, altura da carroceria
  if(uCaN > 0 && dist < 60.){ vec3 w = (uCam*vec4(P, 1.)).xyz, nw = mat3(uCam)*N; float s = 0.; if(nw.y > .7) for(int i = 0; i < 24; i++){ if(i >= uCaN) break; vec3 e = w - uCa[i].xyz; if(dot(e.xz, e.xz) > 90. && uCb[i].x < 3.) continue; vec2 q = vec2(dot(e.xz, uCb[i].zw), dot(e.xz, vec2(-uCb[i].w, uCb[i].z))); vec2 fora = abs(q) - uCb[i].xy; if(max(fora.x, fora.y) > 3.5 || abs(e.y - uCc[i].x*q.x) > .28) continue;
      float baixo = placa(q, uCb[i].xy*vec2(.95, .93), uCa[i].w), corpo = placa(q, uCb[i].xy*vec2(.8, .9), uCc[i].y); s = max(s, baixo + corpo*(1. - baixo)); }
    if(s > .01){ bool so = uSolF < .02 || !noSol(w + vec3(0., .04, 0.)); ao *= (1. - s*(so ? .93 : .3)*smoothstep(60., 42., dist)); } }
  gl_FragColor = vec4(gi, ao*ct); }`, { defines: { TAPS: 10 } });

// reflexo em espaço de tela para vidro e poça: só onde o material marcou no alfa da imagem quanto espelha (alfa = 1 - espelho)
export const matReflexo = () => passe({ tCor: { value: null }, tProf: { value: null }, uPI: { value: new THREE.Matrix4() }, uP: { value: new THREE.Matrix4() }, uPx: { value: new THREE.Vector2() } }, /* glsl */`
varying vec2 vUv; uniform sampler2D tCor; uniform highp sampler2D tProf; uniform mat4 uPI, uP; uniform vec2 uPx;
vec3 pos(vec2 uv){ float z = textureLod(tProf, uv, 0.).r; vec4 p = uPI*vec4(vec3(uv, z)*2. - 1., 1.); return p.xyz/p.w; }
void main(){ gl_FragColor = vec4(0.); float esp = 1. - textureLod(tCor, vUv, 0.).a; if(esp < .03 || textureLod(tProf, vUv, 0.).r >= .999999) return;
  vec3 P = pos(vUv), N = normalize(cross(pos(vUv + vec2(uPx.x, 0.)) - P, pos(vUv + vec2(0., uPx.y)) - P)); if(dot(N, P) > 0.) N = -N; vec3 V = normalize(P), R = reflect(V, N); if(R.z > .3) return;
  float passo = .25, s = .15, ant = 0.; for(int i = 0; i < PASSOS; i++){ ant = s; s += passo; passo *= 1.22; vec3 q = P + R*s; if(q.z > -.2) return; vec4 h = uP*vec4(q, 1.); vec2 uv = h.xy/h.w*.5 + .5; if(uv.x < 0. || uv.x > 1. || uv.y < 0. || uv.y > 1.) return;
    float dz = pos(uv).z - q.z; if(dz > 0. && dz < passo*1.5 + .3){ float a = ant, b = s; for(int k = 0; k < 5; k++){ float m = (a + b)*.5; vec4 g = uP*vec4(P + R*m, 1.); vec2 u2 = g.xy/g.w*.5 + .5; if(pos(u2).z > (P + R*m).z) b = m; else a = m; } vec4 g = uP*vec4(P + R*b, 1.); uv = g.xy/g.w*.5 + .5; vec2 e = smoothstep(vec2(0.), vec2(.12), uv)*smoothstep(vec2(0.), vec2(.12), 1. - uv);
      float fr = .06 + .94*pow(1. - max(dot(-V, N), 0.), 5.); gl_FragColor = vec4(min(textureLod(tCor, uv, 0.).rgb, vec3(8.)), esp*fr*e.x*e.y*smoothstep(.3, -.1, R.z)); return; } } }`, { defines: { PASSOS: 24 } });
