// Luzes da noite com orçamento fixo: postes, letreiros, vitrines, faróis e giroflex numa grade de 8 m no chão.
// Cada ponto da imagem só soma as luzes da sua casa da grade (16 fixas e 12 que andam, no máximo), haja 50 ou 900 na rua.
// Não atravessa parede: cada luz fixa guarda, em 64 direções, a distância até a primeira parede (tirada do mapa de alturas).
// Não pisca: a luz que anda entra e sai com peso contínuo; a última da lista tem sempre peso zero.
import { THREE } from './base.js?v=2612282233';

export const L = 512, CASA = 8, SF = 16, SV = 12, TX = (SF + SV) / 4, NF = 960, NV = 64, DIRS = 64;       // largura da textura, casa da grade, lugares fixos e vivos por casa, luzes fixas e vivas
export const uniformesNoite = () => ({ tLuz: { value: null }, uG: { value: new THREE.Vector4(-360, -160, 165, 30) }, uGl: { value: new THREE.Vector4() }, uNoiteOn: { value: 1 }, uCabP: { value: new THREE.Vector4() }, uCabD: { value: new THREE.Vector4(1, 0, .5, -1.7) }, uCabH: { value: new THREE.Vector4(1.4, .95, .74, 1.05) }, uPoA: { value: new THREE.Vector4() }, uPoN: { value: new THREE.Vector4(1, 0, 1, 2.3) }, uPoC: { value: new THREE.Vector4() }, uFoN: { value: 0 }, uFoP: { value: Array.from({ length: 6 }, () => new THREE.Vector4()) }, uFoC: { value: Array.from({ length: 6 }, () => new THREE.Vector4()) }, uFoA: { value: Array.from({ length: 6 }, () => new THREE.Vector4()) }, uFoD: { value: Array.from({ length: 6 }, () => new THREE.Vector4(1, 0, 1, 1)) } });

export const GLSL_NOITE = /* glsl */`
uniform highp sampler2D tLuz; uniform vec4 uG, uGl; uniform float uNoiteOn;      // uG: canto x, canto z, casas em x, casas em z · uGl: onde começam luzes, paredes e lojas (linha)
vec4 lz(int i, float lin){ return texelFetch(tLuz, ivec2(i & ${L - 1}, int(lin) + (i >> 9)), 0); }
// dentro do carro: a luz só entra pelos vidros. uCabP: centro no chão, ligado; uCabD: para onde aponta, onde começa e acaba o teto; uCabH: teto, peitoril, meia largura, pé do para-brisa
uniform vec4 uCabP, uCabD, uCabH;
float naCabine(vec3 P){ if(uCabP.w < .5) return 0.; vec3 e = P - uCabP.xyz; vec2 q = vec2(dot(e.xz, uCabD.xy), dot(e.xz, vec2(-uCabD.y, uCabD.x))); return step(q.x, uCabH.w + .05)*step(uCabD.w - .25, q.x)*step(abs(q.y), uCabH.z + .02)*step(.12, e.y)*step(e.y, uCabH.x + .01); }
float pelaJanela(vec3 P, vec3 L){ if(naCabine(P) < .5) return 1.; vec3 e = P - uCabP.xyz, d = L - P; vec2 q = vec2(dot(e.xz, uCabD.xy), dot(e.xz, vec2(-uCabD.y, uCabD.x))), l = vec2(dot(d.xz, uCabD.xy), dot(d.xz, vec2(-uCabD.y, uCabD.x))); float v = 1.;
  if(d.y > .001){ float t = max(uCabH.x - e.y, 0.)/d.y; vec2 h = q + l*t; float f = smoothstep(uCabD.z - .02, uCabD.z + .09, h.x) + smoothstep(uCabD.w + .02, uCabD.w - .09, h.x) + smoothstep(uCabH.z - .06, uCabH.z + .02, abs(h.y)); v *= min(f, 1.); }
  float ts = abs(l.y) > .001 ? (sign(l.y)*uCabH.z - q.y)/l.y : 1e5, tf = l.x > .001 ? (uCabH.w - q.x)/l.x : l.x < -.001 ? (uCabD.w - q.x)/l.x : 1e5; float y = e.y + d.y*max(min(ts, tf), 0.); v *= smoothstep(uCabH.y - .03, uCabH.y + .05, y + (tf < ts && l.x > 0. ? -.12 : 0.)); return max(v, .012); }
vec3 umaLuz(int id, vec3 P, vec3 N, float usaN){
  vec4 a = lz(id*3, uGl.x); vec3 d = a.xyz - P; float d2 = dot(d, d); if(d2 >= a.w*a.w) return vec3(0.);
  vec4 b = lz(id*3 + 1, uGl.x), c = lz(id*3 + 2, uGl.x); vec3 l = d*inversesqrt(d2 + 1e-4); float j = d2/(a.w*a.w), ate = (1. - j)*(1. - j)/(d2 + b.w);
  float lg = length(c.xyz); if(lg > .001) ate *= smoothstep(c.w, c.w + lg, dot(-l, c.xyz/lg));
  ate *= mix(1., max(dot(N, l), 0.), usaN);
  if(ate*max(b.r, max(b.g, b.b)) < .006) return vec3(0.);
  if(id < ${NF}){          // parede entre a luz e o ponto
    float dh = length(d.xz), an = (atan(-d.z, -d.x)*.15915494 + 1.)*${DIRS}. - .5; int i0 = int(floor(an)) & ${DIRS - 1}, i1 = (i0 + 1) & ${DIRS - 1}; float f = fract(an);
    float p0 = lz(id*16 + (i0 >> 2), uGl.y)[i0 & 3], p1 = lz(id*16 + (i1 >> 2), uGl.y)[i1 & 3]; ate *= mix(smoothstep(p0 + .9, p0 - .1, dh), smoothstep(p1 + .9, p1 - .1, dh), f); }
  if(uCabP.w > .5) ate *= pelaJanela(P, a.xyz); return b.rgb*ate; }
// fogo (fumaca.js): até seis chamas, de dia e de noite, sem passar pela grade. uFoP: lugar e alcance; uFoC: cor e tamanho
uniform int uFoN; uniform vec4 uFoP[6], uFoC[6], uFoA[6], uFoD[6];      // uFoA: centro x z e altura da chapa que tapa essa luz, ligado; uFoD: para onde o carro aponta, meio comprimento, meia largura
float tapaCarro(int i, vec3 P){ vec4 a = uFoA[i], D = uFoD[i]; float dy = uFoP[i].y - P.y; if(a.w < .5 || P.y > a.z || dy < .05) return 1.; vec2 c = P.xz + (uFoP[i].xz - P.xz)*(a.z - P.y)/dy - a.xy, q = abs(vec2(dot(c, D.xy), dot(c, vec2(-D.y, D.x)))); vec2 g = (D.zw - q)/(.18 + .22*(a.z - P.y)); return 1. - .88*smoothstep(-1., 1., min(g.x, g.y)); }
vec3 luzFogo(vec3 P, vec3 N, float usaN){ vec3 s = vec3(0.); for(int i = 0; i < 6; i++){ if(i >= uFoN) break; vec3 d = uFoP[i].xyz - P; float d2 = dot(d, d), j = d2/(uFoP[i].w*uFoP[i].w); if(j >= 1.) continue; float n = max(dot(N, d)*inversesqrt(d2 + 1e-4)*.85 + .15, 0.); s += uFoC[i].rgb*(1. - j)*(1. - j)/(d2 + uFoC[i].w)*mix(1., n, usaN)*(uCabP.w > .5 ? pelaJanela(P, uFoP[i].xyz) : 1.)*tapaCarro(i, P); } return s; }
// luz de dentro que sai por uma porta: três lâmpadas no teto da loja, cortadas pela folha que sobe. uPoA: meio da soleira e altura aberta; uPoN: para fora, meia largura, recuo das lâmpadas; uPoC: cor, altura das lâmpadas
uniform vec4 uPoA, uPoN, uPoC;
vec3 luzPorta(vec3 P, vec3 N, float usaN){ vec3 e = P - uPoA.xyz; float a = dot(e.xz, uPoN.xy), b = dot(e.xz, vec2(-uPoN.y, uPoN.x)); if(a < .015 || a > 16.) return vec3(0.); float s = 0.;
  for(int i = -1; i <= 1; i++){ float lb = float(i)*uPoN.z*.62, D = uPoN.w + .5*float(i*i), f = D/(D + a), y = uPoC.w + (e.y - uPoC.w)*f, x = lb + (b - lb)*f, pen = .03 + .05*a; float v = smoothstep(uPoA.w + pen, uPoA.w - pen, y)*smoothstep(uPoN.z + pen, uPoN.z - pen, abs(x))*smoothstep(-.06, .02, y); if(v < .002) continue; vec3 d = vec3(uPoN.x, 0., uPoN.y)*(-D - a) + vec3(-uPoN.y, 0., uPoN.x)*(lb - b) + vec3(0., uPoC.w - e.y, 0.); float d2 = dot(d, d); s += v*mix(1., max(dot(N, d)*inversesqrt(d2), 0.), usaN)/(d2 + .6); } return uPoC.rgb*s; }
vec3 luzesGrade(vec3 P, vec3 N, float usaN);
vec3 luzes(vec3 P, vec3 N, float usaN){ vec3 s = luzesGrade(P, N, usaN); if(uFoN > 0) s += luzFogo(P, N, usaN); if(uPoA.w > .001) s += luzPorta(P, N, usaN); return s; }
vec3 luzesGrade(vec3 P, vec3 N, float usaN){
  vec2 q = (P.xz - uG.xy)/${CASA}.; if(uNoiteOn < .004 || P.y > 45. || q.x < 0. || q.y < 0. || q.x >= uG.z || q.y >= uG.w) return vec3(0.);
  int base = (int(q.y)*int(uG.z) + int(q.x))*${TX}; vec3 s = vec3(0.);
  for(int k = 0; k < ${SF / 4}; k++){ vec4 v = lz(base + k, 0.); for(int e = 0; e < 4; e++){ if(v[e] < 0.) break; s += umaLuz(int(v[e]), P, N, usaN); } if(v.w < 0.) break; }
  for(int k = ${SF / 4}; k < ${TX}; k++){ vec4 v = lz(base + k, 0.); for(int e = 0; e < 4; e++){ if(v[e] < 0.) break; s += umaLuz(int(v[e]), P, N, usaN); } if(v.w < 0.) break; }
  return s*uNoiteOn; }
// versão barata para chuva, vapor e respingo (milhares de pontos): só as quatro luzes mais fortes da casa, sem parede e sem normal
vec3 luzesNoAr(vec3 P){ vec2 q = (P.xz - uG.xy)/${CASA}.; if(uNoiteOn < .004 || P.y > 26. || q.x < 0. || q.y < 0. || q.x >= uG.z || q.y >= uG.w) return vec3(0.);
  vec4 v = lz((int(q.y)*int(uG.z) + int(q.x))*${TX}, 0.); vec3 s = vec3(0.); for(int e = 0; e < 4; e++){ if(v[e] < 0.) break; int i = int(v[e])*3; vec4 a = lz(i, uGl.x); vec3 d = a.xyz - P; float d2 = dot(d, d), j = d2/(a.w*a.w); if(j >= 1.) continue; vec4 b = lz(i + 1, uGl.x); s += b.rgb*(1. - j)*(1. - j)/(d2 + b.w)*smoothstep(-.05, .65, d.y*inversesqrt(d2 + 1e-4)); }
  return s*uNoiteOn; }
// brilho das vitrines por metro de calçada, lido e emendado
float loja(float x, float lado){ float u = clamp(x + 350., 0., 1398.); int i = int(u), o = lado > 0. ? 1400 : 0; float a = lz((o + i) >> 2, uGl.z)[(o + i) & 3], b = lz((o + i + 1) >> 2, uGl.z)[(o + i + 1) & 3]; return mix(a, b, fract(u)); }
`;

export class Noite {
  constructor({ uniforms, mapa, qualidade }){
    this.u = uniforms; this.m = mapa; const gx = Math.ceil(mapa.w / CASA), gz = Math.ceil(mapa.h / CASA), lg = Math.ceil(gx * gz * TX / L), ll = Math.ceil((NF + NV) * 3 / L), lp = Math.ceil(NF * 16 / L), ls = Math.ceil(2800 / 4 / L);
    this.gx = gx; this.gz = gz; this.linL = lg; this.linP = lg + ll; this.linS = lg + ll + lp; const alt = this.linS + ls; this.d = new Float32Array(L * alt * 4).fill(-1); this.t = new THREE.DataTexture(this.d, L, alt, THREE.RGBAFormat, THREE.FloatType); this.t.minFilter = this.t.magFilter = THREE.NearestFilter; this.t.generateMipmaps = false;
    uniforms.tLuz.value = this.t; uniforms.uG.value.set(mapa.x0, mapa.z0, gx, gz); uniforms.uGl.value.set(this.linL, this.linP, this.linS, 0); this.fixas = []; this.vivas = []; this.cheias = 0; this.q = qualidade; this.t.needsUpdate = true;
  }
  qualidade(q){ this.q = q; }
  // luz: { x, y, z, cor: [r,g,b], alc (m), mole (m², suaviza perto), dir: [x,y,z] ou nada, abre (cosseno onde começa), larg (quanto leva para abrir) }
  grava(id, l, w = 1){ const o = this.linL * L * 4 + id * 12, d = this.d, g = l.larg || .7; d[o] = l.x; d[o + 1] = l.y; d[o + 2] = l.z; d[o + 3] = l.alc; d[o + 4] = l.cor[0] * w; d[o + 5] = l.cor[1] * w; d[o + 6] = l.cor[2] * w; d[o + 7] = l.mole ?? 4; const D = l.dir; d[o + 8] = D ? D[0] * g : 0; d[o + 9] = D ? D[1] * g : 0; d[o + 10] = D ? D[2] * g : 0; d[o + 11] = l.abre ?? -1; }
  casas(l, f){ const { x0, z0 } = this.m, a = l.alc, i0 = Math.max(0, Math.floor((l.x - a - x0) / CASA)), i1 = Math.min(this.gx - 1, Math.floor((l.x + a - x0) / CASA)), j0 = Math.max(0, Math.floor((l.z - a - z0) / CASA)), j1 = Math.min(this.gz - 1, Math.floor((l.z + a - z0) / CASA));
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++){ const cx = Math.max(x0 + i * CASA, Math.min(l.x, x0 + (i + 1) * CASA)), cz = Math.max(z0 + j * CASA, Math.min(l.z, z0 + (j + 1) * CASA)), d2 = (cx - l.x) ** 2 + (cz - l.z) ** 2; if (d2 >= a * a) continue;
      // facho (farol) só entra nas casas que ele alcança: sem isto a casa lota de farol de costas e a luz é cortada em linha reta
      if (l.dir && l.abre > .3){ const vx = x0 + (i + .5) * CASA - l.x, vz = z0 + (j + .5) * CASA - l.z, m = Math.hypot(vx, vz), n = Math.hypot(l.dir[0], l.dir[2]) || 1; if (m > CASA && (vx * l.dir[0] + vz * l.dir[2]) / (m * n) < Math.cos(Math.min(Math.PI, Math.acos(l.abre) + Math.asin(CASA * .71 / m)))) continue; }
      f(j * this.gx + i, d2); } }
  // distância até a parede em cada direção, na altura do peito: marquise e vão livre deixam passar, prédio e pilar não
  parede(l){ const r = new Float32Array(DIRS), m = this.m; for (let k = 0; k < DIRS; k++){ const a = (k + .5) / DIRS * Math.PI * 2, dx = Math.cos(a), dz = Math.sin(a); let t = 0, saiu = false; for (; t < l.alc; t += .5){ const q = m.idx(l.x + dx * t, l.z + dz * t); if (q < 0) continue; const c = m.cheio(q, Math.min(3.2, l.y)); if (!c) saiu = true; else if (saiu || t > 2.5) break; } r[k] = t >= l.alc ? 1e4 : t; } return r; }
  assa(lista){
    const n = Math.min(NF, lista.length); if (lista.length > NF) console.warn(`Luzes fixas demais: ${lista.length}, cabem ${NF}; ficam as mais fortes`); lista = [...lista].sort((a, b) => Math.max(...b.cor) * b.alc - Math.max(...a.cor) * a.alc).slice(0, n); this.fixas = lista;
    const casa = Array.from({ length: this.gx * this.gz }, () => []); lista.forEach((l, id) => { this.grava(id, l); if (this.m.pronto) this.d.set(this.parede(l), (this.linP * L + id * 16) * 4); else this.d.fill(1e4, (this.linP * L + id * 16) * 4, (this.linP * L + id * 16 + 16) * 4); const f = Math.max(...l.cor); this.casas(l, (c, d2) => casa[c].push([f * (1 - d2 / l.alc ** 2) ** 2 / (d2 + (l.mole ?? 4)), id])); });
    this.cheias = 0; casa.forEach((c, i) => { c.sort((a, b) => b[0] - a[0]); if (c.length > SF) this.cheias++; const o = i * TX * 4; for (let k = 0; k < SF; k++) this.d[o + k] = k < c.length ? c[k][1] : -1; }); this.t.needsUpdate = true; return this.cheias;
  }
  lojas(f){ const o = this.linS * L * 4; for (let s = 0; s < 2; s++) for (let x = 0; x < 1400; x++) this.d[o + s * 1400 + x] = f(x - 350, s ? 1 : -1); this.t.needsUpdate = true; }
  // luzes que andam neste quadro. As mais próximas entram; o peso cai a zero na distância da primeira que ficou de fora, então ninguém acende nem apaga de repente
  anda(lista, cam){
    const max = Math.min(NV, this.q.luzesVivas), usadas = this.usadas ||= []; for (const o of usadas) this.d[o] = -1; usadas.length = 0; const P = cam.position; for (const l of lista) l._d = Math.hypot(l.x - P.x, l.z - P.z) - (l.alc || 0) * .3; lista.sort((a, b) => a._d - b._d);
    const corte = Math.min(260, lista.length > max ? lista[max]._d : 260), cont = this.cont ||= new Uint8Array(this.gx * this.gz); cont.fill(0); this.sobrou = 0; let n = 0;
    for (const l of lista){ if (n >= max || l._d >= corte) break; const t = Math.min(1, Math.max(0, (corte - l._d) / Math.max(10, corte * .25))), w = t * t * (3 - 2 * t); if (w < .004) continue; const id = NF + n++; this.grava(id, l, w); this.casas(l, (c) => { if (cont[c] >= SV){ this.sobrou++; return; } const o = c * TX * 4 + SF + cont[c]++; this.d[o] = id; usadas.push(o); }); }
    this.acesas = n; this.t.needsUpdate = true;
  }
}

// ---------- receitas de luz de São Paulo (cor em luz linear)
export const LED = [.93, .97, 1], SODIO = [1, .52, .17], QUENTE = [1, .74, .42];
const vezes = (c, k) => c.map((v) => v * k);
export const poste = (x, z, { y = 10.3, cor = LED, forca = 640, alc = 36 } = {}) => ({ x, y, z, cor: vezes(cor, forca), alc, mole: 34, dir: [0, -1, 0], abre: -.05, larg: .7 });
export const lampada = (x, y, z, cor, alc) => ({ x, y, z, cor, alc, mole: 1.2 });
// par de faróis vira um facho só; dir é para onde o carro aponta
export const farol = (x, y, z, dx, dz, forca = 1, lanterna = false) => lanterna ? { x, y, z, cor: vezes([1, .03, .015], 5 * forca), alc: 8, mole: 1.5, dir: [dx, -.1, dz], abre: -.1, larg: .8 } : { x, y, z, cor: vezes([1, .96, .88], 260 * forca), alc: 46, mole: 14, dir: [dx * .995, -.075, dz * .995], abre: .84, larg: .14 };
// giroflex: vermelho e azul em rampa suave (nunca liga e desliga seco) e com brilho médio constante, que não ofusca a imagem inteira
export const giroflex = (x, y, z, t) => { const a = .5 + .5 * Math.sin(t * 9), k = a * a * (3 - 2 * a); return { x, y, z, cor: [230 * k, 3, 14 + 250 * (1 - k)], alc: 32, mole: 16 }; };

// postes de sódio das travessas: braço curvo, luminária âmbar. ruas: [x do eixo, meia largura, lado]. Devolve as luzes; as malhas entram na cena num só desenho cada
export function postesTravessa(scene, ruas, { de = 34, ate = 142, passo = 27, lados = { '1': 66, '-1': 142 }, material, vidro } = {}){
  const L = [], M = []; for (const [x, hw, sd] of ruas) for (const s of sd ? [sd] : [-1, 1]) for (let z = de, k = 0; z < Math.min(ate, lados[s]); z += passo, k++){ const e = k % 2 ? 1 : -1, px = x + e * (hw + .7); M.push([px, s * z, e]); L.push(poste(px - e * 2.1, s * z, { y: 7.7, cor: SODIO, forca: 420, alc: 27 })); }
  const g = []; const cil = (a, b, h) => new THREE.CylinderGeometry(a, b, h, 8); g.push(cil(.07, .11, 7).translate(0, 3.5, 0)); for (let i = 0; i < 5; i++){ const a0 = i / 5 * 1.45, a1 = (i + 1) / 5 * 1.45, p = (a) => [-(1 - Math.cos(a)) * 1.9, 7 + Math.sin(a) * .95], A = p(a0), B = p(a1), d = Math.hypot(B[0] - A[0], B[1] - A[1]); g.push(cil(.05, .055, d + .04).rotateZ(-Math.atan2(B[0] - A[0], B[1] - A[1])).translate((A[0] + B[0]) / 2, (A[1] + B[1]) / 2, 0)); } g.push(new THREE.BoxGeometry(.75, .13, .26).translate(-2.05, 7.93, 0));
  const junta = (l) => { const P = [], N = [], I = []; for (const q of l){ const b = P.length / 3; P.push(...q.attributes.position.array); N.push(...q.attributes.normal.array); for (const i of q.index.array) I.push(i + b); } const r = new THREE.BufferGeometry(); r.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); r.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); r.setIndex(I); return r; };
  const T = new THREE.Matrix4(), a = new THREE.InstancedMesh(junta(g), material, M.length), b = new THREE.InstancedMesh(new THREE.BoxGeometry(.55, .05, .2).translate(-2.05, 7.84, 0), vidro, M.length); M.forEach(([x, z, e], i) => { T.makeRotationY(e > 0 ? 0 : Math.PI).setPosition(x, 0, z); a.setMatrixAt(i, T); b.setMatrixAt(i, T); }); a.frustumCulled = b.frustumCulled = false; scene.add(a, b); return L; }
