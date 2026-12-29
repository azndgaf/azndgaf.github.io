// Pintura automotiva para Three.js r160 (MeshPhysicalMaterial + onBeforeCompile).
// Camadas, de baixo para cima: tinta (sólida, metálica, perolizada, fosca, vinil) > flocos > verniz com casca de laranja > desgaste e sujeira.
// Tudo por projeção triplanar em METROS no espaço do objeto: não depende de UV e não escorrega quando o carro anda.
import * as THREE from 'three';
import { AGUA, agua } from './agua.js?v=72';
import { PELE_DEF, PELE_GLSL } from './pelicula.js?v=72';
import { SEGURO } from './limpo.js?v=72';

export const TIPOS = {
  solida:     { metal: 0.0, rug: 0.52, espec: 0.10, floco: 0.0, flop: 0.0, verniz: 1.0, vernizRug: 0.018, casca: 0.0030 },
  metalica:   { metal: 0.66, rug: 0.40, floco: 0.55, flop: 0.62, verniz: 1.0, vernizRug: 0.018, casca: 0.0030 },
  perolizada: { metal: 0.42, rug: 0.36, floco: 0.30, flop: 0.35, verniz: 1.0, vernizRug: 0.014, casca: 0.0026, perola: 1.0 },
  fosca:      { metal: 0.25, rug: 0.55, floco: 0.12, flop: 0.25, verniz: 1.0, vernizRug: 0.46, casca: 0.006 },
  vinil:      { espec: 0.8, metal: 0.0, rug: 0.30, floco: 0.0, flop: 0.0, verniz: 0.0, vernizRug: 0.3, casca: 0.016 },
};
// cores comuns na rua de São Paulo (sRGB), sem nome de montadora
export const CORES = {
  branco: ['solida', 0xeceeec], prata: ['metalica', 0xb9bcbf], preto: ['solida', 0x0a0a0b], cinza: ['metalica', 0x6d7177],
  vermelho: ['solida', 0x9d0f12], vinho: ['metalica', 0x5a0d18], azul: ['metalica', 0x16336b], verde_anos90: ['metalica', 0x17463c],
  bege: ['metalica', 0xa89a80], amarelo_taxi_antigo: ['solida', 0xe0a70c], branco_perola: ['perolizada', 0xe9e7e1, 0xcfd9ea], roxo_perola: ['perolizada', 0x3a1d5c, 0x1c5a78],
  cinza_fosco: ['fosca', 0x3c3f42], verde_vinil: ['vinil', 0x51614a],
};

const PARS_V = /* glsl */`
varying vec3 vPin; varying vec3 vNin; uniform mat3 uEixos; uniform mat4 uPeca;
#ifdef PIN_BORDA
attribute float borda; varying float vBorda;
#endif
#ifdef PIN_GOLPE
attribute float dTinta; varying float vGolpe;
#endif
`;
const PARS_F = SEGURO + AGUA + /* glsl */`
#ifdef PIN_PELE
${PELE_DEF}uniform highp sampler2DArray tPele; uniform vec4 uPelE[8]; uniform float uPelicula, uPeleTom;
#ifdef PIN_PELE_D
uniform highp sampler2DArray tPeleD; uniform float uVolta;
#endif
${PELE_GLSL}
#endif
varying vec3 vPin; varying vec3 vNin; uniform mat3 uEixos; uniform mat3 normalMatrix;
#ifdef PIN_BORDA
varying float vBorda;
#endif
#ifdef PIN_GOLPE
varying float vGolpe;
#endif
uniform sampler2D tFlocos, tCasca, tMa, tMb, tMc, tFe;
uniform vec3 uCor2, uCorSuj, uCorPo, uCorBarro, uCorFundo; uniform vec4 uRodas; uniform float uRaioRoda, uChao;
uniform float uFloco, uFlop, uPerola, uCasca, uEscFloco;
uniform float uSujeira, uPoeira, uBarro, uRisco, uPingo, uPano, uFerrugem, uQueimado, uLascado;
float pinVerniz, pinVernizRug, pinF0;
vec3 pinPesos(vec3 n, float k){ n = pOk(abs(n), vec3(k)); return n / max(n.x + n.y + n.z, 1e-6); }
vec3 pinTri(sampler2D t, vec3 p, vec3 w){ return texture2D(t, p.zy + vec2(.37,.0)).rgb * w.x + texture2D(t, p.xz + vec2(.71,.53)).rgb * w.y + texture2D(t, p.xy).rgb * w.z; }
vec3 pinTriN(sampler2D t, vec3 p, vec3 w){ // inclinação (rg em -1..1) levada para o espaço da vista
  vec2 a = texture2D(t, p.zy + vec2(.37,.0)).rg*2.-1., b = texture2D(t, p.xz + vec2(.71,.53)).rg*2.-1., c = texture2D(t, p.xy).rg*2.-1.;
  vec3 o = (vec3(0., a.y, a.x)*w.x + vec3(b.x, 0., b.y)*w.y + vec3(c.x, c.y, 0.)*w.z) * uEixos; return nOk(normalMatrix * o + 1e-6) * length(o); }
vec3 pinRelevo(vec3 n, vec3 pos, float h, float face){ // relevo por derivada da altura (m)
  vec3 sx = dFdx(pos), sy = dFdy(pos), r1 = cross(sy, n), r2 = cross(n, sx); float d = dot(sx, r1) * face;
  vec3 g = sign(d) * (dFdx(h)*r1 + dFdy(h)*r2); vec3 r = abs(d)*n - g; float l = dot(r, r); return l > 1e-24 ? r*inversesqrt(l) : n; } // triângulo de quina: vetor nulo não pode ir ao normalize
`;
const CORPO = /* glsl */`
{
  vec3 pinV = nOk(vViewPosition), pinNo = nOk(vNin); vec3 w = pinPesos(pinNo, 5.);
  float pinPx = length(fwidth(vPin)); pinF0 = .043; float ndv = clamp(dot(normal, pinV), 0., 1.);
  
  #ifdef USE_CLEARCOAT
    pinVerniz = clearcoat; pinVernizRug = clearcoatRoughness;
  #else
    pinVerniz = 0.; pinVernizRug = .3;
  #endif
  float peleAlto = 0.;
  // --- tinta: a cor "vira" com o ângulo (flop)
  diffuseColor.rgb *= mix(1., mix(.42, 1.12, pOk(ndv, 1.25)), uFlop);
  if (uPerola > 0.) { float f = pOk(1. - ndv, 1.6); diffuseColor.rgb = mix(diffuseColor.rgb, uCor2, uPerola * smoothstep(.02, .75, f)); }
  // --- flocos: só existem quando o pixel é menor que eles; de longe viram rugosidade, por isso não cintilam
  if (uFloco > 0.) {
    float k = 1. - smoothstep(.45, 2.2, pinPx / (.00033 * uEscFloco));
    if (k > .001) { vec3 q = vPin / (.08 * uEscFloco); vec3 b = pinTri(tFlocos, q, w); normal = nOk(normal + pinTriN(tFlocos, q, w) * uFloco * 1.5 * k);
      diffuseColor.rgb *= mix(1., .62 + .76*b.b, k * uFloco); }
    roughnessFactor = mix(rOk(roughnessFactor*roughnessFactor + .06*uFloco), roughnessFactor*.80, k);
  }
  // --- casca de laranja só no verniz (ou na própria película, no vinil)
  { vec3 c = (pinTriN(tCasca, vPin / .25, w) + .55*pinTriN(tCasca, vPin / .93 + .31, w)) * uCasca * mix(.95, .65, smoothstep(.3, .9, abs(pinNo.y)));
    #ifdef USE_CLEARCOAT
      clearcoatNormal = nOk(clearcoatNormal + c);
    #else
      normal = nOk(normal + c);
    #endif
  }
  #ifdef PIN_PELE
  // --- película de frota: por baixo do risco e da sujeira, com brilho próprio e sem floco
  float pele = 0.; if (uPelicula > .5) { int pc = clamp(int(uPelicula + .5) - 1, 0, 7); vec4 pl = peleDe(tPele, pc, uPelE[pc], vPin, pinNo); pele = pl.a; diffuseColor.rgb = mix(diffuseColor.rgb, pl.rgb*uPeleTom, pele); metalnessFactor *= 1.-pele; pinVerniz *= 1.-.55*pele; float asp = .42;
    #ifdef PIN_PELE_D
      vec3 pd = peleDe(tPeleD, pc, uPelE[pc], vPin, pinNo).rgb; asp = mix(.42, .30, pd.g); peleAlto = pd.r*pele*.00025; totalEmissiveRadiance += pl.rgb*pd.g*pele*uVolta;
    #endif
    roughnessFactor = mix(roughnessFactor, asp, pele); pinVernizRug = mix(pinVernizRug, .16, pele); }
  #endif
  // --- desgaste e sujeira
  float molha = 0., lav = 0., fil = 0.; vec4 ag = vec4(0.);
  #ifdef PIN_SUJEIRA
  if (uChuva > .001) { ag = agua(vPin, pinNo, pinPx, lav, fil); molha = uChuva; }
  #endif
  #ifdef PIN_GOLPE
  if (vGolpe > .01) { vec3 mg = pinTri(tMc, vPin / .21 + .5, w); float f = mg.g*.6 + mg.r*.4, t = 1.02 - vGolpe*.95, nu = smoothstep(t, t+.04, f), orla = smoothstep(t-.10, t, f)*(1.-nu); // lasca: tinta, primer, aço
    diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.42,.41,.39), orla*.8); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.40,.395,.385), nu); pinVerniz *= 1.-max(nu, orla*.9); metalnessFactor = mix(metalnessFactor*(1.-orla), .85, nu); roughnessFactor = mix(roughnessFactor, .42, max(nu, orla)); }
  #endif
  float cima = smoothstep(.15, .95, pinNo.y), alt = vPin.y - uChao, baixo = 1. - smoothstep(.12, .85, alt); float hh = peleAlto;
  #ifdef PIN_DESGASTE
  if (uFerrugem + uQueimado + uLascado > 0.) {
    vec3 mc = pinTri(tMc, vPin / .8, w); vec3 mf = pinTri(tMc, vPin / .19 + .37, w);
    if (uQueimado > 0.) { // sol: primeiro embaça, depois o verniz descasca em ilhas, sobretudo em cima
      float q = uQueimado * mix(.22, 1., cima), t = mix(1.04, .26, q), f = mc.g + (mf.g-.5)*.12, ilha = smoothstep(t, t+.055, f), orla = smoothstep(t-.075, t, f) * (1.-ilha);
      float cz = dot(diffuseColor.rgb, vec3(.3,.59,.11)); vec3 giz = mix(diffuseColor.rgb, vec3(cz), .38) * .80 + .075;
      diffuseColor.rgb = mix(diffuseColor.rgb, mix(diffuseColor.rgb, vec3(cz)*.7+.09, .25), q*.8); pinVernizRug = mix(pinVernizRug, .34, q*.8);
      diffuseColor.rgb = mix(diffuseColor.rgb, giz*1.25+.05, orla*.55); pinVernizRug = mix(pinVernizRug, .6, orla);
      diffuseColor.rgb = mix(diffuseColor.rgb, giz * (.86+.28*mf.g), ilha); pinVerniz *= 1.-ilha; roughnessFactor = mix(roughnessFactor, .78, ilha); metalnessFactor *= 1.-.75*ilha; hh -= ilha * .00010; }
    float l = smoothstep(.35, .6, mc.b) * step(.001, uLascado) * smoothstep(1.02 - uLascado, 1.1 - uLascado, .55 + .45*baixo);
    diffuseColor.rgb = mix(diffuseColor.rgb, uCorFundo, l); pinVerniz *= 1.-l; roughnessFactor = mix(roughnessFactor, .8, l); metalnessFactor *= 1.-l; hh -= l*.00012;
    if (uFerrugem > 0.) {
      #ifdef PIN_BORDA
        float onde = max(1. - smoothstep(.004, .055, vBorda), .35*(1. - smoothstep(.0, .42, alt - .12)));
      #else
        float onde = 1. - smoothstep(.0, .42, alt - .12);
      #endif
      float t = mix(1.08, .22, uFerrugem * (.10 + .90*onde)), f = mc.r*.72 + mf.r*.28, fe = smoothstep(t, t+.03, f), bolha = smoothstep(t-.085, t, f) * (1.-fe);
      vec3 cf = pinTri(tFe, vPin / .35, w) * (.72 + .5*mf.r); // ferrugem fotografada
      diffuseColor.rgb = mix(mix(diffuseColor.rgb, cf*1.5, bolha*.38), cf, fe); pinVerniz *= 1.-fe; pinVernizRug = mix(pinVernizRug, .35, bolha); roughnessFactor = mix(roughnessFactor, .92, fe); metalnessFactor *= 1.-fe; hh += bolha*.0005 + fe*(.0002 + mf.r*.0012); }
  }
  #endif
  #ifdef PIN_SUJEIRA
  if (uRisco + uPingo + uPano > 0.) {
    vec3 mb = pinTri(tMb, vPin / .5, w); float r = mb.r * smoothstep(0., .25, uRisco), fundo = smoothstep(1.25 - uRisco*.75, 1.32 - uRisco*.75, mb.r);
    float leve = r * mix(.35, 1., uRisco); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb*.75 + .13, leve*.55); pinVernizRug = mix(pinVernizRug, .5, leve); pinVerniz *= 1.-.45*leve;
    diffuseColor.rgb = mix(diffuseColor.rgb, uCorFundo, fundo); pinVerniz *= 1.-fundo; roughnessFactor = mix(roughnessFactor, .7, fundo); metalnessFactor *= 1.-fundo; hh -= (leve*.4 + fundo)*.00008;
    pinVernizRug += uPano * mb.b * .16; diffuseColor.rgb = mix(diffuseColor.rgb, uCorPo, uPano*mb.b*.05);
    float pg = mb.g * uPingo * mix(.35, 1., cima); diffuseColor.rgb = mix(diffuseColor.rgb, uCorPo*1.15, pg*.62); pinVernizRug = mix(pinVernizRug, .62, pg); metalnessFactor *= 1.-pg*.6; pinVerniz *= 1.-pg*.55; }
  if (uSujeira + uPoeira + uBarro > 0.) {
    vec3 ma = pinTri(tMa, vPin, w); float mf = pinTri(tMa, vPin / .31 + .21, w).g;
    float dr = 9.; vec2 pr = vec2(vPin.x, vPin.y); dr = min(length(pr - uRodas.xy), length(pr - uRodas.zw)) - uRaioRoda; float roda = exp(-max(dr, 0.) / .22);
    
    float fresta = 0.;
    #ifdef PIN_BORDA
      fresta = 1. - smoothstep(.0015, .020 + .022*ma.r, vBorda);
    #endif
    float grande = pinTri(tMa, vPin / 2.7 + .13, w).g;
    float s = uSujeira * smoothstep(-.15, .95, ma.r*.62 + baixo*.80 + mf*.22 + fresta*.55 + (grande-.5)*.7 - .55 + uSujeira*.42) * mix(.8, 1., ma.r);
    float p = uPoeira * mix(.30, 1., cima) * mix(.18, 1., smoothstep(.22, .85, grande*.65 + ma.g*.35 + fresta*.3)) * mix(.72, 1., mf);
    float perto = max(roda, baixo*.55); s = max(s, uBarro * smoothstep(.15, 1., perto + (ma.r + mf - 1.)*.45) * .80); s *= 1. - .55*lav; p *= (1. - .85*lav) * (1. - .55*molha); float tb = 1.22 - uBarro * (.10 + .95*perto); float b = smoothstep(tb, tb + .22, ma.b + ma.g*.10) * step(.001, uBarro);
    vec3 cb = uCorBarro * (.70 + .60*mf);
    diffuseColor.rgb = mix(diffuseColor.rgb, uCorPo, p*.72); diffuseColor.rgb = mix(diffuseColor.rgb, uCorSuj*(.8+.4*mf), s*.86); diffuseColor.rgb = mix(diffuseColor.rgb, cb, b);
    float c = 1. - (1.-p*.80)*(1.-s*.95)*(1.-b); pinF0 *= 1. - .5*c; metalnessFactor *= 1.-c; roughnessFactor = mix(roughnessFactor, .92, c); pinVernizRug = mix(pinVernizRug, .75, min(1., c*1.35)); pinVerniz *= 1.-min(1., c*1.12); hh += b*(.0006 + ma.b*.0012); }
  #endif
  #ifdef PIN_SUJEIRA
  if (uChuva > .001) { float seco = 1. - pinVerniz;
    diffuseColor.rgb *= mix(1., .52, molha * seco);
    pinVerniz = mix(pinVerniz, 1., molha * .88); float longe = smoothstep(.0016, .0050, pinPx); pinVernizRug = mix(pinVernizRug, .045 + .045*longe, molha * mix(.80, 1., max(ag.w, lav)));
    #ifdef USE_CLEARCOAT
      // de longe a gota não se resolve, mas a lâmina de água continua ondulando o reflexo em faixas que descem
      { vec3 q = vPin * vec3(1., .34, 1.); q.y += uTempo * .012; vec3 o = pinTriN(tCasca, q / 1.9, w) + .6*pinTriN(tCasca, q / .62 + .4, w); clearcoatNormal = nOk(clearcoatNormal + o * .011 * longe * molha); }
    #endif
  }
  #endif
  if (hh != 0. || fwidth(hh) > 0.) { float kh = 1. - smoothstep(.0015, .006, pinPx); vec3 pp = -vViewPosition; normal = pinRelevo(normal, pp, hh*kh, faceDirection);
    #ifdef USE_CLEARCOAT
      clearcoatNormal = pinRelevo(clearcoatNormal, pp, hh*kh, faceDirection);
    #endif
  }
  if (ag.w > .001) { vec3 g = normalMatrix * (ag.xyz * uEixos) ; g = nOk(g + 1e-6) * length(ag.xyz);
    #ifdef USE_CLEARCOAT
      clearcoatNormal = nOk(clearcoatNormal + g);
    #endif
    normal = nOk(normal - g * .35); diffuseColor.rgb *= 1. - .16*ag.w; } // a gota também é lente: a tinta embaixo escurece e desloca
  #ifdef PIN_BORDA
  // beira da chapa: a quina de 1 mm pegava o céu e virava tracinho claro. Fio escuro de uns 3,5 mm de cada lado; quando o ponto da tela é maior que isso, o fio fica mais fraco em vez de mais grosso
  { float px = max(fwidth(vBorda), 1e-5), lb = max(.0032, px*1.5), forca = min(1., .0085/(px*1.5 + .0052)), fr = (1. - smoothstep(0., lb, vBorda))*forca; diffuseColor.rgb *= 1. - .78*fr; pinVerniz *= 1. - .95*fr; pinF0 *= 1. - .9*fr; roughnessFactor = mix(roughnessFactor, .95, fr); }
  #endif
}
`;

let _cache = {};
/** Carrega as 5 texturas da pintura. base: URL desta pasta. longe: usa a versão 512. */
export function texturasPintura(base = './', { longe = false, anisotropia = 8 } = {}) {
  const ch = base + longe; if (_cache[ch]) return _cache[ch]; const L = new THREE.TextureLoader(), d = base + (longe ? '512/' : ''), esperas = [];
  const t = (u) => { let ok; esperas.push(new Promise(r => ok = r)); const x = L.load(d + u, ok, undefined, () => { console.error('pintura: falhou ' + u); ok(); }); x.wrapS = x.wrapT = THREE.RepeatWrapping; x.colorSpace = THREE.NoColorSpace; x.anisotropy = anisotropia; return x; };
  const o = { tFlocos: t('pintura/flocos.webp'), tCasca: t('pintura/casca.webp'), tMa: t('mascara/mascaras_a.webp'), tMb: t('mascara/mascaras_b.webp'), tMc: t('mascara/mascaras_c.webp'), tFe: t('metal/ferrugem_cor.webp') }; o.tFe.colorSpace = THREE.SRGBColorSpace;
  o.pronto = Promise.all(esperas); return _cache[ch] = o;
}
/**
 * criaPintura({ tipo, cor, cor2, ... }, texturasPintura(base))
 * tipo: solida | metalica | perolizada | fosca | vinil. cor/cor2: qualquer THREE.ColorRepresentation (cor2 = cor de borda da perolizada).
 * 0 a 1: sujeira, poeira, barro, risco, pingo, pano, ferrugem, queimado, lascado. Mude depois em mat.userData.pintura.<nome>.value
 * eixo: para onde fica o "cima": 'y' (GLB) ou 'z' (malha crua do hatch.py). frente: 'z' (GLB da casa, padrão) ou 'x' (eixos do jogo do dev). chao: altura do chão no objeto. rodas: [x1,y1,x2,y2] e raioRoda para o barro.
 * borda: true se a geometria tem o atributo 'borda' = distância em metros até a beira da peça (vesteCarro calcula com medeBorda): sujeira junta na fresta e a ferrugem nasce na quina.
 * pelicula: { tex, dados?, ext?, camada?, tom? } de pelicula.js (montaPeliculas): arte de frota. Troque de carro em mat.userData.pintura.pelicula.value = camada (0 = sem).
 * leve: true tira o código de sujeira e desgaste (carro de longe).
 */
export const PADRAO = {};      // o que toda pintura nova recebe (o jogo põe aqui a película de frota)
export function criaPintura(o = {}, tex) {
  o = { ...PADRAO, ...o };
  const T = { ...TIPOS[o.tipo || 'solida'], ...o }; const m = new THREE.MeshPhysicalMaterial({
    color: o.cor ?? 0x9d0f12, metalness: T.metal, roughness: T.rug, specularIntensity: T.espec ?? 1, clearcoat: T.verniz, clearcoatRoughness: T.vernizRug, envMapIntensity: o.envMapIntensity ?? 1, side: o.side ?? THREE.FrontSide });
  const C = (c) => ({ value: new THREE.Color(c) }), F = (v) => ({ value: v });
  const E = new THREE.Matrix3(); if (o.eixo === 'z') E.set(1,0,0, 0,0,1, 0,-1,0); else if ((o.frente || 'z') === 'z') E.set(0,0,1, 0,1,0, -1,0,0);
  const r = o.rodas || [1.225, .29, -1.235, .29];
  const u = { uPeca: { value: new THREE.Matrix4() }, uEixos: { value: E }, tFlocos: F(tex.tFlocos), tCasca: F(tex.tCasca), tMa: F(tex.tMa), tMb: F(tex.tMb), tMc: F(tex.tMc), tFe: F(tex.tFe),
    uCor2: C(o.cor2 ?? 0xcfd9ea), uCorSuj: C(o.corSujeira ?? 0x5d564c), uCorPo: C(o.corPoeira ?? 0x9b9082), uCorBarro: C(o.corBarro ?? 0x625142), uCorFundo: C(o.corFundo ?? 0x9a9b98),
    uRodas: { value: new THREE.Vector4(...r) }, uRaioRoda: F(o.raioRoda ?? .33), uChao: F(o.chao ?? 0),
    uFloco: F(T.floco), uFlop: F(T.flop), uPerola: F(T.perola || 0), uCasca: F(T.casca), uEscFloco: F(o.escalaFloco ?? 1),
    uSujeira: F(o.sujeira ?? 0), uPoeira: F(o.poeira ?? 0), uBarro: F(o.barro ?? 0), uRisco: F(o.risco ?? 0), uPingo: F(o.pingo ?? 0), uPano: F(o.pano ?? 0), uFerrugem: F(o.ferrugem ?? 0), uQueimado: F(o.queimado ?? 0), uLascado: F(o.lascado ?? 0), ...agua };
  if (o.pelicula) { const q = o.pelicula, v = (x) => x && x.isTexture ? F(x) : x; u.tPele = v(q.tPele || q.tex); u.uPelE = q.uPelE || { value: Array.from({ length: 8 }, () => new THREE.Vector4(...(q.ext || [-2.396, 2.346, 1.431, 1.05]))) }; u.uPelicula = F(q.camada ?? 0); u.uPeleTom = F(q.tom ?? .9); if (q.dados) { u.tPeleD = v(q.dados); u.uVolta = F(0); } }
  liga(m, u, o); const pub = {}; for (const k in u) if (/^u[A-Z]/.test(k)) pub[k[1].toLowerCase() + k.slice(2)] = u[k]; m.userData.pintura = pub; m.userData._pin = [u, o]; return m;
}
function liga(m, u, o) {
  m.defines = { ...m.defines }; if (!o.leve) { m.defines.PIN_SUJEIRA = ''; m.defines.PIN_DESGASTE = ''; } if (o.pelicula) m.defines.PIN_PELE = ''; if (o.pelicula && o.pelicula.dados) m.defines.PIN_PELE_D = ''; if (o.borda) m.defines.PIN_BORDA = ''; else delete m.defines.PIN_BORDA; if (o.golpes) m.defines.PIN_GOLPE = ''; else delete m.defines.PIN_GOLPE;
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\n' + SEGURO + PARS_V).replace('#include <begin_vertex>', '#include <begin_vertex>\nvPin = uEixos * (uPeca * vec4(position, 1.)).xyz; vNin = uEixos * nOk(mat3(uPeca) * normal);\n#ifdef PIN_BORDA\nvBorda = borda;\n#endif\n#ifdef PIN_GOLPE\nvGolpe = dTinta;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + PARS_F)
      .replace('#include <clearcoat_normal_fragment_maps>', '#include <clearcoat_normal_fragment_maps>\n' + CORPO)
      .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\n#ifdef USE_CLEARCOAT\nmaterial.clearcoat = clamp(pinVerniz, 0., 1.); material.clearcoatRoughness = clamp(pinVernizRug, .0525, 1.); material.clearcoatF0 = vec3(pinF0);\n#endif');
  };
  m.customProgramCacheKey = () => 'pintura2' + (o.leve ? 'L' : '') + (o.borda ? 'B' : '') + (o.golpes ? 'G' : '') + (o.pelicula ? o.pelicula.dados ? 'PD' : 'P' : '');
}
/**
 * vestePintura(raiz, material, nome='pintura'): troca em todas as peças da raiz o material com esse nome. Guarda, por peça, a posição de REPOUSO dentro do carro
 * (o GLB vem compactado e a origem do nó é o centro da caixa): sujeira e flocos continuam de uma peça para a outra e não escorregam quando a peça solta.
 * Os controles seguem juntos: mexer em material.userData.pintura.sujeira.value muda o carro inteiro. O programa de vídeo é um só.
 */
export function vestePintura(raiz, material, nome = 'pintura') {
  raiz.updateMatrixWorld(true); const inv = raiz.matrixWorld.clone().invert(), [u, o] = material.userData._pin, n = [];
  raiz.traverse((x) => { if (!x.isMesh || x.material.name !== nome) return; const ud = material.userData; material.userData = {}; const m = material.clone(); material.userData = ud; m.name = nome; m.userData.pintura = ud.pintura;
    liga(m, { ...u, uPeca: { value: inv.clone().multiply(x.matrixWorld) } }, { ...o, borda: !!x.geometry.attributes.borda, golpes: !!x.geometry.attributes.dTinta }); x.material = m; n.push(x); }); return n;
}
/** Pintura pelo nome da lista CORES. */
export const pinturaDaRua = (nome, tex, extra = {}) => criaPintura({ tipo: CORES[nome][0], cor: CORES[nome][1], cor2: CORES[nome][2], ...extra }, tex);
