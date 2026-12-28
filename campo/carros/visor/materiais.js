// materiais.js: monta os materiais dos carros pelo NOME (campo/carros/LEIA.md) e já deixa neles os ganchos do dano.
//   const mats = criaMateriais({ cor: '#7a0d0b' });   mats.get('pintura', { peca: 'capo', dano: true })
//   await mats.texturas('../texturas/');              // veste com as texturas do artista de materiais (indice.json)
// Três famílias:
//   criaMateriais()  um material por nome: carro do jogador e carros a poucos metros
//   materialUnico()  tudo num material só, por atributo de vértice: um desenho por malha, para trânsito instanciado
//   tabela()         os números crus, para quem quiser montar de outro jeito
import * as THREE from 'three';
import { COMUM, NORMAL as FRAG_NORMAL, TINTA as FRAG_TINTA, APLICA as FRAG_TINTA_APLICA, VIDRO_COMUM as FRAG_VIDRO_COMUM, VIDRO_N as FRAG_VIDRO_N, VIDRO as FRAG_VIDRO } from './chapa.js';

const c = (r, g, b) => [r, g, b];
// cor em espaço linear (os mesmos números do ateliê, foto.py). r rugosidade, m metal, v verniz, env força do reflexo, base = o que há debaixo da tinta (metal | plastico)
export const TABELA = {
  pintura:      { cor: c(.42, .012, .010), r: .42, m: 0, v: 1, vr: .025, env: 1.0, tinta: 1 },
  cromado:      { cor: c(.80, .81, .83), r: .08, m: 1 },
  refletor:     { cor: c(.90, .91, .93), r: .14, m: 1, env: .9 },
  farol_fundo:  { cor: c(.10, .10, .11), r: .35, m: .3 },
  bulbo:        { cor: c(.85, .85, .82), r: .05, m: 0, luz: 1 },
  ambar:        { cor: c(.95, .28, .01), r: .12, m: 0, luz: 1 },
  aro:          { cor: c(.62, .63, .65), r: .26, m: .9, v: .6 },
  aro_escuro:   { cor: c(.10, .10, .105), r: .4, m: .6 },
  calota:       { cor: c(.55, .56, .58), r: .32, m: .75, v: .5, base: 'plastico' },
  miolo:        { cor: c(.30, .30, .31), r: .4, m: .6 },
  disco:        { cor: c(.42, .41, .40), r: .32, m: 1 },
  tambor:       { cor: c(.10, .095, .09), r: .7, m: .5 },
  pinca:        { cor: c(.16, .155, .15), r: .55, m: .6 },
  pneu:         { cor: c(.018, .018, .019), r: .72, m: 0 },
  banda:        { cor: c(.022, .022, .022), r: .86, m: 0 },
  pneu_lado:    { cor: c(.018, .018, .019), r: .68, m: 0 },
  borracha:     { cor: c(.012, .012, .012), r: .55, m: 0, env: .6 },
  plastico:     { cor: c(.022, .022, .023), r: .58, m: 0, base: 'plastico' },
  preto:        { cor: c(.010, .010, .010), r: .75, m: 0, env: .5 },
  preto_liso:   { cor: c(.012, .012, .013), r: .16, m: 0 },
  serigrafia:   { cor: c(.006, .006, .007), r: .10, m: 0 },
  espelho:      { cor: c(.92, .93, .95), r: .015, m: 1 },
  placa:        { cor: c(.82, .83, .84), r: .35, m: 0, base: 'metal' },
  marca:        { cor: c(.80, .80, .78), r: .5, m: 0, luzPainel: .5 },
  ponteiro:     { cor: c(.85, .10, .04), r: .4, m: 0, luzPainel: 1 },
  mostrador:    { cor: c(.012, .012, .014), r: .35, m: 0 },
  tela:         { cor: c(.02, .05, .07), r: .12, m: 0, luzPainel: .8 },
  painel:       { cor: c(.035, .035, .038), r: .66, m: 0, dentro: 1 },
  painel_claro: { cor: c(.20, .195, .185), r: .68, m: 0, dentro: 1 },
  tecido:       { cor: c(.060, .062, .070), r: .96, m: 0, dentro: 1, pelo: .4 },
  tecido2:      { cor: c(.115, .12, .135), r: .96, m: 0, dentro: 1, pelo: .4 },
  forro:        { cor: c(.34, .33, .31), r: .95, m: 0, dentro: 1 },
  carpete:      { cor: c(.022, .022, .024), r: .98, m: 0, dentro: 1 },
  couro:        { cor: c(.030, .030, .032), r: .48, m: 0, dentro: 1 },
  aco:          { cor: c(.42, .42, .43), r: .42, m: .9 },
  cinza:        { cor: c(.20, .20, .205), r: .5, m: 0 },
  motor_bloco:  { cor: c(.17, .165, .16), r: .62, m: .7 },
  motor_tampa:  { cor: c(.52, .52, .53), r: .42, m: .85 },
  radiador:     { cor: c(.30, .30, .31), r: .5, m: .8 },
  escape:       { cor: c(.24, .20, .17), r: .6, m: .8 },
  bateria_polo: { cor: c(.30, .30, .31), r: .55, m: .9 },
  reservatorio: { cor: c(.62, .58, .47), r: .38, m: 0, base: 'plastico' },
  pintura_fosca: { cor: c(.30, .012, .010), r: .55, m: 0, tinta: 1, fosca: 1 },
  vidro:        { cor: c(.012, .020, .018), r: .02, m: 0, vidro: .30, env: 1.35 },
  lente:        { cor: c(.55, .57, .60), r: .03, m: 0, vidro: .07, env: 1.3, lente: 1 },
  lente_grossa: { cor: c(.70, .72, .75), r: .04, m: 0, vidro: .16, env: 1.3, lente: 1 },
  lente_re:     { cor: c(.95, .45, .10), r: .06, m: 0, vidro: .45, env: 1.2, lente: 1 },
  lanterna:     { cor: c(.55, .004, .006), r: .05, m: 0, vidro: .66, env: 1.2, lente: 1 },
};
export const tabela = () => TABELA;
export const TRANSPARENTES = Object.keys(TABELA).filter((k) => TABELA[k].vidro);
// tintas que se vê na rua em São Paulo: branco, prata, preto e cinza são mais de três quartos da frota. floco 0 = sólida, 1 = metálica
export const CORES = { 'Vermelho sólido': ['#ab1a18', 0], 'Branco sólido': ['#e9e9e4', 0], 'Prata': ['#a9adb0', 1], 'Preto': ['#0b0b0d', .35], 'Cinza grafite': ['#3f444a', 1], 'Azul noite': ['#12264d', 1], 'Vermelho perolado': ['#6d0a12', .8], 'Marrom': ['#3a2a21', .9], 'Verde musgo': ['#26362a', .8], 'Bege táxi': ['#b7a27c', .4], 'Amarelo': ['#e0a800', 0] };

const RUIDO = /* glsl */`
  float hC(vec3 p){ p = fract(p*vec3(.1031,.1030,.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y)*p.z); }
  vec3 hC3(vec3 p){ p = fract(p*vec3(.1031,.1030,.0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx)*p.zyx); }
  float nC(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(mix(hC(i), hC(i+vec3(1,0,0)), f.x), mix(hC(i+vec3(0,1,0)), hC(i+vec3(1,1,0)), f.x), f.y), mix(mix(hC(i+vec3(0,0,1)), hC(i+vec3(1,0,1)), f.x), mix(hC(i+vec3(0,1,1)), hC(i+vec3(1,1,1)), f.x), f.y), f.z); }`;
// atributos do dano, escritos por dano.js (só existem na malha própria do carro batido):
//   aRep  posição de repouso + estrago da tinta (w): a posição de repouso mantém riscos e flocos grudados na chapa quando ela dobra
//   aDan  x = raspado 0..1, y = amassado 0..1 (quanto a chapa enrugou), z = fuligem, w = distância até a borda (só vidro, em m)
//   aRis  direção do risco no espaço do carro
const VERT_COMUM = /* glsl */`
  #ifdef DANO
    attribute vec4 aRep; attribute vec4 aDan; attribute vec3 aRis; varying vec4 vDan; varying vec3 vRis; varying float vEst;
  #endif
  varying vec3 vRep; varying vec3 vNl;
  #ifdef PNEU
    uniform vec4 uRoda; uniform float uGiro, uMurcho;
  #endif`;
const VERT = /* glsl */`
  #ifdef DANO
    vRep = aRep.xyz; vEst = aRep.w; vDan = aDan; vRis = aRis;
  #else
    vRep = position;
  #endif
  vNl = normal;
  #ifdef PNEU
  { vec2 q = transformed.yz - uRoda.yz; float cg = cos(uGiro), sg = sin(uGiro); q = vec2(cg*q.x - sg*q.y, sg*q.x + cg*q.y); float ch = -uRoda.w*(1. - .17*uMurcho), alt = smoothstep(0., -uRoda.w, q.x)*uMurcho;      // pneu murcho: a banda assenta no chão e o flanco dobra para fora
    float d = max(0., ch - q.x); q.x = max(q.x, ch); transformed.x += sign(transformed.x - uRoda.x)*(alt*.018 + d*.5)*smoothstep(uRoda.w*.55, uRoda.w*.75, length(q)); q.y *= 1. + d*.6; transformed.yz = uRoda.yz + vec2(cg*q.x + sg*q.y, -sg*q.x + cg*q.y); }
  #endif`;
const FRAG_COMUM = /* glsl */`
  #ifdef DANO
    varying vec4 vDan; varying vec3 vRis; varying float vEst; uniform vec4 uFuro[12]; uniform int uNF; uniform vec4 uQueima, uCarv, uCarvB, uCarvR, uCarvP; float dQueima = 0., dCinza = 0.; float dFuro = 0., dSemV = 0., dFundo = 0., dNu = 0., dVinco = 0.;
  #endif
  uniform mat3 normalMatrix; varying vec3 vRep; varying vec3 vNl;` + RUIDO + COMUM;
const AVESSO = `if (!gl_FrontFacing){\n#ifdef USE_CLEARCOAT\n material.clearcoat = 0.;\n#endif\n material.diffuseColor *= .38; material.roughness = .7; material.specularColor *= .6; }\n`;
// vidro: opaco no rasante, claro de frente, reflexo por cima sem segunda passada (nada de transmission, que redesenha a cena inteira).
// uTrin[i] = xyz do ponto da pancada, w = força. uEst: x = 0 inteiro, 1 trincado, 2 estilhaçado; y = 1 laminado (para-brisa, teia) ou 0 temperado (vira farelo)
// os trechos de shader, para completo.js montar o carro de três desenhos com a mesma cara
export const GLSL = { VERT_COMUM, VERT, FRAG_COMUM, NORMAL: FRAG_NORMAL, TINTA: FRAG_TINTA, APLICA: FRAG_TINTA_APLICA, VIDRO_COMUM: FRAG_VIDRO_COMUM, VIDRO_N: FRAG_VIDRO_N, VIDRO: FRAG_VIDRO };
// que textura veste cada material (nomes de campo/carros/texturas/indice.json). Troque aqui, ou em criaMateriais({ veste: {...} }), para outra época ou carro gasto
export const VESTE_PADRAO = { tecido: { t: 'tecido/malha_preta' }, tecido2: { t: 'tecido/pontilhado' }, painel: { t: 'plastico/painel_areia' }, painel_claro: { t: 'plastico/painel_areia', cor: [5.6, 5.4, 5.1] }, couro: { t: 'tecido/couro_liso' }, forro: { t: 'tecido/forro' }, carpete: { t: 'tecido/carpete' }, plastico: { t: 'plastico/parachoque_novo' }, preto_liso: { t: 'plastico/preto_brilhante' }, borracha: { t: 'plastico/borracha' },
  aro: { t: 'metal/liga' }, calota: { t: 'metal/liga', cor: [.86, .86, .88], metal: .75 }, tambor: { t: 'metal/fundido' }, pinca: { t: 'metal/fundido' }, pneu: { t: 'pneu/lateral_185_60_r15_novo', uv: 1 }, pneu_lado: { t: 'pneu/lateral_185_60_r15_novo', uv: 1 }, banda: { t: 'pneu/banda_comum_novo', uv: 1 }, disco: { t: 'metal/disco_riscado', uv: 1 }, aco: { t: 'metal/roda_aco' }, motor_bloco: { t: 'metal/fundido' }, motor_tampa: { t: 'cofre/aluminio' }, radiador: { t: 'cofre/radiador' }, escape: { t: 'cofre/escape' } };
const TRI_COMUM = `
  uniform sampler2D tC, tN, tO; uniform vec2 uM; vec3 tW; vec2 tA, tB, tD; vec3 trS(sampler2D t){ return texture2D(t, tA).rgb*tW.x + texture2D(t, tB).rgb*tW.y + texture2D(t, tD).rgb*tW.z; } vec2 trI(vec2 c){ vec3 n = texture2D(tN, c).rgb*2. - 1.; return n.xy/max(n.z, .25); }`;
export function criaMateriais(op = {}){ const VESTE = { ...VESTE_PADRAO, ...op.veste };
  const U = { uCor: { value: new THREE.Color(op.cor || '#ab1a18') }, uFloco: { value: op.floco ?? 0 }, uMolhado: { value: 0 }, uFuro: { value: Array.from({ length: 12 }, () => new THREE.Vector4()) }, uNF: { value: 0 }, uBala: { value: Array.from({ length: 8 }, () => new THREE.Vector4()) }, uNB: { value: 0 }, uQueima: { value: new THREE.Vector4() } }, cache = new Map(), tex = new Map(), todos = [];
  function faz(nome, { peca = '', dano = false, proprio = false, pneu = null } = {}){
    const t = TABELA[nome] || (console.warn('material sem ficha:', nome), { cor: [.5, 0, .5], r: .5, m: 0 }), plast = t.base === 'plastico' || /parachoque|retrovisor|calota|grade/.test(peca);
    const chave = nome + (dano ? '|d' : '') + (t.tinta && plast ? '|p' : ''); if (!proprio && cache.has(chave)) return cache.get(chave);
    const fisico = !!(t.v || t.vidro || t.pelo), m = fisico ? new THREE.MeshPhysicalMaterial() : new THREE.MeshStandardMaterial();
    m.name = nome; m.color.setRGB(...t.cor, THREE.LinearSRGBColorSpace); m.roughness = t.r; m.metalness = t.m; m.envMapIntensity = t.env ?? (t.dentro ? .55 : 1); m.userData.ficha = t; m.defines = { ...m.defines, DUREZA: plast ? '.15' : '1.' };
    if (t.v){ m.clearcoat = t.v; m.clearcoatRoughness = t.vr ?? .08; } if (t.pelo){ m.sheen = t.pelo; m.sheenRoughness = .6; m.sheenColor.setRGB(.3, .3, .32); }
    if (!t.vidro) m.side = THREE.DoubleSide; if (dano) m.defines.DANO = 1; if (!plast && (t.tinta || t.m > .3)) m.defines.CHAPA = 1; if (/^(pneu|banda|pneu_lado|borracha)$/.test(nome)) m.defines.BORRACHA = 1;
    const Um = {}; m.userData.U = Um; if (pneu){ m.defines.PNEU = 1; Um.uRoda = { value: new THREE.Vector4(pneu.x, pneu.y, pneu.z, pneu.raio) }; Um.uGiro = { value: 0 }; Um.uMurcho = { value: 0 }; }
    if (t.luz){ m.emissive.copy(m.color); m.emissiveIntensity = 0; }
    if (t.luzPainel){ m.emissive.copy(m.color); m.emissiveIntensity = 0; }
    if (t.vidro){ m.transparent = true; m.depthWrite = false; m.side = t.lente ? THREE.FrontSide : THREE.DoubleSide; m.specularIntensity = 1; m.ior = 1.52; Um.uTrin = { value: [0, 1, 2, 3].map(() => new THREE.Vector4()) }; Um.uEst = { value: new THREE.Vector4() }; Um.uMinA = { value: t.vidro }; if (t.lente){ m.emissive.copy(m.color); m.emissiveIntensity = 0; } }
    m.onBeforeCompile = (s) => { Object.assign(s.uniforms, U, Um);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>' + VERT_COMUM).replace('#include <begin_vertex>', '#include <begin_vertex>' + VERT);
      let f = s.fragmentShader.replace('#include <common>', '#include <common>' + FRAG_COMUM + (t.tinta ? '\n uniform vec3 uCor; uniform float uFloco;' : '') + (t.vidro ? FRAG_VIDRO_COMUM : ''));
      f = f.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (t.vidro ? FRAG_VIDRO_N : FRAG_NORMAL + FRAG_TINTA) + (t.tinta ? `
        { float pxF = length(fwidth(vRep)), perto = smoothstep(.0016, .0003, pxF);                        // floco de alumínio: brilha só de perto; de longe entra na conta do metal
          if (uFloco > .01){ vec3 f1 = hC3(floor(vRep*1500.)) - .5, f2 = hC3(floor(vRep*3400.)) - .5; normal = normalize(normal + (f1 + f2*.6)*.24*uFloco*perto); } }` : ''));
      if (t.tinta){
        f = f.replace('#include <color_fragment>', `#include <color_fragment>
          diffuseColor.rgb = uCor; { float vis = abs(dot(normalize(vViewPosition), normalize(vNormal))); diffuseColor.rgb *= mix(1., mix(.55, 1.18, vis), uFloco*.8); }                         // a tinta metálica escurece de lado (flop)
          `).replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n metalnessFactor = .62*uFloco; roughnessFactor = mix(.5, .34, uFloco);')
          .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
          #ifdef USE_CLEARCOAT
            #ifdef DANO
              if (vDan.x + vDan.y + vEst > .01) clearcoatNormal = normal;
            #endif
            { float px = length(fwidth(vRep)), pt = smoothstep(.003, .0006, px); vec3 q = vRep*420.; float a0 = nC(q); clearcoatNormal = normalize(clearcoatNormal + normalMatrix*(vec3(nC(q + vec3(.5,0,0)), nC(q + vec3(0,.5,0)), nC(q + vec3(0,0,.5))) - a0)*.010*pt); }        // casca de laranja
          #endif`); }
      if (m.defines.TRI) f = f.replace('#include <common>', '#include <common>' + TRI_COMUM).replace('#include <map_fragment>', 'tW = pow(abs(normalize(vNl)), vec3(8.)); tW /= tW.x + tW.y + tW.z; tA = vRep.zy*uM; tB = vRep.xz*uM + vec2(.41, .17); tD = vRep.xy*uM + vec2(.23, 0.); diffuseColor.rgb *= trS(tC); vec3 tOrm = trS(tO);')
        .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(roughness*tOrm.g, 0., 1.);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = metalness*tOrm.b;').replace('#include <aomap_fragment>', '{ float ao = mix(1., tOrm.r, .8); reflectedLight.indirectDiffuse *= ao; reflectedLight.indirectSpecular *= mix(1., ao, .7); }')
        .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n { vec2 a = trI(tA), b = trI(tB), d = trI(tD); vec3 q = vec3(0., a.y, a.x)*tW.x + vec3(b.x, 0., b.y)*tW.y + vec3(d.x, d.y, 0.)*tW.z; normal = normalize(normal + normalize(normalMatrix*q + 1e-6)*length(q)); }');
      if (!t.vidro) f = f.replace('#include <lights_physical_fragment>', '\n#include <lights_physical_fragment>\n' + (t.tinta ? AVESSO : '') + FRAG_TINTA_APLICA);
      else f = f.replace('#include <opaque_fragment>', '#include <opaque_fragment>\n float luzV = dot(reflectedLight.indirectDiffuse + reflectedLight.directDiffuse, vec3(.33))*6.;' + FRAG_VIDRO);
      s.fragmentShader = f; };
    m.customProgramCacheKey = () => ['carro6', t.tinta ? 't' : t.vidro ? 'v' : 'c', JSON.stringify(m.defines)].join('|');
    poeTex(nome, m); if (!proprio) cache.set(chave, m); todos.push(m); return m;
  }
  // texturas do ateliê (campo/carros/texturas, do artista de materiais): lê indice.json e veste pelo nome. Sem a pasta, fica a cor lisa.
  // Superfície sem direção entra triplanar em metros, pela posição de REPOUSO (vRep): quando a chapa dobra, a textura dobra junto. Pneu e disco usam o UV
  let ind = null, baseT = ''; const TL = new THREE.TextureLoader(), abre = (n, s, rep = true) => { const k = n + '_' + s; if (tex.has(k)) return tex.get(k); const x = TL.load(baseT + k + '.webp'); x.colorSpace = s === 'cor' ? THREE.SRGBColorSpace : THREE.NoColorSpace; x.wrapS = x.wrapT = rep ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; x.anisotropy = 8; tex.set(k, x); return x; };
  function poeTex(nome, m){ const d = ind && VESTE[nome]; if (!d || !ind[d.t]) return; const f = (s) => abre(d.t, s);
    if (d.uv){ m.map = f('cor'); m.normalMap = f('normal'); m.roughnessMap = m.metalnessMap = f('orm'); m.roughness = m.metalness = 1; m.color.set(1, 1, 1); m.userData.escala = 1; }
    else { const M = ind[d.t].metros; m.defines.TRI = 1; m.roughness = m.metalness = 1; if (d.metal !== undefined) m.metalness = d.metal; m.color.setRGB(...(d.cor || [1, 1, 1]), THREE.LinearSRGBColorSpace); Object.assign(m.userData.U, { tC: { value: f('cor') }, tN: { value: f('normal') }, tO: { value: f('orm') }, uM: { value: new THREE.Vector2(1 / M[0], 1 / M[1]) } }); } m.needsUpdate = true; }
  async function texturas(base = '../texturas/'){ const r = await fetch(base + 'indice.json').catch(() => null); if (!r || !r.ok) return []; ind = await r.json(); baseT = base; const v = []; for (const m of todos){ poeTex(m.name, m); } for (const n in VESTE) if (ind[VESTE[n].t]) v.push(n); return v; }
  return { get: faz, U, texturas, todos, pinta(cor, floco){ U.uCor.value.set(cor); if (floco !== undefined) U.uFloco.value = floco; }, libera(){ for (const m of todos) m.dispose(); } };
}

// ---------- um material para o carro inteiro (trânsito): cada vértice traz a sua ficha
// atributos: color (cor linear), aMat = (rugosidade, metal, verniz, classe). classe: 0 comum, 1 pintura, 2 vidro, 3 farol, 4 lanterna, 5 seta, 6 ré. aInst (por carro) = (freio, faróis, seta esq/dir -1..1, floco)
export const CLASSE = { pintura: 1, vidro: 2, serigrafia: 2, bulbo: 3, lente: 3, refletor: 3, lanterna: 4, ambar: 5, lente_re: 6 };
export function fichaVertice(nome, peca = ''){ const t = TABELA[nome] || TABELA.preto; let k = CLASSE[nome] || 0; if (nome === 'refletor' && !/farol/.test(peca)) k = 0; if (nome === 'bulbo' && /lanterna/.test(peca)) k = 4; return { cor: t.vidro && k === 2 ? [.010, .013, .013] : t.cor, mat: [t.r, t.m, t.tinta ? 1 : 0, k] }; }
export const MAX_PECAS = 48;      // peças por carro no material único com dano
export function materialUnico({ dano = false, instanciado = true } = {}){
  const m = new THREE.MeshPhysicalMaterial({ vertexColors: true, clearcoat: 1, clearcoatRoughness: .03, roughness: 1, metalness: 1, side: THREE.DoubleSide }); m.name = 'carro_unico'; m.defines = { ...m.defines, DUREZA: '1.', CHAPA: 1 }; if (dano) m.defines.DANO = 1; if (instanciado) m.defines.INST = 1;
  const Um = m.userData.U = { uCor: { value: new THREE.Color('#ab1a18') }, uInst: { value: new THREE.Vector4(0, 0, 0, 0) } }; if (dano){ Um.uPecas = { value: Array.from({ length: MAX_PECAS }, () => new THREE.Matrix4()) }; Um.uEstP = { value: new Float32Array(MAX_PECAS) }; } const PC = dano ? `attribute float aPeca; uniform mat4 uPecas[${MAX_PECAS}]; uniform float uEstP[${MAX_PECAS}]; varying float vEstP;\n` : '', PM = dano ? '\n transformed = (uPecas[int(aPeca + .5)]*vec4(transformed, 1.)).xyz; vEstP = uEstP[int(aPeca + .5)];' : '';
  if (dano){ const dp = m.userData.sombra = new THREE.MeshDepthMaterial({ depthPacking: THREE.RGBADepthPacking, side: THREE.DoubleSide }); dp.onBeforeCompile = (s) => { s.uniforms.uPecas = Um.uPecas; s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n attribute float aPeca; uniform mat4 uPecas[${MAX_PECAS}];`).replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed = (uPecas[int(aPeca + .5)]*vec4(transformed, 1.)).xyz;'); }; }
  m.onBeforeCompile = (s) => { Object.assign(s.uniforms, Um);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>' + VERT_COMUM + `
      attribute vec4 aMat; varying vec4 vMat; varying vec4 vInst; varying vec3 vCorI;
      #ifdef INST
        attribute vec4 aInst;
      #else
        uniform vec4 uInst;
      #endif
      uniform vec3 uCor;\n` + PC).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>' + (dano ? '\n objectNormal = mat3(uPecas[int(aPeca + .5)])*objectNormal;' : '')).replace('#include <begin_vertex>', '#include <begin_vertex>' + VERT + PM + `
      vMat = aMat;
      #ifdef INST
        vInst = aInst;
      #else
        vInst = uInst;
      #endif`).replace('#include <color_vertex>', `
      vColor = color; vCorI = uCor;
      #ifdef USE_INSTANCING_COLOR
        vCorI = instanceColor.xyz;
      #endif`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>' + FRAG_COMUM + (dano ? '\n varying float vEstP;' : '') + '\n varying vec4 vMat; varying vec4 vInst; varying vec3 vCorI;')
      .replace('#include <color_fragment>', (dano ? 'if (abs(vMat.w - 2.) < .5 && vEstP > 1.5 && vDan.w > .012 + .05*pow(nC(vRep*30.), 3.)) discard;\n' : '') + 'bool pin = abs(vMat.w - 1.) < .5; diffuseColor.rgb = pin ? vCorI : vColor; if (pin){ float vis = abs(dot(normalize(vViewPosition), normalize(vNormal))); diffuseColor.rgb *= mix(1., mix(.55, 1.18, vis), vInst.w*.8); }')
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = pin ? mix(.5, .34, vInst.w) : vMat.x;').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = pin ? .62*vInst.w : vMat.y;')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + FRAG_NORMAL + FRAG_TINTA)
      .replace('#include <emissivemap_fragment>', '\n{ float k = floor(vMat.w + .5);' + (dano ? ' if (vEstP > .5 && k > 2.) k = 0.;' : '') + ' if (k == 3.) totalEmissiveRadiance += vec3(1., .95, .85)*2.6*vInst.y; else if (k == 4.) totalEmissiveRadiance += vec3(1., .03, .015)*(.45*vInst.y + 2.2*vInst.x); else if (k == 5.) totalEmissiveRadiance += vec3(1., .33, .02)*3.*step(.5, vInst.z*sign(vRep.x)); }')
      .replace('#include <lights_physical_fragment>', '\n#include <lights_physical_fragment>\n' + (dano ? ' if (abs(vMat.w - 2.) < .5 && vEstP > .5){ float tv = smoothstep(.55, .75, nC(vRep*vec3(60.)))*.6; material.diffuseColor = mix(material.diffuseColor, vec3(.5, .55, .55), .25 + tv); material.roughness = .4; }\n' : '') + ' #ifdef USE_CLEARCOAT\n if (!pin || !gl_FrontFacing) material.clearcoat = 0.; if (!gl_FrontFacing) material.diffuseColor *= .38;\n #endif\n' + FRAG_TINTA_APLICA); };
  m.customProgramCacheKey = () => 'unico3|' + JSON.stringify(m.defines); return m;
}
