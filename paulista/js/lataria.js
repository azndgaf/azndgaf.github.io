// Lataria na rua: o que a chapa reflete (asfalto, calçada, prédios, vitrines, postes), a sujeira de São Paulo, o risco e a película de frota.
// Usado por cars.js (todas as distâncias) e cheio.js (carro inteiro). Só conta, sem textura nova; a película usa UMA (camadas).
import { THREE } from './shared.js?v=68';
import { montaPeliculas, PELE_DEF, PELE_GLSL } from './pelicula.js?v=68';
import { SEGURO, limpaShader, limpa } from './limpo.js?v=68';
export { limpaShader, limpa };
export { montaPeliculas, PELE_DEF };

// a rua em volta: ponto do eixo (x, z), direção (cos, sen); meia largura até a fachada, começo da calçada, altura média dos prédios, distância entre postes (0 = sem poste);
// mata: trecho de um lado só que tem árvore no lugar de prédio (x0, x1, lado). Avenida Paulista de fábrica; outra rua chama rua({...})
export const UREF = { uRefRua: { value: new THREE.Vector4(0, 0, 1, 0) }, uRefMed: { value: new THREE.Vector4(23, 14.2, 38, 32) }, uRefMata: { value: new THREE.Vector4(-115, 95, -1, 0) }, uRefLiga: { value: 1 } };
export function rua({ x = 0, z = 0, rumo = 0, fachada = 23, calcada = 14.2, altura = 38, poste = 32, mata = null } = {}){ UREF.uRefRua.value.set(x, z, Math.cos(rumo), Math.sin(rumo)); UREF.uRefMed.value.set(fachada, calcada, altura, poste); UREF.uRefMata.value.set(...(mata ? [mata[0], mata[1], mata[2] ?? -1] : [0, 0, 0]), 0); }

export const GLSL_RUA = SEGURO + /* glsl */`
uniform vec4 uRefRua, uRefMed, uRefMata; uniform float uRefLiga;
float hR(vec2 p){ p = fract(p*vec2(.1031, .1030)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y)*p.x*97.); }
float nR(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3. - 2.*f); return mix(mix(hR(i), hR(i + vec2(1., 0.)), f.x), mix(hR(i + vec2(0., 1.)), hR(i + vec2(1.)), f.x), f.y); }
// o que se vê do ponto P na direção R (mundo). ceu: o céu do jogo nessa direção; rug: aspereza, borra a imagem; sol: 1 se a rua em volta do carro está no sol
vec3 ruaVista(vec3 P, vec3 R, vec3 ceu, float rug, float sol){
  R = nOk(R, vec3(0., 1., 0.)); rug = clamp(rug, 0., 1.); ceu = clamp(ceu, vec3(0.), vec3(30.)); P = clamp(P, vec3(-5e3), vec3(5e3));
  vec2 e = uRefRua.zw; vec2 q0 = P.xz - uRefRua.xy; vec3 p = vec3(dot(q0, e), P.y, dot(q0, vec2(-e.y, e.x))), r = vec3(dot(R.xz, e), R.y, dot(R.xz, vec2(-e.y, e.x)));
  float borra = .012 + rug*.55, lado = r.z >= 0. ? 1. : -1.; vec3 amb = uAmb*mix(.5, 1., uDay), sl = uSunCol*uDay;
  // chão
  // na ladeira o ponto fica abaixo de zero
  float tc = max(p.y, .05)/max(-r.y, .012); vec2 g = p.xz + r.xz*tc; float bc = borra*tc + .03, az = abs(g.y);
  float cal = smoothstep(uRefMed.y - bc, uRefMed.y + bc, az); vec3 chao = mix(vec3(.052, .053, .056)*(.8 + .4*nR(g*.7)), vec3(.21, .205, .195), cal);
  float fx = abs(fract(az/3.3 + .5) - .5)*3.3, fa = smoothstep(.07 + bc, .05, fx)*(1. - cal)*step(fract(g.x/7.), .45)*smoothstep(1.2, .1, bc); chao = mix(chao, vec3(.42), fa*.8);
  float junto = smoothstep(.0, 1.5, tc*length(r.xz)); vec3 cChao = chao*(amb*.85 + sl*max(uSunDir.y, 0.)*mix(.25, 1., sol))*mix(.22, 1., junto);
  #ifndef REF_LEVE
  if(uLampOn > .02) cChao += chao*lampGlow(vec3(P.x + R.x*tc, .1, P.z + R.z*tc))*.5*junto;
  #else
  cChao += chao*vec3(.55, .56, .55)*uLampOn*junto;
  #endif
  // paredão de prédios do lado para onde o raio vai
  float tp = clamp((uRefMed.x*lado - p.z)/(abs(r.z) < 1e-3 ? 1e-3*lado : r.z), 0., 400.),      // carro além da fachada dava distância negativa, e a neblina virava infinito
     x = p.x + r.x*tp, y = p.y + r.y*tp, bp = borra*tp + .06;
  float lote = floor(x/19.), h1 = hR(vec2(lote, lado*7. + 3.)), h2 = hR(vec2(lote + 51., lado)), alto = uRefMed.z*(.38 + 1.25*h1*h1); bool mata = uRefMata.z*lado > .5 && x > uRefMata.x && x < uRefMata.y;
  vec3 tom = mix(mix(vec3(.36, .33, .28), vec3(.22, .23, .25), step(.4, h2)), vec3(.07, .10, .14), step(.7, h2)); vec3 nF = vec3(e.y*lado, 0., -e.x*lado); float solF = max(dot(nF, uSunDir), 0.)*smoothstep(4., 22., y)*.9;
  vec2 jn = vec2(x/2.6, y/3.1), fj = abs(fract(jn) - .5); float nitido = smoothstep(1.7, .25, bp), jan = mix(.42, smoothstep(.40, .33, fj.x)*smoothstep(.36, .30, fj.y), nitido);
  vec3 cPre = mix(tom, vec3(.035, .042, .05), jan)*(amb*.62 + sl*solF); float acesa = mix(.32, step(.66, hR(floor(jn) + lote)), nitido); cPre += vec3(.62, .48, .30)*jan*acesa*uLampOn*.55;
  float terreo = 1. - smoothstep(3.8 - bp, 3.8 + bp, y); float vit = uLampOn*mix(.75, .35 + .8*step(.35, hR(vec2(floor(x/6.), lado))), smoothstep(5., 1., bp)); cPre = mix(cPre, vec3(.05)*amb + vec3(1., .78, .5)*vit*1.15, terreo);
  if(mata){ alto = 9. + 7.*nR(vec2(x*.22, lado)) + 2.5*nR(vec2(x*1.3, 4.)); float cop = nR(vec2(x*1.1, y*1.1)); cPre = mix(vec3(.018, .014, .010), vec3(.030, .058, .018)*(.45 + 1.1*cop), smoothstep(3., 6., y))*(amb*.8 + sl*.35*smoothstep(5., 13., y)) + vec3(.05, .045, .035)*uLampOn*(1. - smoothstep(0., 6., y)); }
  float per = 1. - exp(-tp*.0055); cPre = mix(cPre, uRefHor(ceu), per*.7);
  float some = r.z*lado > 1e-3 && (uRefMed.x*lado - p.z)*lado > .2 ? smoothstep(alto + bp + .3, alto - bp - .3, y) : 0.; vec3 cAr = mix(ceu, cPre, some);
  // luminárias: a cabeça do poste é a mancha comprida que corre pela lataria à noite
  if(uRefMed.w > 0. && uLampOn > .02 && r.y > .02){ float tl = (10.3 - p.y)/r.y; vec2 l = p.xz + r.xz*tl, c = vec2((floor(l.x/uRefMed.w) + .5)*uRefMed.w - uRefMed.w*.5, 12.*(l.y > 0. ? 1. : -1.)); c.x += uRefMed.w*step(uRefMed.w*.5, l.x - c.x); vec2 d = (l - c)/vec2(.42 + borra*tl*.5, .22 + borra*tl*.5); cAr += vec3(.93, .97, 1.)*uLampOn*15.*exp(-dot(d, d))/(1. + borra*borra*tl*tl*2.); }
  return clamp(mix(cChao, cAr, smoothstep(-.018 - borra*.6, .018 + borra*.6, r.y)), vec3(0.), vec3(40.)); }
`;
// Troca o reflexo de "céu borrado" pelo da rua. s: o shader já passado por lit(). leve: sem o laço de luzes no chão
export function refleteRua(s, { verniz = true, base = 1, leve = false } = {}){
  Object.assign(s.uniforms, UREF); const n = s.fragmentShader;
  s.fragmentShader = n.replace('void main() {', (leve ? '#define REF_LEVE\n' : '') + 'vec3 uRefHor(vec3 c){ return mix(uAmb*.8*uDay + vec3(.02, .017, .016), c, .35); }\n' + GLSL_RUA + 'void main() {')
    .replace('#include <lights_fragment_maps>', `#include <lights_fragment_maps>
      if (uRefLiga > .5) { vec3 Vw = nOk(cameraPosition - vLW);
        #define VISTA_CEU(R) clamp(dot(ambiente(vLW, R), vec3(.333))/(dot(uAmb, vec3(.333))*.8 + .02), .12, 1.)
        ${verniz ? `#ifdef USE_CLEARCOAT
        { vec3 R = reflect(-Vw, nOk((vec4(geometryClearcoatNormal, 0.)*viewMatrix).xyz, Vw)); clearcoatRadiance = ruaVista(vLW, R, clearcoatRadiance*(R.y > 0. ? VISTA_CEU(R) : 1.), material.clearcoatRoughness, shSunL); }
        #endif` : ''}
        ${base ? `if (dot(material.specularColor, vec3(1.)) > ${verniz ? '.08' : '0.'}) { vec3 R = reflect(-Vw, nOk((vec4(geometryNormal, 0.)*viewMatrix).xyz, Vw)); radiance = ruaVista(vLW, R, radiance*(R.y > 0. ? VISTA_CEU(R) : 1.), material.roughness, shSunL); }` : ''}
      }`)
    .replace('reflectedLight.indirectSpecular *= oE;', 'reflectedLight.indirectSpecular *= mix(oE, 1., uRefLiga);').replace('clearcoatSpecularIndirect *= oE;', 'clearcoatSpecularIndirect *= mix(oE, 1., uRefLiga);');
  if (s.fragmentShader === n) console.warn('lataria: o reflexo da rua não encaixou neste material'); }

// Normais da pintura refeitas pela própria chapa: modelo comprado vem com a sombra gravada torta e parece amassado. Vértices no mesmo lugar se juntam; quina acima de 38 graus continua quina.
export function arrumaNormais(g, quina = 38){
  const P = g.attributes.position.array, N = g.attributes.normal.array, C = g.attributes.aCls.array, I = g.index.array, nt = I.length / 3, F = new Float32Array(nt * 3), A = new Float32Array(nt), V = new Map(), id = new Int32Array(P.length / 3).fill(-1); let k = 0;
  const lista = []; for (let t = 0; t < nt; t++){ const a = I[t * 3] * 3, b = I[t * 3 + 1] * 3, c = I[t * 3 + 2] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2]; let x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx; const m = Math.hypot(x, y, z); if (m < 1e-9 || C[I[t * 3]] > .3) continue; F[t * 3] = x / m; F[t * 3 + 1] = y / m; F[t * 3 + 2] = z / m; A[t] = m;
    for (let e = 0; e < 3; e++){ const v = I[t * 3 + e]; if (id[v] < 0){ const ch = Math.round(P[v * 3] * 1500) + '_' + Math.round(P[v * 3 + 1] * 1500) + '_' + Math.round(P[v * 3 + 2] * 1500); let q = V.get(ch); if (q === undefined){ q = k++; V.set(ch, q); lista.push([]); } id[v] = q; } lista[id[v]].push(t); } }
  const cos = Math.cos(quina * Math.PI / 180), S = new Float32Array(N.length); for (let t = 0; t < nt; t++) if (A[t]) for (let e = 0; e < 3; e++){ const v = I[t * 3 + e] * 3; S[v] += F[t * 3] * A[t]; S[v + 1] += F[t * 3 + 1] * A[t]; S[v + 2] += F[t * 3 + 2] * A[t]; }
  const ang = (t, v) => { let i = 0; const q = id[v]; for (let e = 0; e < 3; e++) if (id[I[t * 3 + e]] === q) i = e; const o = I[t * 3 + i] * 3, a = I[t * 3 + (i + 1) % 3] * 3, b = I[t * 3 + (i + 2) % 3] * 3; const ux = P[a] - P[o], uy = P[a + 1] - P[o + 1], uz = P[a + 2] - P[o + 2], vx = P[b] - P[o], vy = P[b + 1] - P[o + 1], vz = P[b + 2] - P[o + 2]; return Math.acos(Math.max(-1, Math.min(1, (ux * vx + uy * vy + uz * vz) / (Math.hypot(ux, uy, uz) * Math.hypot(vx, vy, vz) + 1e-12)))); };
  // modelo bom (menos de 8% da chapa com normal torta) fica com as normais de fábrica
  let ruim = 0, tot = 0; for (let t = 0; t < nt; t++) if (A[t]) for (let e = 0; e < 3; e++){ const v = I[t * 3 + e] * 3; tot += A[t]; if (F[t * 3] * N[v] + F[t * 3 + 1] * N[v + 1] + F[t * 3 + 2] * N[v + 2] < .906) ruim += A[t]; }
  if (ruim > tot * .08) for (let v = 0; v < id.length; v++){ if (id[v] < 0) continue; let sx = S[v * 3], sy = S[v * 3 + 1], sz = S[v * 3 + 2], m = Math.hypot(sx, sy, sz); if (m < 1e-9) continue; sx /= m; sy /= m; sz /= m; let x = 0, y = 0, z = 0; for (const t of lista[id[v]]) if (F[t * 3] * sx + F[t * 3 + 1] * sy + F[t * 3 + 2] * sz > cos){ const w = ang(t, v) * Math.sqrt(A[t]); x += F[t * 3] * w; y += F[t * 3 + 1] * w; z += F[t * 3 + 2] * w; } m = Math.hypot(x, y, z); if (m < 1e-9) continue; const inv = (x * N[v * 3] + y * N[v * 3 + 1] + z * N[v * 3 + 2]) < -.2 * m ? -1 : 1;
    N[v * 3] = x / m * inv; N[v * 3 + 1] = y / m * inv; N[v * 3 + 2] = z / m * inv; }
  // aba da fresta: tira estreita que vira para dentro entre duas peças. Ali não entra luz de poste nem céu; sem isto a fresta acende à noite
  const K = g.attributes.color && g.attributes.color.array; if (K){ const fina = new Uint8Array(id.length).fill(1), larg = new Float32Array(nt); for (let t = 0; t < nt; t++){ let m = 0; for (let e = 0; e < 3; e++){ const a = I[t * 3 + e] * 3, b = I[t * 3 + (e + 1) % 3] * 3; m = Math.max(m, Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2])); } larg[t] = A[t] ? A[t] / m : 0; if (larg[t] > .034) for (let e = 0; e < 3; e++) fina[I[t * 3 + e]] = 0; }
    for (let v = 0; v < id.length; v++){ if (id[v] < 0 || !fina[v]) continue; let x = 0, y = 0, z = 0, ma = 0; for (const t of lista[id[v]]) if (larg[t] > ma){ ma = larg[t]; x = F[t * 3]; y = F[t * 3 + 1]; z = F[t * 3 + 2]; } if (ma > .034 && Math.abs(x * N[v * 3] + y * N[v * 3 + 1] + z * N[v * 3 + 2]) < .62) for (let e = 0; e < 3; e++) K[v * 3 + e] *= .16; } g.attributes.color.needsUpdate = true; }
  g.attributes.normal.needsUpdate = true; return g; }

// onde nasce o para-brisa (altura da base) neste vidro, para o arco do limpador; -9 = não tem
export function baseParabrisa(g, info){ if (!g) return -9; const P = g.attributes.position.array, I = g.index.array; let y0 = 9; for (let t = 0; t < I.length; t += 3){ const a = I[t] * 3, b = I[t + 1] * 3, c = I[t + 2] * 3, ux = P[b] - P[a], uy = P[b + 1] - P[a + 1], uz = P[b + 2] - P[a + 2], vx = P[c] - P[a], vy = P[c + 1] - P[a + 1], vz = P[c + 2] - P[a + 2], x = uy * vz - uz * vy, y = uz * vx - ux * vz, z = ux * vy - uy * vx, m = Math.hypot(x, y, z); if (m < 1e-6 || Math.abs(z) > .5 * m || Math.abs(y) < .35 * m || x * y < 0) continue; const xm = (P[a] + P[b] + P[c]) / 3; if (xm < 0 || xm > info.len * .27 || (P[a + 1] + P[b + 1] + P[c + 1]) / 3 < info.alt * .58) continue; y0 = Math.min(y0, P[a + 1], P[b + 1], P[c + 1]); } return y0 > 5 ? -9 : y0; }

// ---------- pedaços de GLSL que entram no material dos carros (cars.js)
export const VERT_PARS = 'varying vec4 vLat; varying float vPel; ';
export const VERT = `vLat = vec4(max(aDano.y, 3.4), aRoda.z > 0. ? 1. - length(position.xy - aRoda.xy)/aRoda.z : -1., aRoda.x > 0. ? 1. : 0., fract(sin(dot(aInst.zw, vec2(127.1, 311.7)))*43758.5453)); vPel = floor(aInst.y*.5 + .01); vInst.y = aInst.y - 2.*vPel; `;
export const FRAG_PARS = SEGURO + `varying vec4 vLat; varying float vPel; float freC = 0., risC = 0., pelA = 0.; uniform highp sampler2DArray tPele; uniform vec4 uPelE[8];
${PELE_GLSL}
        vec4 peleC(){ int c = clamp(int(vPel + .5) - 1, 0, 7); vec4 E = uPelE[c]; return peleDe(tPele, c, E, vLP, nOk(vLNl)); }`;
// sujeira, freio, risco e película. Usa hC, nC, dustC, rustC, fadeC, upC, nearC do cars.js
export const FRAG_COR = `upC = smoothstep(.45, .95, vLNl.y); nearC = smoothstep(7., 1., length(vViewPosition));
        float pxC = length(fwidth(vLP)), n0C = nC(vLP*vec3(1.7, 2.3, 1.7) + vLat.w*17.), n1C = nC(vLP*7.), n2C = mix(nC(vLP*31.), .5, smoothstep(.012, .04, pxC)), LC = vLat.x, sjC = .24 + .86*vInst.z;
        if (vCls < .5 && vPel > .5){ vec4 pl = peleC(); diffuseColor.rgb = mix(diffuseColor.rgb, pl.rgb*.72, pl.a); pelA = pl.a; }
        float altC = 1. - smoothstep(.14, .92, vLP.y + (n0C - .5)*.42 + (n1C - .5)*.14), baiC = 1. - smoothstep(.12, .46, vLP.y + (n1C - .5)*.16);          // poeira: cheia na soleira, acaba em nuvem na altura da maçaneta
        float jatoC = max(exp(-abs(vLP.x - LC*.29 + .46)*3.2), exp(-abs(vLP.x + LC*.35 + .40)*3.2))*altC;                                          // o que o pneu joga, logo atrás de cada roda
        float choC = smoothstep(.39, .46, abs(vLP.x)/LC)*(1. - smoothstep(.30, .80, vLP.y + (n0C - .5)*.25))*(vLP.x < 0. ? 1. : .8);                 // para-choque, mais atrás
        float escC = .72 + .28*nC(vec3(vLP.x*34., vLP.y*1.7, vLP.z*34.));                                                                            // riscos de água que escorreu
        dustC = sjC*(altC*.55 + baiC*.62 + jatoC*.55 + choC*.62)*(.62 + .38*n2C)*mix(escC, 1., upC) + sjC*upC*(.10 + .16*n0C)*(.6 + .4*n2C);
        if (vLat.y > -.5) dustC = sjC*.42*(.6 + .4*n2C); if (vCls > 2.5) dustC *= .35; dustC = dustC*.35 + .75*smoothstep(.08, .78, dustC + (n1C - .5)*.22*sjC); dustC = clamp(dustC, 0., .93)*(1. - .6*uWetC);
        if (vCls < .5){
          fadeC = vInst.w*upC*(.7 + .3*n1C);
          rustC = smoothstep(.7, 1., vInst.w)*smoothstep(.6, .22, vLP.y)*smoothstep(.57, .7, n1C*.55 + n2C*.45);
          float lumP = dot(diffuseColor.rgb, vec3(.3, .5, .2));
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(lumP)*1.12 + .035, fadeC*.55);
          // um em cada cinco: chave corrida na lateral, ou raspada no canto do para-choque
          if (vLat.w > .8){ float s1 = fract(vLat.w*91.7), s2 = fract(vLat.w*517.3), ld = s1 > .5 ? 1. : -1., xa = LC*(-.34 + .42*s2), xb = xa + .55 + 1.1*fract(vLat.w*233.1);
            if (vLP.z*ld > .35 && abs(vLNl.z) > .5 && vLP.x > xa && vLP.x < xb){ float yr = .56 + .22*s2 + (vLP.x - xa)*(s1 - .75)*.22 + (nC(vec3(vLP.x*6., 1., s2*9.)) - .5)*.03, w = .0016*(.5 + nC(vec3(vLP.x*21., 3., 1.))), m = max(w, pxC*.45); risC = (smoothstep(m*1.6, m*.5, abs(vLP.y - yr))*step(.22, nC(vec3(vLP.x*13., 7., s1))) + .55*smoothstep(m*1.4, m*.4, abs(vLP.y - yr - .011 - .006*s1))*step(.5, nC(vec3(vLP.x*9., 2., s1))))*w/m*smoothstep(0., .12, min(vLP.x - xa, xb - vLP.x)); }
            if (s2 > .35 && abs(vLP.x) > LC*.40 && vLP.x*(s1 - .5) > 0. && vLP.z*ld > .36){ float rp = nC(vec3(vLP.y*85., (vLP.x + vLP.z)*4., 3.)); risC = max(risC, smoothstep(.62, .74, rp*.75 + nC(vLP*9.)*.38)*smoothstep(.12, .03, abs(vLP.y - .47))); } }
          risC = clamp(risC, 0., 1.); diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(.40, .40, .39), vec3(.16, .16, .165), smoothstep(.2, .45, lumP)), risC*.85);
          diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.2, .085, .035)*(.6 + .8*n2C), rustC);
          diffuseColor.rgb *= mix(1., .82, smoothstep(.3, .55, lumP));
          diffuseColor.rgb *= mix(1., .86, uWetC)*mix(.70, 1., smoothstep(.12, .85, vLP.y))*mix(.72, 1., smoothstep(-.75, .1, vLNl.y));          // embaixo da cintura a chapa vê o asfalto, não o céu
        }
        if (vCls > .5 && vCls < 1.5) diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*vec3(1., .93, .68), vInst.w*.6);
        if (vCls > 1.5 && vCls < 2.5 && vLat.y > .33){ diffuseColor.rgb *= .44; freC = min(1., .30 + sjC)*mix(.55, 1., vLat.z)*(.35 + .65*smoothstep(.30, .85, vLat.y))*(.55 + .45*n1C)*(1. - .45*uWetC); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.050, .036, .027), clamp(freC*1.05, 0., .82)); }   // pó de pastilha: gruda no aro, mais na frente
        if (vCls > 1.5 && vCls < 2.5 && abs(vLP.x) > LC*.38 && vLP.y < .8 && vLat.y < -.5) diffuseColor.rgb *= .8 + .25*n2C;
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.150, .127, .101)*(.8 + .4*n1C), dustC*.95);`;
// tinta lisa quase não brilha por si (quem brilha é o verniz): sem isto o vermelho vira rosa
export const FRAG_LUZ = `if (vCls < .5){ float ndvC = clamp(dot(geometryNormalC, nOk(vViewPosition)), 0., 1.); material.specularColor *= mix(.10, mix(.5, 1.15, ndvC), vInst.y); material.specularF90 *= mix(.10, 1., vInst.y); material.roughness = mix(material.roughness, .5, risC*.8); if (pelA > .01) material.roughness = mix(material.roughness, .36, pelA); }`;

// ---------- película de frota (pelicula.js) nos carros da rua
const nada = () => { const t = new THREE.DataArrayTexture(new Uint8Array(4), 1, 1, 1); t.needsUpdate = true; return t; };
export const UPEL = { tPele: { value: nada() }, uPelE: { value: Array.from({ length: 8 }, () => new THREE.Vector4(-2.396, 2.346, 1.431, 1.05)) } };
/** liga a frota nos carros da rua (cars.js). Depois: vestePelicula(c, camada) em cada carro */
export async function ligaPeliculas(frota, op){ const r = await montaPeliculas(frota, op); UPEL.tPele.value.dispose(); UPEL.tPele.value = r.tex; for (let i = 0; i < 8; i++) UPEL.uPelE.value[i].set(...r.ext); UPEL.camadas = r.camadas; return r.camadas; }
export function vestePelicula(c, camada){ const k = typeof camada === 'string' ? (UPEL.camadas || []).find((q) => q.id === camada) : (UPEL.camadas || [])[camada - 1]; c.pel = k ? k.camada : 0; c.pelM = c.model; if (k){ c.col = parseInt(k.cor.slice(1), 16); c.metal = 0; } return c; }

/** frota no trânsito: parte dos Jaçanãs (grisalho) sai de táxi, entrega e tráfego, cada um com o seu número. Chamada sozinha por makeCars; ?pelicula=nao desliga. Polícia não entra no sorteio: a viatura é do Sistemas */
export async function vesteFrota(carros, lista){ const k = lista.findIndex((m) => m.id === 'grisalho'), q = new URLSearchParams(location.search).get('pelicula'); if (k < 0 || q === 'nao') return []; const meus = carros.filter((c) => c.model === k); if (!meus.length) return [];
  const plano = ['taxi', 'entrega-myfudi', '', 'taxi', 'cet', '', 'taxi', ''], frota = meus.map((c, i) => ({ c, id: plano[i % 8] })).filter((v) => v.id).slice(0, 6);
  try { const L = await ligaPeliculas(frota.map((v, i) => ({ id: v.id, numero: 17 + i * 31 })), { lado: matchMedia('(pointer: coarse)').matches ? 1024 : 1536 }); frota.forEach((v, i) => { if (v.c.model === k) vestePelicula(v.c, L[i].camada); }); return L; } catch (e) { console.warn('Película de frota não chegou:', e); return []; } }
