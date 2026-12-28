// Cabelo e roupa que se mexem, baratos. Puro: sem Three.js e sem DOM. Quem liga no Three é pano-three.js.
//   const ficha = preparaPano({ cabelo, cabeca, roupa, solto, ossos })   uma vez por pessoa, lê a própria malha
//   const vivo = new Pano(ficha, { semente });  vivo.passo(dt, ossos, { vento:[x,y,z], chuva:0..1 })  ->  vivo.desl (deslocamentos no mundo)
// A malha não é simulada: 10 mechas guia de 3 nós, 10 pontos na barra, 1 por manga e 1 no topete. O sombreador
// espalha o deslocamento desses pontos pelos vértices. Eixos: +Y cima, pessoa em repouso olhando +Z.
export const SETORES = 10, NIVEIS = 3, NH = SETORES * NIVEIS, NB = SETORES, N = NH + NB + 3;
export const iBarra = NH, iManga = NH + NB, iTopo = NH + NB + 2;
const G = 9.81, H = 1 / 120, cl = (x, a, b) => x < a ? a : x > b ? b : x;
/** ossos que o passo lê, na ordem de `ossos` (matriz 4x4 em coluna, 16 números por osso) */
export const OSSOS = ['Head', 'Neck', 'Spine2', 'Pelvis', 'L Clavicle', 'R Clavicle', 'L UpperArm', 'R UpperArm', 'L Forearm', 'R Forearm', 'L Thigh', 'R Thigh', 'L Calf', 'R Calf'];
const [HEAD, NECK, SPINE2, PELVIS, LCLAV, RCLAV, LUP, RUP, LFORE, RFORE, LTH, RTH, LCALF, RCALF] = OSSOS.map((_, i) => i);

/** Medidas de fio e de tecido. ESTIMADO: não achei medida direta de mecha cacheada; ver RELATORIO.md. */
export const CABELO = { v45: 6.2, amort: 3.2, cacho: 9, amortMolhado: 7, massaMolhado: 1.45, arrastoMolhado: .3 };
export const PANO = { gramatura: .18, gramaturaMolhado: .42, mola: 700, amort: 18, cola: .85 };

const inverte = (m, o) => { // rígida com escala uniforme
  const s = 1 / (m[o] * m[o] + m[o + 1] * m[o + 1] + m[o + 2] * m[o + 2]);
  return (x, y, z) => { x -= m[o + 12]; y -= m[o + 13]; z -= m[o + 14]; return [(m[o] * x + m[o + 1] * y + m[o + 2] * z) * s, (m[o + 4] * x + m[o + 5] * y + m[o + 6] * z) * s, (m[o + 8] * x + m[o + 9] * y + m[o + 10] * z) * s]; };
};
const seg = (x, y, z, a, b) => { // distância de ponto a segmento
  const dx = b[0] - a[0], dy = b[1] - a[1], dz = b[2] - a[2], t = cl(((x - a[0]) * dx + (y - a[1]) * dy + (z - a[2]) * dz) / (dx * dx + dy * dy + dz * dz + 1e-12), 0, 1);
  return [Math.hypot(x - a[0] - dx * t, y - a[1] - dy * t, z - a[2] - dz * t), t];
};
const setor = (x, z) => { const a = Math.atan2(x, z) / (2 * Math.PI) * SETORES; return a < 0 ? a + SETORES : a; };

/**
 * Lê a pessoa parada na pose em que foi modelada.
 * cabelo, cabeca, roupa: posições [x,y,z...]; solto: 0 a 1 por vértice da roupa; ossos: matrizes na ordem de OSSOS.
 */
export function preparaPano({ cabelo = null, cabeca = null, roupa = null, solto = null, ossos }) {
  const O = ossos, p = (i) => [O[i * 16 + 12], O[i * 16 + 13], O[i * 16 + 14]];
  // centro do crânio: metade de cima da cabeça
  let c = p(HEAD), topo = c[1] + .2, queixo = c[1] - .05, raio = .085;
  if (cabeca) {
    let y0 = 1e9, y1 = -1e9; for (let i = 1; i < cabeca.length; i += 3) { y0 = Math.min(y0, cabeca[i]); y1 = Math.max(y1, cabeca[i]); }
    topo = y1; queixo = y0;
    let xa = 1e9, xb = -1e9, za = 1e9, zb = -1e9; const ym = y1 - .09;
    for (let i = 0; i < cabeca.length; i += 3) if (cabeca[i + 1] > ym) { xa = Math.min(xa, cabeca[i]); xb = Math.max(xb, cabeca[i]); za = Math.min(za, cabeca[i + 2]); zb = Math.max(zb, cabeca[i + 2]); }
    c = [(xa + xb) / 2, y1 - .1, (za + zb) / 2]; raio = Math.min(xb - xa, zb - za) / 2;
  }
  const yRaiz = c[1] - .015; // altura da orelha: daqui para baixo o cabelo comprido pende solto
  // mechas: onde está o cabelo de verdade em cada fatia
  const compr = new Float64Array(SETORES), local = new Float64Array(N * 3), osso = new Int32Array(N).fill(HEAD), bind = new Float64Array(N * 3), raizL = new Float64Array(SETORES * 3), raizB = new Float64Array(SETORES * 3);
  let longo = 0;
  if (cabelo) {
    const baixo = Array.from({ length: SETORES }, () => []);
    for (let i = 0; i < cabelo.length; i += 3) if (cabelo[i + 1] < yRaiz) baixo[Math.round(setor(cabelo[i] - c[0], cabelo[i + 2] - c[2])) % SETORES].push(cabelo[i + 1]);
    for (let s = 0; s < SETORES; s++) if (baixo[s].length > 60) { baixo[s].sort((a, b) => a - b); const l = yRaiz - baixo[s][Math.floor(baixo[s].length * .02)]; if (l > .11) { compr[s] = l; longo++; } }
    if (longo) {
      const soma = new Float64Array(SETORES * (NIVEIS + 1) * 4);
      for (let i = 0; i < cabelo.length; i += 3) {
        const x = cabelo[i], y = cabelo[i + 1], z = cabelo[i + 2], s = Math.round(setor(x - c[0], z - c[2])) % SETORES; if (!compr[s]) continue;
        const u = (yRaiz - y) / compr[s] * NIVEIS; if (u < -.4) continue; const k = cl(Math.round(u), 0, NIVEIS), q = (s * (NIVEIS + 1) + k) * 4;
        soma[q] += x; soma[q + 1] += y; soma[q + 2] += z; soma[q + 3]++;
      }
      for (let s = 0; s < SETORES; s++) if (compr[s]) {
        let ult = null;
        for (let k = 0; k <= NIVEIS; k++) {
          const q = (s * (NIVEIS + 1) + k) * 4, n = soma[q + 3], y = yRaiz - compr[s] * k / NIVEIS;
          const w = n > 3 ? [soma[q] / n, y, soma[q + 2] / n] : [ult ? ult[0] : c[0], y, ult ? ult[2] : c[2]]; ult = w;
          if (k) bind.set(w, (s * NIVEIS + k - 1) * 3); else raizB.set(w, s * 3);
        }
      }
    }
  }
  // roupa: raio da barra, folga até o corpo, mangas, grossura da coxa
  const eixo = p(PELVIS), folga = new Float64Array(SETORES).fill(.02), barraR = new Float64Array(SETORES); let yBarra = eixo[1], maxS = 0, coxa = .075; const mangas = [[0, 0, 0, 0], [0, 0, 0, 0]];
  const temRoupa = !!(roupa && solto);
  if (temRoupa) {
    for (const s of solto) maxS = Math.max(maxS, s);
    const yManga = eixo[1] + .16, dentro = new Float64Array(SETORES), nd = new Float64Array(SETORES), nb = new Float64Array(SETORES); let sy = 0, ny = 0;
    for (let i = 0, v = 0; v < solto.length; v++, i += 3) if (solto[v] > maxS * .7 && roupa[i + 1] < yManga) { sy += roupa[i + 1]; ny++; }
    yBarra = ny ? sy / ny : eixo[1];
    let sx = 0, sz = 0; for (let i = 0, v = 0; v < solto.length; v++, i += 3) if (solto[v] > maxS * .7 && roupa[i + 1] < yManga) { sx += roupa[i]; sz += roupa[i + 2]; } if (ny) { eixo[0] = sx / ny; eixo[2] = sz / ny; }
    const L = p(LTH), LC = p(LCALF), ds = [];
    for (let i = 0, v = 0; v < solto.length; v++, i += 3) {
      const x = roupa[i], y = roupa[i + 1], z = roupa[i + 2], r = Math.hypot(x - eixo[0], z - eixo[2]), s = Math.round(setor(x - eixo[0], z - eixo[2])) % SETORES;
      if (solto[v] > maxS * .7 && y < yManga) { barraR[s] += r; nb[s]++; }
      else if (solto[v] > maxS * .5 && y > yManga) { const m = mangas[x > 0 ? 0 : 1]; m[0] += x; m[1] += y; m[2] += z; m[3]++; }
      else if (!solto[v] && Math.abs(y - yBarra) < .03) { dentro[s] += r; nd[s]++; }
      if (!solto[v] && x > 0) { const [d, t] = seg(x, y, z, L, LC); if (t > .15 && t < .5 && d < .2) ds.push(d); }
    }
    if (ds.length > 20) { ds.sort((a, b) => a - b); coxa = ds[Math.floor(ds.length * .5)]; }
    const media = barraR.reduce((a, b) => a + b, 0) / (nb.reduce((a, b) => a + b, 0) || 1);
    for (let s = 0; s < SETORES; s++) { barraR[s] = nb[s] ? barraR[s] / nb[s] : media; folga[s] = cl(nd[s] ? barraR[s] - dentro[s] / nd[s] : .02, .006, .07); const a = s / SETORES * 2 * Math.PI, i = iBarra + s; bind.set([eixo[0] + Math.sin(a) * barraR[s], yBarra, eixo[2] + Math.cos(a) * barraR[s]], i * 3); osso[i] = PELVIS; }
    mangas.forEach((m, k) => { const i = iManga + k; osso[i] = k ? RUP : LUP; if (m[3]) bind.set([m[0] / m[3], m[1] / m[3], m[2] / m[3]], i * 3); else bind.set(p(osso[i]), i * 3); });
  } else for (let i = iBarra; i < iTopo; i++) { osso[i] = i < iManga ? PELVIS : i === iManga ? LUP : RUP; bind.set(p(osso[i]), i * 3); }
  bind.set([c[0], topo + .02, c[2]], iTopo * 3);
  for (let i = 0; i < N; i++) local.set(inverte(O, osso[i] * 16)(bind[i * 3], bind[i * 3 + 1], bind[i * 3 + 2]), i * 3);
  for (let s = 0; s < SETORES; s++) raizL.set(inverte(O, HEAD * 16)(raizB[s * 3], raizB[s * 3 + 1], raizB[s * 3 + 2]), s * 3);
  // cápsulas: [osso A, osso B, raio]; a cabeça é a única presa por dois pontos próprios
  const omb = Math.hypot(p(LUP)[0] - p(RUP)[0], p(LUP)[1] - p(RUP)[1], p(LUP)[2] - p(RUP)[2]) / .34, cab = [inverte(O, 0)(c[0], topo - raio, c[2]), inverte(O, 0)(c[0], queixo + raio, c[2])];
  const caps = [[HEAD, HEAD, raio], [NECK, HEAD, .052 * omb], [LCLAV, LUP, .085 * omb], [RCLAV, RUP, .085 * omb], [SPINE2, NECK, .135 * omb], [LUP, LFORE, .068 * omb], [RUP, RFORE, .068 * omb], [LTH, LCALF, coxa + .006], [RTH, RCALF, coxa + .006]];
  // o repouso manda: nenhum nó é empurrado para fora de onde ele já nasceu
  const rep = new Float64Array(N * caps.length); const inv0 = (q) => { const m = O, x = q[0], y = q[1], z = q[2]; return [m[0] * x + m[4] * y + m[8] * z + m[12], m[1] * x + m[5] * y + m[9] * z + m[13], m[2] * x + m[6] * y + m[10] * z + m[14]]; };
  for (let i = 0; i < N; i++) for (let k = 0; k < caps.length; k++) { const A = k ? p(caps[k][0]) : inv0(cab[0]), B = k ? p(caps[k][1]) : inv0(cab[1]); rep[i * caps.length + k] = Math.min(caps[k][2], seg(bind[i * 3], bind[i * 3 + 1], bind[i * 3 + 2], A, B)[0]); }
  // rosto livre: cada nó tem um ângulo mínimo até a frente do rosto (o do repouso menos 10 graus)
  const az0 = new Float64Array(NH); for (let i = 0; i < NH; i++) { const a = Math.atan2(bind[i * 3] - c[0], bind[i * 3 + 2] - c[2]); az0[i] = Math.sign(a || 1) * (Math.abs(a) < .7 ? Math.abs(a) : Math.max(.6, Math.min(Math.abs(a) - .17, 1.75))); }
  const eixoL = (v) => { const e2 = O[0] ** 2 + O[1] ** 2 + O[2] ** 2; return [0, 4, 8].map((k) => (O[k] * v[0] + O[k + 1] * v[1] + O[k + 2] * v[2]) / e2); }, frente = eixoL([0, 0, 1]), lado = eixoL([1, 0, 0]), cL = inverte(O, 0)(...c);
  const gLocal = [O[1], O[5], O[9]]; // "para baixo" da cabeça em repouso, no eixo do osso
  const eg = Math.hypot(...gLocal); for (let k = 0; k < 3; k++) gLocal[k] /= eg;
  return { c, topo, raio, yRaiz, compr, longo: longo > 0, local, raizL, osso, folga, barraR, eixo, yBarra, coxa, maxS, temRoupa, caps, cab, rep, gLocal, bind, az0, frente, lado, cL, queixo };
}
/** Por vértice do cabelo: [fatia, altura na mecha 0..3, quanto segue a mecha, quanto segue o topete] */
export function pesosCabelo(f, pos, cabeca = null) {
  const n = pos.length / 3, o = new Float32Array(n * 4), NU = 48, NVv = 24, mapa = new Float32Array(NU * NVv);
  const cel = (x, y, z, r) => (cl(Math.floor((Math.atan2(x, z) / (2 * Math.PI) + .5) * NU), 0, NU - 1)) + NU * cl(Math.floor((y / r * .5 + .5) * NVv), 0, NVv - 1);
  if (cabeca) for (let i = 0; i < cabeca.length; i += 3) { const x = cabeca[i] - f.c[0], y = cabeca[i + 1] - f.c[1], z = cabeca[i + 2] - f.c[2], r = Math.hypot(x, y, z), k = cel(x, y, z, r); if (r > mapa[k]) mapa[k] = r; }
  for (let v = 0, i = 0; v < n; v++, i += 3) {
    const x = pos[i] - f.c[0], y = pos[i + 1] - f.c[1], z = pos[i + 2] - f.c[2], a = setor(x, z), s0 = Math.floor(a) % SETORES, s1 = (s0 + 1) % SETORES, t = a - Math.floor(a);
    const l0 = f.compr[s0], l1 = f.compr[s1], l = l0 && l1 ? l0 + (l1 - l0) * t : l0 || l1;
    o[v * 4] = l0 ? (l1 ? a : Math.floor(a)) : l1 ? s1 : 0; if (o[v * 4] >= SETORES) o[v * 4] -= SETORES;
    if (l) { const u = (f.yRaiz - pos[i + 1]) / l * NIVEIS; o[v * 4 + 1] = cl(u, 0, NIVEIS); o[v * 4 + 2] = u > 0 ? 1 : 0; }
    const r = Math.hypot(x, y, z), R = mapa[cel(x, y, z, r)] || f.raio; // só a ponta que sai da pele balança; barba e sobrancelha ficam
    o[v * 4 + 3] = y > .01 ? cl((r - R - .004) / .035, 0, 1) * cl((y - .01) / .04, 0, 1) : 0;
  }
  return o;
}
/** Por vértice da roupa: [fatia da barra ou 100 manga esquerda / 101 direita, quanto segue] */
export function pesosRoupa(f, pos, solto) {
  const n = solto.length, o = new Float32Array(n * 2), ym = f.eixo ? f.yBarra + .2 : 0;
  for (let v = 0, i = 0; v < n; v++, i += 3) { if (!solto[v]) continue; const manga = pos[i + 1] > ym; o[v * 2] = manga ? (pos[i] > 0 ? 100 : 101) : setor(pos[i] - f.eixo[0], pos[i + 2] - f.eixo[2]); if (o[v * 2] === SETORES) o[v * 2] = 0; o[v * 2 + 1] = solto[v] / f.maxS; }
  return o;
}

/** Vento de rua com rajada. media em m/s, dir em radianos (0 sopra para +Z). Intensidade de turbulência .28, de rua entre prédios. */
export class Vento {
  constructor({ media = 2, dir = 0, turb = .28, semente = 1 } = {}) { this.media = media; this.dir = dir; this.turb = turb; this.t = semente * 37.7; this.v = [0, 0, 0]; this.sopros = []; }
  /** veículo passando perto: o ar vem atrás dele. dir no rumo do veículo, v em m/s, dist em metros do lado do veículo */
  passa({ v, dir, dist = 1, porte = 1 }) { this.sopros.push({ f: v * .38 * porte / (1 + dist * dist * .5), dir, t: 0, d: cl(9 / v, .35, 1.6) }); }
  passo(dt) {
    this.t += dt; const t = this.t, m = this.media, g = 1 + this.turb * .68 * (Math.sin(t * .43) + .8 * Math.sin(t * 1.07 + 1.3) + .6 * Math.sin(t * 2.31 + .4) + .35 * Math.sin(t * 5.3 + 2)), a = this.dir + this.turb * .9 * (Math.sin(t * .31 + 2) + .5 * Math.sin(t * 1.63));
    const q = m * Math.max(.1, g); this.v[0] = Math.sin(a) * q; this.v[1] = m * .06 * Math.sin(t * 1.9); this.v[2] = Math.cos(a) * q;
    for (let i = this.sopros.length - 1; i >= 0; i--) { const s = this.sopros[i]; s.t += dt; const u = s.t / s.d; if (u > 3.2) { this.sopros.splice(i, 1); continue; } const k = s.f * (u < .25 ? u / .25 : Math.exp(-(u - .25) * 1.5)) * (1 + .3 * Math.sin(s.t * 23)); this.v[0] += Math.sin(s.dir) * k; this.v[2] += Math.cos(s.dir) * k; }
    return this.v;
  }
}

export class Pano {
  constructor(ficha, { semente = 1, preso = false } = {}) {
    this.f = ficha; this.preso = preso; this.fase = semente * 1.7; this.fc = 0; this.fp = 0; // fases somadas aos poucos: rajada não faz a onda pular
    this.t = 0; this.molhado = 0; this.pronto = false;
    this.p = new Float64Array(N * 3); this.v = new Float64Array(N * 3); this.r = new Float64Array(N * 3); this.r0 = new Float64Array(N * 3); this.ra = new Float64Array(N * 3);
    this.raiz = new Float64Array(SETORES * 3); this.raiz0 = new Float64Array(SETORES * 3); this.cap = new Float64Array(ficha.caps.length * 6); this.cap0 = new Float64Array(ficha.caps.length * 6);
    this.desl = new Float32Array(N * 3); this.gd = [0, 0, 0]; this.fF = [0, 0, 1]; this.fL = [1, 0, 0]; this.fC = [0, 0, 0]; this.barra = [0, 0]; this.nx = new Float64Array(SETORES * 2); this.nx0 = new Float64Array(2);
    const L = this.comp = new Float64Array(NH); for (let s = 0; s < SETORES; s++) for (let k = 0; k < NIVEIS; k++) { const i = (s * NIVEIS + k) * 3, b = ficha.bind; if (!ficha.compr[s]) continue; const a = k ? [b[i - 3], b[i - 2], b[i - 1]] : null; L[s * NIVEIS + k] = a ? Math.hypot(b[i] - a[0], b[i + 1] - a[1], b[i + 2] - a[2]) : 0; }
    for (let s = 0; s < SETORES; s++) if (ficha.compr[s]) { const a = s * 3, i = s * NIVEIS * 3, l = ficha.raizL, m = ficha.local; L[s * NIVEIS] = Math.hypot(l[a] - m[i], l[a + 1] - m[i + 1], l[a + 2] - m[i + 2]); }
  }
  _le(M) { // pose de repouso presa aos ossos, cápsulas e raízes, no mundo
    const { local, osso, raizL, caps, cab } = this.f, r = this.r, z = this.raiz, C = this.cap;
    for (let i = 0; i < N; i++) { const o = osso[i] * 16, x = local[i * 3], y = local[i * 3 + 1], w = local[i * 3 + 2]; r[i * 3] = M[o] * x + M[o + 4] * y + M[o + 8] * w + M[o + 12]; r[i * 3 + 1] = M[o + 1] * x + M[o + 5] * y + M[o + 9] * w + M[o + 13]; r[i * 3 + 2] = M[o + 2] * x + M[o + 6] * y + M[o + 10] * w + M[o + 14]; }
    for (let s = 0; s < SETORES; s++) { const x = raizL[s * 3], y = raizL[s * 3 + 1], w = raizL[s * 3 + 2]; for (let k = 0; k < 3; k++) z[s * 3 + k] = M[k] * x + M[4 + k] * y + M[8 + k] * w + M[12 + k]; }
    for (let j = 0; j < caps.length; j++) for (let e = 0; e < 2; e++) for (let k = 0; k < 3; k++) { if (!j) { const q = cab[e]; C[e * 3 + k] = M[k] * q[0] + M[4 + k] * q[1] + M[8 + k] * q[2] + M[12 + k]; } else C[j * 6 + e * 3 + k] = M[caps[j][e] * 16 + 12 + k]; }
    const g = this.f.gLocal; let e = Math.hypot(M[0], M[1], M[2]); // gravidade a mais: zero com a cabeça em pé, cheia com a cabeça deitada
    const ux = (M[0] * g[0] + M[4] * g[1] + M[8] * g[2]) / e, uy = (M[1] * g[0] + M[5] * g[1] + M[9] * g[2]) / e, uz = (M[2] * g[0] + M[6] * g[1] + M[10] * g[2]) / e;
    const ap = (q, d, w) => { for (let k = 0; k < 3; k++) d[k] = M[k] * q[0] + M[4 + k] * q[1] + M[8 + k] * q[2] + (w ? M[12 + k] : 0); }; ap(this.f.frente, this.fF, 0); ap(this.f.lado, this.fL, 0); ap(this.f.cL, this.fC, 1); // rosto
    this.gd[0] = G * ux; this.gd[1] = G * (uy - 1); this.gd[2] = G * uz; this.escala = e;
    for (let s = 0; s < SETORES; s++) { const i = (iBarra + s) * 3, x = r[i], w = r[i + 2]; this.nx[s * 2] = x; this.nx[s * 2 + 1] = w; }
    let cx = 0, cz = 0; for (let s = 0; s < SETORES; s++) { cx += this.nx[s * 2] / SETORES; cz += this.nx[s * 2 + 1] / SETORES; } for (let s = 0; s < SETORES; s++) { const a = this.nx[s * 2] - cx, b = this.nx[s * 2 + 1] - cz, l = Math.hypot(a, b) || 1; this.nx[s * 2] = a / l; this.nx[s * 2 + 1] = b / l; }
  }
  zera() { this.p.set(this.r); this.v.fill(0); this.r0.set(this.r); this.raiz0.set(this.raiz); this.cap0.set(this.cap); this.desl.fill(0); this.pronto = true; }
  /** ossos: matrizes do mundo, 16 números por osso, na ordem de OSSOS */
  passo(dt, ossos, { vento = null, chuva = 0 } = {}) {
    dt = Math.min(dt, .1); this._le(ossos);
    // molha em 45 s de chuva forte, seca em 15 min
    this.molhado = cl(this.molhado + (chuva > .02 ? dt * chuva / 45 : -dt / 900), 0, 1);
    const d = Math.hypot(this.r[0] - this.r0[0], this.r[1] - this.r0[1], this.r[2] - this.r0[2]), db = Math.hypot(this.r[iTopo * 3] - this.r0[iTopo * 3], this.r[iTopo * 3 + 2] - this.r0[iTopo * 3 + 2]);
    if (!this.pronto || Math.max(d, db) > 1.2) { this.zera(); return this.desl; } // sumiu daqui e apareceu ali: não chicoteia
    const n = Math.max(1, Math.ceil(dt / H - 1e-6)); // de 30 a 144 quadros o pedaço fica entre 1/144 e 1/120 s
    if (dt > 0) { for (let k = 1; k <= n; k++) this._sub(k / n, (k - 1) / n, dt / n, vento); this.r0.set(this.r); this.raiz0.set(this.raiz); this.cap0.set(this.cap); }
    const D = this.desl, p = this.p, r = this.r0; for (let i = 0; i < N * 3; i++) D[i] = p[i] - r[i];
    for (let q = 0; q < SETORES; q++) if (!this.f.compr[q] || this.preso) for (let i = q * NIVEIS * 3, e = i + NIVEIS * 3; i < e; i++) D[i] = 0; // fatia sem mecha
    return D;
  }
  _sub(a, b, h, vento) {
    const f = this.f, { compr, rep, caps, folga } = f, p = this.p, v = this.v, w = this.molhado, C = this.cap, C0 = this.cap0, nc = caps.length, gd = this.gd, { fF, fL, fC } = this; this.t += h;
    const wx = vento ? vento[0] : 0, wy = vento ? vento[1] : 0, wz = vento ? vento[2] : 0, vel = Math.hypot(wx, wz), t = this.t, esc = this.escala;
    // mechas
    const cA = G / (CABELO.v45 * CABELO.v45) * (1 + (CABELO.arrastoMolhado - 1) * w) / (1 + (CABELO.massaMolhado - 1) * w), am = CABELO.amort + (CABELO.amortMolhado - CABELO.amort) * w, fst = Math.min(7, .2 * vel / .18) * 6.283, fc = this.fc += fst * h;
    if (f.longo && !this.preso) for (let s = 0; s < SETORES; s++) {
      if (!compr[s]) continue; const L = compr[s] * esc;
      // atrás da cabeça o vento chega fraco; a esteira balança de lado a lado
      const nx = this.raiz[s * 3] - (C[0] + C[3]) / 2, nz = this.raiz[s * 3 + 2] - (C[2] + C[5]) / 2, nl = Math.hypot(nx, nz) || 1, fr = vel > .1 ? (nx * wx + nz * wz) / (nl * vel) : 0, abr = 1 - .45 * Math.max(0, fr), es = .22 * Math.sin(fc + this.fase + s * .5) + .16 * Math.sin(fc * .37 + s * 1.9 + this.fase), k2 = 1 + .22 * Math.sin(t * 1.7 + fc * .21 + s * 2.4 + this.fase);
      let ux = (wx * k2 - wz * es) * abr, uz = (wz * k2 + wx * es) * abr; const
 uy = wy + vel * .10 * Math.sin(fc * .6 + s);
      if (fr < 0) { // o ar contorna a cabeça: perde a parte que entra e, se fosse levar a mecha para cima do rosto, leva para trás
        const ex = nx / nl, ez = nz / nl, en = ux * ex + uz * ez; if (en < 0) { ux -= ex * en * .85; uz -= ez * en * .85; }
        const lad = f.az0[s * NIVEIS] > 0 ? 1 : -1, tx = fL[0] * lad - fF[0], tz = fL[2] * lad - fF[2], pr = ux * fL[0] * lad + uz * fL[2] * lad; // para fora e para trás
        if (pr < 0) { const m = -pr; ux += tx * m * .9 + fL[0] * lad * m * .3; uz += tz * m * .9 + fL[2] * lad * m * .3; }
      }
      let px = this.raiz0[s * 3] + (this.raiz[s * 3] - this.raiz0[s * 3]) * a, py = this.raiz0[s * 3 + 1] + (this.raiz[s * 3 + 1] - this.raiz0[s * 3 + 1]) * a, pz = this.raiz0[s * 3 + 2] + (this.raiz[s * 3 + 2] - this.raiz0[s * 3 + 2]) * a;
      for (let k = 0; k < NIVEIS; k++) {
        const i = s * NIVEIS + k, j = i * 3, rx = this.r0[j] + (this.r[j] - this.r0[j]) * a, ry = this.r0[j + 1] + (this.r[j + 1] - this.r0[j + 1]) * a, rz = this.r0[j + 2] + (this.r[j + 2] - this.r0[j + 2]) * a;
        const vx = (this.r[j] - this.r0[j]) * (a - b) / h, vy = (this.r[j + 1] - this.r0[j + 1]) * (a - b) / h, vz = (this.r[j + 2] - this.r0[j + 2]) * (a - b) / h;
        const mola = G / (L * (k + 1) / NIVEIS) + CABELO.cacho * (NIVEIS - k) * (1 - .5 * w), ox = p[j], oy = p[j + 1], oz = p[j + 2];
        let ax = ux - v[j], ay = uy - v[j + 1], az = uz - v[j + 2]; const ar = cA * Math.sqrt(ax * ax + ay * ay + az * az), q = 1 / (1 + h * (ar + am));
        const nvx = (v[j] + h * (mola * (rx - ox) + gd[0] + ar * ux + am * vx)) * q, nvy = (v[j + 1] + h * (mola * (ry - oy) + gd[1] + ar * uy + am * vy)) * q, nvz = (v[j + 2] + h * (mola * (rz - oz) + gd[2] + ar * uz + am * vz)) * q;
        let x = ox + nvx * h, y = oy + nvy * h, z = oz + nvz * h, toca = 0; const l = this.comp[i] * esc;
        for (let it = 0; it < 2; it++) {
          let dx = x - px, dy = y - py, dz = z - pz, d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-9, m = d > l ? l / d : d < l * .55 ? l * .55 / d : 1; /* cacho encolhe, mas não estica */ x = px + dx * m; y = py + dy * m; z = pz + dz * m;
          { // ninguém fica com cabelo na cara: abaixo do ângulo mínimo a mecha escorre para o lado
            const dx = x - fC[0], dy = y - fC[1], dz = z - fC[2], F0 = dx * fF[0] + dy * fF[1] + dz * fF[2], L0 = dx * fL[0] + dy * fL[1] + dz * fL[2], A = f.az0[i], l = A > 0 ? L0 : -L0, ca = Math.cos(A), sa = Math.abs(Math.sin(A)), fora = l * ca - F0 * sa; // negativo: passou do limite para o rosto
            if (fora < 0 && (F0 > 0 || l < 0)) { const m = -fora, q = A > 0 ? 1 : -1; x += (fL[0] * q * ca - fF[0] * sa) * m; y += (fL[1] * q * ca - fF[1] * sa) * m; z += (fL[2] * q * ca - fF[2] * sa) * m; }
          }
          for (let c = 0; c < 7; c++) { // cabeça, pescoço, ombros, peito, braços
            const e = c * 6, x0 = C0[e] + (C[e] - C0[e]) * a, y0 = C0[e + 1] + (C[e + 1] - C0[e + 1]) * a, z0 = C0[e + 2] + (C[e + 2] - C0[e + 2]) * a, ex = C0[e + 3] + (C[e + 3] - C0[e + 3]) * a - x0, ey = C0[e + 4] + (C[e + 4] - C0[e + 4]) * a - y0, ez = C0[e + 5] + (C[e + 5] - C0[e + 5]) * a - z0;
            let u = ((x - x0) * ex + (y - y0) * ey + (z - z0) * ez) / (ex * ex + ey * ey + ez * ez + 1e-12); u = u < 0 ? 0 : u > 1 ? 1 : u; const gx = x - x0 - ex * u, gy = y - y0 - ey * u, gz = z - z0 - ez * u, R = rep[i * nc + c] * esc, d2 = gx * gx + gy * gy + gz * gz;
            if (d2 < R * R && d2 > 1e-12) { const g = R / Math.sqrt(d2) - 1; x += gx * g; y += gy * g; z += gz * g; toca = 1; }
          }
        }
        v[j] = (x - ox) / h; v[j + 1] = (y - oy) / h; v[j + 2] = (z - oz) / h; if (toca) { const q = 1 - 9 * h; v[j] = vx + (v[j] - vx) * q; v[j + 1] = vy + (v[j + 1] - vy) * q; v[j + 2] = vz + (v[j + 2] - vz) * q; } /* roça no ombro */ p[j] = x; p[j + 1] = y; p[j + 2] = z; px = x; py = y; pz = z;
      }
    }
    // topete e ponta do cabelo curto: um ponto só, solto poucos centímetros
    { const j = iTopo * 3; this._solta(j, a, b, h, 260 - 90 * w, 14 + 10 * w, this.preso ? 0 : cA * 1.6, wx, wy, wz, .028 * (1 - .75 * w)); }
    if (!f.temRoupa) return;
    // barra da camisa: do lado do vento encosta no corpo, e o que sobra de pano estufa do outro lado
    const gr = PANO.gramatura + (PANO.gramaturaMolhado - PANO.gramatura) * w, cP = .5 * 1.2 * 1.1 / gr * .5, fp = this.fp += Math.min(9, 1.1 * vel) * 6.283 * h; let sobra = 0;
    for (let s = 0; s < SETORES; s++) { const n = vel > .1 ? (this.nx[s * 2] * wx + this.nx[s * 2 + 1] * wz) / vel : 0; if (n < 0) sobra -= n * folga[s]; } sobra *= cl(vel / 8, 0, 1) * 2 / SETORES * 2;
    for (let s = 0; s < SETORES; s++) {
      const i = iBarra + s, j = i * 3, nx = this.nx[s * 2], nz = this.nx[s * 2 + 1], o = p, cola = PANO.cola * w * folga[s] * esc, k = 1 + .5 * Math.sin(fp + s * 2.1 + this.fase) * cl(vel / 5, 0, 1);
      this._solta(j, a, b, h, PANO.mola, PANO.amort + 10 * w, cP, wx * k, wy + vel * .12 * k, wz * k, 9, -nx * cola, -nz * cola);
      const rx = this.r0[j] + (this.r[j] - this.r0[j]) * a, ry = this.r0[j + 1] + (this.r[j + 1] - this.r0[j + 1]) * a, rz = this.r0[j + 2] + (this.r[j + 2] - this.r0[j + 2]) * a;
      let dx = p[j] - rx, dy = p[j + 1] - ry, dz = p[j + 2] - rz, rad = dx * nx + dz * nz, tx = dx - rad * nx, tz = dz - rad * nz; const fora = (folga[s] * .6 + sobra + .012) * esc * (1 - .6 * w), den = folga[s] * esc * .9, tl = Math.hypot(tx, tz), tm = .025 * esc;
      rad = cl(rad, -den, fora); if (tl > tm) { tx *= tm / tl; tz *= tm / tl; } dy = cl(dy, -.004, .5 * Math.max(0, rad) + .006);
      let x = rx + nx * rad + tx, y = ry + dy, z = rz + nz * rad + tz;
      for (let c = 7; c < 9; c++) { // coxa levanta a barra
        const e = c * 6, x0 = C0[e] + (C[e] - C0[e]) * a, y0 = C0[e + 1] + (C[e + 1] - C0[e + 1]) * a, z0 = C0[e + 2] + (C[e + 2] - C0[e + 2]) * a, ex = C0[e + 3] + (C[e + 3] - C0[e + 3]) * a - x0, ey = C0[e + 4] + (C[e + 4] - C0[e + 4]) * a - y0, ez = C0[e + 5] + (C[e + 5] - C0[e + 5]) * a - z0;
        let u = ((x - x0) * ex + (y - y0) * ey + (z - z0) * ez) / (ex * ex + ey * ey + ez * ez + 1e-12); if (u < 0) continue; if (u > 1) u = 1; const gx = x - x0 - ex * u, gy = y - y0 - ey * u, gz = z - z0 - ez * u, R = rep[i * nc + c] * esc, d2 = gx * gx + gy * gy + gz * gz; if (d2 >= R * R) continue;
        const el = 1 / (ex * ex + ey * ey + ez * ez + 1e-12), pe = (nx * ex + ey + nz * ez) * el; let mx = nx - ex * pe, my = 1 - ey * pe, mz = nz - ez * pe; const ml = Math.hypot(mx, my, mz); if (ml < .1) continue; mx /= ml; my /= ml; mz /= ml; // o pano está por cima: sai para fora e para cima, nunca por baixo da perna
        const gm = gx * mx + gy * my + gz * mz; if (gm > -.2 * R && d2 > 1e-9) { const g = R / Math.sqrt(d2) - 1; x += gx * g; y += gy * g; z += gz * g; } else { const g = -gm + Math.sqrt(R * R - d2 + gm * gm); x += mx * g; y += my * g; z += mz * g; }
      }
      { const q = (x - rx) * nx + (z - rz) * nz + den; if (q < 0) { x -= nx * q; z -= nz * q; } } // a coxa nunca empurra o pano para dentro da barriga
      p[j] = x; p[j + 1] = y; p[j + 2] = z; if (Math.abs(rad) >= Math.min(den, fora) - 1e-9) { const c = (v[j] * nx + v[j + 2] * nz) * .8; v[j] -= nx * c; v[j + 2] -= nz * c; }
    }
    for (let m = 0; m < 2; m++) this._solta((iManga + m) * 3, a, b, h, PANO.mola * 1.3, PANO.amort + 10 * w, cP * .5, wx, wy, wz, .018 * (1 - .6 * w));
  }
  _solta(j, a, b, h, mola, am, c, wx, wy, wz, lim, ax = 0, az = 0) { // ponto com mola para o repouso e alcance curto
    const p = this.p, v = this.v, r = this.r, r0 = this.r0, rx = r0[j] + (r[j] - r0[j]) * a, ry = r0[j + 1] + (r[j + 1] - r0[j + 1]) * a, rz = r0[j + 2] + (r[j + 2] - r0[j + 2]) * a, g = (a - b) / h, vx = (r[j] - r0[j]) * g, vy = (r[j + 1] - r0[j + 1]) * g, vz = (r[j + 2] - r0[j + 2]) * g;
    const ux = wx - v[j], uy = wy - v[j + 1], uz = wz - v[j + 2], ar = c * Math.sqrt(ux * ux + uy * uy + uz * uz), q = 1 / (1 + h * (ar + am) + h * h * mola);
    v[j] = (v[j] + h * (mola * (rx + ax - p[j]) + ar * wx + am * vx + mola * h * vx)) * q; v[j + 1] = (v[j + 1] + h * (mola * (ry - p[j + 1]) + ar * wy + am * vy + mola * h * vy)) * q; v[j + 2] = (v[j + 2] + h * (mola * (rz + az - p[j + 2]) + ar * wz + am * vz + mola * h * vz)) * q;
    p[j] += v[j] * h; p[j + 1] += v[j + 1] * h; p[j + 2] += v[j + 2] * h; const dx = p[j] - rx, dy = p[j + 1] - ry, dz = p[j + 2] - rz, d = Math.sqrt(dx * dx + dy * dy + dz * dz), L = lim * this.escala;
    if (d > L) { const k = L / d; p[j] = rx + dx * k; p[j + 1] = ry + dy * k; p[j + 2] = rz + dz * k; v[j] = vx + (v[j] - vx) * k; v[j + 1] = vy + (v[j + 1] - vy) * k; v[j + 2] = vz + (v[j + 2] - vz) * k; }
  }
}
