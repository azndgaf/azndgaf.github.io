// Peças compartilhadas: medidas da avenida, ruído, luz dos postes, neblina e ajudantes de geometria.
import * as THREE from 'three';
import { GLSL_LUZ, ULUZ } from './luz/luz.js?v=71';
import { QUADRAS } from './quadras.js?v=71';
export { THREE };

export function rng(seed){ return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// sorteio do cenário: sempre o mesmo. comSemente roda um pedaço com outro sorteio, sem mexer no do resto (é o que deixa crescer a cidade sem mudar o que já existe)
let gerador = rng(1578); export const R = () => gerador();
export function comSemente(s, fn){ const a = gerador; gerador = rng(Math.round(s * 10) + 7919); try { return fn(); } finally { gerador = a; } }
// o mundo construído, em metros ao longo da avenida, e a janela de vida: carros e pedestres existem até 345 m para cada lado do jogador e dão a volta fora da vista
export const MUNDO = { x0: -345, x1: 945, base: 350, n: 1400 };       // base e n: tabelas por metro (índice = x + base)
export const JAN = { c: 0, meia: 345, segue(x){ JAN.c = Math.max(0, Math.min(MUNDO.x1 - 345, x)); return JAN.c; } };
export const pick = (a) => a[Math.floor(R() * a.length)];
export function cv(w, h){ const c = document.createElement('canvas'); c.width = w; c.height = h; return c; }
export function tx(c, repeat = true){ const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; if (repeat) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; return t; }

// Medidas em metros (1 unidade = 1 m). Sentido +x = Paraíso -> Consolação; z<0 = lado ímpar (Jardins).
// Fontes: canteiro central de 4 m com ciclovia elevada 18 cm; 8 faixas, 2 delas de ônibus (Prefeitura de SP, 2015).
export const L = {
  MED: 2.0, CURB: 13.8, BL: 24, LANE: 2.95, LANES: [3.475, 6.425, 9.375, 12.325],
  LAMPZ: 12.0, LAMPH: 10.4, SWH: 0.15, MEDH: 0.18, XMAX: 340, FENCE: -24.6,
};
// Ruas transversais tiradas das lacunas entre os prédios do OpenStreetMap: [x do eixo, meia largura, lado (0 = os dois)]
export const STREETS = [[-52.5, 6.5, 0], [127, 6.5, 0], [261, 8, 0], [-189, 7, -1], [-151, 7, 1], [-238, 5, 1], [45, 6, 1], [319, 8, 1],
  [401, 5.5, 1], [433.5, 6, -1], [571, 7.5, 0], [695, 7, 0], [825, 7.5, 0], [958, 15, 0]];      // Frei Caneca, Padre João Manuel, Augusta, Haddock Lobo, Bela Cintra, Consolação
export const XS = [-52.5, 127, 261, 571, 695, 825];              // cruzamentos com semáforo e faixa de pedestres
// Pontos reais do OpenStreetMap (© colaboradores, ODbL) e endereços conferidos: posição e tipo são os reais, a marca é fictícia.
// [x, lado, categoria, meia largura, marca (opcional, índice no atlas de marcas)]. Categorias: 0 banco · 1 bar/restaurante · 2 farmácia · 3 roupa · 4 loja geral · 5 café/doce · 6 lanchonete · 7 serviços · 8 portaria
export const POIS = [
  [180, 1, 2, 4], [171, 1, 3, 4], [151, 1, 0, 4], [64, 1, 4, 4], [109, 1, 8, 8], [-85, 1, 0, 5], [-122, 1, 0, 5], [-173, 1, 0, 4], [-274, 1, 0, 5], [-203, 1, 8, 6],
  [237, -1, 6, 11, 24], [151, -1, 7, 4], [-64, -1, 1, 4], [-73, -1, 5, 4], [-82, -1, 5, 4], [-94, -1, 6, 3.5, 25], [-100, -1, 5, 2.5], [-105, -1, 4, 2.5], [-109, -1, 1, 2], [-149, -1, 0, 5], [-215, -1, 8, 6], [-317, -1, 0, 5],
  [384, 1, 0, 5], [417, 1, 6, 5], [438, 1, 5, 4], [451, 1, 0, 5], [473, 1, 6, 4], [489, 1, 0, 6], [545, 1, 0, 5], [622, 1, 6, 4], [655, 1, 4, 5], [676, 1, 5, 4], [840, 1, 2, 4], [857, 1, 5, 3.5], [878, 1, 4, 4], [890, 1, 3, 4],
  [411, -1, 5, 4], [421, -1, 3, 4], [471, -1, 2, 5], [502, -1, 3, 5], [521, -1, 0, 5], [533, -1, 2, 4], [545, -1, 3, 4], [655, -1, 3, 5], [677, -1, 5, 5], [716, -1, 3, 5], [736, -1, 1, 4], [809, -1, 2, 5], [844, -1, 4, 4],
];
// mobiliário nas posições reais: bancas de jornal, entradas do metrô e pontos de ônibus [x, lado]
export const BANCAS = [[166, 1], [61, 1], [-78, 1], [-161, 1], [-259, 1], [283, -1], [102, -1], [-30, -1], [-179, -1],
  [381, 1], [419, 1], [638, 1], [785, 1], [918, 1], [531, -1], [677, -1]];
export const METRO = [[-166, 1], [-220, 1], [-268, 1], [-313, 1], [-169, -1], [-222, -1], [-274, -1],
  [590, 1], [604, 1], [665, 1], [593, -1], [607, -1], [664, -1]];
export const BUS = [[38.5, -1], [207, 1], [-230, 1], [476.5, -1], [757, -1]];      // deslocados poucos metros para não cair em cima de um poste
export const PARK = [-45, 118];                   // frente do Parque Trianon
export const MASP = { x0: -35, x1: 35, z0: 17, z1: 47, f1: 22.5, f2: 40.5 };
export const inStreet = (x, side) => STREETS.some(([sx, hw, sd]) => Math.abs(x - sx) < hw && (sd === 0 || sd === side));
export const crossDist = (x) => Math.min(...XS.map((X) => Math.abs(x - X)));
// altura do piso: pista, calçada ou canteiro
export const RELEVO = { h: null };      // trecho com ladeira: responde a altura ou undefined
// altura(x, z, y): quem conhece um trecho melhor corrige a altura y daqui (campo/fisica/masp.js)
let ALTURA = null; export const ligaAltura = (f) => { ALTURA = f; };
// chão guardado (campo/sistemas): mesmo x e z, mesma altura
const CG_N = 8192, cgX = new Float64Array(CG_N).fill(NaN), cgZ = new Float64Array(CG_N), cgY = new Float64Array(CG_N), cgT = new Int32Array(CG_N); let cgN = 0, cgF = null, cgA = null;
export function groundH(x, z){ const k = (Math.imul(x * 1024 | 0, 73856093) ^ Math.imul(z * 1024 | 0, 19349663)) >>> 19; cgN = cgN + 1 | 0; if (cgF !== RELEVO.h || cgA !== ALTURA){ cgF = RELEVO.h; cgA = ALTURA; cgX.fill(NaN); }
  if (cgX[k] === x && cgZ[k] === z && cgN - cgT[k] < 16000) return cgY[k]; const y0 = groundH0(x, z), y = ALTURA ? ALTURA(x, z, y0) : y0; cgX[k] = x; cgZ[k] = z; cgY[k] = y; cgT[k] = cgN; return y; }
function groundH0(x, z){
  if (RELEVO.h){ const y = RELEVO.h(x, z); if (y !== undefined) return y; }
  const az = Math.abs(z);
  if (az <= L.MED && crossDist(x) >= 13.5) return L.MEDH;
  if (az > L.CURB && !inStreet(x, Math.sign(z))) return L.SWH;
  return 0;
}

export const NOISE = /* glsl */`
float hash21(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float vnoise(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(hash21(i),hash21(i+vec2(1.,0.)),f.x), mix(hash21(i+vec2(0.,1.)),hash21(i+vec2(1.,1.)),f.x), f.y); }
float fbm(vec2 p){ float a=.5, s=0.; for(int i=0;i<4;i++){ s+=a*vnoise(p); p=p*2.03+17.; a*=.5; } return s; }
`;
// Postes a cada 32 m dos dois lados, calculados no shader: luz "infinita" e barata.
export const LAMP = GLSL_LUZ;
// O painel de LED da FIESP colore o entorno.
export const LEDG = /* glsl */`
uniform vec3 uLed;
vec3 ledLight(vec3 P, vec3 N){
  vec3 d = vec3(-268.5, 50., -43.) - P; float d2 = dot(d,d); vec3 l = d*inversesqrt(d2);
  return uLed * max(dot(N,l), 0.) * smoothstep(-46., -30., P.z) * (2600./(d2+900.));
}
`;
export const FOGU = /* glsl */`
uniform vec3 uFogColor; uniform float uFogDensity;
float fogAmt(float d){ return 1.0 - exp(-uFogDensity*uFogDensity*d*d); }
`;

// noite: céu escuro com um brilho urbano discreto, levemente quente, sem o alaranjado forte de antes
export const FOG = new THREE.Color(0.088, 0.076, 0.078);
const BRANCO1 = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); BRANCO1.needsUpdate = true;
// brilho das vitrines por metro de avenida (linha 0 lado ímpar, linha 1 lado par), tirado do tipo de térreo de cada lote
function lojaTex(){ const BR = { lojas: 1, departamento: 1, lobby: .45, classica: .2, pilotis: .25, cego: .04, tapume: .03, casa: .12 }, d = new Uint8Array(MUNDO.n * 2).fill(Math.round(.8 * 255));
  for (const q of QUADRAS){ const lin = q.lado > 0 ? 1 : 0; for (let x = Math.max(-350, Math.ceil(q.x0)); x < Math.min(MUNDO.n - 350, q.x1); x++) d[lin * MUNDO.n + x + 350] = Math.round((BR[q.tipo] ?? .8) * 255); }
  const t = new THREE.DataTexture(d, MUNDO.n, 2, THREE.RedFormat, THREE.UnsignedByteType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; return t; }
export const U = {
  time: { value: 0 }, fogColor: { value: FOG.clone() }, fogDensity: { value: 0.0046 },
  flash: { value: 0 }, cam: { value: new THREE.Vector3() }, pscale: { value: 600 },
  led: { value: new THREE.Color(0.2, 0.2, 0.6) },
  // ambiente: 1 = postes acesos; sol (direção e cor); chão molhado; intensidade da chuva; vento (x,z em m/s)
  shN: { value: BRANCO1 }, shF: { value: BRANCO1 }, shMN: { value: new THREE.Matrix4() }, shMF: { value: new THREE.Matrix4() }, shOn: { value: 0 },
  loja: { value: lojaTex() }, lampOn: { value: 1 }, sunDir: { value: new THREE.Vector3(0, 1, 0) }, sunCol: { value: new THREE.Color(0, 0, 0) },
  wet: { value: 1 }, rain: { value: .85 }, wind: { value: new THREE.Vector2(-4, 1.8) },
  tex: { value: 0 },      // 1 quando as texturas fotográficas terminaram de carregar
  day: { value: 0 }, amb: { value: FOG.clone() }, halo: { value: 1 }, cloud: { value: 1 }, sunDisc: { value: 0 },
  zen: { value: new THREE.Color(.053, .046, .055) }, hor: { value: new THREE.Color(.095, .082, .084) },
  parkMap: { value: Object.assign(new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1), { needsUpdate: true }) },
};
// uniforms de ambiente que todo shader com luz de poste ou de sol precisa receber
export const ENVU = () => ({ uLampOn: U.lampOn, uDay: U.day, uSunDir: U.sunDir, uSunCol: U.sunCol, uAmb: U.amb, uShOn: U.shOn, ...ULUZ });
// grava o mapa de luz do parque a partir da posição dos postes dos caminhos (1 m por ponto)
export function bakeParkMap(lampsXZ){
  const x0 = PARK[0] - 2, w = PARK[1] - PARK[0] + 4, h = 87, d = new Uint16Array(w * h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++){ const px = x0 + i + .5, pz = -112 + j + .5; let a = 0; for (const [lx, lz] of lampsXZ){ const dx = lx - px, dz = lz - pz; a += 26 / (dx * dx + dz * dz + 14.8 + 7); } d[j * w + i] = THREE.DataUtils.toHalfFloat(a); }
  const t = new THREE.DataTexture(d, w, h, THREE.RedFormat, THREE.HalfFloatType); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; U.parkMap.value = t;
}
export const nightGlows = [];       // materiais que só brilham à noite: [material, cor base, fração de dia]
export const nightEmis = [];        // idem, para materiais com mapa emissivo: [material, intensidade base, fração de dia]

// Materiais padrão recebem a luz dos postes, a cor do LED e a neblina por altura.
export function lit(m, hook){
  m.onBeforeCompile = (s) => {
    s.uniforms.uLed = U.led; Object.assign(s.uniforms, ENVU());
    s.vertexShader = s.vertexShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vLW; varying vec3 vLN;')
      .replace('#include <project_vertex>', `#include <project_vertex>
        vec4 lw = vec4(transformed,1.0); vec3 ln = objectNormal;
        #ifdef USE_INSTANCING
          lw = instanceMatrix*lw; ln = mat3(instanceMatrix)*ln;
        #endif
        vLW = (modelMatrix*lw).xyz; vLN = normalize(mat3(modelMatrix)*ln);`);
    s.fragmentShader = s.fragmentShader
      .replace('#include <common>', '#include <common>\nvarying vec3 vLW; varying vec3 vLN; float shSunL = 1.;\n' + LAMP + LEDG)
      .replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
        reflectedLight.directDiffuse *= shSunL; reflectedLight.directSpecular *= shSunL;
        { // o mapa de ambiente do three.js ilumina tudo com o céu inteiro, até embaixo de laje: a parte difusa sai (quem cuida é ambiente()) e o brilho só fica onde o reflexo alcança o céu
          vec3 Vr = normalize(cameraPosition - vLW), Nr = normalize(vLN); if (dot(Vr, Nr) < 0.) Nr = -Nr; float oE = clamp(dot(ambiente(vLW, reflect(-Vr, Nr)), vec3(.333))/(dot(uAmb, vec3(.333))*.8 + .02), .06, 1.);
          reflectedLight.indirectDiffuse = vec3(0.); reflectedLight.indirectSpecular *= oE;
          #ifdef USE_CLEARCOAT
            clearcoatSpecularIndirect *= oE;
          #endif
        }
        #ifdef USE_CLEARCOAT
          clearcoatSpecularDirect *= shSunL;
        #endif`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>
        totalEmissiveRadiance += diffuseColor.rgb * (lampLight(vLW, normalize(vLN))*0.44 + vitrineLight(vLW, normalize(vLN))*1.0 + parkLight(vLW)*.5 + ledLight(vLW, normalize(vLN)) + sunLight(normalize(vLN))*.7*(shSunL = sunShadow(vLW, normalize(vLN)))*uDay + ambiente(vLW, normalize(vLN))*mix(.7,1.,uDay));`)
      .replace('#include <fog_fragment>', `#include <fog_fragment>
        #ifdef USE_FOG
          gl_FragColor.rgb = mix(gl_FragColor.rgb, fogColor, smoothstep(115.,205.,vLW.y)*.96);
        #endif`);
    if (hook) hook(s);
  };
  return m;
}
export const std = (o, hook) => lit(new THREE.MeshStandardMaterial(o), hook);
// material que brilha à noite; de dia vira uma peça apagada (dayK = fração do brilho que sobra)
export const glow = (r, g, b, o = {}, dayK = .05) => { const m = new THREE.MeshBasicMaterial({ color: new THREE.Color(r, g, b), ...o }); nightGlows.push([m, m.color.clone(), dayK]); return m; };

// Listas de geometria por material (poucos draw calls), caixas de colisão e pontos de luz.
export const G = {}, boxes = [], halos = [], trees = [], stops = [], lamps = [];
// ambulantes: onde cada vendedor fica em pé, [x, z]; a cidade preenche e a vida na rua põe uma pessoa parada em cada ponto
export const vendedores = [];
export function add(key, g, x = 0, y = 0, z = 0, ry = 0){ if (ry) g.rotateY(ry); g.translate(x, y, z); (G[key] ||= []).push(g); return g; }
export const box = (w, h, d) => new THREE.BoxGeometry(w, h, d);
export const cyl = (r1, r2, h, n = 8) => new THREE.CylinderGeometry(r1, r2, h, n);
export const halo = (x, y, z, r, g, b, size, blink = 0) => halos.push([x, y, z, r, g, b, size, blink]);
