// Céu físico: dispersão Rayleigh, Mie e ozônio calculada na CPU numa tabela pequena, sol e lua na posição real, estrelas e nuvens volumétricas.
// Nuvens: o domo do céu inteiro é uma imagem redesenhada em 64 pedaços, um por quadro (custo fixo). As duas últimas versões são levadas pelo vento e misturadas:
// como a imagem é do CÉU e não da TELA, girar a câmera não deixa rastro nenhum. A mesma nuvem que se vê joga a sombra na rua.
import { THREE, passe, pinta, alvo } from './base.js?v=2612281930';
import * as ASTRO from './astro.js?v=2612281930';
const { sin, cos, exp, sqrt, max, min, PI, acos } = Math, lerp = THREE.MathUtils.lerp, sm = THREE.MathUtils.smoothstep;

/* ---------- atmosfera ---------- */
const RT = 6371, RA = 6451, BR = [.005802, .013558, .0331], BO = [.00065, .001881, .000085], NH = 24, NM = 48, HR = 8, HM = 1.2;       // km
export class Ar {
  constructor(){ this.turvo = 0; this.T = new Float32Array(NH * NM * 3); this.ajusta(3); }
  ajusta(turvo){ if (Math.abs(turvo - this.turvo) < .05) return false; this.turvo = turvo; this.bM = .003996 * turvo; this.aM = this.bM * 1.11;
    for (let i = 0; i < NH; i++) for (let j = 0; j < NM; j++){ const h = (i / (NH - 1)) ** 2 * 79.5, mu = this.muDe(j / (NM - 1)), r = RT + h, o = [0, 0, 0]; const b = r * mu, disc = b * b - r * r + RT * RT; let bloqueia = mu < 0 && disc > 0; const tM = -b + sqrt(b * b - r * r + RA * RA), n = 24, dt = tM / n; for (let k = 0; k < n; k++){ const t = (k + .5) * dt, hh = sqrt(r * r + t * t + 2 * r * t * mu) - RT, dR = exp(-hh / HR), dM = exp(-hh / HM), dO = max(0, 1 - Math.abs(hh - 25) / 15); for (let c = 0; c < 3; c++) o[c] += (BR[c] * dR + this.aM * dM + BO[c] * dO) * dt; }
      for (let c = 0; c < 3; c++) this.T[(i * NM + j) * 3 + c] = bloqueia ? 0 : exp(-min(o[c], 40)); } return true; }
  muDe(u){ const v = u * 2 - 1; return Math.sign(v) * v * v; }
  trans(h, mu, out){ const u = min(NH - 1.001, sqrt(max(h, 0) / 79.5) * (NH - 1)), v = min(NM - 1.001, max(0, (Math.sign(mu) * sqrt(Math.abs(mu)) * .5 + .5) * (NM - 1))), i = u | 0, j = v | 0, a = u - i, b = v - j, T = this.T; for (let c = 0; c < 3; c++){ const p = (i * NM + j) * 3 + c; out[c] = (T[p] * (1 - b) + T[p + 3] * b) * (1 - a) + (T[p + NM * 3] * (1 - b) + T[p + NM * 3 + 3] * b) * a; } return out; }
  // luz do céu numa direção: ray (sem a fase), mie (sem a fase) e a luz que rebateu várias vezes
  olha(el, daz, solEl, o){ const y = sin(el), ch = cos(el), sy = sin(solEl), sc = cos(solEl), r0 = RT + .8, b = r0 * y, disc = b * b - r0 * r0 + RT * RT; let tM = -b + sqrt(b * b - r0 * r0 + RA * RA); if (y < 0 && disc > 0) tM = -b - sqrt(disc); tM = min(tM, 420); const n = 20, od = [0, 0, 0], Ts = this.ts ||= [0, 0, 0]; o.fill(0); let t0 = 0; const nu = ch * sc * cos(daz) + y * sy;
    for (let k = 0; k < n; k++){ const t1 = tM * ((k + 1) / n) ** 2, dt = t1 - t0, t = (t0 + t1) / 2; t0 = t1; const r = sqrt(r0 * r0 + t * t + 2 * r0 * t * y), h = r - RT, mus = (r0 * sy + t * nu) / r, dR = exp(-h / HR), dM = exp(-h / HM), dO = max(0, 1 - Math.abs(h - 25) / 15); this.trans(h, mus, Ts); const sombra = sm(mus, -.35, .1);
      for (let c = 0; c < 3; c++){ const ex = BR[c] * dR + this.aM * dM + BO[c] * dO, a = exp(-(od[c] + ex * dt * .5)); od[c] += ex * dt; const w = a * dt; o[c] += BR[c] * dR * Ts[c] * w; o[3 + c] += this.bM * dM * Ts[c] * w; o[6 + c] += (BR[c] * dR + this.bM * dM * .8) * w * (Ts[c] * .55 + .45 * sombra * sombra * [.3, .63, 1][c] * exp(-max(0, .12 - mus) * 14)); } } const az = 1 - sm(solEl, -.09, -.01); if (az > 0) for (let b = 0; b < 9; b += 3){ o[b] *= 1 - .55 * az; o[b + 1] *= 1 + .12 * az; } return o; }          // três cores só deixam o crepúsculo roxo demais; o céu de verdade fica azul
}
const fR = (c) => 3 / (16 * PI) * (1 + c * c), fM = (c, g = .78) => { const k = 3 / (8 * PI) * (1 - g * g) / (2 + g * g); return k * (1 + c * c) / Math.pow(1 + g * g - 2 * g * c, 1.5); };
const NA = 32, NE = 64;       // tabela: rumo em relação ao sol x altura
const elDe = (v) => { const u = v * 2 - 1; return Math.sign(u) * u * u * PI / 2; };

/* ---------- GLSL ---------- */
export const uniformesCeu = () => ({
  tCeuT: { value: null }, uSolD: { value: new THREE.Vector3(0, 1, 0) }, uLuaD: { value: new THREE.Vector3(0, 1, 0) }, uE0: { value: 18 }, uNuvemV: { value: new THREE.Vector4() }, tDomoA: { value: null }, tDomoB: { value: null }, uDomo: { value: new THREE.Vector4(0, 0, 0, 1400) },
  uCidade: { value: new THREE.Color(.06, .045, .035) }, uCob: { value: .3 },
});
export const uniformesNuvemRua = () => ({ tNuvem: { value: null }, uNv: { value: new THREE.Vector4(0, 0, 0, 1) }, uNv2: { value: new THREE.Vector4(0, 0, 1400, 0) } });       // centro xz da região, mistura, ligado · deslocamento do vento, base
export const GLSL_NUVEM_RUA = /* glsl */`
uniform sampler2D tNuvem; uniform vec4 uNv, uNv2;
// sombra das nuvens no chão: a mesma nuvem do céu, vista do sol
float nuvemSombra(vec3 w){ if(uNv.w < .01) return 1.; vec2 q = w.xz + uSunDir.xz/max(uSunDir.y, .1)*(uNv2.z - w.y) - uNv2.xy; vec2 uv = (q - uNv.xy)/9000. + .5; if(uv.x < 0. || uv.y < 0. || uv.x > 1. || uv.y > 1.) return mix(1., uNv2.w, uNv.w); vec2 t = textureLod(tNuvem, uv, 0.).rg; return mix(1., mix(t.g, t.r, uNv.z), uNv.w); }
`;
const GLSL_AR = /* glsl */`
uniform sampler2D tCeuT; uniform vec3 uSolD; uniform float uE0;
vec3 ceuT(float bloco, float a, float v){ return textureLod(tCeuT, vec2((a*${NA - 1}. + .5)/${NA}., (bloco*${NE}. + .5 + v*${NE - 1}.)/${NE * 3}.), 0.).rgb; }
vec3 arCeu(vec3 d){ float el = asin(clamp(d.y, -1., 1.)), v = sign(el)*sqrt(abs(el)/1.5707963)*.5 + .5; vec2 a = normalize(d.xz + 1e-5), s = normalize(uSolD.xz + 1e-5); float az = acos(clamp(dot(a, s), -1., 1.))*.31830989, c = dot(d, uSolD);
  float g = .78, k = .1193662*(1. - g*g)/(2. + g*g); return uE0*(ceuT(0., az, v)*.0596831*(1. + c*c) + ceuT(1., az, v)*k*(1. + c*c)/pow(1. + g*g - 2.*g*c, 1.5) + ceuT(2., az, v)*.0795775); }
`;
const GLSL_NUVEM = /* glsl */`
precision highp sampler3D; uniform sampler3D tRuido; uniform vec4 uTipo; uniform float uCob, uDens;      // uTipo: base, espessura, quanto é camada (0 cúmulo, 1 estrato), detalhe
float altN(float y){ return clamp((y - uTipo.x)/uTipo.y, 0., 1.); }
float densidade(vec3 p, bool fino){          // p em metros, já no referencial que anda com o vento
  float h = altN(p.y); if(h <= 0. || h >= 1.) return 0.;
  float mapa = textureLod(tRuido, vec3(p.xz/9500., .37), 0.).b*.65 + textureLod(tRuido, vec3(p.zx/3900. + .31, .71), 0.).b*.35;
  float cob = clamp(uCob*1.25 - .18 + (mapa - .5)*mix(2.3, .9, uTipo.z), 0., 1.); if(cob <= .02) return 0.;
  float perfil = mix(smoothstep(0., .09, h)*smoothstep(1., .35 + .3*cob, h), smoothstep(0., .2, h)*smoothstep(1., .7, h), uTipo.z);
  vec4 r = textureLod(tRuido, vec3(p.x, p.y*1.25, p.z)/2300., 0.); float f = r.r*.72 + r.g*.28, d = f*perfil - (1. - cob); d = clamp(d/max(cob, .05), 0., 1.);
  if(fino && d > 0.){ vec4 e = textureLod(tRuido, p/470. + .13, 0.); d = clamp(d - (e.g*.6 + e.a*.4)*uTipo.w*(1. - d)*mix(.35, .8, h), 0., 1.); }
  return d*uDens; }
`;
const GERA_RUIDO = /* glsl */`varying vec2 vUv; uniform float uZ; const float N = 64.;
vec3 h3(vec3 p, float n){ p = mod(p, n); p = fract(p*vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx)*p.zyx); }
float worley(vec3 p, float n){ p *= n; vec3 i = floor(p), f = p - i; float m = 1.; for(int x=-1;x<=1;x++) for(int y=-1;y<=1;y++) for(int z=-1;z<=1;z++){ vec3 o = vec3(x,y,z), q = o + h3(i + o, n) - f; m = min(m, dot(q,q)); } return 1. - sqrt(m); }
float valor(vec3 p, float n){ p *= n; vec3 i = floor(p), f = p - i; vec3 u = f*f*f*(f*(f*6.-15.)+10.); 
  #define G(o) dot(h3(i + o, n)*2. - 1., f - o)
  return mix(mix(mix(G(vec3(0,0,0)),G(vec3(1,0,0)),u.x),mix(G(vec3(0,1,0)),G(vec3(1,1,0)),u.x),u.y),mix(mix(G(vec3(0,0,1)),G(vec3(1,0,1)),u.x),mix(G(vec3(0,1,1)),G(vec3(1,1,1)),u.x),u.y),u.z); }
void main(){ vec3 p = vec3(vUv, uZ); float pf = valor(p, 4.)*.55 + valor(p, 8.)*.28 + valor(p, 16.)*.14; pf = clamp(pf*1.1 + .5, 0., 1.); float w1 = worley(p, 4.)*.6 + worley(p, 8.)*.28 + worley(p, 16.)*.12, w2 = worley(p, 8.)*.55 + worley(p, 16.)*.3 + worley(p, 32.)*.15;
  float pw = clamp((pf - (w1 - 1.)*.55 - .18)/(1. - (w1 - 1.)*.55 - .18), 0., 1.); float baixo = clamp((valor(p, 3.)*.6 + valor(p, 6.)*.3 + valor(p, 12.)*.14)*1.35 + .5, 0., 1.); gl_FragColor = vec4(mix(pw, w1, .45), w2, baixo, worley(p, 16.)); }`;

const DOMO_FRAG = `varying vec2 vUv; ${GLSL_AR} ${GLSL_NUVEM} uniform vec3 uSolCor, uAmbN, uCidade, uVentoC; uniform float uDia, uChuva;
const float RT = 6371000.;
float casca(float y, float h){ float r = RT + h; float b = RT*y; return -b + sqrt(b*b + r*r - RT*RT); }
void main(){ vec2 q = vUv*2. - 1.; float r2 = dot(q, q); if(r2 > 1.06){ gl_FragColor = vec4(0.); return; } vec3 d = vec3(2.*q.x, 1. - r2, 2.*q.y)/(1. + r2);      // projeção estereográfica: mais pontos no horizonte, onde a gente olha
  float y = max(d.y, .012), t0 = casca(y, uTipo.x), t1 = casca(y, uTipo.x + uTipo.y); if(t0 > 60000.){ gl_FragColor = vec4(0.); return; } t1 = min(t1, t0 + uTipo.y*7.); float dt = (t1 - t0)/float(PASSOS), T = 1., tm = 0., pm = 0.; vec3 L = vec3(0.);
  vec2 c = mod(floor(gl_FragCoord.xy), 4.); float j = fract((c.x*4. + mod(c.y*7. + c.x*5., 16.))/16. + (c.y*4. + c.x)/16.); float mu = dot(d, uSolD);
  float hg = mix(.0795775*(1. - .5625)/pow(1.5625 - 1.5*mu, 1.5), .0795775*(1. - .0625)/pow(1.0625 + .5*mu, 1.5), .45) + .02*pow(max(mu, 0.), 40.);
  float passoL = uTipo.y*.11;
  for(int i = 0; i < PASSOS; i++){ float t = t0 + (float(i) + j)*dt; vec3 p = d*t; float alt = sqrt(p.x*p.x + p.z*p.z + (p.y + RT)*(p.y + RT)) - RT; vec3 w = vec3(p.x + uVentoC.x, alt, p.z + uVentoC.z); float ds = densidade(w, t < 26000.); if(ds < .001) continue;
    float od = 0., s = passoL; for(int k = 0; k < 5; k++){ od += densidade(w + uSolD*s, k < 2)*passoL*(1. + float(k)*.9); s += passoL*(1.4 + float(k)*.9); } od *= .055;
    float h = altN(alt), po = 1. - exp(-ds*34.), luz = max(exp(-od), .32*exp(-od*.28)) + .08*exp(-od*.06); vec3 S = uSolCor*hg*12.566*luz*mix(1., po, .35*max(-mu, 0.) + .15)*.62;
    S += uAmbN*(.32 + .68*h)*(1. - .35*uChuva); S += uCidade*(1.25 - h)*1.5; float ex = ds*.055, a = exp(-ex*dt); L += T*(1. - a)*S; tm += T*(1. - a)*t; pm += T*(1. - a); T *= a; if(T < .01) break; }
  float dist = pm > 0. ? tm/pm : t0, longe = exp(-pow(dist/30000., 1.5))*smoothstep(.012, .05, d.y); gl_FragColor = vec4(L*longe, (1. - T)*longe); }`;

const RUA_FRAG = `varying vec2 vUv; ${GLSL_NUVEM} uniform vec3 uSolN; uniform vec2 uCen, uCenA; uniform sampler2D tAnt; uniform float uMix;
void main(){ vec2 q = (vUv - .5)*9000. + uCen; float od = 0.; vec3 s = uSolN/max(uSolN.y, .1); for(int i = 0; i < 10; i++){ float h = (float(i) + .5)/10.*uTipo.y; od += densidade(vec3(q.x + s.x*h, uTipo.x + h, q.y + s.z*h), false)*uTipo.y*.1*min(length(s), 3.); }
  float n = max(exp(-od*.045), .14); vec2 ua = (q - uCenA)/9000. + .5; vec2 a = textureLod(tAnt, ua, 0.).rg; float v = mix(a.g, a.r, uMix); if(ua.x < 0. || ua.y < 0. || ua.x > 1. || ua.y > 1. || uMix < 0.) v = n; gl_FragColor = vec4(n, v, 0., 1.); }`;

const CEU_FRAG = `varying vec3 vDir; ${GLSL_AR}
uniform vec3 uLuaD, uCidade, uSolCor, uNebl; uniform float uTempo, uDiscoSol, uNoite, uLuaL, uClarao, uNeblina, uCob; uniform vec4 uDomo; uniform sampler2D tDomoA, tDomoB, tEst; uniform vec2 uVento, uIda; uniform mat3 uGiro;
float h21(vec2 p){ p = fract(p*vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x*p.y); }
float vn(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3. - 2.*f); return mix(mix(h21(i), h21(i + vec2(1., 0.)), f.x), mix(h21(i + vec2(0., 1.)), h21(i + vec2(1., 1.)), f.x), f.y); }
vec4 domo(sampler2D t, vec3 d, float idade){ vec3 p = vec3(d.x, max(d.y, .012), d.z); p *= uDomo.w/p.y; p.xz -= uVento*idade*smoothstep(.02, .12, d.y); p = normalize(p); vec2 uv = p.xz/(1. + p.y)*.5 + .5, k = 1./vec2(textureSize(t, 0)); return (textureLod(t, uv + k*vec2(1., 1.), 0.) + textureLod(t, uv + k*vec2(-1., 1.), 0.) + textureLod(t, uv + k*vec2(1., -1.), 0.) + textureLod(t, uv - k, 0.))*.25; }      // desfaz o desenho 4x4 do domo
void main(){ vec3 d = normalize(vDir); float y = d.y; vec3 e = vec3(d.x, max(y, .0), d.z); e = normalize(e); vec3 c = arCeu(e);
  c += uCidade*(.35 + 1.5*exp(-max(y, 0.)*4.5))*(1. - .55*uCob*0.);                    // clarão da cidade
  float ceuLimpo = uNoite*smoothstep(.02, .3, y);
  if(ceuLimpo > .01){ vec3 q = uGiro*d; vec3 a = abs(q); vec2 g; float f; if(a.x > a.y && a.x > a.z){ g = q.yz/a.x; f = q.x > 0. ? 0. : 1.; } else if(a.y > a.z){ g = q.xz/a.y; f = q.y > 0. ? 2. : 3.; } else { g = q.xy/a.z; f = q.z > 0. ? 4. : 5.; }
    vec2 k = g*46., id = floor(k); float r = h21(id + f*57.3); if(r > .93){ vec2 o = k - id - .5 - (vec2(h21(id + 3.1), h21(id + 8.7)) - .5)*.7; c += vec3(.9, .95, 1.)*exp(-dot(o, o)*260.)*(r - .93)*1.9*ceuLimpo; }
    vec2 w = (g*.5 + .5 + vec2(mod(f, 3.), floor(f/3.)))/vec2(3., 2.); vec4 s = textureLod(tEst, w, 0.); c += s.rgb*ceuLimpo; }
  // lua: disco com meio grau, fase pela posição do sol e manchas próprias
  { float m = dot(d, uLuaD), ra = .00452; if(m > .9998 && uLuaL > .001){ vec3 u = normalize(cross(vec3(0., 1., .01), uLuaD)), v = cross(uLuaD, u); vec2 p = vec2(dot(d, u), dot(d, v))/ra; float r = length(p); if(r < 1.){ vec3 n = u*p.x + v*p.y - uLuaD*sqrt(1. - r*r); float il = smoothstep(-.02, .12, dot(n, uSolD)), man = vn(p*2.1 + 4.)*.6 + vn(p*5. + 9.)*.4; c += vec3(1., .96, .88)*(il*(.62 + .5*smoothstep(.3, .65, man)) + .012)*uLuaL*smoothstep(1., .96, r); } } c += vec3(.8, .85, 1.)*uLuaL*.012*exp(-(1. - m)*900.); }
  float sd = dot(d, uSolD); vec3 sol = uSolCor*uDiscoSol*(smoothstep(.999989, .9999905, sd)*60.*step(-.004, y) + 1.3*exp(-(1. - sd)*9000.));
  // cirro fino e alto, pintado (só dá o fio branco de céu de verdade)
  if(y > .03){ vec2 q = d.xz/(y + .08)*1.4 + uIda*.00004; float z = vn(q*vec2(.9, 3.2)) * vn(q*2.7 + 11.); z = smoothstep(.28, .75, z)*(.2 + .5*uCob)*smoothstep(.03, .3, y); c = mix(c, c + (uSolCor*.09 + vec3(.02))*(1. + 2.*pow(max(sd, 0.), 8.)), z*.5); }
  vec4 A = domo(tDomoA, d, uDomo.x), B = domo(tDomoB, d, uDomo.y), n = mix(A, B, uDomo.z); n *= smoothstep(-.01, .03, y);
  c = c + sol*(1. - n.a*.4)*exp(-n.a*7.); c = c*(1. - n.a) + n.rgb; c += uClarao*vec3(.55, .6, .82)*(.15 + 1.2*n.a)*smoothstep(-.05, .2, y);
  { vec2 q = d.xz/(max(y, 0.) + .22); float m = vn(q*1.1 + uIda*.00035)*.62 + vn(q*2.9 - uIda*.0006)*.38; c *= mix(1., .62 + .76*smoothstep(.2, .8, m), smoothstep(.6, 1., uCob)*.75*(1. - uNeblina)); }      // camada fechada nunca é lisa
  float hz = exp(-max(y, 0.)*mix(26., .35, uNeblina)); c = mix(c, uNebl, hz*mix(.55, 1., uNeblina)); if(y < 0.) c = uNebl;
  gl_FragColor = vec4(c, 1.); }`;

// tempo -> forma da nuvem: base, espessura, camada, detalhe, densidade
function tipoNuvem(cob, chuva){ const c = sm(cob, .78, .98); return { base: lerp(1300, 700, c * .6 + chuva * .4), esp: lerp(1500, 1900, c), camada: c * (1 - chuva * .3), det: lerp(.42, .3, c), dens: lerp(1, 1.25, chuva) }; }

export class Ceu {
  constructor({ renderer, scene, uniforms, uniformsRua, U, qualidade }){
    this.r = renderer; this.u = uniforms; this.ur = uniformsRua; this.U = U; this.ar = new Ar(); this.d = new Uint16Array(NA * NE * 3 * 4); this.t = new THREE.DataTexture(this.d, NA, NE * 3, THREE.RGBAFormat, THREE.HalfFloatType); this.t.minFilter = this.t.magFilter = THREE.LinearFilter; this.t.needsUpdate = true; uniforms.tCeuT.value = this.t; this.elT = 99; this.cor = {};
    const N = 64, rt = new THREE.WebGL3DRenderTarget(N, N, N); Object.assign(rt.texture, { minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping, wrapR: THREE.RepeatWrapping, generateMipmaps: false }); const g = passe({ uZ: { value: 0 } }, GERA_RUIDO); for (let k = 0; k < N; k++){ g.uniforms.uZ.value = (k + .5) / N; pinta(renderer, g, rt, k); } g.dispose(); this.ruido = rt;
    const nuv = this.nuv = { tRuido: { value: rt.texture }, uTipo: { value: new THREE.Vector4(1300, 1500, 0, .4) }, uCob: { value: .3 }, uDens: { value: 1 } };
    this.vento = new THREE.Vector2(4, 1); this.ida = new THREE.Vector2(); this.mDomo = passe({ ...uniforms, ...nuv, uSolCor: { value: new THREE.Color() }, uAmbN: { value: new THREE.Color() }, uVentoC: { value: new THREE.Vector3() }, uDia: { value: 1 }, uChuva: { value: 0 } }, DOMO_FRAG, { defines: { PASSOS: 28 } }); this.mDomo.uniforms.uCob = nuv.uCob;
    this.mRua = passe({ ...nuv, uSolN: { value: new THREE.Vector3(0, 1, 0) }, uCen: { value: new THREE.Vector2() }, uCenA: { value: new THREE.Vector2() }, tAnt: { value: null }, uMix: { value: -1 } }, RUA_FRAG); this.rua = [0, 1].map(() => alvo(256, 256)); this.ruaT = -1e9;
    this.mCeu = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false, toneMapped: false, uniforms: { ...uniforms, uSolCor: { value: new THREE.Color() }, uNebl: { value: new THREE.Color() }, uTempo: { value: 0 }, uDiscoSol: { value: 1 }, uNoite: { value: 0 }, uLuaL: { value: 0 }, uClarao: U.flash, uNeblina: { value: 0 }, tEst: { value: this.estrelas() }, uVento: { value: this.vento }, uIda: { value: this.ida }, uGiro: { value: new THREE.Matrix3() }, uCob: nuv.uCob },
      vertexShader: 'varying vec3 vDir; void main(){ vDir = position; vec4 p = projectionMatrix*vec4(mat3(viewMatrix)*mat3(modelMatrix)*position, 1.); gl_Position = p.xyww; }', fragmentShader: CEU_FRAG });
    this.malha = new THREE.Mesh(new THREE.SphereGeometry(100, 48, 24), this.mCeu); this.malha.frustumCulled = false; this.malha.renderOrder = 10; this.malha.userData.part = 'ceu'; this.malha.layers.enableAll(); if (scene) scene.add(this.malha);
    // reflexo: o céu inteiro (com as nuvens) num panorama pequeno e borrado, para vidro e lataria
    this.pano = alvo(256, 128, { generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter }); this.pano.texture.wrapS = THREE.RepeatWrapping; this.mPano = passe(this.mCeu.uniforms, 'varying vec2 vUv;\n' + CEU_FRAG.replace('varying vec3 vDir;', '').replace('vec3 d = normalize(vDir);', 'float la = (vUv.y - .5)*3.14159265, lo = (vUv.x - .5)*6.2831853; vec3 d = vec3(cos(la)*cos(lo), sin(la), cos(la)*sin(lo));').replace('*60.*step', '*3.*step'));
    this.domos = []; this.qualidade(qualidade); this.t0 = null;
  }
  qualidade(q){ this.q = q; for (const d of this.domos) d.dispose(); this.domos = [0, 1, 2].map(() => alvo(q.domo, q.domo)); for (const d of this.domos) d.scissorTest = true; this.mDomo.defines.PASSOS = q.passosNuvem; this.mDomo.needsUpdate = true; this.k = 0; this.a = 0; this.b = 1; this.n = 2; this.tA = this.tB = this.tN = 0; this.cheio = false; }
  estrelas(){ const W = 1536, H = 1024, F = 512, d = new Uint8Array(W * H * 4); for (const [ra, de, mag, bv] of ASTRO.ESTRELAS){ const a = ra * PI / 180, e = de * PI / 180, x = cos(e) * cos(a), y = sin(e), z = cos(e) * sin(a), A = [Math.abs(x), Math.abs(y), Math.abs(z)]; let g, f; if (A[0] > A[1] && A[0] > A[2]){ g = [y / A[0], z / A[0]]; f = x > 0 ? 0 : 1; } else if (A[1] > A[2]){ g = [x / A[1], z / A[1]]; f = y > 0 ? 2 : 3; } else { g = [x / A[2], y / A[2]]; f = z > 0 ? 4 : 5; }
      const px = (g[0] * .5 + .5 + f % 3) * F, py = (g[1] * .5 + .5 + Math.floor(f / 3)) * F, L = 2.2 * Math.pow(2.512, -mag * .75), c = bv < 0 ? [.75, .87, 1] : bv < .6 ? [.95, .97, 1] : bv < 1.2 ? [1, .9, .72] : [1, .72, .5]; for (let j = -3; j <= 3; j++) for (let i = -3; i <= 3; i++){ const u = Math.floor(px) + i, v = Math.floor(py) + j; if (u < 0 || v < 0 || u >= W || v >= H) continue; const r2 = (u + .5 - px) ** 2 + (v + .5 - py) ** 2, k = (v * W + u) * 4; for (let q = 0; q < 3; q++) d[k + q] = min(255, d[k + q] + 255 * min(1, L * .5) * c[q] * exp(-r2 * 1.1)); d[k + 3] = 255; } }
    const t = new THREE.DataTexture(d, W, H); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; }
  // tabela do céu para uma altura do sol; devolve as cores que o resto do jogo usa. linhas = quantas refaz por chamada
  tabela(elev, turvo){ if (!this.ar.ajusta(turvo) && Math.abs(elev - this.elT) < .06) return; this.elT = elev; const f = THREE.DataUtils.toHalfFloat, o = this.o ||= new Float32Array(9), s = elev * PI / 180; for (let j = 0; j < NE; j++) for (let i = 0; i < NA; i++){ this.ar.olha(elDe(j / (NE - 1)), i / (NA - 1) * PI, s, o); for (let b = 0; b < 3; b++){ const k = ((b * NE + j) * NA + i) * 4; for (let c = 0; c < 3; c++) this.d[k + c] = f(o[b * 3 + c]); this.d[k + 3] = 15360; } } this.t.needsUpdate = true; this.novo = true; }
  // cores do céu sem nuvem, para uma altura do sol: luz direta, luz ambiente (média do céu pesada pelo cosseno) e horizonte
  mede(elev, turvo){ const ar = this.ar, k = Math.round(elev * 10) + '|' + turvo.toFixed(1); if (this.cor.k === k) return this.cor; ar.ajusta(turvo); const s = elev * PI / 180, E0 = this.u.uE0.value, T = ar.trans(.8, sin(s), [0, 0, 0]).slice(), amb = [0, 0, 0], hor = [0, 0, 0], frente = [0, 0, 0], o = new Float32Array(9); let W = 0; const rad = (el, da) => { ar.olha(el, da, s, o); const c = cos(el) * cos(s) * cos(da) + sin(el) * sin(s); return [0, 1, 2].map((q) => E0 * (o[q] * fR(c) + o[3 + q] * fM(c) + o[6 + q] / (4 * PI))); };
    for (let j = 0; j < 7; j++) for (let i = 0; i < 6; i++){ const el = (j + .5) / 7 * PI / 2, w = sin(el) * cos(el), L = rad(el, (i + .5) / 6 * PI); W += w; for (let q = 0; q < 3; q++) amb[q] += min(L[q], 6) * w; } for (let q = 0; q < 3; q++) amb[q] /= W; for (let i = 0; i < 6; i++){ const L = rad(.045, (i + .5) / 6 * PI); for (let q = 0; q < 3; q++) hor[q] += min(L[q], 4) / 6; } const F = rad(.05, .5); for (let q = 0; q < 3; q++) frente[q] = min(F[q], 5);
    const apar = sm(elev, -1.2, .6); return this.cor = { k, sol: T.map((v) => v * E0 / PI * apar), amb, hor, frente }; }
  // e: { data (Date) ou sol/lua prontos, cob, chuva, neblina, vento [x,z] m/s, solDir, luaDir, solElev, sideral, luaFase }
  // dia de poucas nuvens ainda mostra nuvem: com 18% de cobertura a conta crua deixava o céu liso. Céu limpo (0) continua limpo
  cobre(c){ return c + .1 * sm(c, .02, .14) * (1 - sm(c, .3, .6)); }
  update(cam, e, dt, t, tudo = false){
    const u = this.u, nu = this.nuv, tp = tipoNuvem(e.cob, e.chuva), C = this.mCeu.uniforms; if (this.t0 === null) tudo = true; this.t0 = t; nu.uTipo.value.set(tp.base, tp.esp, tp.camada, tp.det); nu.uDens.value = tp.dens; nu.uCob.value = this.cobre(e.cob); u.uSolD.value.fromArray(e.solDir).normalize(); u.uLuaD.value.fromArray(e.luaDir).normalize(); this.tabela(e.solElev, e.turvo); this.vento.set(e.vento[0] * 1.6 + 2.5, e.vento[1] * 1.6 + .8); this.ida.set((t % 86400) * this.vento.x, (t % 86400) * this.vento.y);
    const noite = 1 - sm(e.solElev, -14, -5), dia = sm(e.solElev, -6, 3); C.uNoite.value = noite * (1 - e.cob * .6); C.uLuaL.value = sm(e.luaElev, -1, .5) * (e.luaFase * .9 + .1) * lerp(.35, 2.2, noite) * (1 - e.neblina * .8); C.uNeblina.value = e.neblina; C.uNebl.value.setRGB(...e.nebl); C.uSolCor.value.setRGB(...e.solCru); C.uDiscoSol.value = (1 - e.neblina * .8); C.uTempo.value = t; { const k = this.clarao || 1, q = u.uCidade.value.setRGB(...e.cidade).multiplyScalar(k), n = C.uNebl.value, j = k > 1 ? 1.2 * (1 - 1 / k) : 0; n.r += q.r * j; n.g += q.g * j; n.b += q.b * j; }      // com a cidade acesa no céu, a névoa do horizonte também acende
    { const g = -e.sideral * PI / 180, la = ASTRO.LAT * PI / 180, b = ASTRO.RUMO * PI / 180, cs = (az, el) => ASTRO.paraCena(az, el); /* céu -> cena: colunas são os eixos equatoriais vistos daqui */ const eixo = (ra, de) => { const h = (e.sideral - ra) * PI / 180, d = de * PI / 180, el = Math.asin(sin(la) * sin(d) + cos(la) * cos(d) * cos(h)), az = Math.atan2(-cos(d) * sin(h), sin(d) * cos(la) - cos(d) * cos(h) * sin(la)); return cs(az * 180 / PI, el * 180 / PI); }; const X = eixo(0, 0), Y = eixo(0, 90), Z = eixo(90, 0); C.uGiro.value.set(X[0], X[1], X[2], Y[0], Y[1], Y[2], Z[0], Z[1], Z[2]); }
    // domo das nuvens, aos pedaços
    const M = this.mDomo.uniforms, q = this.q, lado = Math.round(sqrt(q.ladrilhos)); const luz = () => { M.uSolCor.value.setRGB(...e.solNuvem); M.uAmbN.value.setRGB(...e.ambNuvem); M.uChuva.value = e.chuva; M.uDia.value = dia; };
    const pedaco = (k) => { const S = q.domo / lado, i = k % lado, j = (k / lado) | 0, d = this.domos[this.n]; d.scissor.set(Math.floor(i * S), Math.floor(j * S), Math.ceil(S), Math.ceil(S)); pinta(this.r, this.mDomo, d); };
    const inteiro = () => { luz(); M.uVentoC.value.set(-this.ida.x, 0, -this.ida.y); this.domos[this.n].scissor.set(0, 0, q.domo, q.domo); pinta(this.r, this.mDomo, this.domos[this.n]); const a = this.a; this.a = this.b; this.b = this.n; this.n = a; this.tA = this.tB; this.tB = t; };
    if (tudo || !this.cheio){ inteiro(); this.a = this.b; if (this.n === this.a) this.n = [0, 1, 2].find((x) => x !== this.b); else if (this.n === this.b) this.n = [0, 1, 2].find((x) => x !== this.b); this.tA = this.tB; this.cheio = true; this.k = 0; this.mix = 1; this.dur = 1; this.tFim = t; }
    else { if (this.k === 0){ luz(); M.uVentoC.value.set(-this.ida.x, 0, -this.ida.y); this.tN = t; } if (this.k < q.ladrilhos) pedaco(this.k++); if (this.k >= q.ladrilhos && this.mix >= 1){ const livre = [0, 1, 2].find((x) => x !== this.b && x !== this.n); this.a = this.b; this.b = this.n; this.n = livre; this.tA = this.tB; this.tB = this.tN; this.k = 0; this.dur = max(.3, t - this.tN); this.tFim = t; } this.mix = min(1, (t - this.tFim) / this.dur); }
    u.tDomoA.value = this.domos[this.a].texture; u.tDomoB.value = this.domos[this.b].texture; const mx = this.mix; u.uDomo.value.set(t - this.tA, t - this.tB, mx * mx * (3 - 2 * mx), tp.base + tp.esp * .25);
    // sombra das nuvens na rua: refeita a cada 4 s, com passagem suave
    const R = this.ur, r = this.mRua.uniforms; R.uNv2.value.set(this.ida.x, this.ida.y, tp.base, exp(-e.cob * 2.2)); R.uNv.value.w = this.semNuvem ? 0 : sm(e.solElev, 1, 6); if (tudo || t - this.ruaT > 4 || t < this.ruaT){ const cx = cam.position.x + e.solDir[0] / max(e.solDir[1], .1) * tp.base - this.ida.x, cz = cam.position.z + e.solDir[2] / max(e.solDir[1], .1) * tp.base - this.ida.y; r.uSolN.value.fromArray(e.solDir).normalize(); r.uCenA.value.set(R.uNv.value.x, R.uNv.value.y); r.uCen.value.set(cx, cz); r.tAnt.value = this.rua[0].texture; r.uMix.value = tudo || this.ruaT < -1e8 ? -1 : R.uNv.value.z; pinta(this.r, this.mRua, this.rua[1]); this.rua.reverse(); this.ruaT = t; R.tNuvem.value = this.rua[0].texture; R.uNv.value.x = cx; R.uNv.value.y = cz; } R.uNv.value.z = tudo ? 1 : min(1, (t - this.ruaT) / 3.5);
    if (tudo || this.novo || (this.quadro = (this.quadro || 0) + 1) % 90 === 0){ this.novo = false; pinta(this.r, this.mPano, this.pano); this.panoV = (this.panoV || 0) + 1; }
    this.malha.position.copy(cam.position); }
}
