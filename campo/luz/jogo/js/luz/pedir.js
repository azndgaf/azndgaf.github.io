// O que os outros pedem para a luz: letreiro que ilumina a calçada, lâmpada de cômodo e luz que entra pela janela.
// Unidade única do jogo: 1 = 10 lux no chão. Um poste de LED da avenida dá 2,6 (26 lux) logo embaixo. Intensidade = candela / 10.
import { THREE } from './base.js?v=2612281648';
import * as ASTRO from './astro.js?v=2612281648';
import { Ar } from './ceu.js?v=2612281648';
const lin = (hex) => { const c = new THREE.Color(hex); return [c.r, c.g, c.b]; };       // três converte sRGB para luz linear

/* ---------- 1. letreiro ---------- */
// cd por m² de placa (ou por metro de tubo), já descontando a parte que não acende. ESTIMADO por ordem de grandeza de catálogo de fabricante, não medido na rua.
export const TECNICAS = {
  'luminoso de acrílico': { cdm2: 280 }, 'lona com luz por trás': { cdm2: 170 }, 'letra-caixa com luz': { cdm2: 70 },
  'neon de vidro': { cdm: 28 }, 'neon de LED': { cdm: 38 }, 'painel de LED': { cdm2: 160 }, 'vitrine': { cdm2: 60 },
};
// p: { x, y, z (centro da placa), nx, nz (para onde ela olha), larg, alt (m), cor '#rrggbb', forca 0..1, tecnica, tubo (m de neon), idade 0..1, dupla (bandeirola: dois lados) }
// devolve a lista de luzes para luz.fixa(). Uma por placa; placa com mais de 4 m vira duas ou três, para a luz acompanhar a largura
export const GANHO = 1.8;      // escolha de direção: no número puro, a vitrine ao lado engole o letreiro
export function letreiro(p){
  const t = TECNICAS[p.tecnica] || TECNICAS['luminoso de acrílico'], area = p.larg * p.alt, cd = (t.cdm ? t.cdm * (p.tubo || (p.larg + p.alt) * 2.2) : t.cdm2 * area) * (p.forca ?? 1) * (1 - .45 * (p.idade || 0)) * GANHO, c = lin(p.cor), m = Math.max(...c, 1e-3);
  // a luz de neon é cor na borda e quase branca no núcleo: o que chega na calçada é a cor puxada 15% para o branco
  const cor = c.map((v) => (v / m) * .85 + .15), n = p.larg > 4 ? Math.min(3, Math.ceil(p.larg / 4)) : 1, L = [];
  for (const s of p.dupla ? [1, -1] : [1]) for (let i = 0; i < n; i++){ const u = ((i + .5) / n - .5) * p.larg, k = cd / 10 / n, h = Math.hypot(p.nx, p.nz) || 1, nx = p.nx / h * s, nz = p.nz / h * s, d = Math.hypot(1, .3);
    L.push({ x: p.x - nz * u + nx * .3, y: p.y, z: p.z + nx * u + nz * .3, cor: cor.map((v) => v * k), alc: Math.max(4, Math.min(16, Math.sqrt(k / .035))), mole: .35 + area / n / 3.1416, dir: [nx / d, -.3 / d, nz / d], abre: -.12, larg: .95 }); }
  return L; }
// direto do campo/marca/letreiros/letreiros.json. loja: o item da lista; onde: { x, z (meio da frente), nx, nz (para a rua), piso (altura da calçada) }
// placa por dentro do vidro perde 15%; bandeirola de balanço acende dos dois lados
export function daMarca(loja, { x, z, nx, nz, piso = 0 }){ const L = [], h = Math.hypot(nx, nz) || 1, ux = nx / h, uz = nz / h;
  for (const p of loja.pecas || []){ if (!p.luz) continue; const c = p.centro_mm.x / 1000, tubo = (p.camadas || []).reduce((s, k) => s + (k.material === 'tubo' ? k.comprimento_mm || 0 : 0), 0) / 1000; L.push(...letreiro({ x: x + uz * c, y: piso + p.centro_mm.z / 1000, z: z - ux * c, nx: ux, nz: uz, larg: p.largura_mm / 1000, alt: p.altura_mm / 1000, cor: p.luz.cor, forca: p.luz.forca * (/dentro/.test(p.onde) ? .85 : 1), tecnica: p.tecnica, tubo: tubo || undefined, idade: p.idade, dupla: /balan|bandeirola/.test(p.tecnica + p.onde) })); } return L; }
// quanto chega num ponto do chão, em lux: para conferir no papel antes de ver na tela
export function lux(luzes, x, y, z){ let s = 0; for (const l of luzes){ const dx = l.x - x, dy = l.y - y, dz = l.z - z, d2 = dx * dx + dy * dy + dz * dz, j = d2 / (l.alc * l.alc); if (j >= 1) continue; const d = Math.sqrt(d2); let e = (1 - j) ** 2 / (d2 + l.mole) * Math.max(0, dy / d); if (l.dir){ const g = l.larg || .7, c = -(dx * l.dir[0] + dy * l.dir[1] + dz * l.dir[2]) / d, u = Math.min(1, Math.max(0, (c - l.abre) / g)); e *= u * u * (3 - 2 * u); } s += e * (l.cor[0] * .2126 + l.cor[1] * .7152 + l.cor[2] * .0722); } return s * 10; }

/* ---------- 2. lâmpada de cômodo: números para THREE.PointLight (decay 2) do Interiores ---------- */
export const LAMPADAS = {      // lúmens de embalagem e cor em luz linear
  'led quente 9W': { lm: 806, cor: [1, .7, .4] }, 'led fria 9W': { lm: 810, cor: [.9, .97, 1] }, 'fluorescente tubo': { lm: 1850, cor: [.86, 1, .93] }, 'abajur': { lm: 350, cor: [1, .62, .3] }, 'tv': { lm: 90, cor: [.55, .72, 1] }, 'geladeira aberta': { lm: 120, cor: [.95, .98, 1] }, 'vela': { lm: 12, cor: [1, .5, .16] },
};
export const lampadaDeComodo = (tipo) => { const l = LAMPADAS[tipo]; return { cor: l.cor, intensidade: l.lm / 12.566 / 10 }; };

/* ---------- 3. luz pela janela ---------- */
export const MAXJAN = 4;
export const uniformesJanela = () => ({ uJanC: { value: Array.from({ length: MAXJAN }, () => new THREE.Vector4()) }, uJanN: { value: Array.from({ length: MAXJAN }, () => new THREE.Vector4()) }, uJanS: { value: Array.from({ length: MAXJAN }, () => new THREE.Color()) }, uJanL: { value: Array.from({ length: MAXJAN }, () => new THREE.Color()) }, uJanF: { value: Array.from({ length: MAXJAN }, () => new THREE.Vector4(1, 1, .04, 0)) }, uJanD: { value: new THREE.Vector3(0, 1, 0) }, uJanQ: { value: 0 } });
// Para o material do cômodo: some luzJanela(posição no mundo, normal) à luz, antes de multiplicar pela cor da parede.
// Sol: raio exato do ponto até a janela, com caixilho e borda que abre com a distância (o sol tem meio grau). Céu e rua: a janela inteira como luz de área.
export const GLSL_JANELA = /* glsl */`
uniform vec4 uJanC[${MAXJAN}], uJanN[${MAXJAN}], uJanF[${MAXJAN}]; uniform vec3 uJanS[${MAXJAN}], uJanL[${MAXJAN}], uJanD; uniform int uJanQ;      // C: centro e meia largura · N: normal para DENTRO e meia altura · F: folhas em x, em y, caixilho (m), cortina (0 aberta, 1 fechada)
vec3 luzJanela(vec3 P, vec3 N){ vec3 s = vec3(0.);
  for(int i = 0; i < uJanQ; i++){ vec3 C = uJanC[i].xyz, D = uJanN[i].xyz, T = normalize(cross(vec3(0., 1., 0.), D)); float w = uJanC[i].w, h = uJanN[i].w; vec3 v = P - C; float f = dot(v, D); if(f < .001) continue;
    vec4 F = uJanF[i]; float ab = 1. - F.w; float sd = -dot(uJanD, D);           // sol
    if(sd > .01 && ab > .01){ float t = f/sd; vec3 q = v + uJanD*t; vec2 p = vec2(dot(q, T), q.y); float b = max(t*.0047, .004); vec2 a = smoothstep(vec2(-b), vec2(b), vec2(w, h) - abs(p)); vec2 cel = 2.*vec2(w, h)/F.xy, g = abs(fract((p + vec2(w, h))/cel + .5) - .5)*cel; vec2 cx = vec2(F.x > 1.5 ? smoothstep(F.z*.5 - b, F.z*.5 + b, g.x) : 1., F.y > 1.5 ? smoothstep(F.z*.5 - b, F.z*.5 + b, g.y) : 1.); s += uJanS[i]*a.x*a.y*cx.x*cx.y*ab*max(dot(N, uJanD), 0.); }
    float A = 4.*w*h, S = 0.; for(int k = 0; k < 4; k++){ vec3 c = C + T*w*(k == 0 || k == 3 ? -.5 : .5) + vec3(0., h*(k < 2 ? -.5 : .5), 0.) - P; float d2 = dot(c, c); vec3 l = c*inversesqrt(d2); S += max(dot(N, l)*.8 + .2, 0.)*max(-dot(l, D), 0.)/(3.1416*d2 + A*.25); }      // céu: quatro pedaços da janela
    s += uJanL[i]*A*.25*S*mix(1., .35, F.w); }
  return s; }
`;
// janelas: [{ x, y, z (centro), nx, nz (normal para DENTRO), larg, alt, folhas: [2,1], caixilho: .04, cortina: 0..1 }], até 4 por cômodo.
// fora: o que há do lado de fora de cada uma, vindo de luz.pelaJanela(j) no jogo ou de tempo() numa página solta
export function ajustaJanelas(u, janelas, fora){ const n = Math.min(MAXJAN, janelas.length); u.uJanQ.value = n; for (let i = 0; i < n; i++){ const j = janelas[i], f = fora[i], m = Math.hypot(j.nx, j.nz) || 1; u.uJanC.value[i].set(j.x, j.y, j.z, j.larg / 2); u.uJanN.value[i].set(j.nx / m, 0, j.nz / m, j.alt / 2); u.uJanF.value[i].set(...(j.folhas || [2, 1]), j.caixilho ?? .04, j.cortina || 0); u.uJanS.value[i].setRGB(...f.sol); u.uJanL.value[i].setRGB(...f.ceu); u.uJanD.value.fromArray(f.dirSol); } }

/* ---------- 4. tempo sem o jogo: para as páginas de cena soltas, sem renderizador ---------- */
let ar = null; const o9 = new Float32Array(9);
// data: Date; cob 0..1. Devolve { dirSol, sol, ceu, elev, noite } na unidade do jogo. eixo: quantos graus o +x da sua cena aponta a partir do norte (a avenida é 312)
export function tempo(data, cob = .2, eixo = 312){ ar ||= new Ar(); ar.ajusta(3.6); const s = ASTRO.sol(data), el = ASTRO.refrata(s.elev), r = el * Math.PI / 180, T = ar.trans(.8, Math.sin(r), [0, 0, 0]).slice(), ap = Math.max(0, Math.min(1, (el + 1.2) / 1.8)), fe = Math.max(0, Math.min(1, (cob - .78) / .21)), amb = [0, 0, 0]; let W = 0;
  for (let j = 0; j < 6; j++) for (let i = 0; i < 5; i++){ const e = (j + .5) / 6 * 1.5708, a = (i + .5) / 5 * Math.PI, w = Math.sin(e) * Math.cos(e), c = Math.cos(e) * Math.cos(r) * Math.cos(a) + Math.sin(e) * Math.sin(r); ar.olha(e, a, r, o9); W += w; for (let k = 0; k < 3; k++) amb[k] += Math.min(6, 18 * (o9[k] * .0597 * (1 + c * c) + o9[3 + k] * .11 + o9[6 + k] / 12.566)) * w; }
  const g = 5.73 * (.05 + .3 * Math.max(0, Math.sin(r)) ** .9) * Math.max(0, Math.min(1, (el + 7) / 13)), m = amb.map((v) => v / W * 1.3), y = m[0] * .3 + m[1] * .55 + m[2] * .15; const p = ASTRO.paraCena(s.az - eixo + 312, el);
  return { dirSol: p, elev: el, noite: Math.max(0, Math.min(1, (2 - el) / 7)), sol: T.map((v) => v * 5.73 * ap * (1 - fe)), ceu: m.map((v, k) => (y + (v - y) * .5) * (1 - fe) + g * [.95, 1, 1.07][k] * fe + .09) }; }
