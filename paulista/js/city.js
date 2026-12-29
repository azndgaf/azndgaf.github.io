// A cidade: fachadas com salas simuladas atrás do vidro, marcos da Paulista, árvores, mobiliário urbano e horizonte.
import { THREE, R, pick, cv, tx, L, STREETS, PARK, MASP, POIS, BANCAS, METRO, BUS, inStreet, NOISE, LAMP, LEDG, FOGU, U, ENVU, bakeParkMap, nightGlows, nightEmis, std, glow, G, boxes, trees, stops, lamps, add, box, cyl, halo, vendedores, XS, comSemente, MUNDO, halos } from './shared.js?v=72';
import { OSM } from './osm.js?v=72';
import { QUADRAS, TIPO_COD } from './quadras.js?v=72';
import { FUNDOS_LESTE } from './osm_leste.js?v=72';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { tex, pbr, hdr, EQUI } from './assets.js?v=72';

/* ---------- letreiros inventados e pichações (atlas desenhado por código) ---------- */
// Marcas fictícias, originais, por categoria (4 por linha): banco, bar/restaurante, farmácia, roupa, loja geral, café/doce, lanchonete, serviços.
// Nome, cor de fundo, cor da marca e símbolo. Nenhuma imita nome, símbolo ou combinação de cores de empresa real.
const BRANDS = [
  ['BANCO GAROA', '#0f6f78', '#f2f6f5', 'drop'], ['BANCO TAMANDUÁ', '#1d3b2a', '#efe6c8', 'hill'], ['COFRE PAULISTA', '#5a1626', '#f1e2c4', 'key'], ['BANCO CAPIVARA', '#5a3a22', '#d7f06a', 'coin'],
  ['BAR DO ZÉ GAROA', '#151515', '#ffb52e', 'glass'], ['PADOCA TRÊS ESPIGAS', '#f3e3c0', '#7a3b12', 'wheat'], ['CANTINA NONNA BRISA', '#12351f', '#f4efe2', 'fork'], ['PF DO ESPIGÃO', '#c7401f', '#fff3d6', 'plate'],
  ['FARMÁCIA PÍLULA DOURADA', '#f6f6f2', '#6a2fb5', 'pill'], ['DROGARIA SARA CURA', '#0c8c86', '#ffffff', 'cross'], ['FARMA JÁ PASSA', '#ff7a1a', '#1c1c1c', 'pill'], ['BOTICA DO TRIANON', '#22304f', '#e8d9a8', 'leaf'],
  ['MALHA FINA', '#111111', '#f2f2f2', 'hanger'], ['ALFAIATARIA TRIANON', '#2b1d16', '#d9b77a', 'needle'], ['MODA GAROA', '#e9e2f5', '#4a2a7a', 'hanger'], ['BRECHÓ DA ESQUINA', '#f2c84b', '#3a1f4f', 'star'],
  ['ALÔ PAULISTA TELECOM', '#0f1c24', '#ff7b5a', 'wave'], ['LIVRARIA TRAÇA FELIZ', '#f5efe0', '#8a2a1c', 'book'], ['ÓTICA QUATRO OLHOS', '#0e2a3a', '#7fe3ff', 'glasses'], ['ELETRO FAÍSCA', '#ffe12e', '#141414', 'bolt'],
  ['CAFÉ PINGADO & CIA', '#3a2418', '#f1dfc2', 'cup'], ['CAFÉ COADO NA HORA', '#efe7d6', '#a8452a', 'cup'], ['DOCERIA QUINDIM', '#ffd23a', '#7a3a0c', 'sun'], ['BOMBOM DA SERRA', '#4a2416', '#f3c9a0', 'heart'],
  ['BURGÃO 1891', '#141414', '#ff5a36', 'burger'], ['X-TUDO PAULISTA', '#ffe9a8', '#1f3a8a', 'burger'], ['PASTEL DO BEXIGA', '#f4f0e6', '#0f7a4a', 'pastel'], ['COXINHA EXPRESS', '#ff8a1f', '#3a1606', 'drop'],
  ['CINE ESPIGÃO', '#12121a', '#ff4fd8', 'reel'], ['ATLETA DE SOFÁ ESPORTES', '#0e1e12', '#c8ff3a', 'ball'], ['LOTÉRICA QUASE LÁ', '#3a1a5c', '#ffe45a', 'clover'], ['PÓ DE ARROZ COSMÉTICOS', '#f7dfe6', '#8a1f4f', 'flower'],
  // mais três por categoria, na mesma ordem das categorias (índice 32 em diante: categoria = (índice - 32) mod 8)
  ['BANCO DO TROCO', '#f1ede2', '#1f4d3a', 'coin'], ['BOTECO SALDO ZERO', '#2a1638', '#ffcf5a', 'glass'], ['DROGARIA ATCHIM', '#e9f6f2', '#c2452f', 'cross'], ['CAMISARIA VÃO LIVRE', '#1a2a44', '#e9e3d2', 'hanger'],
  ['PAPELARIA RASCUNHO', '#fff4c9', '#23408f', 'book'], ['CAFÉ SEM AÇÚCAR', '#1d1d1d', '#e8c9a0', 'cup'], ['ESFIHA ABERTA 24H', '#f6efe2', '#b0461f', 'sun'], ['ACADEMIA SEGUNDA EU COMEÇO', '#101418', '#9dff5a', 'bolt'],
  ['BANCO BOLETO FELIZ', '#2b2f6b', '#ffd9a0', 'star'], ['QUILO & PROSA', '#e7f0dc', '#3a5a1f', 'plate'], ['FARMÁCIA DOR DE COTOVELO', '#3b1f4a', '#ffd0e4', 'heart'], ['BAINHA PRONTA', '#f3ede6', '#b5651d', 'needle'],
  ['SEBO PÁGINA VIRADA', '#3a2a1c', '#e9d7a8', 'book'], ['BRIGADERIA COLHER DE PAU', '#4b2a1a', '#ffd6e0', 'heart'], ['HOT DOG PRENSADÃO', '#1f2f5a', '#ffe9b0', 'pastel'], ['BARBEARIA NAVALHA CEGA', '#141414', '#d8c08a', 'needle'],
  ['BANCO JACARANDÁ', '#4a2b5e', '#f0e6d2', 'leaf'], ["TEMAKERIA PEIXE FORA D'ÁGUA", '#10282e', '#ff9f80', 'drop'], ['FARMÁCIA SANA SANA', '#fdf3d0', '#1f6b5a', 'leaf'], ['MEIA ESTAÇÃO MODAS', '#c9d6c2', '#2a2a2a', 'hanger'],
  ['TUDO A PREÇO DE BANANA', '#16351f', '#ffe14a', 'star'], ['SORVETERIA FRIO NA BARRIGA', '#dff3f6', '#d4477a', 'sun'], ['AÇAÍ DA LADEIRA', '#2c0f3a', '#d7f06a', 'drop'], ['CHAVEIRO ABRE-TE SÉSAMO', '#e8e2d2', '#7a1f1f', 'key'],
];
function icon(g, kind, cx, cy, r, fg, bg){
  g.fillStyle = fg; g.strokeStyle = fg; g.lineWidth = r * .16; g.lineCap = 'round'; g.lineJoin = 'round';
  const C = (x, y, rad) => { g.beginPath(); g.arc(cx + x * r, cy + y * r, rad * r, 0, 6.283); };
  const P = (pts, close = true) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(cx + x * r, cy + y * r) : g.moveTo(cx + x * r, cy + y * r)); if (close) g.closePath(); };
  switch (kind){
    case 'drop': P([[0, -1], [.62, .1], [0, 1], [-.62, .1]]); g.fill(); C(0, .25, .62); g.fill(); break;
    case 'hill': P([[-1, .7], [-.3, -.5], [.1, .1], [.45, -.25], [1, .7]]); g.fill(); break;
    case 'key': C(-.45, 0, .42); g.stroke(); P([[-.03, 0], [1, 0], [1, .4]], false); g.stroke(); P([[.6, 0], [.6, .32]], false); g.stroke(); break;
    case 'coin': C(0, 0, .85); g.stroke(); C(0, 0, .42); g.fill(); break;
    case 'glass': P([[-.7, -.8], [.7, -.8], [.45, .8], [-.45, .8]]); g.stroke(); P([[-.55, -.2], [.55, -.2], [.43, .68], [-.43, .68]]); g.fill(); break;
    case 'wheat': for (let i = -1; i <= 1; i++){ P([[i * .5, .9], [i * .5, -.3]], false); g.stroke(); for (let k = 0; k < 3; k++){ C(i * .5 - .16, -.25 - k * .26, .13); g.fill(); C(i * .5 + .16, -.25 - k * .26, .13); g.fill(); } } break;
    case 'fork': P([[0, .9], [0, -.1]], false); g.stroke(); for (const x of [-.35, 0, .35]){ P([[x, -.1], [x, -.9]], false); g.stroke(); } P([[-.35, -.1], [.35, -.1]], false); g.stroke(); break;
    case 'plate': C(0, 0, .9); g.stroke(); C(0, 0, .5); g.fill(); break;
    case 'pill': g.save(); g.translate(cx, cy); g.rotate(-.6); g.beginPath(); g.roundRect(-r * .95, -r * .42, r * 1.9, r * .84, r * .42); g.stroke(); g.fillRect(0, -r * .42, r * .7, r * .84); g.beginPath(); g.arc(r * .55, 0, r * .42, -1.57, 1.57); g.fill(); g.restore(); break;
    case 'cross': g.fillRect(cx - r * .28, cy - r * .9, r * .56, r * 1.8); g.fillRect(cx - r * .9, cy - r * .28, r * 1.8, r * .56); break;
    case 'leaf': P([[-.8, .8], [-.6, -.5], [.7, -.8], [.5, .4]]); g.fill(); g.strokeStyle = bg; P([[-.75, .78], [.5, -.6]], false); g.stroke(); break;
    case 'hanger': P([[-1, .6], [0, -.2], [1, .6]]); g.stroke(); g.beginPath(); g.arc(cx, cy - r * .5, r * .28, 1.2, 5.4); g.stroke(); break;
    case 'needle': P([[-.8, .8], [.8, -.8]], false); g.stroke(); C(.62, -.62, .14); g.fillStyle = bg; g.fill(); g.beginPath(); g.moveTo(cx + r * .7, cy - r * .7); g.bezierCurveTo(cx + r * 1.2, cy, cx - r * .2, cy - r * .2, cx - r * .1, cy + r * .9); g.stroke(); break;
    case 'star': { const pts = []; for (let i = 0; i < 10; i++){ const a = -1.571 + i * .6283, rr = i % 2 ? .42 : 1; pts.push([Math.cos(a) * rr, Math.sin(a) * rr]); } P(pts); g.fill(); break; }
    case 'wave': for (let k = 0; k < 3; k++){ g.beginPath(); g.arc(cx - r * .7, cy + r * .7, r * (.5 + k * .55), -1.45, -.12); g.stroke(); } C(-.7, .7, .16); g.fill(); break;
    case 'book': P([[-.95, -.6], [0, -.35], [0, .8], [-.95, .55]]); g.fill(); P([[.95, -.6], [0, -.35], [0, .8], [.95, .55]]); g.stroke(); break;
    case 'glasses': C(-.5, 0, .4); g.stroke(); C(.5, 0, .4); g.stroke(); P([[-.1, 0], [.1, 0]], false); g.stroke(); break;
    case 'bolt': P([[.25, -1], [-.55, .12], [-.05, .12], [-.3, 1], [.6, -.2], [.08, -.2]]); g.fill(); break;
    case 'cup': g.beginPath(); g.roundRect(cx - r * .7, cy - r * .35, r * 1.1, r * 1.05, r * .22); g.fill(); g.beginPath(); g.arc(cx + r * .5, cy + r * .1, r * .32, -1.3, 1.3); g.stroke(); for (const x of [-.4, -.05]){ g.beginPath(); g.moveTo(cx + x * r, cy - r * .55); g.quadraticCurveTo(cx + (x + .2) * r, cy - r * .78, cx + x * r, cy - r); g.stroke(); } break;
    case 'sun': C(0, 0, .5); g.fill(); for (let i = 0; i < 8; i++){ const a = i * .785; P([[Math.cos(a) * .68, Math.sin(a) * .68], [Math.cos(a) * .98, Math.sin(a) * .98]], false); g.stroke(); } break;
    case 'heart': g.beginPath(); g.moveTo(cx, cy + r * .85); g.bezierCurveTo(cx - r * 1.4, cy - r * .1, cx - r * .6, cy - r * 1.1, cx, cy - r * .35); g.bezierCurveTo(cx + r * .6, cy - r * 1.1, cx + r * 1.4, cy - r * .1, cx, cy + r * .85); g.fill(); break;
    case 'burger': g.beginPath(); g.arc(cx, cy - r * .15, r * .85, 3.1416, 0); g.fill(); g.fillRect(cx - r * .9, cy + r * .02, r * 1.8, r * .2); g.beginPath(); g.roundRect(cx - r * .85, cy + r * .36, r * 1.7, r * .42, r * .16); g.fill(); break;
    case 'pastel': P([[-.95, .55], [.95, .55], [.95, -.35], [-.2, -.6]]); g.fill(); g.strokeStyle = bg; g.setLineDash([r * .12, r * .14]); P([[-.8, .38], [.78, .38]], false); g.stroke(); g.setLineDash([]); break;
    case 'reel': C(0, 0, .9); g.stroke(); for (let i = 0; i < 5; i++){ const a = i * 1.2566; C(Math.cos(a) * .5, Math.sin(a) * .5, .2); g.fill(); } break;
    case 'ball': C(0, 0, .88); g.stroke(); g.beginPath(); g.arc(cx - r * 1.1, cy, r * .9, -.9, .9); g.stroke(); g.beginPath(); g.arc(cx + r * 1.1, cy, r * .9, 2.24, 4.04); g.stroke(); break;
    case 'clover': for (const [x, y] of [[-.4, -.4], [.4, -.4], [-.4, .4], [.4, .4]]){ C(x, y, .42); g.fill(); } break;
    case 'flower': for (let i = 0; i < 6; i++){ const a = i * 1.047; C(Math.cos(a) * .55, Math.sin(a) * .55, .32); g.fill(); } g.fillStyle = bg; C(0, 0, .25); g.fill(); break;
  }
}
function signAtlas(){
  const W = 2048, H = 2048, c = cv(W, H), g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  const fonts = ['900 70px "Arial Black", Arial, sans-serif', '700 74px Georgia, "Times New Roman", serif', '700 74px "Trebuchet MS", Verdana, sans-serif', '700 78px Impact, "Arial Narrow", sans-serif', 'italic 700 72px Georgia, serif', '700 70px "Courier New", monospace', '700 72px Verdana, sans-serif'];
  BRANDS.forEach(([name, bg, fg, ic], i) => {
    const x = (i % 4) * 512, y = Math.floor(i / 4) * 128;
    g.fillStyle = bg; g.beginPath(); g.roundRect(x + 5, y + 8, 502, 112, 10); g.fill();
    icon(g, ic, x + 64, y + 64, 34, fg, bg);
    g.fillStyle = fg; g.font = fonts[(i * 5 + 2) % fonts.length]; g.textAlign = 'left'; g.textBaseline = 'middle';
    // nomes compridos vão em duas linhas, partidos no espaço mais perto do meio
    let lines = [name];
    if (name.length > 15){ let best = -1; for (let k = 0; k < name.length; k++) if (name[k] === ' ' && (best < 0 || Math.abs(k - name.length / 2) < Math.abs(best - name.length / 2))) best = k; if (best > 0) lines = [name.slice(0, best), name.slice(best + 1)]; }
    lines.forEach((ln, li) => {
      const fs = Math.min(lines.length > 1 ? .66 : 1, 372 / g.measureText(ln).width);
      g.save(); g.translate(x + 118, y + (lines.length > 1 ? 40 + li * 52 : 67)); g.scale(fs, Math.max(fs, lines.length > 1 ? .5 : .62)); g.fillText(ln, 0, 0); g.restore();
    });
  });
  for (let t = 0; t < 8; t++){
    const x = (t % 4) * 512, y = (14 + Math.floor(t / 4)) * 128; g.strokeStyle = '#fff'; g.lineWidth = 5; g.lineCap = 'round'; g.setLineDash([]);
    let px = x + 30;
    for (let k = 0; k < 9 && px < x + 460; k++){
      const w = 26 + R() * 26; g.beginPath(); g.moveTo(px, y + 104);
      for (let j = 0, n = 3 + Math.floor(R() * 3); j < n; j++) g.lineTo(px + R() * w, y + 16 + R() * 90);
      g.stroke(); px += w + 9;
    }
  }
  return tx(c, false);
}

/* ---------- material de fachada: tudo procedural, sem textura repetida ---------- */
// estilos: 0 grelha de concreto · 1 pele de vidro · 2 janelas em fita · 3 pedra escura · 4 térreo · 5/6 relevo claro/escuro
//          7 residencial de pastilha · 8 faixa luminosa · 9 letreiro · 10 toldo
const FVERT = /* glsl */`attribute vec4 aInfo; varying vec3 vW; varying vec3 vN; varying vec2 vUv; varying vec4 vI;
  void main(){ vUv = uv; vI = aInfo; vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vN = normalize(mat3(modelMatrix)*normal); gl_Position = projectionMatrix*viewMatrix*w; }`;
function loteTex(){
  const d = new Uint8Array(MUNDO.n * 2 * 4);
  for (const q of QUADRAS){ const lin = q.lado > 0 ? 1 : 0; for (let x = Math.max(-350, Math.ceil(q.x0)); x < Math.min(MUNDO.n - 350, q.x1); x++){ const o = (lin * MUNDO.n + (x + 350)) * 4;
    d[o] = TIPO_COD[q.tipo]; d[o + 1] = q.marca || 0; d[o + 2] = (x - q.x0 < 7 || q.x1 - x < 7) ? 255 : 0; d[o + 3] = 255; } }
  const t = new THREE.DataTexture(d, MUNDO.n, 2, THREE.RGBAFormat, THREE.UnsignedByteType); t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true; return t;
}
export const PANO = { value: null };      // panorama do céu (js/luz/ceu.js)
import * as VIT from '../obra/js/vitrine.js?v=72'; VIT.liga(THREE).catch((e) => console.warn('vitrine', e));
const facadeMat = new THREE.ShaderMaterial({
  uniforms: { ...VIT.uniformes, uTime: U.time, uFlash: U.flash, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, uSigns: { value: null }, uSimple: { value: 0 }, ...ENVU(), uTex: U.tex, uCloudF: U.cloud,
    tPano: PANO,
    tWcon: { value: tex('tex/concreto/cor.jpg', true) }, tWreb: { value: tex('tex/reboco/cor.jpg', true) }, tWpas: { value: tex('tex/pastilha/cor.jpg', true) }, tWgra: { value: tex('tex/granito/cor.jpg', true) },
    tDoor: { value: tex('tex/porta_aco/cor.jpg', true) }, tGlass: { value: tex('acg/fachada_a/cor.jpg', true) }, tFarE: { value: tex('acg/fachada_b/emissao.jpg', true) },
    uPoi: { value: POIS.map(([x, sd, cat, hw]) => new THREE.Vector4(x, sd, cat, hw)) }, uPoiB: { value: POIS.map((p) => p[4] ?? -1) }, uPorta: { value: (globalThis.__portas ||= { poi: new Float32Array(POIS.length), geral: new Float32Array(8).fill(-9) }).poi }, uGeral: { value: globalThis.__portas.geral }, tLote: { value: loteTex() } },
  vertexShader: FVERT,
  fragmentShader: /* glsl */`varying vec3 vW; varying vec3 vN; varying vec2 vUv; varying vec4 vI;
    #define NPOI ${POIS.length}
    uniform float uTime, uFlash, uSimple; uniform sampler2D uSigns, tLote; uniform vec4 uPoi[NPOI]; uniform float uPoiB[NPOI]; uniform float uPorta[NPOI]; uniform float uGeral[8];
    ${NOISE} ${LAMP} ${LEDG} ${FOGU}
    ${EQUI}
    uniform sampler2D tPano, tWcon, tWreb, tWpas, tWgra, tDoor, tGlass, tFarE; uniform float uTex, uCloudF;
    // o que o vidro reflete: de dia o céu fotografado (HDRI), à noite o brilho da cidade com um resto das luzes do panorama noturno
    vec3 skyRef(vec3 r){ vec3 c = min(textureLod(tPano, equi(vec3(r.x, max(r.y, .01), r.z)), 1.5).rgb, vec3(6.)); vec3 rua = uAmb*.22 + uSunCol*max(uSunDir.y, 0.)*.05 + vec3(.07,.074,.082)*uLampOn; return mix(rua, c, smoothstep(-.04, .05, r.y)); }
    ${VIT.GLSL}
    vec3 pal(float t){ return .55+.45*cos(6.2831*(t+vec3(0.,.33,.67))); }
    float n2(vec2 p){ return vnoise(p)*.65 + vnoise(p*2.3+7.)*.35; }
    vec3 signTex(float idx, vec2 sv){ float cx = mod(idx,4.), cy = floor(idx/4.); return texture2D(uSigns, vec2((cx+sv.x)/4., 1.-(cy+1.-sv.y)/16.)).rgb; }
    vec3 lampSpec(vec3 P, vec3 Rv){ vec3 acc = vec3(0.);
      for(int s=0;s<2;s++){ float side = s==0 ? 1. : -1.;
        for(int k=-1;k<=1;k++){ vec3 Ld = normalize(vec3((floor(P.x/32.+.5)+float(k))*32., 10.3, side*12.) - P); float d = max(dot(Rv,Ld),0.); acc += LAMP_COL*(pow(d,900.)*5. + pow(d,60.)*.09); } }
      return acc; }
    void main(){
      float seed = floor(vI.x*1024.+.5)/1024.; float sraw = vI.y + .5, tint = floor(sraw/20.); int style = int(sraw - tint*20.); float FW = vI.z, FH = vI.w;
      vec2 wx = dFdx(vUv), wy = dFdy(vUv);        // derivadas da parede, tiradas fora dos desvios
      vec3 N = normalize(vN); vec3 Vv = cameraPosition - vW; float dist = length(Vv); vec3 V = Vv/dist;
      float h1 = hash21(vec2(seed*91.7,3.1)), h2 = hash21(vec2(seed*37.3,9.2)), h3 = hash21(vec2(seed*11.3,5.5));
      // luz: brilho do céu nublado, postes, LED da FIESP e o rebatido quente da rua
      vec3 light = ambiente(vW, N)*1.1 + sunLight(N)*sunShadow(vW, N) + lampLight(vW,N)*.32 + ledLight(vW,N)
        + vec3(.082,.086,.094)*uLampOn*exp(-max(vW.y,0.)/9.)*(1.-abs(N.y)) + uFlash*vec3(.5,.56,.72)*(.8+.5*N.y);
      light *= mix(1., 1.9, uDay);   // as cores das paredes foram acertadas para a noite; de dia a fachada precisa do ganho para não ficar preta
      vec3 col; float espK = 0.;
      if(style == 8){
        col = (h1 < .5 ? vec3(.9,.95,1.) : (h1 < .8 ? vec3(1.,.8,.5) : vec3(.5,.7,1.)))*1.4*mix(.2,1.,uLampOn);
      } else if(style == 9){
        col = abs(N.y) > .5 ? vec3(.02) : signTex(floor(h1*56.), clamp(vUv/vec2(FW,FH),0.,1.))*(1.6*mix(.3,1.,uLampOn) + light*.6*uDay) + vec3(.01);
      } else if(style == 11){
        // letreiro de cobertura: só nomes de banco, hotel e operadora
        float k = mod(floor(seed*1024.+.5),4.); float idx = k < 1. ? 0. : (k < 2. ? 2. : (k < 3. ? 16. : 28.));
        col = abs(N.y) > .5 ? vec3(.02) : signTex(idx, clamp(vUv/vec2(FW,FH),0.,1.))*(1.6*mix(.3,1.,uLampOn) + light*.6*uDay) + vec3(.01);
      } else if(style == 10){
        vec3 c1 = pal(h1)*.3+.04; col = mix(c1, vec3(.36,.34,.3), step(.5,fract(vUv.x*1.6))*step(.4,h2))*light*(N.y < -.5 ? .5 : 1.);
      } else if(N.y > .5){
        float g = vnoise(vUv*3.), pd = smoothstep(.5,.62,n2(vUv*.25+seed*20.));
        vec3 alb = mix(vec3(.05,.05,.052), vec3(.09,.085,.08), h1)*(.7+.5*g);
        col = alb*light*mix(1.,.5,pd) + skyRef(reflect(-V,N))*pd*(.04+.96*pow(1.-max(V.y,0.),5.));
      } else if(N.y < -.5){
        col = vec3(.3,.29,.27)*light*.5;
      } else {
        vec3 T = normalize(cross(vec3(0.,1.,0.),N));
        bool gf = style==4;
        float bw = style==1 ? 1.7 : (style==3 ? 2.4 : (gf ? mix(3.6,5.4,h2) : (style==7 ? 3.6 : 3.2)));
        float fh = gf ? FH : (style==1 ? 3.8 : (style==7 ? 3.0 : 3.4));
        float nb = max(1.,floor(FW/bw+.5)), nf = max(1.,floor(FH/fh+.5));
        vec2 cs = vec2(FW/nb, FH/nf);
        vec2 c = vUv/cs; vec2 id = floor(c), f = fract(c); vec2 fwc = fwidth(c);
        float kd = clamp(max(fwc.x,fwc.y)*4.,0.,1.);
        vec2 rid = id + floor(seed*1024.+.5)*vec2(.37,.61) + floor(N.x*3.+N.z*7.+.25)*13.;
        float r1 = hash21(rid), r2 = hash21(rid+7.7), r3 = hash21(rid+19.3);
        // tipo do vão no térreo: porta de aço, garagem, portaria, banco, bar, farmácia, loja de roupa, loja comum
        float porta = -1.; float gt = r2; if(gf && h3 > .72) gt = r1 < .12 ? .16 : .23;
        // marca do vão: o índice anda de 13 em 13 ao longo da calçada, então o mesmo letreiro só volta mais de 100 m adiante
        vec3 cw = vW - T*(f.x-.5)*cs.x; float kb = floor((abs(N.z) > .5 ? cw.x : cw.z+311.)/3.6);
        float sidx = mod(kb*13. + (vW.z > 0. ? 7. : 0.), 56.), cat = sidx < 32. ? floor(sidx/4.) : mod(sidx-32.,8.), showSign = 1.;
        if(gf && abs(N.z) > .5 && N.z*vW.z < 0.){
          // térreo real do lote (js/quadras.js): onde não há loja de verdade, some a fileira de lojinhas
          vec4 lo = texelFetch(tLote, ivec2(clamp(int(floor(cw.x + 350.)), 0, ${MUNDO.n - 1}), vW.z > 0. ? 1 : 0), 0); float lt = floor(lo.r*255. + .5);
          if(lt > .5 && lt < 1.5){ gt = .23; showSign = 0.; }                        // lobby de vidro
          else if(lt > 1.5 && lt < 2.5){ gt = .05; showSign = 0.; }                  // cego: porta de aço ou muro
          else if(lt > 2.5 && lt < 4.5){ gt = .23; showSign = 0.; }                  // base clássica e pilotis: vão alto e escuro, sem placa
          else if(lt > 4.5 && lt < 5.5){ gt = .5; cat = 3.; sidx = floor(lo.g*255. + .5); showSign = lo.b > .5 ? 1. : 0.; }   // loja de departamento: uma marca só, nome nas pontas
          else if(lt > 5.5){ gt = .05; showSign = 0.; }                              // tapume de obra
        }
        if(gf && abs(N.z) > .5 && N.z*vW.z < 0.){
          // pontos reais: posição e tipo de negócio vêm do OpenStreetMap e dos endereços conferidos; a marca é fictícia
          for(int i=0;i<NPOI;i++){ vec4 p = uPoi[i]; if(p.y*vW.z > 0. && abs(cw.x-p.x) < max(p.w, cs.x*.5)){
            if(p.z > 7.5) gt = .23; else { porta = uPorta[i]; gt = .5; cat = p.z; float b = mod(float(i),7.); sidx = uPoiB[i] >= 0. ? uPoiB[i] : (b < 4. ? cat*4.+b : 32.+(b-4.)*8.+cat);
              showSign = abs(cw.x-p.x) < cs.x*.5 ? 1. : 0.; } } }      // loja de vários vãos: um letreiro só, no vão do meio
        }
        bool shut = gf && gt < .14, garage = gf && gt >= .14 && gt < .19, lobby = gf && gt >= .19 && gt < .28;
        vec4 wr = style==0 ? vec4(.13,.87,.27,.85) : (style==1 ? vec4(.02,.98,.26,.98) : (style==2 ? vec4(0.,1.,.32,.84) : (style==3 ? vec4(.27,.73,.07,.93) : (style==7 ? vec4(.12,.88,.06,.8) : vec4(.04,.96,0.,.745)))));
        if(garage) wr = vec4(.07,.93,0.,.8); if(lobby) wr = vec4(.03,.97,0.,.9);
        if(gf && !shut && !garage && !lobby && cat > .5){ if(porta < 0.) porta = clamp((uGeral[int(cat)] - r1*.45)/.05, 0., 1.); if(porta > 0. && f.y < wr.w && f.y > wr.w*(1.-porta)) shut = true; }
        float win = 0.;
        if(style < 5 || style == 7) win = smoothstep(wr.x-fwc.x,wr.x+fwc.x,f.x)*(1.-smoothstep(wr.y-fwc.x,wr.y+fwc.x,f.x))*smoothstep(wr.z-fwc.y,wr.z+fwc.y,f.y)*(1.-smoothstep(wr.w-fwc.y,wr.w+fwc.y,f.y));
        // parede: material por prédio (concreto, pintura, pastilha, pedra, vidro), sujeira e água escorrida
        bool darkStone = style==3 || style==6;
        vec3 wallC;
        if(style==1) wallC = h2 < .3 ? vec3(.015,.04,.04) : (h2 < .6 ? vec3(.015,.028,.055) : (h2 < .8 ? vec3(.05,.033,.018) : vec3(.02)));
        else if(darkStone) wallC = mix(vec3(.035,.035,.04),vec3(.07,.05,.042),h2);
        else if(gf) wallC = mix(vec3(.04,.04,.045), vec3(.12,.11,.1), step(.5,h1));
        else {
          float m = floor(h1*6.);
          wallC = m < 1. ? vec3(.30,.29,.27) : (m < 2. ? vec3(.17,.15,.13) : (m < 3. ? vec3(.36,.31,.24) : (m < 4. ? vec3(.2,.25,.3) : (m < 5. ? vec3(.38,.3,.17) : vec3(.44,.43,.41)))));
          wallC *= .7+.5*h2;
        }
        // material e cor pedidos pelo registro do lote (js/quadras.js): 1 vidro preto · 2 vidro bronze · 3 vidro azul · 4 vidro azul-esverdeado · 5 granito bege-rosado · 6 granito marrom
        // 7 branco · 8 creme · 9 terracota · 10 metal escuro · 11 concreto com vidro azul
        vec3 gtint = vec3(1.);
        if(tint > .5){
          if(tint < 1.5){ wallC = vec3(.012,.012,.014); gtint = vec3(.34,.35,.38); }
          else if(tint < 2.5){ wallC = vec3(.05,.033,.018); gtint = vec3(1.05,.7,.4); }
          else if(tint < 3.5){ wallC = vec3(.02,.035,.07); gtint = vec3(.55,.75,1.15); }
          else if(tint < 4.5){ wallC = vec3(.015,.045,.045); gtint = vec3(.55,1.,.95); }
          else if(tint < 5.5) wallC = vec3(.40,.32,.27);
          else if(tint < 6.5) wallC = vec3(.19,.12,.085);
          else if(tint < 7.5) wallC = vec3(.52,.52,.5);
          else if(tint < 8.5) wallC = vec3(.47,.42,.32);
          else if(tint < 9.5) wallC = vec3(.36,.15,.08);
          else if(tint < 10.5) wallC = vec3(.03,.03,.034);
          else { wallC = vec3(.33,.32,.3); gtint = vec3(.5,.72,1.15); }
        }
        float grime = .7+.45*n2(vUv*vec2(.35,.2)+seed*9.);
        float streak = smoothstep(.45,.8,vnoise(vec2(vUv.x*2.3+seed*40., vUv.y*.11)));
        float drip = (style==0||style==2||style==7) ? smoothstep(wr.z, wr.z-.25, f.y)*smoothstep(.35,.7,vnoise(vec2(vUv.x*5.+seed*7., id.y))) : 0.;
        vec3 alb = wallC*grime*(1.-.35*streak)*(1.-.45*drip)*mix(.55,1.,smoothstep(0.,7.,vW.y));
        if(uTex > .5 && style != 1){
          // material fotografado por tipo de prédio: granito escuro, pastilha, reboco pintado ou concreto aparente
          vec3 wt;
          if(darkStone) wt = textureGrad(tWgra, vUv/2.4, wx/2.4, wy/2.4).rgb*13.;
          else if(style==7 || (style==0 && h1 > .5)) wt = textureGrad(tWpas, vUv/1.3, wx/1.3, wy/1.3).rgb*12.;
          else if(gf || h2 > .5) wt = textureGrad(tWreb, vUv/3.2, wx/3.2, wy/3.2).rgb*2.7;
          else wt = textureGrad(tWcon, vUv/3., wx/3., wy/3.).rgb*4.4;
          alb *= wt;
        }
        float seam = (style==0||style==2||style==5) ? smoothstep(.03,0.,min(min(f.x,1.-f.x)*cs.x, min(f.y,1.-f.y)*cs.y))*(1.-clamp(fwc.x*6.,0.,1.)) : 0.;
        alb *= 1.-.4*seam;
        if(style==7 || (style==0 && h1 > .5)){ vec2 tg = fract(vUv/.06); alb *= 1.-.25*smoothstep(.12,0.,min(tg.x,tg.y))*(1.-clamp(fwidth(vUv.x)*40.,0.,1.)); }   // pastilha
        float gloss = style==1 ? .8 : (darkStone ? .45 : (style==7 ? .2 : .1));
        // prédios com iluminação de fachada: lavagem de luz subindo da base ou descendo do topo
        if(h2 > .7 && style != 4) light += uLampOn*(h1 < .5 ? vec3(1.,.8,.55) : vec3(.6,.75,1.))*.2*(h3 < .5 ? exp(-vUv.y/16.) : exp(-(FH-vUv.y)/12.));
        vec3 wall = alb*light*.8 + skyRef(reflect(-V,N))*(.04+.96*pow(1.-max(dot(V,N),0.),5.))*gloss;
        col = wall;
        if(win > .001){
          vec2 w = vec2((f.x-wr.x)/(wr.y-wr.x), (f.y-wr.z)/(wr.w-wr.z));
          bool resid = style==7 || (style==0 && h2 > .6);
          float occ = .25+.9*h3*h3;
          float fl = hash21(vec2(id.y+seed*57., seed*13.));
          float pLit = resid ? .14+.2*h3 : (fl < .3*occ ? .85 : (fl < .55*occ ? .3 : .04));
          float on = step(r1, pLit);
          vec3 cool = mix(vec3(.80,.90,1.), vec3(.86,1.,.9), step(.8,r3)), warm = vec3(1.,.74,.45);
          vec3 lc = resid ? mix(warm, vec3(1.,.86,.66), r3) : mix(cool, warm, step(.82, hash21(vec2(id.y*3.1+seed*5.,seed))));
          float b = (.25+1.1*r2*r2)*on, depth = 4.5;
          if(gf){
            on = 1.; b = .55+.5*r3;
            if(garage){ lc = vec3(.7,.8,1.); b = .1; depth = 14.; }
            else if(lobby){ lc = vec3(1.,.8,.55); b = .5; depth = 9.; }
            else if(cat < .5){ lc = vec3(.78,.9,1.); b = .8; depth = 8.; }
            else if(cat < 1.5){ lc = vec3(1.,.72,.38); b = .75; depth = 6.; }
            else if(cat < 2.5){ lc = vec3(.9,.97,1.); b = 1.1; depth = 7.; }
            else if(cat < 3.5){ lc = vec3(1.,.9,.75); b = .8; depth = 4.; }
            else if(cat < 4.5){ lc = vec3(1.,.84,.6); b = .7; depth = 7.; }
            else if(cat < 5.5){ lc = vec3(1.,.8,.55); b = .7; depth = 6.; }
            else if(cat < 6.5){ lc = vec3(1.,.9,.72); b = 1.05; depth = 6.5; }
            else { lc = vec3(.95,.95,1.); b = .75; depth = 6.; }
            if(hash21(rid+61.) < .14) b *= .12;
          }
          vec3 Ng = normalize(N + T*(hash21(id+seed)-.5)*.035 + vec3(0.,1.,0.)*(hash21(id+seed+5.)-.5)*.035);
          float fr = .04+.96*pow(1.-max(dot(V,Ng),0.),5.);
          vec3 Rg = reflect(-V,Ng);
          vec3 room;
          if(uSimple > .5 || kd > .97){
            room = lc*b*.5;          // caminho barato: reflexo no chão e prédios muito distantes
            // de longe, as janelas acesas vêm de uma foto de fachada à noite (uma fileira da foto por andar)
            if(uTex > .5 && !gf && !resid) room = mix(room, texture2D(tFarE, vec2(vUv.x/38. + seed*7., c.y/16. + seed*3.)).rgb*(1.1+1.6*h3), .85);
          } ${VIT.TROCA}else {
            // interior mapping: um raio entra pela janela e bate em parede, teto ou piso de uma sala imaginária
            vec3 d = vec3(dot(-V,T), -V.y, dot(-V,N));
            vec3 dc = d/vec3(cs.x, cs.y, depth);
            vec2 dxy = mix(vec2(-1.),vec2(1.),step(0.,dc.xy))*max(abs(dc.xy),1e-4);      // nunca divide por zero (raio na altura exata dos olhos)
            vec2 txy = (step(0.,dc.xy)-f)/dxy;
            float tz = -1./min(dc.z,-1e-4);
            float t = min(min(txy.x,txy.y),tz);
            vec3 hp = vec3(f,0.) + dc*t;
            vec3 sc;
            if(t == tz){
              vec3 wc = mix(vec3(.75,.72,.66), vec3(.55,.62,.7), r3);
              if(gf){
                if(garage) wc = vec3(.2)*(.4+.6*step(.5,fract(hp.x*3.)));
                else if(lobby){ wc = mix(vec3(.4,.33,.26), vec3(.62,.56,.48), step(.04,abs(fract(hp.x*4.)-.5))); wc *= 1.-.8*step(hp.y,.26)*step(abs(hp.x-.5),.3); }
                else if(cat < .5){ wc = mix(vec3(.6,.62,.66), pal(r3)*.5+.2, step(.62,hp.y)); wc = mix(wc, vec3(.5,1.6,2.2), step(abs(fract(hp.x*4.)-.5),.3)*step(.3,hp.y)*step(hp.y,.5)*.8); }
                else if(cat < 1.5 || (cat > 4.5 && cat < 5.5)){ float row = floor(hp.y*8.), pr = hash21(vec2(floor(hp.x*46.),row)+rid); wc = mix(vec3(.22,.14,.08), pal(pr)*.5+.3, step(.45,pr)*step(.45,hp.y)*smoothstep(.1,.3,fract(hp.y*8.))); wc *= 1.-.75*step(hp.y,.34); }
                else if(cat > 5.5 && cat < 6.5){
                  // lanchonete: painéis de cardápio iluminados em cima, balcão embaixo
                  float mb = step(.66,hp.y)*step(hp.y,.9), p5 = fract(hp.x*5.), panel = mb*step(.07,p5)*step(p5,.93);
                  float txt = step(.45,hash21(vec2(floor(hp.x*70.),floor(hp.y*42.))+rid))*step(.16,p5)*step(p5,.84)*step(.35,fract(hp.y*14.));
                  wc = mix(vec3(.5,.46,.4), vec3(.05), mb); wc = mix(wc, mix(vec3(1.5,1.38,1.1), vec3(.3,.13,.05), txt*.85), panel); wc *= 1.-.7*step(hp.y,.34); }
                else if(cat < 2.5 || cat > 3.5){ float row = floor(hp.y*9.), pr = hash21(vec2(floor(hp.x*34.),row)+rid); wc = mix(vec3(.2,.17,.14), mix(vec3(.5,.46,.4), pal(pr+r3), .38)*(.45+.5*hash21(vec2(pr,row))), smoothstep(.06,.14,fract(hp.y*9.))*step(.2,pr)*step(hp.y,.8)); wc *= 1.-.75*step(hp.y,.3)*step(abs(hp.x-.5+.3*(r3-.5)),.28); }
                else { wc = vec3(.7,.68,.64); wc = mix(wc, pal(hash21(vec2(floor(hp.x*18.),5.)+rid))*.5+.15, step(.3,hp.y)*step(hp.y,.62)*step(.25,hash21(vec2(floor(hp.x*18.),3.)+rid))); }
              } else {
                wc *= 1.-.7*step(hp.y,.32)*step(.35,hash21(vec2(floor(hp.x*3.),1.)+rid));
                wc *= 1.-.5*step(.7,hash21(vec2(floor(hp.x*2.),floor(hp.y*2.))+rid+3.))*step(.4,hp.y);
              }
              sc = wc;
            } else if(t == txy.y){
              if(dc.y > 0.){ float lum = (1.-step(.3,abs(fract(hp.x*2.)-.5)))*(1.-step(.2,abs(fract(hp.z*2.5)-.5))); sc = mix(vec3(.7), vec3(3.), lum); }
              else if(gf && !garage){
                // piso de loja: placas claras de 60 cm com junta, e o brilho das luminárias refletido
                vec2 pm = vec2(hp.x*cs.x, -hp.z*depth); vec2 pl = abs(fract(pm/.6)-.5);
                sc = mix(vec3(.5,.49,.46), vec3(.36,.35,.33), step(.47, max(pl.x,pl.y))) * (lobby ? vec3(.8,.72,.62) : vec3(1.));
                sc += vec3(.5)*(1.-step(.3,abs(fract(hp.x*2.)-.5)))*(1.-step(.2,abs(fract(hp.z*2.5)-.5)))*.35;
              } else sc = vec3(.16,.14,.12)*(1.6+.6*hp.z);
            } else if(gf && !garage && !lobby){
              // paredes laterais: prateleiras com produtos até 2,2 m, parede lisa acima
              float ym = hp.y*cs.y, zm = -hp.z*depth, pr = hash21(vec2(floor(zm*5.), floor(ym/.42)) + rid + 3.);
              sc = mix(vec3(.62,.6,.56), mix(vec3(.2,.17,.14), pal(pr)*.5+.28, step(.25,pr)*smoothstep(.05,.12,fract(ym/.42))), step(ym, 2.2)*step(.25, ym)*(cat < .5 ? 0. : 1.));      // banco não tem prateleira: parede lisa
            } else sc = gf ? vec3(.3,.28,.26) : vec3(.5,.48,.45);
            float zf = -hp.z;
            if(gf && !garage){
              // dentro da loja, entre a vitrine e o fundo: balcão ou gôndola a 60% da profundidade e até três pessoas em profundidades diferentes
              float inv = 1./max(-dc.z, 1e-4);
              { float zp = lobby ? .72 : .6, tp = zp*inv;
                if(tp < t){ vec2 q = f + dc.xy*tp; float X = q.x*cs.x, Y = q.y*cs.y, larg = lobby ? .34 : (cat < .5 ? .8 : .6), c0 = lobby ? .5 : mix(.32,.68,r1);
                  float dentro = step(abs(q.x-c0), larg*.5)*step(Y, 1.04)*step(0.,q.y)*step(0.,q.x)*step(q.x,1.);
                  vec3 cb = mix(vec3(.3,.22,.15), vec3(.52,.52,.54), step(.5,r3)); cb = mix(cb, vec3(.82,.81,.78), step(.95,Y));
                  if(cat > .5 && !lobby){ float pr = hash21(vec2(floor(X*7.), floor(Y*5.)) + rid); cb = mix(cb, pal(pr)*.55+.25, step(.3,Y)*step(Y,.9)*step(.3,pr)*step(.14,fract(X*7.))*step(.1,fract(Y*5.))*.85); }
                  else if(cat < .5) cb = mix(cb, vec3(.6,.85,1.)*.9, step(1.,Y)*0. + step(abs(fract(X*.8)-.5),.04)*step(.95,Y));       // banco: balcão liso
                  sc = mix(sc, cb, dentro); zf = mix(zf, zp, dentro); } }
              for(int k = 0; k < 3; k++){
                float fk = float(k), hk = hash21(rid + 71. + fk*13.); if(hk < (lobby ? .5 : .32)) continue;
                float zp = .24 + .2*fk + .1*hk, tp = zp*inv; if(tp >= t) continue;
                vec2 q = f + dc.xy*tp; if(q.x < 0. || q.x > 1. || q.y < 0.) continue;
                float anda = step(.72,hk)*sin(uTime*.22 + hk*40.)*.22;                                   // alguns andam devagar de um lado para o outro
                float px = (q.x - (.2 + .6*fract(hk*7.3) + anda))*cs.x, py = q.y*cs.y, alt = 1.56 + .22*fract(hk*3.1);
                float pernas = step(py, alt*.47)*step(abs(abs(px)-.09), .075), tronco = step(alt*.47, py)*step(py, alt*.86)*step(abs(px), .2 - .04*smoothstep(alt*.7, alt*.86, py)), cabeca = step(length(vec2(px, py - alt*.93)), .105);
                float sil = min(pernas + tronco + cabeca, 1.);
                vec3 roupa = pal(fract(hk*5.7))*.45+.12, pele = mix(vec3(.86,.66,.5), vec3(.42,.27,.18), fract(hk*11.3));
                vec3 cp = mix(mix(roupa*.45+.04, roupa, tronco), pele, cabeca); cp = mix(cp, vec3(.05), cabeca*step(alt*.96, py)*step(.4, fract(hk*2.9)));   // cabelo
                sc = mix(sc, cp, sil); zf = mix(zf, zp, sil);
              }
            }
            room = sc*lc*b*mix(1.,.5,zf)*(gf ? .7 : 1.25);
            room = mix(room, (uTex > .5 && !gf && !resid) ? texture2D(tFarE, vec2(vUv.x/38. + seed*7., c.y/16. + seed*3.)).rgb*(1.1+1.6*h3) : lc*b*.5, kd) + sc*vec3(.004,.005,.008)*(1.-on);
            if(on < .5 && r2 > .88 && resid) room += vec3(.2,.3,.55)*(.25+.75*vnoise(vec2(uTime*4.+r1*50.,r2*9.)))*.3;
            if(!gf){
              if(resid){ float cur = step(.5-.3*hash21(rid+31.), abs(w.x-.5)); room = mix(room, (lc*b*.55+vec3(.008))*vec3(.9,.84,.74), cur*step(.3,r3)); }
              else if(r3 < .4){ float lvl = .25+.7*hash21(rid+31.), cov = smoothstep(1.-lvl-.01, 1.-lvl+.01, w.y); float sph = w.y*cs.y*(wr.w-wr.z)*55.; room = mix(room, (lc*b*.5+vec3(.006))*mix(.8+.2*sin(sph), .9, clamp(fwidth(sph)*.6,0.,1.))*vec3(.9,.88,.82), cov); }
            } else if(cat > 2.5 && cat < 3.5 && !shut && !garage && !lobby){
              // manequins na vitrine
              float Ww = cs.x*(wr.y-wr.x), mi = floor(w.x*3.), px = (fract(w.x*3.)-.5)*Ww/3., py = w.y*cs.y*(wr.w-wr.z);
              float man = step(abs(abs(px)-.09),.065)*step(.3,py)*step(py,1.12) + step(abs(px),.2-.06*smoothstep(1.55,1.1,py))*step(1.08,py)*step(py,1.6) + step(length(vec2(px,py-1.74)),.105);
              man = min(man,1.)*step(.2,hash21(vec2(mi,7.)+rid));
              room = mix(room, mix(pal(hash21(vec2(mi,9.)+rid))*.4+.12, vec3(.75,.7,.62), step(1.62,py))*lc*b*.75, man*(1.-kd));
            }
          }
          room *= mix(1., gf ? .85 : .2, uDay);          // de dia o interior dos andares some atrás do reflexo do céu; o das lojas, que é iluminado, continua aparecendo
          vec3 glass = room*(1.-fr) + skyRef(Rg)*fr*1.3 + uSunCol*pow(max(dot(Rg,uSunDir),0.),420.)*3.*sunShadow(vW, N);
          // pele de vidro: cada painel pega o tom do painel correspondente numa foto de fachada envidraçada
          if(uTex > .5 && style == 1){ vec3 gt = textureGrad(tGlass, c/vec2(16.,10.), wx/(cs*vec2(16.,10.)), wy/(cs*vec2(16.,10.))).rgb*12.; glass = glass*mix(vec3(1.), gt, .65) + gt*light*.012; }
          glass *= gtint;
          if(kd < .6 && vW.y < 45. && uSimple < .5) glass += lampSpec(vW,Rg)*(.25+.75*fr)*(1.-kd);
          if(shut){
            // porta de aço, às vezes pichada
            float rph = vUv.y*52.;
            vec3 s0 = r3 < .4 ? vec3(.11,.115,.125) : (r3 < .6 ? vec3(.05,.09,.07) : (r3 < .8 ? vec3(.07,.09,.14) : vec3(.2,.19,.16)));
            vec3 sa = s0*mix(.7+.3*sin(rph), .85, clamp(fwidth(rph)*.6,0.,1.))*grime;
            if(uTex > .5) sa *= textureGrad(tDoor, vUv.yx/1.3, wx.yx/1.3, wy.yx/1.3).rgb*2.35;        // chapa ondulada fotografada, com as ondas na horizontal
            float tg = texture2D(uSigns, vec2((floor(r1*4.)+clamp(w.x*1.1-.05,0.,1.))/4., (clamp(w.y*1.6-.3,0.,1.) + 1. - step(.5,r3))/16.)).r;
            sa = mix(sa, pal(r3*3.)*.5+.2, tg*step(.5,hash21(rid+41.))*.85);
            glass = sa*light;
          }
          vec2 e = min(vec2(f.x-wr.x, f.y-wr.z), vec2(wr.y-f.x, wr.w-f.y))*cs;
          float frame = 1.-smoothstep(.05,.09,min(e.x,e.y));
          if(style==2) frame = max(frame, 1.-smoothstep(.025,.05,abs(fract(c.x*2.)-.5)*cs.x*.5));
          if(style==7) frame = max(frame, 1.-smoothstep(.02,.045,abs(f.x-.5)*cs.x));
          if(gf && !shut && !garage) frame = max(frame, 1.-smoothstep(.03,.06,min(abs(f.x-.36),abs(f.x-.68))*cs.x));
          glass = mix(glass, (garage ? vec3(.5,.4,.05)*step(.5,fract((f.x+f.y)*6.)) + vec3(.03) : vec3(.05,.052,.056))*light, frame*(1.-kd));
          glass *= 1.-.3*smoothstep(.8,1.,w.y)*(1.-kd);
          col = mix(wall, glass, win); espK = win*(1.-kd)*.9;
        }
        if(gf && !garage && !lobby && f.y > .76 && showSign > .5){
          vec2 sv = vec2((f.x-.06)/.88, (f.y-.79)/.17);
          if(r3 > .55) sv = vec2((f.x-.2)/.6, (f.y-.81)/.13);
          if(sv.x > 0. && sv.x < 1. && sv.y > 0. && sv.y < 1.){
            float flick = hash21(rid+77.) > .9 ? step(.25, vnoise(vec2(uTime*9., r1*30.))) : 1.;
            vec3 sg = signTex(sidx, sv); col += sg*(shut ? .08 : 1.05)*flick*mix(.3,1.,uLampOn) + sg*light*.55*uDay;
          }
        }
      }
      float fg = max(fogAmt(dist), smoothstep(115.,205.,vW.y)*.96);
      gl_FragColor = vec4(mix(col,uFogColor,fg), 1. - espK*(1. - fg));
    }`,
});
// pré-passe de profundidade: cada pixel de fachada é sombreado uma vez só, por mais prédios que haja atrás
const depthMat = new THREE.ShaderMaterial({ vertexShader: FVERT, fragmentShader: `void main(){ gl_FragColor = vec4(0.); }`, colorWrite: false });

const FNEAR = [], FFAR = [];
const sd = () => Math.floor(R() * 1023 + 1) / 1024;
function fbox(x, y, z, w, h, d, seed, style, far = false){
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, p = g.attributes.position, info = new Float32Array(p.count * 4);
  for (let f = 0; f < 6; f++) for (let i = 0; i < 4; i++){
    const k = f * 4 + i;
    if (f === 2 || f === 3){ uv.setXY(k, p.getX(k) + w / 2, p.getZ(k) + d / 2); info.set([seed, style, w, d], k * 4); }
    else { const fw = f < 2 ? d : w; uv.setXY(k, uv.getX(k) * fw, uv.getY(k) * h); info.set([seed, style, fw, h], k * 4); }
  }
  g.setAttribute('aInfo', new THREE.BufferAttribute(info, 4)); g.translate(x, y, z); (far ? FFAR : FNEAR).push(g);
}

const acs = [], pads = [];
function antenna(x, y, z){ const Lh = 8 + R() * 30; add('plain', cyl(.1, .32, Lh, 6), x, y + Lh / 2, z); halo(x, y + Lh + .2, z, 1.6, .06, .04, 4.5, .1 + R() * .9); if (Lh > 24) halo(x, y + Lh * .5, z, 1.2, .05, .03, 3, .1 + R() * .9); }
// um volume de torre com o relevo do seu estilo
function tower(cx, cz, w, d, y0, y1, seed, style, side, top, tinta = 0){
  const T = tinta * 20;      // cor e material do registro do lote, lidos pelo shader junto do estilo
  const th = y1 - y0, cy = y0 + th / 2, front = cz - side * d / 2, rel = (style === 1 || style === 3) ? 6 : 5;
  fbox(cx, cy, cz, w, th, d, seed, style + T);
  if (style === 0){
    const nb = Math.max(1, Math.round(w / 3.2)), cs = w / nb, nd = Math.max(1, Math.round(d / 3.2)), ds = d / nd;
    for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .13, .36, th, .3, seed, 5 + T);
    for (const sx of [-1, 1]) for (let j = 0; j <= nd; j++) fbox(cx + sx * (w / 2 + .13), cy, cz - d / 2 + j * ds, .3, th, .36, seed, 5 + T);
    const nf = Math.max(1, Math.round(th / 3.4)), fhh = th / nf;
    if (R() < .6) for (let k = 0; k < 22; k++) acs.push([cx - w / 2 + (Math.floor(R() * nb) + .5) * cs, y0 + Math.floor(R() * nf) * fhh + .55, front - side * .3]);
  } else if (style === 1){
    if (R() < .5){ const nb = Math.max(1, Math.round(w / 6.8)), cs = w / nb; for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .2, .18, th, .4, seed, 6 + T); }
  } else if (style === 2){
    const nf = Math.max(1, Math.round(th / 3.4)), fhh = th / nf; for (let k = 0; k < nf; k++) fbox(cx, y0 + (k + .3) * fhh, cz, w + .9, .2, d + .9, seed, 5 + T);
  } else if (style === 3){
    const nb = Math.max(1, Math.round(w / 2.4)), cs = w / nb; for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .22, .14, th, .46, seed, 6 + T);
  } else if (style === 7){
    // sacadas com mureta, em colunas alternadas
    const nb = Math.max(1, Math.round(w / 3.6)), cs = w / nb, nf = Math.max(1, Math.round(th / 3.0)), fhh = th / nf, off = Math.floor(R() * 2);
    for (let i = off; i < nb; i += 2) for (let k = 1; k < nf; k++){
      const bx = cx - w / 2 + (i + .5) * cs, by = y0 + k * fhh;
      fbox(bx, by + .04, front - side * .6, cs - .3, .12, 1.2, seed, 5 + T); fbox(bx, by + .6, front - side * 1.17, cs - .3, 1.0, .08, seed, 5 + T);
    }
  }
  fbox(cx, y1 + .5, cz, w + .4, 1.0, d + .4, seed, rel + T);
  if (!top) return;
  // cobertura: casa de máquinas, caixa d'água, condensadoras, antenas, heliponto, faixa luminosa, letreiro
  const px = cx + (R() - .5) * w * .25;
  fbox(px, y1 + 2.6, cz, w * (.3 + R() * .2), 3.2, d * (.3 + R() * .2), seed, rel + T);
  if (R() < .65) add('plain', cyl(1.5, 1.5, 2.4, 12), cx - w * .32, y1 + 2.2, cz + (R() - .5) * d * .4);
  for (let k = 0; k < 3; k++) add('plain', box(2.2, 1.1, 1.3), cx + w * .28 + (R() - .5) * 3, y1 + 1.55, cz + (k - 1) * d * .25);
  if (style === 1 && R() < .45) fbox(cx, y1 + 1.2, cz, w + .5, .3, d + .5, seed, 8);
  if (y1 > 105 && R() < .6) pads.push([cx + w * .1, y1 + 1.04, cz, Math.min(w, d) * .22]);
  else if (R() < .5){ const n = R() < .3 ? 3 : 1; for (let k = 0; k < n; k++) antenna(px + (k - (n - 1) / 2) * 2.2, y1 + 4.2, cz + (R() - .5) * d * .2); }
  if (R() < .14){ const sw = Math.min(w * .7, 16); fbox(cx, y1 + 3.4, front + side * .6, sw, 3.2, .4, sd(), 11); for (const sx of [-1, 1]) add('plain', box(.2, 2.4, .2), cx + sx * sw * .4, y1 + 1.6, front + side * .9); }
}
function building(x, z, w, h, d, side, o = {}){
  const seed = sd(), style = o.style ?? pick([0, 0, 1, 1, 1, 2, 2, 3, 7, 7]), shop = o.shop !== false;
  if (o.far){ fbox(x, h / 2, z, w, h, d, seed, style, true); if (R() < .25) halo(x, h + 6, z, 1.6, .06, .04, 5, .1 + R() * .9); return; }
  const bh = shop ? 4.4 + R() * 1.4 : 0, front = z - side * d / 2;
  // volumetria: lâmina simples, embasamento com torre recuada, topo escalonado ou duas lâminas
  const m = R(), mass = o.mass ?? (m < .3 ? 'podium' : (m < .5 ? 'step' : (m < .64 && w > 34 ? 'twin' : 'slab')));
  if (mass === 'podium'){
    const ph = bh + 3.6 * (1 + Math.floor(R() * 3)), iw = 2.5 + R() * 4, idp = 3 + R() * 5;
    tower(x, z, w, d, bh, ph, seed, style, side, false); tower(x, z + side * idp / 2, w - iw * 2, d - idp, ph + 1, h, seed, style, side, true);
  } else if (mass === 'step'){
    const y1 = h * (.7 + R() * .14);
    tower(x, z, w, d, bh, y1, seed, style, side, false); tower(x + (R() - .5) * w * .15, z + side * d * .1, w * (.55 + R() * .2), d * .7, y1 + 1, h, seed, style, side, true);
  } else if (mass === 'twin'){
    const gp = 3 + R() * 3, w2 = (w - gp) / 2;
    tower(x - (w2 + gp) / 2, z, w2, d, bh, h, seed, style, side, true); tower(x + (w2 + gp) / 2, z, w2, d, bh, h * (.7 + R() * .3), sd(), pick([0, 1, 2, 7]), side, true);
  } else tower(x, z, w, d, bh, h, seed, style, side, true);
  if (shop){
    fbox(x, bh / 2, z, w + .4, bh, d + .4, seed, 4);
    const rel = (style === 1 || style === 3) ? 6 : 5;
    if (R() < .55) fbox(x, bh + .13, front - side * 1.4, w + .4, .26, 2.8, seed, rel);
    // toldos: um por vão de loja (os vãos têm 3,6 m, contados do zero do mapa), logo abaixo da faixa do letreiro, para não tampar o nome
    else for (let kb = Math.ceil((x - w / 2 + .4) / 3.6); (kb + 1) * 3.6 < x + w / 2 - .4; kb++){ if (R() < .4){ const s2 = sd(), bx = (kb + .5) * 3.6, ty = bh * .76 - .1; fbox(bx, ty, front - side * .7, 3.3, .08, 1.3, s2, 10); fbox(bx, ty - .16, front - side * 1.33, 3.3, .3, .05, s2, 10); } }
    // as placas de bandeira (perpendiculares à fachada) saíram: mostravam uma marca sorteada, diferente da loja, e ficavam na frente do letreiro (defeito 24)
  }
  boxes.push([x - w / 2 - .25, x + w / 2 + .25, z - d / 2 - .25, z + d / 2 + .25, h + 4.4]);
}
function fillRow(side, x0, x1, zf = L.BL, shop = true, hMin = 42, hVar = 115){
  let x = x0;
  while (x < x1 - 12){
    let w = 22 + R() * 24; if (x + w > x1 || x1 - (x + w) < 14) w = x1 - x;
    const d = 28 + R() * 11, h = hMin + R() * R() * hVar, set = shop && R() < 0.28 ? 3 + R() * 5 : 0;
    building(x + w / 2, side * (zf + set + d / 2), w - 1.6, h, d, side, { shop });
    x += w;
  }
}

/* ---------- texturas dos marcos ---------- */
// MASP: caixa de vidro escuro com montantes verticais; cada imagem cobre 23,2 m de fachada (20 montantes) pela altura da caixa
function maspTex(){
  const W = 2048, H = 1024, A = cv(W, H), E = cv(W, H), a = A.getContext('2d'), e = E.getContext('2d');
  const ga = a.createLinearGradient(0, 0, 0, H); ga.addColorStop(0, '#1b2629'); ga.addColorStop(.5, '#131b1e'); ga.addColorStop(1, '#10171a'); a.fillStyle = ga; a.fillRect(0, 0, W, H);
  e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
  // luz interna fraca e irregular das galerias, vista através do vidro
  for (const [y0, y1] of [[.04, .46], [.54, .96]]) for (let i = 0; i < 20; i++){
    const x = i * W / 20, k = R(); if (k < .35) continue;
    const g = e.createLinearGradient(0, y0 * H, 0, y1 * H); g.addColorStop(0, `rgba(255,236,200,${(.1 + k * .32).toFixed(2)})`); g.addColorStop(1, `rgba(255,226,180,${(.03 + k * .1).toFixed(2)})`);
    e.fillStyle = g; e.fillRect(x, y0 * H, W / 20, (y1 - y0) * H);
    if (R() < .5){ e.fillStyle = 'rgba(0,0,0,.55)'; e.fillRect(x + 20 + R() * 40, (y1 - .09 - R() * .12) * H, 14 + R() * 30, .2 * H); }
  }
  for (let i = 0; i < 240; i++){ a.fillStyle = `rgba(190,215,220,${(R() * .05).toFixed(3)})`; a.fillRect(R() * W, R() * H, 2 + R() * 3, 30 + R() * 200); }      // escorridos de chuva no vidro
  for (let i = 0; i <= 20; i++){ const x = i * W / 20; a.fillStyle = '#07090a'; a.fillRect(x - 5, 0, 10, H); e.fillStyle = '#000'; e.fillRect(x - 6, 0, 12, H); }
  a.fillStyle = '#0a0d0e'; a.fillRect(0, H * .5 - 16, W, 32); e.fillStyle = '#000'; e.fillRect(0, H * .5 - 18, W, 36);
  const ta = tx(A, false), te = tx(E, false); ta.wrapS = te.wrapS = THREE.RepeatWrapping; return [ta, te];
}
// UV em metros a partir da posição e da normal, para as fotos não esticarem em peças de tamanhos diferentes
function worldUV(g, s){
  const p = g.attributes.position, n = g.attributes.normal, uv = g.attributes.uv;
  for (let i = 0; i < p.count; i++){ const ax = Math.abs(n.getX(i)), ay = Math.abs(n.getY(i)), az = Math.abs(n.getZ(i));
    if (ay > ax && ay > az) uv.setXY(i, p.getX(i) / s, p.getZ(i) / s); else if (ax > az) uv.setXY(i, p.getZ(i) / s, p.getY(i) / s); else uv.setXY(i, p.getX(i) / s, p.getY(i) / s); }
  return g;
}
// material padrão com foto: a cor pedida é dividida pela média da foto, para o tom final continuar o mesmo
const AVG = { 'tex/concreto': .23, 'tex/concreto_piso': .16, 'tex/reboco': .37, 'tex/metal': .035, 'tex/folhagem': .22, 'acg/porta_enrolar': .33, 'tex/granito': .077 };
function stdFoto(hex, dir, o = {}, normal = false){
  const c = new THREE.Color(hex).multiplyScalar(1 / AVG[dir]); const m = std({ ...o, color: c, map: tex(dir + '/cor.jpg', true) });
  if (normal){ m.normalMap = tex(dir + '/normal.jpg'); m.normalScale = new THREE.Vector2(.8, .8); }
  return m;
}
function pietroTex(){
  // térreo de vidro com 8 m de pé-direito; acima, chapa metálica perfurada (masp.org.br)
  const W = 256, H = 1024, A = cv(W, H), E = cv(W, H), a = A.getContext('2d'), e = E.getContext('2d');
  a.fillStyle = '#2a2c30'; a.fillRect(0, 0, W, H); e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
  a.fillStyle = '#34373c'; for (let x = 0; x < W; x += 4) a.fillRect(x, 0, 1, H);
  const base = H * 8 / 70, fh = (H - base) / 13;
  for (let f = 0; f < 13; f++){
    a.fillStyle = '#1b1d20'; a.fillRect(0, f * fh, W, 3);
    e.globalAlpha = .08 + R() * .22; e.fillStyle = R() < .7 ? '#ffe6bd' : '#e6f0ff'; e.fillRect(0, f * fh + fh * .25, W, fh * .5);
    if (R() < .5){ e.globalAlpha = .4; e.fillRect(R() * W * .6, f * fh + fh * .2, W * .3, fh * .6); }
  }
  e.globalAlpha = .5; e.fillStyle = '#000'; for (let x = 0; x < W; x += 3) e.fillRect(x, 0, 1, H - base);
  const g = e.createLinearGradient(0, H - base, 0, H); g.addColorStop(0, '#ffe9c6'); g.addColorStop(1, '#5a4326');
  e.globalAlpha = .45; e.fillStyle = g; e.fillRect(0, H - base, W, base); a.fillStyle = '#0c1114'; a.fillRect(0, H - base, W, base);
  e.globalAlpha = .9; e.fillStyle = '#000'; for (let x = 0; x < W; x += 32){ e.fillRect(x, H - base, 4, base); a.fillStyle = '#2b2f33'; a.fillRect(x, H - base, 4, base); }
  e.globalAlpha = 1;
  return [tx(A, false), tx(E, false)];
}
// cartaz de mobiliário urbano: anúncio de uma das marcas fictícias, com símbolo grande, nome e uma chamada
function adTex(i){
  const W = 256, H = 512, c = cv(W, H), g = c.getContext('2d');
  const [name, bg, fg, ic] = BRANDS[[20, 24, 16, 9][i % 4]];
  const tag = ['Seu café, do jeito que a manhã pede.', 'Aberto até a última fome.', 'Sinal cheio da Paulista ao litoral.', 'Sarou, curou, passou.'][i % 4];
  g.fillStyle = bg; g.fillRect(0, 0, W, H);
  const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, 'rgba(255,255,255,.10)'); gr.addColorStop(1, 'rgba(0,0,0,.28)'); g.fillStyle = gr; g.fillRect(0, 0, W, H);
  g.globalAlpha = .16; icon(g, ic, W * .5, H * .36, 150, fg, bg); g.globalAlpha = 1; icon(g, ic, W * .5, H * .36, 62, fg, bg);
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const words = name.split(' '), mid = Math.ceil(words.length / 2), lines = words.length > 2 ? [words.slice(0, mid).join(' '), words.slice(mid).join(' ')] : [name];
  lines.forEach((ln, k) => { g.font = '900 34px "Arial Black", Arial, sans-serif'; const fs = Math.min(1, 216 / g.measureText(ln).width); g.save(); g.translate(W / 2, H * .62 + k * 40); g.scale(fs, Math.max(fs, .75)); g.fillText(ln, 0, 0); g.restore(); });
  g.font = '500 15px Arial, sans-serif'; g.globalAlpha = .9; g.fillText(tag, W / 2, H * .62 + lines.length * 40 + 8, 224); g.globalAlpha = 1;
  g.fillRect(40, H - 46, W - 80, 2); g.font = '700 12px Arial, sans-serif'; g.fillText('MARCA FICTÍCIA', W / 2, H - 28);
  return tx(c, false);
}
function textTex(text, bg, fg, size = 60){
  const c = cv(256, 128), g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 256, 128);
  g.fillStyle = fg; g.font = `700 ${size * 2}px "Arial Narrow", Arial, sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle';
  g.save(); g.translate(128, 68); g.scale(.5, size < 40 ? 1.6 : .5); g.fillText(text, 0, 0); g.restore();
  return tx(c, false);
}
// frente de banca de jornal: prateleiras de revistas e jornais inventados
function bancaTex(){
  const c = cv(512, 256), g = c.getContext('2d'); g.fillStyle = '#17120e'; g.fillRect(0, 0, 512, 256);
  g.fillStyle = '#7a1414'; g.fillRect(0, 0, 512, 30); g.fillStyle = '#f3e9d0'; g.font = '700 21px Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('JORNAIS · REVISTAS · ÁGUA · RECARGA', 256, 16);
  const cols = ['#c8372d', '#e8b33a', '#2f6fb5', '#3c9a5f', '#e7e2d6', '#8a4aa8', '#e2703a', '#1f1f1f', '#d94f8a', '#49b3c4'];
  for (let row = 0; row < 3; row++){
    let x = 8; const y = 38 + row * 72;
    while (x < 500){ const w = 30 + R() * 22, col = pick(cols); g.fillStyle = col; g.fillRect(x, y, w, 60); g.fillStyle = col === '#e7e2d6' ? '#222' : '#fff'; g.fillRect(x + 4, y + 5, w - 8, 7); g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(x + 4, y + 18, w - 8, 26); g.fillStyle = 'rgba(255,255,255,.5)'; for (let k = 0; k < 2; k++) g.fillRect(x + 4, y + 48 + k * 5, (w - 8) * (.5 + R() * .5), 2); x += w + 5; }
    g.fillStyle = '#0c0907'; g.fillRect(0, y + 62, 512, 6);
  }
  return tx(c, false);
}
// escada descendo para a estação, vista de cima
function stairTex(){
  const c = cv(256, 64), g = c.getContext('2d');
  for (let i = 0; i < 16; i++){ const k = 1 - i / 16; g.fillStyle = `rgb(${Math.round(150 * k * k + 6)},${Math.round(138 * k * k + 6)},${Math.round(118 * k * k + 6)})`; g.fillRect(i * 16, 0, 16, 64); g.fillStyle = `rgba(255,240,200,${.5 * k})`; g.fillRect(i * 16 + 13, 0, 3, 64); }
  g.fillStyle = 'rgba(120,125,130,.9)'; g.fillRect(0, 30, 256, 4);
  return tx(c, false);
}
// placa de proibido estacionar
function signETex(){
  const c = cv(128, 128), g = c.getContext('2d'); g.fillStyle = '#f4f4f0'; g.fillRect(0, 0, 128, 128);
  g.strokeStyle = '#c21a1a'; g.lineWidth = 14; g.beginPath(); g.arc(64, 64, 52, 0, 6.283); g.stroke();
  g.fillStyle = '#111'; g.font = '900 64px Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('E', 64, 68);
  g.beginPath(); g.moveTo(28, 28); g.lineTo(100, 100); g.stroke();
  return tx(c, false);
}
function padTex(){
  const c = cv(256, 256), g = c.getContext('2d'); g.fillStyle = '#14301f'; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = '#d8c23a'; g.lineWidth = 12; g.beginPath(); g.arc(128, 128, 104, 0, 7); g.stroke();
  g.fillStyle = '#e8e8e8'; g.font = '900 150px Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('H', 128, 136);
  return tx(c, false);
}
// folhagem: um cartão com dezenas de folhas pintadas, recortado por transparência
function leafTex(){
  const S = 256, c = cv(S, S), g = c.getContext('2d');
  for (let i = 0; i < 230; i++){
    const a = R() * 6.283, r = Math.sqrt(R()) * 112, x = S / 2 + Math.cos(a) * r, y = S / 2 + Math.sin(a) * r * .9;
    g.save(); g.translate(x, y); g.rotate(R() * 6.283);
    g.fillStyle = `hsl(${92 + R() * 46}, ${30 + R() * 30}%, ${9 + R() * 26}%)`;
    g.beginPath(); g.ellipse(0, 0, 7 + R() * 9, 3 + R() * 4, 0, 0, 6.283); g.fill();
    g.restore();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

export const FI = { x: -268.5, z: -65.5, bw: 28, bd: 45, tw: 14, td: 38, h: 92 };
// troca de nível de detalhe das árvores conforme a distância (definida em buildCity)
export let updateTrees = () => {};
export const vents = [[-14, .1, 9], [70, .1, -6.4], [-150, .1, 5], [150, .3, -16.2], [22, .3, 15.6], [-96, .1, -9.4]];

// blocos de 230 m da cidade: cada um sai da placa de vídeo quando o jogador está a mais de 900 m e volta quando chega a menos de 860
export const BLOCOS = [];
export function atualizaBlocos(x){ for (const b of BLOCOS){ const d = Math.max(b.x0 - x, x - b.x1, 0); if (b.na && d > 900){ b.na = false; for (const m of b.malhas) m.visible = false; b.geo.dispose(); } else if (!b.na && d < 860){ b.na = true; for (const m of b.malhas) m.visible = true; } } }
// obra: esqueleto de concreto, tapume e grua
function construction(cx, front, w, d, side){
  const cz = front + side * d / 2, seed = sd(), H = 34;
  for (let y = 3.4; y <= H; y += 3.4) fbox(cx, y, cz, w, .28, d, seed, 5);
  for (const sx of [-1, -.33, .33, 1]) for (const sz of [-1, 0, 1]) fbox(cx + sx * (w / 2 - .4), H / 2, cz + sz * (d / 2 - .4), .5, H, .5, seed, 5);
  fbox(cx, 1.3, front - side * .2, w + .6, 2.6, .12, seed, 6);
  add('plain', box(.9, 52, .9), cx + w * .3, 26, cz); add('plain', box(34, .8, .8), cx + w * .3 - 8, 51, cz);
  halo(cx + w * .3, 52.5, cz, 1.6, .06, .04, 4, .5); halo(cx + w * .3 - 24, 51.4, cz, 1.6, .06, .04, 3, .8);
  halo(cx, 30, front, 1, .95, .85, 3.5); halo(cx - w * .3, 16, front, 1, .95, .85, 3);
  boxes.push([cx - w / 2, cx + w / 2, cz - d / 2, cz + d / 2, H]);
}
// prédios reais: cada planta do OpenStreetMap vira um volume com a frente, a largura e a altura do lote
function fromOSM(){
  for (const rec of OSM.split(';')){
    const [name, fl, hg, pts] = rec.trim().split('|');
    const P = pts.trim().split(/\s+/).map((t) => t.split(',').map(Number)).map(([a, b]) => [-a, b]);
    let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, A = 0;
    P.forEach(([x, z], i) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); const [x2, z2] = P[(i + 1) % P.length]; A += x * z2 - x2 * z; });
    A = Math.abs(A) / 2; const side = (z0 + z1) > 0 ? 1 : -1;
    if (name.startsWith('Museu de Arte') || name.startsWith('Edifício Luís')) continue;   // MASP e FIESP são modelados à parte
    let h = parseFloat(hg) || (parseFloat(fl) * 3.5) || NaN;
    if (side < 0 && x0 >= -283 && x1 <= -254 && h > 70) continue;
    if (h > 16 && A < 90) continue;
    if (side > 0 && x1 > -75.5 && x0 < -60.5) x1 = Math.min(x1, -76);                    // lote do Edifício Pietro Maria Bardi (nº 1510)
    const ratio = A / ((x1 - x0) * (z1 - z0));
    x0 = Math.max(x0, -346); x1 = Math.min(x1, 346); if (side > 0) z1 = Math.min(z1, 68); else z0 = Math.max(z0, -88);
    if (x1 - x0 < 5 || z1 - z0 < 5) continue;
    let front = side > 0 ? z0 : z1; if (Math.abs(front) < 21.5) front = side * 21.5;
    const w = x1 - x0, cx = (x0 + x1) / 2, dfull = Math.abs((side > 0 ? z1 : z0) - front), fa = Math.abs(front) < 32;
    if (dfull < 5) continue;
    // lote com corpo descrito em js/quadras.js: o prédio vem de lá, não do sorteio
    const lote = QUADRAS.find((q) => q.corpos && q.lado === side && cx > q.x0 - 2 && cx < q.x1 + 2 && Math.abs(front) < q.frente + 26); if (lote && lote.x0 < 335) continue;
    const volta = lote ? foto() : null;
    if (name === 'Em construção'){ construction(cx, front, w, Math.min(dfull, 40), side); if (volta) volta(); continue; }
    if (isNaN(h)) h = A > 500 ? 38 + R() * 40 : 4.5;
    if (h < 7){
      const f2 = front + side * .6, hh = Math.max(h, fa ? 4.6 : 3.2), d = Math.min(dfull - .6, 46), cz = f2 + side * d / 2, seed = sd();
      fbox(cx, hh / 2, cz, w + .5, hh, d + .5, seed, fa ? 4 : 5); fbox(cx, hh + .3, cz, w + .8, .6, d + .8, seed, 5);
      boxes.push([cx - w / 2 - .4, cx + w / 2 + .4, cz - d / 2 - .4, cz + d / 2 + .4, hh + 1]);
      if (volta) volta(); continue;
    }
    const d = Math.max(12, Math.min(dfull, dfull * Math.max(ratio, .5))), cz = front + side * d / 2;
    const style = /Banco Central|Justiça/.test(name) ? 3 : (/Baronesa|Saint/.test(name) ? 7 : (/Corporate|Ourinvest|Funcef/.test(name) ? 1 : undefined));
    building(cx, cz, w - 1, h, d, side, { style, shop: fa, mass: 'slab' }); if (volta) volta();
  }
}

// guarda o tamanho das listas para desfazer o que for sorteado e não deve aparecer
function foto(){ const L = [FNEAR, FFAR, halos, boxes, acs, pads], n = L.map((l) => l.length), g = {}; for (const k in G) g[k] = G[k].length; return () => { L.forEach((l, i) => { l.length = n[i]; }); for (const k in G) if (g[k] === undefined) delete G[k]; else G[k].length = g[k]; }; }
// ---------- trecho novo (recado DR 4): prédios de trás pelos contornos do mapa e a ponta depois da Consolação
function leste(){
  comSemente(2523, () => {
    for (const [x0, x1, z0, z1, h] of FUNDOS_LESTE){ const w = x1 - x0, d = z1 - z0, cx = (x0 + x1) / 2, cz = (z0 + z1) / 2, seed = sd(), st = h < 14 ? 2 : pick([0, 0, 1, 2, 3, 7, 7]); fbox(cx, h / 2, cz, w, h, d, seed, st); fbox(cx, h + .5, cz, w + .4, 1, d + .4, seed, st === 1 || st === 3 ? 6 : 5); if (h > 30) fbox(cx + w * .1, h + 2.4, cz, w * .35, 3, d * .35, seed, 5); boxes.push([x0 - .25, x1 + .25, z0 - .25, z1 + .25, h + 2]); }
    // fecham os quarteirões por trás, onde o mapa não tem nada perto do eixo; nenhum fica no meio de uma rua transversal
    for (const s of [-1, 1]) for (const [z, a] of s > 0 ? [[78, 40], [132, 60]] : [[100, 40], [150, 70]]) for (let x = 352; x < 1080;){ const w = 20 + R() * 20, d = 24 + R() * 10, cx = x + w / 2, cz = s * (z + d / 2), h = a + R() * R() * 60;
      if (!inStreet(cx - w / 2, s) && !inStreet(cx + w / 2, s) && !inStreet(cx, s) && !FUNDOS_LESTE.some(([a0, a1, b0, b1]) => a0 < cx + w / 2 && a1 > cx - w / 2 && b0 < cz + d / 2 && b1 > cz - d / 2) && !QUADRAS.some((q) => q.lado === s && (q.corpos || []).some((c) => c.x0 < cx + w / 2 && c.x1 > cx - w / 2 && q.frente + (c.recuo || 0) + (c.prof || 30) > z))){ const seed = sd(), st = pick([0, 0, 1, 2, 3, 7]); fbox(cx, h / 2, cz, w - 1.6, h, d, seed, st); fbox(cx, h + .5, cz, w - 1.2, 1, d + .4, seed, 5); boxes.push([cx - w / 2, cx + w / 2, cz - d / 2, cz + d / 2, h + 2]); }
      x += w; }
    // horizonte para além da Consolação
    for (let gx = 860; gx <= 1560; gx += 68) for (let gz = -700; gz <= 700; gz += 68){ const x = gx + (R() - .5) * 26, z = gz + (R() - .5) * 26; if (x < 1100 && z > -215 && z < 170) continue; if (Math.abs(z) < 34) continue; building(x, z, 24 + R() * 20, 28 + R() * R() * 120, 24 + R() * 20, 1, { far: true, shop: false }); }
  });
}

export function buildCity(scene, camera){
  facadeMat.uniforms.uSigns.value = signAtlas();

  fromOSM();
  // fileiras de trás (fora dos dados): fecham os quarteirões
  fillRow(-1, -340, -60, 96, false, 40, 80); fillRow(-1, 133, 340, 96, false, 40, 80);
  fillRow(-1, -340, 340, 150, false, 70, 110); fillRow(1, -340, 340, 74, false, 40, 90);
  // horizonte: prédios simples em todas as direções, para o drone nunca ver o fim do mundo
  for (let gx = -820; gx <= 820; gx += 68) for (let gz = -700; gz <= 700; gz += 68){
    const x = gx + (R() - .5) * 26, z = gz + (R() - .5) * 26;
    if (Math.abs(x) < 380 && z > -215 && z < 140) continue;
    const volta = x > 330 && z > -215 && z < 170 ? foto() : null; building(x, z, 24 + R() * 20, 28 + R() * R() * 120, 24 + R() * 20, 1, { far: true, shop: false }); if (volta) volta();
  }
  for (let i = 0; i < 1400; i++){
    const x = (R() - .5) * 1900, z = (R() - .5) * 1600; if (Math.abs(x) < 360 && z > -150 && z < 76) continue;
    const w = R() < .3; halo(x, 7 + R() * 4, z, w ? 1 : .8, w ? .78 : .9, w ? .5 : 1, 2.2 + R() * 2.4); if (x > 340 && z > -150 && z < 76) halos.pop();
  }

  leste();

  /* postes (luminária de LED voltada para baixo) e lixeiras */
  for (const s of [-1, 1]){
    for (let x0 = -320; x0 <= 928; x0 += 32){
      let x = x0; const st = STREETS.find(([sx, hw, sd2]) => Math.abs(x0 - sx) < hw && (sd2 === 0 || sd2 === s));
      if (st) x = st[0] + (x0 >= st[0] ? 1 : -1) * (st[1] + 1.5);        // poste que cairia na boca de uma rua vai para a esquina
      add('plain', cyl(.1, .15, 10.5, 8), x, 5.25, s * 14.6);
      add('plain', box(.13, .13, 2.8), x, 10.42, s * 13.3);
      add('plain', box(1.1, .1, .44), x, 10.36, s * 12.0);
      add('lampHead', box(.9, .03, .3), x, 10.29, s * 12.0);
      halo(x, 10.22, s * 12.0, .43, .47, .5, 3.4); lamps.push([x, s * 12.0]);
      boxes.push([x - .16, x + .16, s * 14.6 - .16, s * 14.6 + .16, 10.6]);
      const bx = x0 + 9; if (!inStreet(bx, s)){ add('plain', cyl(.24, .2, .8, 10), bx, .85, s * 14.5); add('plain', cyl(.04, .04, .5, 6), bx, .35, s * 14.5); }
    }
  }
  /* bancas de jornal nas posições reais (OpenStreetMap), abertas para a calçada */
  BANCAS.forEach(([x, s]) => {
    const z = s * 16.7;
    add('plain', box(4.4, 2.5, 2.3), x, 1.4, z); add('plain', box(5.2, .14, 3.5), x, 2.72, z + s * .45);
    const fg = new THREE.PlaneGeometry(4.1, 2.0); if (s < 0) fg.rotateY(Math.PI); add('banca', fg, x, 1.42, z + s * 1.17);
    add('warmStrip', box(4.0, .07, .06), x, 2.58, z + s * 1.9); halo(x, 2.3, z + s * 1.7, .9, .7, .45, 2.4);
    for (const dx of [-2.35, 2.35]){ const rg = new THREE.PlaneGeometry(1.0, 1.7); rg.rotateY(dx > 0 ? Math.PI / 2 : -Math.PI / 2); add('banca', rg, x + dx * 1.0, 1.4, z + s * 1.75); add('plain', box(.06, 1.9, 1.1), x + dx * .985, 1.3, z + s * 1.75); }
    boxes.push([x - 2.3, x + 2.3, z - 1.2, z + 1.2, 2.8]);
  });

  /* MASP: 74 m entre eixos dos pilares, caixa de 70 x 30 m suspensa a 8 m, pilares de 4 x 2,5 m, vigas de 3,5 x 2,5 m */
  {
    const zc = (MASP.z0 + MASP.z1) / 2;
    for (const sx of [-1, 1]) for (const z of [MASP.f1, MASP.f2]){
      add('red', box(4, 25.8, 2.5), sx * 37, 12.9, z); boxes.push([sx * 37 - 2, sx * 37 + 2, z - 1.25, z + 1.25, 26]);
      add('warmStrip', box(.5, .1, .5), sx * 34.4, .22, z); halo(sx * 34.4, .5, z, .9, .5, .35, 2.4);
    }
    for (const z of [MASP.f1, MASP.f2]) add('red', box(78, 3.5, 2.5), 0, 24.05, z);
    add('concrete', box(70, 1.2, 30), 0, 8.6, zc); add('concrete', box(70, 1.2, 30), 0, 21.4, zc); add('concrete', box(70.2, .45, 30.2), 0, 15, zc);
    add('maspGlass', box(69.6, 11.6, 29.6), 0, 15, zc);
    for (let i = 0; i < 9; i++) for (const z of [zc - 9, zc, zc + 9]) add('downLight', box(.5, .05, .5), -32 + i * 8, 7.97, z);
    add('concrete', box(5, 8, 7), -24, 4, zc + 5); boxes.push([-26.5, -21.5, zc + 1.5, zc + 8.5, 8]);
    add('concrete', box(100, 1.1, .4), 0, .7, 52); boxes.push([-50, 50, 51.7, 52.3, 1.3]);
    boxes.push([MASP.x0, MASP.x1, MASP.z0, MASP.z1, 26, 8]);     // a caixa suspensa: só bloqueia o drone entre 8 e 26 m
  }
  add('pietro', box(14, 70, 30), -68, 35, 41); boxes.push([-75, -61, 26, 56, 70]);      // nº 1510: x = 1510 - 1578

  /* FIESP: tronco de pirâmide de 92 m, recuado sobre um embasamento de 11,6 m, com o painel de LED voltado para a avenida */
  {
    const { bw, bd, tw, td, h } = FI, y0 = 11.6;
    const b = [[-bw / 2, y0, bd / 2], [bw / 2, y0, bd / 2], [bw / 2, y0, -bd / 2], [-bw / 2, y0, -bd / 2]], t = [[-tw / 2, h, td / 2], [tw / 2, h, td / 2], [tw / 2, h, -td / 2], [-tw / 2, h, -td / 2]];
    const P = [];
    for (let i = 0; i < 4; i++){ const j = (i + 1) % 4; P.push(...b[i], ...b[j], ...t[j], ...b[i], ...t[j], ...t[i]); }
    P.push(...t[0], ...t[1], ...t[2], ...t[0], ...t[2], ...t[3]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, std({ color: 0x0c0c0f, roughness: .35, metalness: .5 })); m.position.set(FI.x, 0, FI.z); scene.add(m);
    fbox(-261.5, y0 / 2, -66, 33, y0, 85, sd(), 6);                          // embasamento (centro cultural)
    add('lobbyGlow', box(24, 3.4, .3), -261.5, 2.3, -23.3); for (let i = 0; i <= 8; i++) add('plain', box(.14, 3.5, .1), -273.5 + i * 3, 2.3, -23.1);
    boxes.push([-278.2, -244.8, -108.5, -23.2, y0], [FI.x - bw / 2, FI.x + bw / 2, FI.z - bd / 2, FI.z + bd / 2, h]);
    halo(FI.x, h + 6, FI.z, 1.6, .06, .04, 5, .37); add('plain', cyl(.15, .3, 12, 6), FI.x, h + 6, FI.z);
    const ya = 14, yb = 90, k = (y) => (y - y0) / (h - y0), hw = (y) => THREE.MathUtils.lerp(bw / 2, tw / 2, k(y)) - .8, zz = (y) => THREE.MathUtils.lerp(bd / 2, td / 2, k(y)) + .3;
    const lg = new THREE.BufferGeometry();
    lg.setAttribute('position', new THREE.Float32BufferAttribute([-hw(ya), ya, zz(ya), hw(ya), ya, zz(ya), hw(yb), yb, zz(yb), -hw(yb), yb, zz(yb)], 3));
    lg.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 1, 0, 1, 1, 0, 1], 2)); lg.setIndex([0, 1, 2, 0, 2, 3]);
    const led = new THREE.Mesh(lg, new THREE.ShaderMaterial({
      uniforms: { uTime: U.time, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLampOn: U.lampOn },
      vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
      fragmentShader: NOISE + FOGU + `varying vec2 vUv; varying float vD; uniform float uTime, uLampOn;
      void main(){
        vec2 grid = vec2(64.,190.); vec2 cell = floor(vUv*grid), f = fract(vUv*grid)-.5, p = cell/grid; float t = uTime*.22;
        float n1 = fbm(p*vec2(2.,6.)+vec2(t,-t*.7)), n2 = fbm(p*vec2(4.,3.)-vec2(t*.6,t));
        float band = sin((p.y*5.+n1*3.-t*2.)*3.14159);
        vec3 col = mix(vec3(.04,.3,1.), vec3(1.,.08,.5), smoothstep(.3,.7,n1));
        col = mix(col, vec3(1.,.5,.06), smoothstep(.45,.8,n2)); col = mix(col, vec3(.1,.95,.6), smoothstep(.6,1.,band)*.6);
        float bright = .25+.75*smoothstep(-.3,.9,band*n2*2.2);
        float px = fwidth(vUv.x*grid.x); float dotm = mix(smoothstep(.5,.22,length(f)), .55, clamp(px*1.6,0.,1.));
        vec3 apagado = vec3(.05,.052,.056)*(.55+.45*dotm);                    // de dia o telão fica desligado: chapa escura perfurada
        gl_FragColor = vec4(mix(mix(apagado, col*bright*dotm*2.6, uLampOn), uFogColor, fogAmt(vD)*.85), 1.);
      }`,
    })); led.position.set(FI.x, 0, FI.z); scene.add(led);
  }

  /* Parque Trianon: grade, portal em frente ao MASP e luzes dos caminhos */
  const FZ = L.FENCE, [PX0, PX1] = PARK;
  {
    for (const [a, b] of [[PX0, -3.2], [3.2, PX1]]){
      add('iron', box(b - a, .09, .09), (a + b) / 2, 2.2, FZ); add('iron', box(b - a, .09, .09), (a + b) / 2, .5, FZ);
      add('concrete', box(b - a, .45, .4), (a + b) / 2, .22, FZ);
      boxes.push([a, b, FZ - .3, FZ + .3, 2.5]);
      for (let x = a; x <= b + .01; x += 10.45) add('stone', box(.6, 2.85, .6), x, 1.42, FZ);
    }
    const parkLamps = [];
    for (const sx of [-1, 1]){ add('stone', box(1.3, 4.5, 1.3), sx * 3.6, 2.25, FZ); add('stone', box(1.7, .3, 1.7), sx * 3.6, 4.6, FZ); halo(sx * 3.6, 5, FZ, .8, .6, .36, 2.2); add('warmStrip', box(.4, .4, .4), sx * 3.6, 4.95, FZ); }
    for (let i = 0; i < 14; i++){ const x = PX0 + 6 + R() * (PX1 - PX0 - 12), z = -34 - R() * 70; add('plain', cyl(.05, .07, 3.6, 6), x, 1.95, z); add('warmStrip', box(.3, .22, .3), x, 3.85, z); halo(x, 3.85, z, .8, .58, .32, 3); parkLamps.push([x, z]); }
    bakeParkMap(parkLamps);
    boxes.push([PX0 - .3, PX1 + .3, -111, -110, 3], [PX0 - .3, PX0 + .3, -110, FZ, 2.5], [PX1 - .3, PX1 + .3, -110, FZ, 2.5]);
    for (const x of [PX0, PX1]){ add('iron', box(.09, .09, 85), x, 2.2, FZ - 42.7); add('concrete', box(.4, .45, 85), x, .22, FZ - 42.7); }
  }

  /* pontos de ônibus e entradas do metrô nas posições reais */
  stops.push(...BUS);
  stops.forEach(([x, s], i) => {
    const z = s * 15.7;
    add('plain', box(9, .14, 2.3), x, 2.92, z);
    for (const dx of [-4.2, 4.2]) add('plain', cyl(.06, .06, 2.75, 6), x + dx, 1.52, z + s * .95);
    add('glass', box(8.4, 1.9, .05), x, 1.6, z + s * 1.0);
    add('plain', box(7, .08, .5), x, .65, z + s * .65);
    add('ad' + (i % 4), box(.16, 2.1, 1.35), x + 4.35, 1.65, z);
    halo(x + 4.35, 1.75, z, .6, .56, .6, 2.6);
    add('plain', cyl(.04, .04, 3.1, 6), x - 5.3, 1.7, s * 14.4); add('busSign', box(.5, .62, .04), x - 5.3, 2.95, s * 14.4);
  });
  METRO.forEach(([mx, s]) => {
    const zc = s * 19.4;
    for (const dz of [-1.25, 1.25]){ add('glass', box(8, 1.1, .06), mx, .9, zc + dz); add('concrete', box(8.2, .2, .2), mx, .25, zc + dz); add('plain', box(8.1, .05, .08), mx, 1.47, zc + dz); }
    add('glass', box(.06, 1.1, 2.5), mx - 4, .9, zc); add('concrete', box(.2, .2, 2.7), mx - 4, .25, zc);
    add('plain', box(.45, 3.7, .45), mx + 5.2, 2, zc); add('metro', box(1.5, .75, .5), mx + 5.2, 4.05, zc);
    halo(mx + 5.2, 4.05, zc, .3, .45, 1, 2.6); halo(mx, .8, zc, .8, .68, .48, 4);
    const g = new THREE.PlaneGeometry(7.6, 2.3); g.rotateX(-Math.PI / 2); add('stair', g, mx, .17, zc);
    boxes.push([mx - 4.1, mx + 4.1, zc - 1.4, zc + 1.4, 1.5]);
  });

  /* mobiliário de calçada: canteiros das árvores, bicicletários, placas, totens de anúncio */
  for (const s of [-1, 1]){
    for (let x = -304; x <= 928; x += 32){
      if (inStreet(x, s) || inStreet(x + 1.2, s) || inStreet(x - 1.2, s) || (s > 0 && x > -42 && x < 40) || (x > 335 && METRO.some(([m, ms]) => ms === s && Math.abs(m - x) < 7))) continue;
      const z = s * 21;
      for (const d of [-1.05, 1.05]){ add('concrete', box(2.3, .2, .16), x, .25, z + d); add('concrete', box(.16, .2, 2.3), x + d, .25, z); }
      add('soil', box(1.96, .1, 1.96), x, .21, z);
    }
    for (let x = -288; x <= 928; x += 64){
      const bx = x + 14; if (inStreet(bx, s) || inStreet(bx + 3, s) || METRO.some(([m, ms]) => ms === s && Math.abs(m - bx) < 9) || stops.some(([m, ms]) => ms === s && Math.abs(m - bx) < 9) || BANCAS.some(([m, ms]) => ms === s && Math.abs(m - bx) < 6)) continue;
      for (let k = 0; k < 4; k++){ const rx = bx + k * .85; boxes.push([rx - .04, rx + .04, s * 15.5 - .37, s * 15.5 + .37, .88]); for (const dz of [-.33, .33]) add('steel', cyl(.022, .022, .8, 6), rx, .55, s * 15.5 + dz); add('steel', box(.045, .045, .7), rx, .95, s * 15.5); }
      // placa de trânsito
      const px = x + 26; if (!inStreet(px, s)){ add('plain', cyl(.035, .035, 2.9, 6), px, 1.6, s * 14.25); const dg = new THREE.CylinderGeometry(.3, .3, .025, 24); dg.rotateZ(Math.PI / 2); add('signE', dg, px, 2.75, s * 14.25); }
    }
    for (const [sx, hw, sd2] of STREETS){
      if (sd2 !== 0 && sd2 !== s) continue;
      for (const e of [-1, 1]){ const px = sx + e * (hw + 1.1); add('plain', cyl(.04, .04, 3.3, 6), px, 1.8, s * 14.35); add('placa', box(1.05, .27, .03), px, 3.2, s * 14.35); add('placaLisa', box(.03, .27, .9), px, 2.9, s * 14.35); }
    }
  }
  [[-140, -1], [90, 1], [196, -1], [-60, 1], [300, 1], [-300, -1], [371, -1], [492, 1], [552, -1], [650, 1], [712, -1], [806, 1], [872, -1], [905, 1]].forEach(([x, s], i) => {
    add('plain', box(.2, .45, 1.0), x, .37, s * 15.3); add('ad' + ((i + 2) % 4), box(.16, 1.9, 1.25), x, 1.55, s * 15.3); add('plain', box(.22, .12, 1.35), x, 2.56, s * 15.3);
    halo(x, 1.6, s * 15.3, .5, .48, .52, 2.2); boxes.push([x - .2, x + .2, s * 15.3 - .7, s * 15.3 + .7, 2.6]);
  });
  // base comunitária de segurança e posto de informações turísticas (nomes públicos, posições do OpenStreetMap)
  add('booth', box(3.4, 2.6, 2.3), -13, 1.45, -22.9); add('plain', box(3.8, .14, 2.8), -13, 2.82, -22.7); add('boothSign', box(2.6, .34, .04), -13, 2.5, -21.73); add('lobbyGlow', box(2.2, .8, .04), -13, 1.7, -21.74);
  boxes.push([-14.8, -11.2, -24.1, -21.7, 2.9]); halo(-13, 2.2, -21.4, .6, .7, 1, 2.2);
  add('booth', box(3, 2.5, 3), 281, 1.4, -33); add('plain', box(3.6, .14, 3.6), 281, 2.72, -33); add('infoSign', box(2.4, .34, .04), 281, 2.4, -31.47); add('lobbyGlow', box(2, .9, .04), 281, 1.6, -31.48);
  boxes.push([279.4, 282.6, -34.6, -31.4, 2.8]); halo(281, 2.1, -31.1, .9, .8, .55, 2.2);
  // estátua do Anhanguera, em frente ao parque
  add('stone', box(1.5, 2.3, 1.5), -8.6, 1.3, -22.6); add('bronze', box(.52, 1.15, .36), -8.6, 3.02, -22.6); add('bronze', box(.72, .95, .42), -8.6, 4.05, -22.6);
  add('bronze', new THREE.SphereGeometry(.2, 12, 9), -8.6, 4.75, -22.6); add('bronze', cyl(.035, .035, 2.5, 6), -8.1, 3.7, -22.4); add('bronze', box(.2, .75, .2), -8.18, 4.15, -22.5);
  boxes.push([-9.4, -7.8, -23.4, -21.8, 5]);

  /* materiais e malhas */
  /* térreos reais (js/quadras.js): o que a fachada sozinha não mostra */
  for (const q of QUADRAS){ const sd = q.lado, fz = sd * q.frente, w = q.x1 - q.x0, cx = (q.x0 + q.x1) / 2;
    for (const e of (q.extras || [])){
      if (e === 'marquise_marca'){ add('marca', box(w + .6, 1.2, 3.6), cx, 5.0, fz - sd * 1.6); add('warmStrip', box(w - 1, .05, .12), cx, 4.37, fz - sd * 3.0); }                // laje contínua na cor da marca, luz embaixo
      if (e === 'marquise_marrom'){ add('bronze', box(w, .45, 4.2), cx, 6, fz - sd * 1.9); for (let x = q.x0 + 2; x < q.x1; x += 6) add('bronze', box(.3, .5, 4), x, 6.4, fz - sd * 1.9); }
      if (e === 'arcada'){ const n = 4, vao = w / n, alt = 6.9, nasc = 2.5, topo = 5.9, meio = .5;      // arcos arredondados que nascem do pilar como um cogumelo: uma peça só, recortada
        const forma = new THREE.Shape(); forma.moveTo(0, 0);
        for (let i = 0; i < n; i++){ const xl = i * vao + meio, xr = (i + 1) * vao - meio; forma.lineTo(xl, 0); forma.lineTo(xl, nasc); forma.absellipse((xl + xr) / 2, nasc, (xr - xl) / 2, topo - nasc, Math.PI, 0, true); forma.lineTo(xr, 0); }
        forma.lineTo(w, 0); forma.lineTo(w, alt); forma.lineTo(0, alt); forma.lineTo(0, 0);
        const ga = new THREE.ExtrudeGeometry(forma, { depth: 2.4, bevelEnabled: false, curveSegments: 18 }); add('creme', ga, q.x0, 0, sd < 0 ? fz + 1 : fz - 3.4);
        for (let i = 0; i <= n; i++){ const x = q.x0 + i * vao, zc = (sd < 0 ? fz + 1 : fz - 3.4) + 1.2; boxes.push([x - meio, x + meio, zc - 1.2, zc + 1.2, alt]); }
        add('concrete', box(w, .4, 1.2), cx, alt - .2, fz - sd * .5);
        add('warmStrip', box(w - 1.5, .07, .12), cx, 4.6, fz - sd * .22); for (let i = 0; i < n; i++) halo(q.x0 + (i + .5) * vao, 4.3, fz - sd * .8, 1.0, .78, .5, 3.2); }

      // loja preta de dois níveis: o telão fica todo acima da marquise do prédio (que chega a 6,1 m), para nada atravessar a frente dele
      if (e === 'telao'){ add('pretoLoja', box(15, 9.4, .5), q.x0 + 8, 6.3 + 4.7, fz - sd * .3); add('telaoLoja', box(9, 4, .12), q.x0 + 8, 9.4, fz - sd * .62); halo(q.x0 + 8, 9.4, fz - sd * 1.2, .5, .6, 1.0, 7); }
      if (e === 'letreiro_topo'){ add('pretoLoja', box(12, 1.9, .4), q.x1 - 8, 12.6, fz - sd * .1); add('letreiroLoja', box(9.5, 1.1, .1), q.x1 - 8, 12.6, fz - sd * .36); }
      // passarelas de concreto entre as duas torres estreitas, uma a cada quatro andares
      if (e === 'passarelas') for (let y = 16; y < 66; y += 13.6){ add('concrete', box(8.6, .5, 3), 428, y, fz + sd * 9); add('concrete', box(8.6, 1, .16), 428, y + .75, fz + sd * 7.6); add('concrete', box(8.6, 1, .16), 428, y + .75, fz + sd * 10.4); }
      // casca curva de concreto aparente sobre a entrada da galeria: um trecho de cilindro deitado, com a borda grossa
      if (e === 'casca'){ const xc = 521, raio = 8.4, forma = new THREE.Shape(); forma.absarc(0, 0, raio, 0, Math.PI, false); forma.absarc(0, 0, raio - .55, Math.PI, 0, true); const g = new THREE.ExtrudeGeometry(forma, { depth: 6.5, bevelEnabled: false, curveSegments: 22 }); g.scale(1, 1.12, 1); add('concrete', comIndice(g), xc, .3, sd > 0 ? fz - 4.6 : fz - 1.9); add('warmStrip', box(12, .07, .14), xc, 5.4, fz - sd * .4);
        for (const dx of [-8.1, 8.1]) boxes.push([xc + dx - .4, xc + dx + .4, Math.min(fz - sd * 4.6, fz + sd * 1.9), Math.max(fz - sd * 4.6, fz + sd * 1.9), 5]); halo(xc, 4.6, fz - sd * 1.5, 1, .78, .5, 4); }
      if (e === 'marquise_branca'){ add('casaBranca', box(w - 1, .55, 4.2), cx, 5.35, fz - sd * 2); add('warmStrip', box(w - 3, .05, .12), cx, 5.05, fz - sd * 3.4); for (let x = q.x0 + 5; x < q.x1; x += 9.4){ add('concrete', cyl(.22, .22, 5.1, 12), x, 2.65, fz - sd * 3.5); boxes.push([x - .25, x + .25, fz - sd * 3.5 - .25, fz - sd * 3.5 + .25, 5]); } }
      // galeria aberta no térreo: pilares largos na frente e a boca acesa a cada 24 m
      if (e === 'galeria_aberta'){ for (let x = q.x0 + 4; x < q.x1; x += 9.6){ add('concrete', box(.9, 5.6, .9), x, 2.8, fz - sd * 1.1); boxes.push([x - .5, x + .5, fz - sd * 1.1 - .5, fz - sd * 1.1 + .5, 5.6]); } add('concrete', box(w, .5, 2.6), cx, 5.75, fz - sd * .9); for (let x = q.x0 + 14; x < q.x1; x += 24){ halo(x, 3.6, fz - sd * .9, 1, .8, .52, 4); } add('warmStrip', box(w - 3, .06, .12), cx, 5.45, fz - sd * 2); }
      // base de estrutura em diagonal: treliça em V na altura do térreo alto
      if (e === 'diagonais') for (let k = 0; k < 4; k++) for (const ld of [-1, 1]){ const g = box(.55, 11.6, .55); g.rotateZ(ld * .31); add('plain', g, q.x0 + 4.6 + k * 7 + ld * 1.75, 5.6, fz - sd * 1.1); }
      if (e === 'marquise_curva'){ const forma = new THREE.Shape(); forma.moveTo(-9, 0); forma.quadraticCurveTo(0, 6.5, 9, 0); forma.lineTo(-9, 0); const g = new THREE.ExtrudeGeometry(forma, { depth: .55, bevelEnabled: false, curveSegments: 20 }); g.rotateX(sd < 0 ? Math.PI / 2 : -Math.PI / 2); add('red', comIndice(g), q.x0 + 16, sd < 0 ? 4.6 : 4.05, fz); add('warmStrip', box(12, .05, .12), q.x0 + 16, 3.98, fz - sd * 1.2); }
      if (e === 'portico'){ for (const x of [q.x0 + 1, q.x1 - 1]){ add('concrete', box(1.2, 8, 1.2), x, 4, fz - sd * 6); boxes.push([x - .6, x + .6, fz - sd * 6 - .6, fz - sd * 6 + .6, 8]); } add('concrete', box(w, 1.3, 1.6), cx, 8.3, fz - sd * 6); }
    } }
  /* ---------- calçada viva (recado BZ, item 5) ---------- */
  // totens pretos nas quatro esquinas de cada cruzamento, com a placa do nome da rua nas duas faces
  for (const X of XS){ const hw = (STREETS.find((t) => t[0] === X) || [0, 6.5])[1];
    for (const sx of [-1, 1]) for (const sz of [-1, 1]){ const x = X + sx * (hw + 1.7), z = sz * 15.2;
      add('totem', box(.34, 4.3, .52), x, 2.25, z); add('totem', box(.46, .12, .64), x, .16, z);
      for (const f of [-1, 1]){ const pg = new THREE.PlaneGeometry(1.2, .3); pg.rotateY(f > 0 ? Math.PI / 2 : -Math.PI / 2); add('placa', pg, x + f * .18, 3.75, z); }
      add('warmStrip', box(.35, .05, .3), x, 4.42, z); boxes.push([x - .22, x + .22, z - .3, z + .3, 4.4]); } }
  // estação de bicicletas compartilhadas: cores e desenho próprios, sem marca
  { const x0 = 14, z = 15.35, n = 9;
    add('totem', box(n * .78 + .4, .09, .5), x0 + (n - 1) * .39, .2, z); add('totem', box(.5, 2.1, .14), x0 - 1.1, 1.2, z); add('lobbyGlow', box(.38, .7, .02), x0 - 1.1, 1.55, z - .08);
    for (let i = 0; i < n; i++){ const x = x0 + i * .78; add('totem', box(.16, .72, .3), x, .52, z + .05);
      if (i % 4 === 2) continue;                                                             // vaga vazia
      // bicicleta de lado para a rua: rodas, quadro, garfo, selim, guidão e cesto
      for (const dz of [-.52, .52]){ const r = new THREE.TorusGeometry(.33, .028, 6, 20); r.rotateY(Math.PI / 2); add('biciPreto', r, x, .5, z + .75 + dz); }
      const tubo = (y0, z0, y1, z1, e = .045) => { const L = Math.hypot(y1 - y0, z1 - z0), g = box(e, L, e); g.rotateX(Math.atan2(z1 - z0, y1 - y0)); add('biciQuadro', g, x, .17 + (y0 + y1) / 2, z + .75 + (z0 + z1) / 2); };
      tubo(.33, .52, .78, .2); tubo(.33, .0, .82, .22, .05); tubo(.33, .0, .33, -.52); tubo(.78, -.3, .33, -.52); tubo(.86, -.28, .33, .0); tubo(.33, .52, .95, .38);
      add('biciPreto', box(.14, .05, .26), x, 1.06, z + .75 - .28); add('biciPreto', box(.5, .04, .04), x, 1.13, z + .75 + .38); add('biciQuadro', box(.3, .2, .22), x, .98, z + .75 + .56); }
    boxes.push([x0 - 1.4, x0 + n * .78, z - .3, z + 1.7, 1.2]); }
  // ambulantes: mesa com mercadoria, guarda-sol listrado e caixa térmica, encostados na fachada onde ela recua; o vendedor fica entre a mesa e o prédio
  const AMB = [[-228, -1, 0], [-103, -1, 1], [-70, -1, 0], [-126, 1, 1], [163, 1, 0], [286, 1, 1], [215, -1, 1], [-205, 1, 0], [388, -1, 0], [456, -1, 1], [620, -1, 0], [735, -1, 1], [842, -1, 0]];
  const addFixo = add, ambulante = ([x, s, tipo], k) => { const add = globalThis.__ruaViva ? () => null : addFixo; (globalThis.__ambulantes ||= []).push([x, s, tipo]); const zm = s * 22.0, zv = s * 22.85;
    add('panoAmb', box(1.7, .74, .8), x, .52, zm); add('mercadoria', box(1.6, .1, .72), x, .94, zm);
    for (let i = 0; i < 9; i++) add('mercadoria', R() < .5 ? box(.16 + R() * .14, .1 + R() * .16, .16 + R() * .1) : cyl(.07 + R() * .04, .09 + R() * .04, .12 + R() * .12, 8), x - .68 + (i % 5) * .34 + (R() - .5) * .06, 1.06, zm + (i < 5 ? -.17 : .17));
    add('totem', cyl(.022, .022, 2.5, 6), x + .95, 1.4, zm); const cg = new THREE.ConeGeometry(1.3, .42, 8, 1, true); add(tipo ? 'guardaSolB' : 'guardaSolA', cg, x + .95, 2.6, zm);
    add('isopor', box(.55, .42, .4), x - 1.25, .36, zm); add('isopor', box(.57, .06, .42), x - 1.25, .6, zm);
    vendedores.push([x, zv]); boxes.push([x - .9, x + .9, zm - .45, zm + .45, 1]); };
  AMB.slice(0, 8).forEach(ambulante); AMB.slice(8).forEach((a, k) => comSemente(4000 + k, () => ambulante(a, k + 8)));
  /* corpo dos prédios descrito por lote (js/quadras.js): forma, altura, janela, cor, base, faixa e o que há no recuo */
  const adiciona = add;
  function comIndice(g){ if (!g.index) g.setIndex([...Array(g.attributes.position.count).keys()]); return g; }      // peça recortada entra na mesma malha das caixas
  function casarao(q){
    // casa eclética branca de dois andares, isolada no lote, com jardim e gradil. Medidas estimadas a partir do contorno do mapa (22 m de frente, 9 m de altura)
    const sd = q.lado, cx = (q.x0 + q.x1) / 2, w = 17, d = 13, fz = sd * q.frente, cz = fz + sd * d / 2, ch = 1, pe = 4.5, topo = ch + 2 * pe, out = (m) => fz - sd * m, ocre = q.casa_cor === 'ocre', add = (k, ...a) => adiciona(ocre && k === 'casaBranca' ? 'casaOcre' : k, ...a);
    if (q.torreao){ const tx0 = cx + w / 2 - 2, tz = fz + sd * 2.2; add('casaBranca', box(4.6, 13.4, 4.6), tx0, 6.7, tz); add('casaBranca', box(5.2, .4, 5.2), tx0, 13.5, tz); for (const f of [0, 1, 2]) adiciona('vidroCasa', box(1.1, 2.1, .1), tx0, 3.4 + f * 4.1, tz - sd * 2.32); const tel = new THREE.ConeGeometry(4, 3.4, 4); tel.rotateY(Math.PI / 4); adiciona('telha', tel, tx0, 15.4, tz); }
    if (ocre){ const tel = new THREE.ConeGeometry(1, 1, 4); tel.rotateY(Math.PI / 4); tel.scale((w - 1) * .707, 3.4, (d - 1) * .707); adiciona('telha', tel, cx, topo + 2.2, cz); }
    add('stone', box(w + .7, ch, d + .7), cx, ch / 2, cz); add('casaBranca', box(w, 2 * pe, d), cx, ch + pe, cz);
    add('casaBranca', box(w + .5, .3, d + .5), cx, ch + pe, cz); add('casaBranca', box(w + .9, .5, d + .9), cx, topo + .1, cz); add('plain', box(w - 2.4, .7, d - 2.4), cx, topo + .7, cz);
    for (let i = 0; i <= 5; i++) add('casaBranca', box(.42, 2 * pe, .22), cx - w / 2 + .21 + i * (w - .42) / 5, ch + pe, out(.1));                // pilastras
    for (let f = 0; f < 2; f++) for (let i = 0; i < 5; i++){ const x = cx - w / 2 + (i + .5) * w / 5, y = ch + f * pe + 2.25, porta = f === 0 && i === 2;   // janelas altas, com verga e peitoril
      add('vidroCasa', box(porta ? 1.6 : 1.25, porta ? 3.1 : 2.7, .1), x, porta ? ch + 1.55 : y, out(.04)); add('casaBranca', box(1.75, .22, .3), x, y + 1.55, out(.12)); if (!porta) add('casaBranca', box(1.6, .14, .32), x, y - 1.42, out(.13)); }
    for (const lx of [-1, 1]) for (let f = 0; f < 2; f++) for (let i = 0; i < 3; i++){ const z = cz - d / 2 + (i + .5) * d / 3, y = ch + f * pe + 2.25, x = cx + lx * (w / 2 + .04);
      add('vidroCasa', box(.1, 2.7, 1.25), x, y, z); add('casaBranca', box(.3, .22, 1.75), cx + lx * (w / 2 + .12), y + 1.55, z); add('casaBranca', box(.32, .14, 1.6), cx + lx * (w / 2 + .13), y - 1.42, z); }
    // pórtico de entrada: quatro colunas, laje com balaustrada e escada
    for (const dx of [-3.1, -1.15, 1.15, 3.1]){ add('casaBranca', cyl(.24, .29, pe - .5, 14), cx + dx, ch + (pe - .5) / 2, out(2.4)); add('casaBranca', box(.72, .22, .72), cx + dx, ch + .11, out(2.4)); add('casaBranca', box(.66, .2, .66), cx + dx, ch + pe - .4, out(2.4)); boxes.push([cx + dx - .3, cx + dx + .3, out(2.4) - .3, out(2.4) + .3, pe]); }
    add('casaBranca', box(7.2, .4, 2.9), cx, ch + pe - .1, out(1.45)); add('stone', box(7.2, ch, 2.9), cx, ch / 2, out(1.45));
    for (let k = 0; k < 4; k++) add('stone', box(4.2, ch * (4 - k) / 5, .34), cx, ch * (4 - k) / 10, out(3.07 + k * .34));
    const balau = (x0, z0, x1, z1, y) => { const L = Math.hypot(x1 - x0, z1 - z0), n = Math.max(2, Math.round(L / .42)); for (let i = 0; i <= n; i++){ const t = i / n; add('casaBranca', cyl(.06, .09, .62, 6), x0 + (x1 - x0) * t, y + .37, z0 + (z1 - z0) * t); }
      const ry = Math.atan2(-(z1 - z0), x1 - x0); add('casaBranca', box(L + .2, .12, .2), (x0 + x1) / 2, y + .74, (z0 + z1) / 2, ry); add('casaBranca', box(L + .2, .08, .2), (x0 + x1) / 2, y + .04, (z0 + z1) / 2, ry); };
    balau(cx - w / 2, out(.2), cx + w / 2, out(.2), topo + .35); balau(cx - w / 2 - .2, fz, cx - w / 2 - .2, fz + sd * d, topo + .35); balau(cx + w / 2 + .2, fz, cx + w / 2 + .2, fz + sd * d, topo + .35);
    balau(cx - 3.5, out(2.8), cx + 3.5, out(2.8), ch + pe + .1); balau(cx - 3.5, out(.3), cx - 3.5, out(2.8), ch + pe + .1); balau(cx + 3.5, out(.3), cx + 3.5, out(2.8), ch + pe + .1);
    boxes.push([cx - w / 2 - .3, cx + w / 2 + .3, Math.min(fz, fz + sd * d) - .3, Math.max(fz, fz + sd * d) + .3, topo + 2]);
    // jardim, caminho de pedra até a porta e gradil de ferro sobre mureta, com portão
    const zg = sd * 22.3; add('stone', box(2.6, .1, Math.abs(out(4.2) - zg)), cx, .2, (out(4.2) + zg) / 2);
    for (let x = q.x0 + .6; x <= q.x1 - .4; x += .17){ if (Math.abs(x - cx) < 1.3) continue; add('iron', box(.03, 1.7, .03), x, 1.25, zg); }
    for (let x = q.x0 + .6; x <= q.x1 - .3; x += 2.45) add('iron', box(.11, 2.1, .11), x, 1.25, zg);
    for (const dx of [-1.45, 1.45]) add('casaBranca', box(.5, 2.5, .5), cx + dx, 1.25, zg);
    for (const [xa, xb] of [[q.x0 + .5, cx - 1.7], [cx + 1.7, q.x1 - .3]]){ add('stone', box(xb - xa, .42, .3), (xa + xb) / 2, .3, zg); add('iron', box(xb - xa, .05, .05), (xa + xb) / 2, 2.05, zg); add('iron', box(xb - xa, .05, .05), (xa + xb) / 2, .6, zg); boxes.push([xa, xb, zg - .2, zg + .2, 2.1]); }
  }
  for (const q of QUADRAS) if ((q.extras || []).includes('casarao')) casarao(q);
  // torre anexa do museu (nº 1510): a chapa perfurada é plissada, em pregas verticais, do alto do térreo de vidro até o topo
  for (let x = -75 + .6; x < -61; x += 1.2) for (const g of [-1, 1]) add('chapaPerf', box(.72, 62, .035), x + g * .3, 39, 25.72, g * .6);
  for (const xs of [-75.28, -60.72]) for (let z = 26.6; z < 56; z += 1.2) for (const g of [-1, 1]) add('chapaPerf', box(.035, 62, .72), xs, 39, z + g * .3, g * .6);
  const TINTA = { vidro_preto: 1, vidro_bronze: 2, vidro_azul: 3, vidro_verde: 4, granito_rosa: 5, granito_marrom: 6, branco: 7, creme: 8, terracota: 9, metal_escuro: 10, concreto_azul: 11 };
  const JANELA = { cortina: 1, fita: 2, quadrada: 0, grelha: 0, varanda: 7, pedra: 3 };
  function palmeira(x, z, h){
    // palmeira-imperial: tronco cinza reto e liso, um trecho verde no alto e a copa de folhas longas que caem para os lados
    add('palmTronco', cyl(.24, .34, h, 10), x, h / 2, z); add('palmTronco', cyl(.42, .5, .5, 10), x, .25, z); add('palmFolha', cyl(.17, .25, 2.2, 8), x, h + 1.1, z);
    const topo = h + 2.2, nf = 13, giro = R() * 6.28;
    for (let f = 0; f < nf; f++){ const a = giro + f / nf * 6.283 + (R() - .5) * .2, sobe = .25 + R() * .75, comp = 4.2 + R() * 1.2;
      for (let k = 0; k < 9; k++){ const u = (k + .5) / 9, r = u * comp, y = topo + sobe * 2.4 * Math.sin(u * 2.2) - u * u * 2.6, inc = Math.atan2(sobe * 2.4 * 2.2 * Math.cos(u * 2.2) - 2 * u * 2.6, comp);
        for (const ld of [-1, 1]){ const g = new THREE.PlaneGeometry(.95 * (1 - u * .45), .3); g.translate(ld * .5 * (1 - u * .45), 0, 0); g.rotateZ(-ld * .55); g.rotateX(Math.PI / 2 - .25 * ld); g.rotateZ(inc); g.rotateY(-a); add('palmFolha', g, x + Math.cos(a) * r, y, z + Math.sin(a) * r); }
        if (k < 8){ const g = new THREE.BoxGeometry(comp / 9 + .05, .05, .07); g.rotateZ(inc); g.rotateY(-a); add('palmFolha', g, x + Math.cos(a) * r, y, z + Math.sin(a) * r); } } }
    boxes.push([x - .4, x + .4, z - .4, z + .4, h]);
  }
  const corpoDoLote = (q) => { const lado = q.lado;
    for (const c of (q.corpos || [])){
      const x0 = c.x0 ?? q.x0 + 1, x1 = c.x1 ?? q.x1 - 1, w = x1 - x0, cx = (x0 + x1) / 2, fr = q.frente + (c.recuo || 0), d = c.prof || 30, cz = lado * (fr + d / 2), tinta = TINTA[c.cor] || 0, estilo = JANELA[c.janela] ?? 1, seed = sd();
      let y0 = c.de || 0; const b = c.base;
      if (b){ const bt = TINTA[b.cor] ?? tinta;
        if (b.tipo === 'pilotis'){      // térreo aberto: colunas de concreto na frente e no fundo, núcleo de vidro escuro recuado
          const n = Math.max(2, Math.round(w / 7));
          for (let i = 0; i <= n; i++) for (const zz of [1.3, d - 1.3]){ const px = x0 + .9 + i * (w - 1.8) / n, pz = lado * (fr + zz); add('concrete', box(1.2, b.alt, 1.2), px, b.alt / 2, pz); boxes.push([px - .65, px + .65, pz - .65, pz + .65, b.alt]); }
          fbox(cx, b.alt / 2, cz, w * .46, b.alt, d * .42, seed, 4 + 20); boxes.push([cx - w * .23, cx + w * .23, cz - d * .21, cz + d * .21, b.alt]);
        } else { const rec = b.recuo || 0; fbox(cx, y0 + (b.alt - y0) / 2, cz + lado * rec / 2, w - (rec ? 1 : 0), b.alt - y0, d - rec, seed, 4 + 20 * bt); }
        y0 = b.alt; }
      if (c.faixa){ fbox(cx, c.faixa.alt + c.faixa.esp / 2, cz, w + .6, c.faixa.esp, d + .6, seed, 5 + 20 * (TINTA[c.faixa.cor] || 0)); y0 = Math.max(y0, c.faixa.alt + c.faixa.esp); }
      if (c.janela === 'vitrine'){ const pe = (c.alt - y0) / (c.andares || 2); for (let k = 0; k < (c.andares || 2); k++) fbox(cx, y0 + (k + .5) * pe, cz, w, pe, d, seed, 4 + 20 * tinta); fbox(cx, c.alt + .3, cz, w + .5, .6, d + .5, seed, 5 + 20 * tinta); }     // loja em andares de vitrine
      else if (c.janela === 'cega'){ fbox(cx, (y0 + c.alt) / 2, cz, w, c.alt - y0, d, seed, 5 + 20 * tinta); fbox(cx, c.alt + .3, cz, w + .5, .6, d + .5, seed, 5 + 20 * tinta); }      // parede lisa, sem janela
      else if (c.janela === 'brise'){      // corpo de vidro em fita coberto por lâminas horizontais de concreto, uma a cada 1,25 m
        fbox(cx, (y0 + c.alt) / 2, cz, w - 1.6, c.alt - y0, d - 1.6, seed, 2 + 20 * tinta); const n = Math.round((c.alt - y0) / (c.alt > 40 ? 1.7 : 1.25)); for (let k = 0; k <= n; k++) fbox(cx, y0 + k * (c.alt - y0) / n, cz, w + .5, .2, d + .5, seed, 5);
        for (let i = 0, m = Math.round(w / 9); i <= m; i++) fbox(cx - w / 2 + i * w / m, (y0 + c.alt) / 2, lado * (fr + .35), .5, c.alt - y0, .7, seed, 5); fbox(cx, c.alt + .5, cz, w + .6, 1, d + .6, seed, 5); }
      else tower(cx, cz, w, d, y0, c.alt, seed, estilo, lado, c.topo !== 'jardim' && !q.corpos.some((u) => u !== c && u.de && Math.abs(u.de - c.alt) < .6), tinta);
      if (!b || b.tipo !== 'pilotis') boxes.push([x0 - .25, x1 + .25, cz - d / 2 - .25, cz + d / 2 + .25, c.alt + 4]);
      if (c.topo === 'jardim'){ const zf = lado * (fr + 1.1); add('concrete', box(w - 1, .7, 1.6), cx, c.alt + 1.35, zf); for (let x = x0 + 2; x < x1 - 1; x += 2.6) add('palmFolha', new THREE.SphereGeometry(.9 + R() * .5, 7, 5), x, c.alt + 2.1 + R() * .3, zf + (R() - .5) * .5); }
    }
    // o que há no recuo, entre a calçada e a fachada
    const tem = q.recuo_tem || [], zc = 21.9, zfr = q.frente + Math.min(...((q.corpos && q.corpos.length ? q.corpos : [{ recuo: 0 }]).map((c) => c.recuo || 0))), larg = q.x1 - q.x0, cxq = (q.x0 + q.x1) / 2;
    if (tem.includes('jardim') && zfr - zc > 2){ add('soil', box(larg - 3, .3, zfr - zc - 1.2), cxq, .25, lado * (zc + zfr) / 2); for (let x = q.x0 + 3; x < q.x1 - 2; x += 2.2) add('palmFolha', new THREE.SphereGeometry(.55 + R() * .35, 7, 5), x, .75, lado * (zc + .9 + R() * (zfr - zc - 2))); }
    if (tem.includes('cerca_viva')){ add('palmFolha', box(larg - 8, .95, .8), cxq, .55, lado * (zc + .6)); }
    if (tem.includes('palmeiras')){ const zp = lado * Math.max(zc + 1.6, Math.min(zfr - 2.2, zc + 3.2)); for (let x = q.x0 + 4; x <= q.x1 - 3; x += 7.5) palmeira(x + (R() - .5), zp, 15 + R() * 4); }
    if (tem.includes('espelho')){ add('espelho', box(larg * .5, .12, Math.max(1.5, (zfr - zc) * .5)), cxq, .16, lado * (zc + zfr) / 2); }
  };
  for (const q of QUADRAS) if (q.x0 < 335) corpoDoLote(q); else comSemente(q.x0, () => corpoDoLote(q));
  const MAT = {
    casaBranca: stdFoto(0xe9e5da, 'tex/reboco', { roughness: .75 }), casaOcre: stdFoto(0xc99a5c, 'tex/reboco', { roughness: .8 }), telha: stdFoto(0x8a4a30, 'tex/reboco', { roughness: .85 }), vidroCasa: std({ color: 0x0c1218, roughness: .08, metalness: .55 }), chapaPerf: (() => { const c = cv(64, 64), g = c.getContext('2d'); g.fillStyle = '#3a3d42'; g.fillRect(0, 0, 64, 64); g.fillStyle = '#131416'; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++){ g.beginPath(); g.arc(x * 8 + (y % 2 ? 6 : 2), y * 8 + 4, 2.1, 0, 6.3); g.fill(); } return std({ map: tx(c), roughness: .45, metalness: .7 }); })(),
    totem: std({ color: 0x0d0e10, roughness: .35, metalness: .5 }), biciPreto: std({ color: 0x0b0b0c, roughness: .6 }), biciQuadro: std({ color: 0x9ccf2a, roughness: .4, metalness: .2 }), isopor: std({ color: 0xe9ebe6, roughness: .9 }),
    panoAmb: stdFoto(0x7d2430, 'tex/reboco', { roughness: .9 }),
    // mercadoria: quadradinhos de cores variadas (chapéus, capas, brinquedos, frutas), sem marca nenhuma
    mercadoria: (() => { const c = cv(64, 64), g = c.getContext('2d'), cores = ['#e23a3a', '#f2b21c', '#2f7fd1', '#2fa35a', '#f0f0ea', '#8a4fc7', '#ff7a2f', '#1d1f24', '#e86aa3', '#3cc6c0']; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++){ g.fillStyle = cores[Math.floor(R() * cores.length)]; g.fillRect(x * 8, y * 8, 8, 8); } const t = tx(c); t.magFilter = THREE.NearestFilter; return std({ map: t, roughness: .7 }); })(),
    guardaSolA: (() => { const c = cv(64, 4), g = c.getContext('2d'); for (let i = 0; i < 8; i++){ g.fillStyle = i % 2 ? '#f4f1e8' : '#c62f2f'; g.fillRect(i * 8, 0, 8, 4); } return std({ map: tx(c), roughness: .8, side: THREE.DoubleSide }); })(),
    guardaSolB: (() => { const c = cv(64, 4), g = c.getContext('2d'); for (let i = 0; i < 8; i++){ g.fillStyle = i % 2 ? '#f2c230' : '#1f5fa8'; g.fillRect(i * 8, 0, 8, 4); } return std({ map: tx(c), roughness: .8, side: THREE.DoubleSide }); })(),
    palmTronco: stdFoto(0x8d8a82, 'tex/concreto', { roughness: .85 }), palmFolha: stdFoto(0x2c5527, 'tex/folhagem', { roughness: .7, side: THREE.DoubleSide }), espelho: std({ color: 0x0a1418, roughness: .05, metalness: .6 }),
    marca: stdFoto(0x0f6e6a, 'tex/reboco', { roughness: .6 }), creme: stdFoto(0xd6cdb6, 'tex/concreto', { roughness: .8 }, true), pretoLoja: stdFoto(0x141416, 'tex/reboco', { roughness: .5 }),
    // telão de LED da loja: desenho abstrato original que se move devagar, com a grade dos pontos de luz visível de perto
    telaoLoja: new THREE.ShaderMaterial({ uniforms: { uTime: U.time, uDay: U.day, uFogColor: U.fogColor, uFogDensity: U.fogDensity },
      vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv = uv; vec4 mv = modelViewMatrix*vec4(position, 1.); vD = length(mv.xyz); gl_Position = projectionMatrix*mv; }`,
      fragmentShader: `uniform float uTime, uDay, uFogDensity; uniform vec3 uFogColor; varying vec2 vUv; varying float vD;
        void main(){ vec2 p = vUv*vec2(9., 4.); float t = uTime*.12;
          float a = sin(p.x*.9 + t*5.) + sin(p.y*1.7 - t*3.) + sin((p.x + p.y)*.6 + t*2.);
          vec3 c = mix(vec3(.04, .16, .8), vec3(.8, .12, .45), smoothstep(-1.5, 1.5, a)); c = mix(c, vec3(1., .75, .25), smoothstep(1.2, 2.6, a));
          vec2 px = abs(fract(vUv*vec2(180., 80.)) - .5); float led = 1. - smoothstep(.3, .48, max(px.x, px.y));
          c *= mix(.7, 1., led)*mix(.85, .7, uDay);
          gl_FragColor = vec4(mix(c, uFogColor, clamp(1. - exp(-uFogDensity*uFogDensity*vD*vD), 0., 1.)), 1.); }` }),
    letreiroLoja: glow(1.6, 1.5, 1.3),
    plain: stdFoto(0x2c2d31, 'acg/porta_enrolar', { roughness: .55, metalness: .3 }),
    concrete: stdFoto(0x77746e, 'tex/concreto', { roughness: .78 }, true),
    stone: stdFoto(0x4a4640, 'tex/concreto_piso', { roughness: .85 }),
    iron: stdFoto(0x0b0c0d, 'acg/porta_enrolar', { roughness: .45, metalness: .6 }),
    red: stdFoto(0xa5170f, 'tex/concreto', { roughness: .5, emissive: 0x140203 }),
    lampHead: glow(7.7, 8.5, 9), downLight: glow(7, 6, 4.4), warmStrip: glow(1.0, .78, .48), lobbyGlow: glow(.5, .4, .26),
    glass: new THREE.MeshStandardMaterial({ color: 0x9fb4c0, roughness: .05, metalness: .2, transparent: true, opacity: .16, depthWrite: false }),
    metro: new THREE.MeshBasicMaterial({ map: textTex('METRÔ', '#0b2a6b', '#fff'), color: new THREE.Color(2.2, 2.2, 2.2) }),
    banca: new THREE.MeshBasicMaterial({ map: bancaTex(), color: new THREE.Color(1.25, 1.2, 1.1) }),
    stair: new THREE.MeshBasicMaterial({ map: stairTex(), color: new THREE.Color(1.2, 1.1, .95), polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }),
    busSign: new THREE.MeshBasicMaterial({ map: textTex('ÔNIBUS', '#1b4fa8', '#fff'), color: new THREE.Color(.9, .9, .9) }),
    placa: new THREE.MeshBasicMaterial({ map: textTex('AV. PAULISTA', '#123a8c', '#fff', 34), color: new THREE.Color(.8, .8, .8) }),
    placaLisa: std({ color: 0x123a8c, roughness: .4 }),
    signE: new THREE.MeshBasicMaterial({ map: signETex(), color: new THREE.Color(.75, .75, .75) }),
    boothSign: new THREE.MeshBasicMaterial({ map: textTex('BASE COMUNITÁRIA', '#0d2c5e', '#fff', 26), color: new THREE.Color(1.3, 1.3, 1.3) }),
    infoSign: new THREE.MeshBasicMaterial({ map: textTex('INFORMAÇÕES TURÍSTICAS', '#0a6b57', '#fff', 20), color: new THREE.Color(1.3, 1.3, 1.3) }),
    booth: stdFoto(0xb9bcc0, 'tex/reboco', { roughness: .5, metalness: .1 }), soil: stdFoto(0x120d09, 'tex/folhagem', { roughness: 1 }),
    steel: stdFoto(0x8d9197, 'acg/porta_enrolar', { roughness: .3, metalness: .85 }), bronze: stdFoto(0x1d241c, 'tex/metal', { roughness: .45, metalness: .7 }),
    polyGlow: glow(1.1, .9, .6, { polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }),
  };
  { const [m, e] = maspTex(); MAT.maspGlass = std({ map: m, emissiveMap: e, emissive: 0xffffff, emissiveIntensity: 1.1, roughness: .06, metalness: .55 }); }
  { const [m, e] = pietroTex(); MAT.pietro = std({ map: m, emissiveMap: e, emissive: 0xffffff, emissiveIntensity: 1.3, roughness: .45, metalness: .65 }); }
  for (let i = 0; i < 4; i++) MAT['ad' + i] = new THREE.MeshBasicMaterial({ map: adTex(i), color: new THREE.Color(1.0, 1.0, 1.0) });
  for (const [k, dk] of [['metro', .45], ['banca', .5], ['stair', .25], ['boothSign', .6], ['infoSign', .6], ['ad0', .6], ['ad1', .6], ['ad2', .6], ['ad3', .6]]) nightGlows.push([MAT[k], MAT[k].color.clone(), dk]);
  for (const k of ['maspGlass', 'pietro']) nightEmis.push([MAT[k], MAT[k].emissiveIntensity, .12]);
  const UVS = { mercadoria: 2, panoAmb: 2, casaBranca: 3, casaOcre: 3, telha: 1.5, chapaPerf: .5, palmTronco: 2, marca: 3, creme: 3, pretoLoja: 3, plain: 1.2, concrete: 3, stone: 2, iron: 1.2, red: 3, booth: 3, soil: 3, steel: 1.2, bronze: .8 };
  for (const k in G){
    const geo = mergeGeometries(G[k]); if (UVS[k]) worldUV(geo, UVS[k]);
    if (k === 'maspGlass'){ const p = geo.attributes.position, n = geo.attributes.normal, uv = geo.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (Math.abs(n.getZ(i)) > .5 ? p.getX(i) : p.getZ(i)) / 23.2, (p.getY(i) - 9.2) / 11.6); }
    const m = new THREE.Mesh(geo, MAT[k]); m.matrixAutoUpdate = false; if (k === 'glass') m.renderOrder = 2; scene.add(m);
  }

  // fachadas: perto (entra no reflexo do chão) e longe (camada 3, fora do reflexo); cada uma com seu pré-passe de profundidade
  // as de perto são separadas em blocos de 230 m ao longo da avenida: o que está fora da vista não é desenhado, e bloco a mais de 900 m sai da memória da placa e volta sozinho quando você se aproxima
  const porBloco = new Map(); for (const g of FNEAR){ const p = g.attributes.position; let c = 0; for (let i = 0; i < p.count; i++) c += p.getX(i); const k = Math.max(0, Math.min(5, Math.floor((c / p.count + 345) / 230))); if (!porBloco.has(k)) porBloco.set(k, []); porBloco.get(k).push(g); }
  for (const [list, layer, bl] of [...[...porBloco].map(([k, l]) => [l, 0, k]), [FFAR, 3, -1]]){
    const geo = mergeGeometries(list);
    const dm = new THREE.Mesh(geo, depthMat); dm.matrixAutoUpdate = false; dm.renderOrder = -6; dm.layers.set(layer); scene.add(dm);
    const fm = new THREE.Mesh(geo, facadeMat); fm.matrixAutoUpdate = false; fm.renderOrder = -5; fm.layers.set(layer); scene.add(fm);
    dm.userData.part = fm.userData.part = 'fachadas'; if (bl >= 0) BLOCOS.push({ k: bl, x0: -345 + bl * 230, x1: bl === 5 ? 1090 : -115 + bl * 230, malhas: [dm, fm], geo, na: true });
    // no reflexo do chão as janelas usam o caminho barato
    fm.onBeforeRender = (r, sc, cam) => { const v = cam === camera ? 0 : 1; if (facadeMat.uniforms.uSimple.value !== v){ facadeMat.uniforms.uSimple.value = v; facadeMat.uniformsNeedUpdate = true; } };
  }

  /* ar-condicionado nas fachadas e helipontos */
  const M = new THREE.Matrix4();
  { const ac = new THREE.InstancedMesh(box(.8, .5, .5), std({ color: 0x8a8d90, roughness: .5, metalness: .3 }), acs.length); acs.forEach((p, i) => { M.makeTranslation(...p); ac.setMatrixAt(i, M); }); scene.add(ac); }
  if (pads.length){
    const pm = std({ map: padTex(), roughness: .6 });
    for (const [x, y, z, r] of pads){ const g = new THREE.CircleGeometry(r, 28); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, pm); m.position.set(x, y, z); scene.add(m); halo(x + r, y + .3, z, .1, 1, .3, 1.6); halo(x - r, y + .3, z, .1, 1, .3, 1.6); }
  }

  /* árvores: tronco com galhos, miolo escuro e dezenas de cartões de folhagem recortada que balançam com o vento */
  {
    // copa irregular: seis tufos de tamanhos diferentes na ponta dos galhos, em vez de uma bola única
    const P = [], UV = [], NR = [];
    const LOBES = [[0, 10.4, 0, 2.5], [2.7, 8.8, .5, 2.0], [-2.3, 9.2, 1.5, 2.1], [.5, 8.5, -2.7, 1.9], [-1.3, 11.9, -.9, 1.7], [1.7, 11.3, 1.9, 1.5], [-2.9, 7.6, -1.4, 1.4]];
    for (const [lx, ly, lz, lr] of LOBES){
      for (let i = 0, n = Math.round(lr * lr * 2.6); i < n; i++){
        const u = R() * 2 - 1, a = R() * 6.283, rr = .5 + .5 * Math.sqrt(R()), sn = Math.sqrt(1 - u * u);
        const dir = new THREE.Vector3(sn * Math.cos(a), u, sn * Math.sin(a));
        const c = new THREE.Vector3(lx + dir.x * lr * rr, ly + dir.y * lr * .72 * rr - .25 * rr * rr, lz + dir.z * lr * rr), sz = .95 + R() * .8;
        const out = new THREE.Vector3(c.x, (c.y - 9.6) * 1.2, c.z).normalize();
        const n2 = dir.clone().add(new THREE.Vector3(R() - .5, R() - .5, R() - .5).multiplyScalar(1.4)).normalize();
        const t1 = new THREE.Vector3().crossVectors(n2, Math.abs(n2.y) < .9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0)).normalize(), t2 = new THREE.Vector3().crossVectors(n2, t1);
        for (const [qa, qb] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]){ const v = c.clone().addScaledVector(t1, qa * sz).addScaledVector(t2, qb * sz); P.push(v.x, v.y, v.z); UV.push(qa * .5 + .5, qb * .5 + .5); NR.push(out.x, out.y * .6 + .5, out.z); }
      }
    }
    const leafG = new THREE.BufferGeometry();
    leafG.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); leafG.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); leafG.setAttribute('normal', new THREE.Float32BufferAttribute(NR, 3));
    const coreG = mergeGeometries(LOBES.map(([lx, ly, lz, lr]) => new THREE.SphereGeometry(lr * .62, 8, 6).scale(1, .7, 1).translate(lx, ly, lz)));
    const br = (len, rz, ry, y) => { const g = cyl(.06, .13, len, 5); g.translate(0, len / 2, 0); g.rotateZ(rz); g.rotateY(ry); g.translate(0, y, 0); return g; };
    const trunkG = mergeGeometries([cyl(.17, .3, 7.6, 12).translate(0, 3.8, 0), cyl(.31, .5, .55, 12).translate(0, .26, 0), ...LOBES.slice(1).map(([lx, ly, lz]) => { const h0 = 5.2 + (ly - 7.5) * .35, dx = lx, dy = ly - h0, dz = lz, len = Math.hypot(dx, dy, dz); return br(len, Math.acos(dy / len), -Math.atan2(dz, -dx) + Math.PI, h0); })]);

    const T = [];
    for (let i = 0; i < 300; i++){ const x = PX0 + 2.5 + R() * (PX1 - PX0 - 5), z = -28.5 - R() * 80; if (Math.abs(x) < 3.2) continue; T.push([x, z, 1.25 + R() * .9]); }
    for (let i = 0; i < 26; i++){ const x = 271 + R() * 66, z = -27 - R() * 36; if (x < 290 && z > -45 && z < -29) continue; T.push([x, z, .8 + R() * .5]); }      // Parque Mário Covas
    for (const s of [-1, 1]) for (let x = -304; x <= 304; x += 32){ if (inStreet(x, s) || (s > 0 && x > -42 && x < 40)) continue; T.push([x, s * 21, .62 + R() * .25]); }
    comSemente(3050, () => { for (const s of [-1, 1]) for (let x = 336; x <= 928; x += 32){ if (inStreet(x, s) || inStreet(x + 1.2, s) || inStreet(x - 1.2, s) || METRO.some(([m, ms]) => ms === s && Math.abs(m - x) < 7)) continue; T.push([x, s * 21, .62 + R() * .25]); }
      for (const x of [381, 387, 393]) T.push([x, -23.6, .95 + R() * .2]); });      // figueiras em frente ao prédio de gradil
    // nível distante: dois cartões cruzados por tufo (14 quadriláteros em vez de 65)
    const P2 = [], UV2 = [], NR2 = [];
    for (const [lx, ly, lz, lr] of LOBES) for (let k = 0; k < 2; k++){
      const a = k * 1.571 + lx, t1 = new THREE.Vector3(Math.cos(a), 0, Math.sin(a)), t2 = new THREE.Vector3(0, .82, 0), c = new THREE.Vector3(lx, ly - .1 * lr, lz), sz = lr * 1.22;
      const out = new THREE.Vector3(lx, (ly - 9.6) * 1.2 + .6, lz).normalize();
      for (const [qa, qb] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]){ const v = c.clone().addScaledVector(t1, qa * sz).addScaledVector(t2, qb * sz); P2.push(v.x, v.y, v.z); UV2.push(qa * .5 + .5, qb * .5 + .5); NR2.push(out.x, out.y * .6 + .5, out.z); }
    }
    const leafFar = new THREE.BufferGeometry();
    leafFar.setAttribute('position', new THREE.Float32BufferAttribute(P2, 3)); leafFar.setAttribute('uv', new THREE.Float32BufferAttribute(UV2, 2)); leafFar.setAttribute('normal', new THREE.Float32BufferAttribute(NR2, 3));
    // Folhagem barata: a luz é calculada por vértice, o recorte é por alpha test e um pré-passe de profundidade
    // garante que cada pixel de folha seja pintado uma vez só, por mais cartões que haja um atrás do outro.
    const leafU = { uTime: U.time, uFlash: U.flash, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, uLeaf: { value: leafTex() }, uWind: U.wind, ...ENVU() };
    const leafVert = `invariant gl_Position;
` + LAMP + LEDG + FOGU + `uniform float uTime, uFlash; uniform vec2 uWind; varying vec2 vUv; varying vec3 vL; varying float vF;
      void main(){ vUv = uv; vec3 p = position;
        vec3 o = instanceMatrix[3].xyz; float vS = fract(o.x*.37+o.z*.71);
        float sw = sin(uTime*1.1 + o.x*.21 + o.z*.17) + .5*sin(uTime*2.7 + p.x*.8 + o.x);
        p.xz += (vec2(.9,.5)*sw*.0009 + uWind*(.00022+.00012*sw))*p.y*p.y; p += normal*sin(uTime*3.1 + p.x*2. + p.z*2.3 + o.x)*.04;
        vec4 w = modelMatrix*instanceMatrix*vec4(p,1.);
        #ifndef SO_FUNDO
        vec3 N = normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);
        float sn_ = dot(N,uSunDir);
        float shF = uDay > .01 ? sunShadow(w.xyz + uSunDir*.9, N) : 1.; vec3 light = ambiente(w.xyz, normalize(N + vec3(0.,.6,0.)))*1.25 + uSunCol*shF*(max(sn_,0.)*.62 + max(-sn_,0.)*.3) + lampLight(w.xyz, N)*.22 + lampGlow(w.xyz)*.05 + parkLight(w.xyz)*.35 + ledLight(w.xyz,N) + uFlash*vec3(.5,.56,.72);
        vL = light*(.75+.6*vS)*mix(2.2,.62,uDay); vF = fogAmt(length(cameraPosition - w.xyz));
        #endif
        gl_Position = projectionMatrix*viewMatrix*w; }`;
    const leafMat = new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: leafU, vertexShader: leafVert, depthFunc: THREE.EqualDepth, depthWrite: false,
      fragmentShader: `uniform sampler2D uLeaf; uniform vec3 uFogColor; uniform float uDay; varying vec2 vUv; varying vec3 vL; varying float vF;
        void main(){ vec4 t = texture2D(uLeaf, vUv); if(t.a < .4) discard;
          vec3 c = mix(t.rgb, vec3(dot(t.rgb,vec3(.3,.5,.2)))*vec3(.8,1.,.6), .45*uDay)*vL;
          gl_FragColor = vec4(mix(c, uFogColor, vF), 1.); }` });
    const leafDepth = new THREE.ShaderMaterial({ side: THREE.DoubleSide, defines: { SO_FUNDO: 1 }, uniforms: leafU, vertexShader: leafVert, colorWrite: false,
      fragmentShader: `uniform sampler2D uLeaf; varying vec2 vUv; void main(){ if(texture2D(uLeaf, vUv).a < .4) discard; gl_FragColor = vec4(0.); }` });
    const N = T.length, mk = (g, mat, ro, part) => { const m = new THREE.InstancedMesh(g, mat, N); m.frustumCulled = false; m.renderOrder = ro; m.userData.part = part; scene.add(m); return m; };
    const nearC = mk(leafG, leafMat, -3, 'folhas'), nearD = mk(leafG, leafDepth, -4, 'folhas'), farC = mk(leafFar, leafMat, -3, 'folhas'), farD = mk(leafFar, leafDepth, -4, 'folhas');
    nearD.instanceMatrix = nearC.instanceMatrix; farD.instanceMatrix = farC.instanceMatrix;
    // tronco e miolo da copa: material simples com luz por vértice, desenhado depois das folhas (o que fica escondido nem é pintado)
    const woodMat = (r, g, b, bark) => new THREE.ShaderMaterial({ uniforms: { uFlash: U.flash, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, uTint: { value: new THREE.Color(r, g, b) }, uBark: { value: bark || null }, uTex: U.tex, ...ENVU() },
      defines: bark ? { CASCA: 1 } : {},
      vertexShader: LAMP + LEDG + FOGU + `uniform float uFlash; uniform vec3 uTint; varying vec3 vC; varying float vF; varying vec3 vP; varying vec3 vNl;
        void main(){ vec4 w = modelMatrix*instanceMatrix*vec4(position,1.); vec3 N = normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);
          vec3 light = ambiente(w.xyz, N) + sunLight(N)*.8*sunShadow(w.xyz, N) + lampLight(w.xyz, N)*.32 + parkLight(w.xyz)*.5 + ledLight(w.xyz,N) + uFlash*vec3(.5,.56,.72);
          vC = uTint*light; vP = position; vNl = normal; vF = fogAmt(length(cameraPosition - w.xyz)); gl_Position = projectionMatrix*viewMatrix*w; }`,
      fragmentShader: `uniform vec3 uFogColor; uniform sampler2D uBark; uniform float uTex; varying vec3 vC; varying float vF; varying vec3 vP; varying vec3 vNl;
        void main(){ vec3 c = vC;
          #ifdef CASCA
            // casca fotografada (Poly Haven, bark_brown_02) enrolada no tronco: duas voltas por circunferência, 2,4 m por repetição na altura
            vec2 uv = vec2(atan(vNl.z, vNl.x)*.3183, vP.y*.42); float fw = max(length(dFdx(vP)), length(dFdy(vP)))*.42;
            vec3 t = textureGrad(uBark, uv, vec2(fw, 0.), vec2(0., fw)).rgb;
            c = vC*mix(vec3(.2), t*3.4*mix(.75, 1.1, smoothstep(0., 2.5, vP.y)), uTex);     // pé do tronco mais escuro, como na rua
          #endif
          gl_FragColor = vec4(mix(c, uFogColor, vF), 1.); }` });
    const core = mk(coreG, woodMat(.019, .04, .016), -5, 'troncos'), trunk = mk(trunkG, woodMat(.26, .24, .21, tex('tex/casca/cor.jpg', true)), -2, 'troncos');
    const q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), TM = [];
    T.forEach(([x, z, s], i) => {
      const sy = s * (.9 + R() * .3);
      q.setFromAxisAngle(up, R() * 6.28); M.compose(new THREE.Vector3(x, 0, z), q, new THREE.Vector3(s, sy, s));
      core.setMatrixAt(i, M); trunk.setMatrixAt(i, M); TM.push(M.clone());
      trees.push([x, z, 3.5 * s, 6.4 * sy, 12.4 * sy]);      // para a colisão: raio da copa, base e topo
    });
    // perto da câmera a copa completa; longe, a versão de 14 cartões. Refeito algumas vezes por segundo.
    let lastX = 1e9, lastZ = 1e9, lastD = -1, lastH = -1;
    updateTrees = (cam, nearDist) => {
      const hi = cam.y < 12 ? 0 : 1;
      if (Math.abs(cam.x - lastX) < 2 && Math.abs(cam.z - lastZ) < 2 && nearDist === lastD && hi === lastH) return; lastX = cam.x; lastZ = cam.z; lastD = nearDist; lastH = hi;
      let a = 0, b = 0, m = 0; const d2 = nearDist * nearDist;
      // da calçada, as copas a mais de 50 m para dentro da mata ficam escondidas atrás das da frente: não são desenhadas
      const fora = cam.y < 12 && cam.z > FZ - 2;
      for (let i = 0; i < N; i++){ const dx = T[i][0] - cam.x, dz = T[i][1] - cam.z, q2 = dx * dx + dz * dz; if (fora && T[i][1] < -76 && q2 > 3600) continue; if (q2 < 360 * 360){ core.setMatrixAt(m, TM[i]); trunk.setMatrixAt(m++, TM[i]); } if (q2 < d2) nearC.setMatrixAt(a++, TM[i]); else if (q2 < 810000) farC.setMatrixAt(b++, TM[i]); }      // tronco e miolo só até 360 m; a copa, até 900 m
      core.count = trunk.count = m; core.instanceMatrix.needsUpdate = trunk.instanceMatrix.needsUpdate = true;
      nearC.count = nearD.count = a; farC.count = farD.count = b; nearC.instanceMatrix.needsUpdate = farC.instanceMatrix.needsUpdate = true;
    };
    scene.userData.folhasSombra = { geo: leafG, M: TM, mapa: leafU.uLeaf.value };
    updateTrees({ x: 0, y: 99, z: 0 }, 45);
    const bars = []; for (const [a, b] of [[PX0, -3.2], [3.2, PX1]]) for (let x = a; x <= b; x += .33) bars.push(x);
    const bar = new THREE.InstancedMesh(cyl(.022, .022, 2.1, 5), MAT.iron, bars.length);
    bars.forEach((x, i) => { M.makeTranslation(x, 1.35, FZ); bar.setMatrixAt(i, M); }); scene.add(bar);
  }

  /* chão distante: quatro planos em volta do trecho detalhado */
  {
    const fm2 = new THREE.MeshBasicMaterial({ color: new THREE.Color(.014, .013, .014) }); nightGlows.push([fm2, fm2.color.clone(), 9]);
    const Pl = (x0, x1, z0, z1) => { const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, fm2); m.position.set((x0 + x1) / 2, 0, (z0 + z1) / 2); scene.add(m); };
    Pl(-2300, 2100, 70, 1300); Pl(-2300, 2100, -1300, -146); Pl(-2300, -360, -146, 70); Pl(1100, 2100, -146, 70);
  }
}
