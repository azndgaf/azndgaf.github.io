// Letreiro é objeto fabricado: chapa, tubo, acrílico, parafuso, fio. Aqui estão as peças; quem monta a fachada escolhe onde vão.
import * as THREE from 'three';
import { L, liso, agua, tex } from './mat.js';
export const GAS = { vermelho: [1, .050, .022], vinho: [1, .035, .10], branco: [1, .80, .62], verde: [.10, 1, .30], azul: [.10, .30, 1], laranja: [1, .26, .045], rosa: [1, .16, .42], amarelo: [1, .52, .12] };
const MAXT = 12;
/** Vidro de neon. Um material para a placa inteira: cada tubo tem cor, força (0 apagado, 1 aceso) e doença (0 são, 1 morrendo). */
export function vidroNeon(derrame, MAXT = 12) {
  const u = { uGas: { value: Array.from({ length: MAXT }, () => new THREE.Vector3()) }, uLiga: { value: new Array(MAXT).fill(1) }, uDoente: { value: new Array(MAXT).fill(0) }, uClaro: { value: new Array(MAXT).fill(0) }, uGanho: { value: 1 }, uTempo: agua.uTempo };
  const M = new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: .06, metalness: 0, ior: 1.5 }); M.name = 'neon'; M.userData = { u, semSombra: false };
  M.onBeforeCompile = (s) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aux; varying vec4 vA;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvA=aux;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec4 vA; uniform vec3 uGas[${MAXT}]; uniform float uLiga[${MAXT}], uDoente[${MAXT}], uClaro[${MAXT}], uGanho, uTempo; float nePreto, neL; vec3 neG;
      float h1(float x){ return fract(sin(x*91.7)*43758.5); } float n1(float x){ float i=floor(x),f=fract(x); return mix(h1(i),h1(i+1.),f*f*(3.-2.*f)); }`)
      .replace('#include <map_fragment>', `int k=int(vA.y+.5); neG=uGas[k]; float cl=uClaro[k], sick=uDoente[k]; neL=uLiga[k];
        // pinta à mão: a beira do preto não é reta
        nePreto=smoothstep(.42,.58,vA.x+(n1(vA.z*900.)-.5)*.35);
        // trecho morrendo: a luz anda pelo tubo, cai e volta
        if(sick>0.){ float t=uTempo; float q=step(.35,n1(t*7.))*step(.2,n1(t*23.+5.)); float on=smoothstep(.12,.5,n1(vA.z*7.-t*3.)+q*.35); neL*=mix(1.,(.10+.75*on)*(.35+.65*q),sick*smoothstep(1.,.45,vA.w)); }
        // perto do eletrodo o vidro escurece por dentro
        float pe=min(vA.w,1.-vA.w); neL*=smoothstep(.0,.035,pe)*.35+.65; vec3 fria=mix(vec3(.80,.80,.76),vec3(.30,.30,.30),cl); fria*=1.-.5*smoothstep(.05,.0,pe); diffuseColor.rgb=mix(fria,vec3(.012),nePreto);`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor=mix(roughness,.5,nePreto);')
      .replace('#include <emissivemap_fragment>', `{ float c=clamp(dot(normal,normalize(vViewPosition)),0.,1.); // coluna de gás: no meio a vista atravessa mais luz e satura para o branco; na borda sobra a cor
        vec3 e=neG*(.60+1.0*c)*1.65+(vec3(1.,.55,.38)*.22+neG*.78)*pow(c,3.)*.60; totalEmissiveRadiance+=e*neL*(1.-nePreto)*uGanho; diffuseColor.rgb*=1.-.75*neL*(1.-nePreto); }`); };
  M.customProgramCacheKey = () => 'neon1' + MAXT; return M;
}
/** Monta a placa de neon. tubos: [{cor, d, p:[x,y,z,preto...]}]. nivel 0 perto (8 lados), 1 médio (5 lados, metade dos anéis). */
export function neon(P, mats, tubos, cx, cy, cz, { nivel = 0, doente = {}, apagado = {}, passo = .45, fundo = .045, k0 = 0 } = {}) {
  const V = mats.neon, u = V.userData.u, lados = nivel ? 5 : 8; P.de(V); const pontos = [], el = [];
  tubos.forEach((t, k_) => { const k = k_ + k0, g = GAS[t.cor]; u.uGas.value[k].set(...g); u.uLiga.value[k] = apagado[k_] ? 0 : 1; u.uDoente.value[k] = doente[k_] || 0; u.uClaro.value[k] = t.cor === 'vermelho' || t.cor === 'vinho' || t.cor === 'laranja' ? 1 : 0;
    let q = []; for (let i = 0; i < t.p.length; i += 4) q.push([cx + t.p[i], cy + t.p[i + 1], cz + t.p[i + 2], t.p[i + 3]]); if (nivel) q = q.filter((p, i) => i % 2 === 0 || i === q.length - 1 || (q[i + 1] && q[i + 1][3] !== p[3]) || q[i - 1][3] !== p[3]);
    P.de(V); const c = P.cur, a0 = c.a.length; P.tubo(q.map(p => p.slice(0, 3)), t.d / 2, lados, false); const S = [0]; for (let i = 1; i < q.length; i++) S.push(S[i - 1] + Math.hypot(q[i][0] - q[i - 1][0], q[i][1] - q[i - 1][1], q[i][2] - q[i - 1][2])); const C = S.at(-1);
    for (let i = 0; i < q.length; i++) for (let j = 0; j <= lados; j++) { const w = a0 + 4 * (i * (lados + 1) + j); c.a[w] = q[i][3]; c.a[w + 1] = k; c.a[w + 2] = S[i]; c.a[w + 3] = S[i] / C; }
    // luz: um ponto a cada 25 cm de tubo aceso
    let ac = 0, s = [0, 0, 0], n = 0; for (let i = 1; i < q.length; i++) { const d = S[i] - S[i - 1]; if (q[i][3] || q[i - 1][3]) continue; ac += d; for (let e = 0; e < 3; e++) s[e] += (q[i][e] + q[i - 1][e]) / 2 * d; if (ac > passo || i === q.length - 1) { pontos.push({ p: s.map(v => v / ac), c: g, m: ac, k }); ac = 0; s = [0, 0, 0]; } } if (ac > .05) pontos.push({ p: s.map(v => v / ac), c: g, m: ac, k });
    el.push(q[0], q.at(-1));
    // suportes: pino de vidro com base e um fio que abraça o tubo
    if (nivel < 2) { let ult = -.12; for (let i = 1; i < q.length - 1; i++) { if (q[i][3] || q[i - 1][3] || q[i + 1][3] || S[i] - ult < .30) continue; ult = S[i]; const [x, y, z] = q[i], zb = cz - fundo; P.de(mats.pino); P.tubo([[x, y, zb], [x, y, z - t.d * .5]], .0035, 6); P.tubo([[x, y, zb], [x, y, zb + .006]], [.009, .0065], 8); P.de(mats.arame); const tg = new THREE.Vector3(q[i + 1][0] - q[i - 1][0], q[i + 1][1] - q[i - 1][1], 0).normalize(), nx = -tg.y, ny = tg.x, R = t.d / 2 + .0007, A = []; for (let e = 0; e <= 8; e++) { const g2 = Math.PI * 2 * e / 8; A.push([x + nx * Math.sin(g2) * R, y + ny * Math.sin(g2) * R, z + Math.cos(g2) * R]); } P.tubo(A, .0006, 4, false); } } });
  // capa de borracha no eletrodo e cabo de alta tensão de ponta a ponta
  for (const [x, y, z] of el) { P.de(mats.borracha); P.tubo([[x, y, z + .010], [x, y, z + .004], [x, y, z - .022], [x, y, z - .030]], [.0072, .0088, .0088, .005], 10); }
  return { pontos, el };
}
/** fio frouxo entre dois pontos */
export function fio(P, mat, a, b, folga, r = .0035, n = 14, lados = 6) { P.de(mat); const q = []; for (let i = 0; i <= n; i++) { const t = i / n, c = 4 * t * (1 - t); q.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - folga * c, a[2] + (b[2] - a[2]) * t]); } P.tubo(q, r, lados); }
/** cabo que segue um caminho com canto arredondado */
export function cabo(P, mat, q, r = .0032, raio = .018, lados = 5) { P.de(mat); const o = [q[0]]; for (let i = 1; i < q.length - 1; i++) { const a = new THREE.Vector3(...q[i - 1]), b = new THREE.Vector3(...q[i]), c = new THREE.Vector3(...q[i + 1]), u = a.clone().sub(b), v = c.clone().sub(b), k = Math.min(raio, u.length() * .45, v.length() * .45); u.setLength(k).add(b); v.setLength(k).add(b); for (let e = 0; e <= 4; e++) { const t = e / 4; o.push([0, 1, 2].map(j => (1 - t) ** 2 * u.getComponent(j) + 2 * t * (1 - t) * b.getComponent(j) + t * t * v.getComponent(j))); } } o.push(q.at(-1)); P.tubo(o, r, lados); }
/** Letra-caixa: chapa dobrada, solta da parede por pinos. pecas em décimos de mm. */
export function letraCaixa(P, frente, lado, pino, pecas, cx, cy, { solta = .03, fundo = .06, bis = .0016, z = 0 } = {}) { P.de(lado); P.de(frente); P.extruda(pecas, cx, cy, z + solta, z + solta + fundo, { bis, matLado: lado }); P.de(pino);
  for (const g of pecas) { let x0 = 1e9, x1 = -1e9; const pt = []; for (let i = 0; i < g.f.length; i += 2) { x0 = Math.min(x0, g.f[i]); x1 = Math.max(x1, g.f[i]); pt.push([g.f[i], g.f[i + 1]]); } const n = Math.max(2, Math.round((x1 - x0) / 1500)); for (let k = 0; k < n; k++) { const a = pt[Math.floor((k + .5) / n * pt.length)], m = pt.reduce((s, p) => [s[0] + p[0], s[1] + p[1]], [0, 0]).map(v => v / pt.length); const d = Math.hypot(m[0] - a[0], m[1] - a[1]) || 1, x = cx + (a[0] + (m[0] - a[0]) / d * 90) * 1e-4, y = cy + (a[1] + (m[1] - a[1]) / d * 90) * 1e-4; P.tubo([[x, y, z], [x, y, z + solta]], .004, 6, false); } } }
/** Frente de acrílico leitoso com tubo por trás. ret = [x0,y0,x1,y1] em m; tubos = [{y, x0, x1, liga, doente}] */
export function acrilico(mapa, ret, tubos, { velho = .5, cor = L(1, .97, .90), ganho = 1, derrame } = {}) {
  const M = liso({ nome: 'acrilico', mapa, rug: .12, sujo: .25, derrame, cor: L(.92, .92, .92) }), u = M.userData.u; Object.assign(u, { uRet: { value: new THREE.Vector4(...ret) }, uTb: { value: Array.from({ length: 4 }, (_, i) => { const t = tubos[i]; return t ? new THREE.Vector4(t.x0, t.y, t.x1, t.liga ?? 1) : new THREE.Vector4(0, 0, 0, 0); }) }, uTd: { value: Array.from({ length: 4 }, (_, i) => tubos[i]?.doente || 0) }, uVelho: { value: velho }, uLum: { value: cor }, uGan: { value: ganho } });
  const f = M.onBeforeCompile; M.onBeforeCompile = (s) => { f(s); s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform vec4 uRet, uTb[4]; uniform float uTd[4], uVelho, uGan; uniform vec3 uLum;\nvoid main() {').replace('#include <emissivemap_fragment>', /* glsl */`{
      vec2 q=(vP.xy-uRet.xy)/(uRet.zw-uRet.xy); float bk=0., alt=uRet.w-uRet.y; for(int i=0;i<4;i++){ vec4 t=uTb[i]; if(t.w<=0.) continue; float pisca=1.; if(uTd[i]>0.){ float a=nA(vec2(uTempo*9.,3.)), b=step(.40,nA(vec2(uTempo*2.1,8.))); pisca=mix(1.,mix(.10,.35+.65*step(.45,a),b),uTd[i]); }
          float dx=max(max(t.x-vP.x,vP.x-t.z),0.), dy=vP.y-t.y; float d2=dx*dx*1.6+dy*dy, e=.045; float pont=uTd[i]>0.?mix(1.,exp(-pow(max(0.,min(vP.x-t.x,t.z-vP.x)),1.)*9.)*1.3+.12,uTd[i]*(1.-pisca)):1.; bk+=t.w*pisca*pont*(.34*exp(-d2/(e*e))+.30/(1.+d2/(.010))); }
      // caixa por dentro: canto escurece, fundo junta pó e inseto
      vec2 bd=min(q,1.-q)*vec2(uRet.z-uRet.x,alt); bk*=mix(.55,1.,smoothstep(0.,.05,min(bd.x,bd.y)));
      float bi=0.; vec2 g=vP.xy*vec2(95.,120.); vec2 id=floor(g), fr=fract(g)-.5; float r=hA(id), pr=exp(-q.y*alt/.016)*.62; if(r<pr*uVelho*1.3){ vec2 o=(vec2(hA(id+3.),hA(id+9.))-.5)*.5; float an=hA(id+5.)*6.28; vec2 z=mat2(cos(an),sin(an),-sin(an),cos(an))*(fr-o); bi=smoothstep(1.,.45,length(z/vec2(.34,.17)))+.6*smoothstep(1.,.3,length((z-vec2(.0,.16))/vec2(.26,.12))); }
      float po=uVelho*.55*exp(-q.y*alt/.030)*(.5+.8*fA(vP.xy*60.));
      vec3 tinta=pow(diffuseColor.rgb/.92,vec3(1.25)); vec3 am=mix(vec3(1.),vec3(1.,.90,.68),uVelho*(.45+.6*fA(vP.xy*3.))); totalEmissiveRadiance+=tinta*uLum*am*bk*uGan*(1.-clamp(bi*.85+po,0.,.92)); diffuseColor.rgb*=am*.86; }`); }; M.customProgramCacheKey = () => 'acr' + Object.keys(M.defines).sort().join(); return M;
}
/** Chapa de ferro esmaltada com o neon na frente. O mapa traz a luz do tubo na chapa e o próprio tubo, que o esmalte espelha com a distância certa. */
export function chapaEsmaltada(cor, mapa, ret, pico, { gas = ['vermelho', 'amarelo'], dist = .045, zf = .06, neon, tubos = [0, 2] } = {}) {
  const M = liso({ nome: 'chapaEsmaltada', cor, rug: .24, verniz: .55, sujo: .45, ferrugem: .10, exposto: .5 }), u = M.userData.u, nu = neon.userData.u; Object.assign(u, { tHalo: { value: mapa }, uRet: { value: new THREE.Vector4(...ret) }, uGa: { value: new THREE.Vector3(...GAS[gas[0]]) }, uGb: { value: new THREE.Vector3(...GAS[gas[1]]) }, uPico: { value: pico }, uDist: { value: dist }, uZf: { value: zf }, uLn: nu.uLiga, uDn: nu.uDoente });
  const f = M.onBeforeCompile; M.onBeforeCompile = (s) => { f(s); s.fragmentShader = s.fragmentShader.replace('void main() {', `uniform sampler2D tHalo; uniform vec4 uRet; uniform vec3 uGa, uGb; uniform float uPico, uDist, uZf, uLn[${MAXT}], uDn[${MAXT}];\nvoid main() {`).replace('#include <lights_fragment_end>', /* glsl */`#include <lights_fragment_end>
      { float fr=step(.5,normalize(vNl).z); vec2 q=(vP.xy-uRet.xy)/(uRet.zw-uRet.xy); vec3 h=texture2D(tHalo,q).rgb; float pi=uDn[${2}]>0.?mix(1.,.25+.75*step(.4,nA(vec2(uTempo*7.,2.))),uDn[2]):1.; vec3 E=(uGa*h.r*h.r*uLn[0]+uGb*h.g*h.g*uLn[2]*pi)*uPico; reflectedLight.directDiffuse+=E*fr*.115*BRDF_Lambert(material.diffuseColor)*3.14;
        vec3 V=normalize(vViewPosition), r=inverseTransformDirection(reflect(-V,normalize(mix(normal,normalize(normalMatrix*vec3(0.,0.,1.)),.6))),viewMatrix); if(r.z>.05&&fr>.5){ vec2 o=(vP.xy+r.xy/r.z*uDist-uRet.xy)/(uRet.zw-uRet.xy); vec3 z=texture2D(tHalo,o,1.5).rgb; float c=clamp(dot(normal,V),0.,1.); vec3 g=z.g*uLn[2]*pi>z.r*uLn[0]?uGb*uLn[2]*pi:uGa*uLn[0]; reflectedLight.directSpecular+=g*z.b*2.6*(.045+.95*pow(1.-c,5.))*1.6; } }`); };
  M.customProgramCacheKey = () => 'esm1'; return M;
}
/** Luminoso em caixa: perfil de alumínio com quina, frente encaixada, parafuso e saída de fio */
export function luminoso(P, mats, matFrente, uv, x0, x1, y0, y1, z0, z1, { perfil = .022, lado = 1 } = {}) { const f = z1, r = .006; P.de(mats.aluminio); P.caixa(x0, x1, y0, y0 + perfil, z0, f, .0025); P.caixa(x0, x1, y1 - perfil, y1, z0, f, .0025); P.caixa(x0, x0 + perfil, y0 + perfil, y1 - perfil, z0, f, .0025, 'fbed'); P.caixa(x1 - perfil, x1, y0 + perfil, y1 - perfil, z0, f, .0025, 'fbed'); P.de(mats.chapa); P.caixa(x0 + .004, x1 - .004, y0 + .004, y1 - .004, z0 - .002, z0, .0005);
  P.de(matFrente); const a = x0 + perfil - .001, b = x1 - perfil + .001, c = y0 + perfil - .001, d = y1 - perfil + .001; P.quad([a, c, f - r], [b, c, f - r], [b, d, f - r], [a, d, f - r], { uv }); P.de(mats.parafuso); for (const x of [x0 + perfil / 2, x1 - perfil / 2]) for (const y of [y0 + perfil / 2, y1 - perfil / 2]) P.tubo([[x, y, f - .001], [x, y, f + .0018]], [.0045, .0038], 8); }
export function comuns(D) { return { neon: vidroNeon(D), pino: liso({ nome: 'pino', cor: L(.72, .75, .74), rug: .12, sujo: .2, derrame: D }), arame: liso({ nome: 'arame', cor: L(.45, .30, .16), metal: 1, rug: .35, sujo: 0, derrame: D }), borracha: liso({ nome: 'borracha', cor: L(.016, .016, .017), rug: .62, sujo: .5, derrame: D }), cabo: liso({ nome: 'cabo', cor: L(.030, .030, .032), rug: .45, sujo: .3 }), aluminio: liso({ nome: 'aluminio', cor: L(.60, .61, .62), metal: 1, rug: .36, sujo: .35, derrame: D }), chapa: liso({ nome: 'chapa', cor: L(.42, .43, .43), metal: .8, rug: .5, derrame: D }), parafuso: liso({ nome: 'parafuso', cor: L(.45, .44, .42), metal: 1, rug: .38, sujo: .2, ferrugem: .5, derrame: D }) }; }
/** põe os pontos de luz no derrame: `k` liga a força viva de cada tubo */
export function poeLuz(D, pontos) { const n = Math.min(pontos.length, D.uP.value.length); if (pontos.length > n) console.warn('luz demais no letreiro: ' + pontos.length); D.uPN.value = n; for (let i = 0; i < n; i++) { const q = pontos[i]; D.uP.value[i].set(...q.p, q.dentro ? 1 : 0); q.base = q.c.map(v => v * (q.f ?? 1) * q.m); D.uC.value[i].set(...q.base); } D.pontos = pontos.slice(0, n); }
