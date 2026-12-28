// Malha de ruas: nós (cruzamentos e pontas) e vias (um sentido cada). Dá posição, rota, semáforo e a via mais próxima.
// Eixos do jogo: x ao longo da avenida, z atravessa. Quem anda para +x tem a direita em +z.
import { lim } from './base.js?v=67';

// mesmo ciclo do jogo (life.js): 50 s, avenida verde 30, amarelo 3, vermelho 17. A transversal anda dentro do vermelho da avenida.
export const CICLO = 50;
export function sinal(t, grupo){ const c = ((t % CICLO) + CICLO) % CICLO;
  if (grupo === 0) return c < 30 ? 'verde' : c < 33 ? 'amarelo' : 'vermelho';
  return c >= 35 && c < 45 ? 'verde' : c >= 45 && c < 48 ? 'amarelo' : 'vermelho'; }
export const restoAmarelo = (t, grupo) => (grupo === 0 ? 33 : 48) - ((t % CICLO) + CICLO) % CICLO;
// pedestre: atravessa a avenida no vermelho dela, e a transversal enquanto a avenida anda. Só começa se der tempo de terminar.
// A avenida se atravessa em duas partes, com o canteiro central no meio, como na rua de verdade.
export function sinalPedestre(t, atravessa){ const c = ((t % CICLO) + CICLO) % CICLO; return atravessa === 'avenida' ? c >= 33.5 && c < 39 : c >= .5 && c < 17; }

export function criaMapa({ nos, vias, pontos = [], nome = 'mapa' }){
  const N = new Map(), V = [];
  for (const n of nos) N.set(n.id, { ...n, entra: [], sai: [], dentro: new Map(), total: 0, sirene: 0, espera: null });
  for (const v of vias){
    const a = N.get(v.de), b = N.get(v.para); if (!a || !b) throw new Error(`via ${v.id}: nó ${!a ? v.de : v.para} não existe`);
    const p = v.pts && v.pts.length > 1 ? v.pts : [[a.x, a.z], [b.x, b.z]], ac = [0]; for (let i = 1; i < p.length; i++) ac.push(ac[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]));
    const total = ac[ac.length - 1], ini = v.recuoIni ?? 0, len = total - ini - (v.recuoFim ?? 0); if (len < 8) throw new Error(`via ${v.id}: sobra só ${len.toFixed(1)} m entre os cruzamentos`);
    const off = v.faixas, nf = off.length, cor = nf > 1 ? (off[0] + off[1]) / 2 : off[0] - 1.9;
    V.push({ i: V.length, id: v.id, nome: v.nome, de: a, para: b, pts: p, ac, ini, len, off: [...off, cor], nf, cor: nf, vmax: v.vmax ?? 11, bus: v.bus ?? -1, grupo: v.grupo ?? 0, semEsquerda: !!v.semEsquerda, zona: v.zona || 'Paulista', pontos: [], oposta: null, sai: [], aprox: !!v.aprox, travessa: !!v.travessa });
  }
  for (const v of V){ v.de.sai.push(v); v.para.entra.push(v); v.oposta = V.find((o) => o.de === v.para && o.para === v.de) || null; }
  const dirNo = (v, fim) => { const k = fim ? v.pts.length - 1 : 1, dx = v.pts[k][0] - v.pts[k - 1][0], dz = v.pts[k][1] - v.pts[k - 1][1], n = Math.hypot(dx, dz); return [dx / n, dz / n]; };
  // para onde dá para seguir: sem retorno em U e, onde for proibido, sem virar à esquerda. giro: -1 esquerda, 0 reto, 1 direita
  for (const v of V){ const [ux, uz] = dirNo(v, true); for (const o of v.para.sai){ if (o === v.oposta) continue; const [wx, wz] = dirNo(o, false), cruz = ux * wz - uz * wx, giro = Math.abs(cruz) < .35 ? 0 : cruz > 0 ? 1 : -1; if (giro < 0 && v.semEsquerda) continue; v.sai.push({ via: o, giro }); } }
  const id = new Map(V.map((v) => [v.id, v]));

  // ponto a s metros do começo útil da via, deslocado lat metros para a direita. out = [x, z, ux, uz]
  function ponto(v, s, lat, out){
    let d = lim(s + v.ini, 0, v.ac[v.ac.length - 1]), k = 1; while (k < v.pts.length - 1 && v.ac[k] < d) k++;
    const a = v.pts[k - 1], b = v.pts[k], n = v.ac[k] - v.ac[k - 1], ux = (b[0] - a[0]) / n, uz = (b[1] - a[1]) / n; d = s + v.ini - v.ac[k - 1];
    out[0] = a[0] + ux * d - uz * lat; out[1] = a[1] + uz * d + ux * lat; out[2] = ux; out[3] = uz; return out;
  }
  // a via mais próxima de um ponto. rumo = [ux, uz] prefere a mão certa. Devolve { via, s, lat, d }
  function viaPerto(x, z, rumo){
    let m = null, melhor = 1e9;
    for (const v of V) for (let k = 1; k < v.pts.length; k++){
      const a = v.pts[k - 1], b = v.pts[k], n = v.ac[k] - v.ac[k - 1], ux = (b[0] - a[0]) / n, uz = (b[1] - a[1]) / n, s = lim((x - a[0]) * ux + (z - a[1]) * uz, 0, n), px = a[0] + ux * s, pz = a[1] + uz * s, lat = -(x - px) * uz + (z - pz) * ux;
      const meio = (v.off[0] + v.off[v.nf - 1]) / 2; let d = Math.hypot(x - (px - uz * meio), z - (pz + ux * meio)); if (rumo && rumo[0] * ux + rumo[1] * uz < .3) d += 14;
      if (d < melhor){ melhor = d; m = { via: v, s: lim(v.ac[k - 1] + s - v.ini, 0, v.len), lat, d: Math.hypot(x - px, z - pz) }; }
    }
    return m;
  }
  // rota de verdade: menor tempo pelas ruas, respeitando a mão e as conversões proibidas. Devolve { vias, tempo, metros } ou null
  const entradas = V.filter((v) => v.de.portal), voltaFora = (a, b) => 14 + Math.hypot(a.para.x - b.de.x, a.para.z - b.de.z) / 9;
  const cus = new Float64Array(V.length), de = new Int32Array(V.length), feito = new Uint8Array(V.length);
  function rota(viaA, sA, viaB, sB, fecha){
    if (viaA === viaB && sB >= sA) return { vias: [viaA], tempo: (sB - sA) / viaA.vmax, metros: sB - sA };
    cus.fill(1e9); feito.fill(0); de.fill(-1);
    const abre = (v, c, p) => { if (fecha && fecha(v)) return; if (c < cus[v.i]){ cus[v.i] = c; de[v.i] = p; } };
    for (const o of viaA.sai) abre(o.via, (viaA.len - sA) / viaA.vmax + 2 + (o.giro ? 2 : 0), -1);
    if (viaA.para.portal) for (const e of entradas) abre(e, (viaA.len - sA) / viaA.vmax + voltaFora(viaA, e), -1);
    for (;;){
      let m = -1, c = 1e9; for (let i = 0; i < V.length; i++) if (!feito[i] && cus[i] < c){ c = cus[i]; m = i; } if (m < 0) return null; feito[m] = 1; const v = V[m];
      if (v === viaB){ const l = []; for (let k = m; k >= 0; k = de[k]) l.push(V[k]); l.push(viaA); l.reverse(); let metros = viaA.len - sA + sB; for (let k = 1; k < l.length - 1; k++) metros += l[k].len; return { vias: l, tempo: c + sB / v.vmax, metros: metros + (l.length - 1) * 24 }; }
      for (const o of v.sai) abre(o.via, c + v.len / v.vmax + 2 + (o.giro ? 2 : 0), m);
      if (v.para.portal) for (const e of entradas) abre(e, c + v.len / v.vmax + voltaFora(v, e), m);      // saiu do mapa: dá a volta por fora e entra de novo
    }
  }
  for (const p of pontos){ const v = id.get(p.via); if (!v) throw new Error('ponto em via que não existe: ' + p.via); v.pontos.push({ s: p.s, tipo: p.tipo || 'onibus', x: p.x, z: p.z }); v.pontos.sort((a, b) => a.s - b.s); }
  const caixa = [1e9, 1e9, -1e9, -1e9]; for (const n of N.values()){ caixa[0] = Math.min(caixa[0], n.x); caixa[1] = Math.min(caixa[1], n.z); caixa[2] = Math.max(caixa[2], n.x); caixa[3] = Math.max(caixa[3], n.z); }
  return { nome, nos: [...N.values()], vias: V, no: (k) => N.get(k), via: (k) => id.get(k), ponto, viaPerto, rota, caixa, voltaFora,
    // vias que cruzam a borda de um círculo: onde um cerco fecha
    saidas(x, z, r){ const l = [], A = [0, 0, 0, 0], B = [0, 0, 0, 0]; for (const v of V){ ponto(v, 0, 0, A); ponto(v, v.len, 0, B); const da = Math.hypot(A[0] - x, A[1] - z), db = Math.hypot(B[0] - x, B[1] - z); if (da < r && db >= r) l.push({ via: v, s: lim(v.len * (r - da) / Math.max(1, db - da), 4, v.len - 4) }); } return l; },
    entradas };
}

// A Paulista do jogo (medidas de shared.js) com as duas paralelas. As transversais têm a posição real do jogo;
// PARALELAS, MÃOS E COMPRIMENTO DAS TRANSVERSAIS SÃO APROXIMADOS até o levantamento da CIDADE chegar.
export const XS = [-52.5, 127, 261, 571, 695, 825];
// fechada para carro desde novembro de 2024 (Prefeitura; decisão da Direção em 28/12). A pessoa passa livre; o sinal e a faixa da avenida continuam
export const FECHADAS = [-52.5];
export const NOMES_X = ['Travessa do Museu', 'Travessa do Parque', 'Travessa Leste', 'Augusta', 'Travessa Norte', 'Travessa Alta'];
export const FAIXAS_AV = [3.475, 6.425, 9.375, 12.325], PONTOS_AV = [[38.5, -1], [207, 1], [-230, 1], [476.5, -1], [757, -1]];
// { x0, x1 } corta um trecho: as bordas viram portais, por onde o trânsito entra e sai. `TRECHO` do ritmo.js é o do MASP
// ladeira: viasDaLadeira() da Augusta. Com ela a quadra de baixo tem as três faixas de verdade (duas descem, uma sobe) e o lado dos Jardins passa a ter mão dupla
export function mapaPaulista({ x0 = -345, x1 = 945, ladeira = null } = {}){
  const Z = 150, P = 270, nos = [], vias = [], XK = XS.filter((x) => x > x0 + 45 && x < x1 - 45);
  const xs = [x0, ...XK, x1], par = (z) => xs.map((x, i) => `${z < 0 ? 's' : 'n'}${i}`);
  xs.forEach((x, i) => { const ponta = i === 0 || i === xs.length - 1; nos.push({ id: 'p' + i, x, z: 0, portal: ponta, sinal: !ponta }, { id: 's' + i, x, z: -Z, portal: ponta, sinal: !!ladeira && x === 571 }, { id: 'n' + i, x, z: ladeira && x === 571 ? ladeira.quadras[0].z1 : Z, portal: ponta, sinal: !!ladeira && x === 571 }); if (!ponta && !FECHADAS.includes(x)) nos.push({ id: 'S' + i, x, z: -P, portal: true }, { id: 'N' + i, x, z: P, portal: true }); });
  const liga = (id, nome, de, para, o) => vias.push({ id, nome, de, para, ...o });
  for (let i = 0; i < xs.length - 1; i++){ const a = i === 0 ? 0 : 13.4, b = i === xs.length - 2 ? 0 : 13.4, av = { faixas: FAIXAS_AV, vmax: 13.9, bus: 3, grupo: 0, semEsquerda: true };
    liga('av+' + i, 'Avenida Paulista', 'p' + i, 'p' + (i + 1), { ...av, recuoIni: a, recuoFim: b }); liga('av-' + i, 'Avenida Paulista', 'p' + (i + 1), 'p' + i, { ...av, recuoIni: b, recuoFim: a });
    // a primeira travessa da Augusta é a Luís Coelho: a paralela passa pelo eixo dela
    const curva = (a, b) => { const t = ladeira && ladeira.travessas[0]; if (!t || xs[a] !== 571 && xs[b] !== 571) return undefined; const oe = xs[b] === 571, P = t.pontos.filter((p) => oe ? p[0] < t.x - 2 : p[0] > t.x + 2), l = oe ? [[xs[a], Z], [P[0][0] - 40, P[0][1] - 4], ...P, [t.x, t.z]] : [[t.x, t.z], ...P, [P[P.length - 1][0] + 40, P[P.length - 1][1] - 4], [xs[b], Z]]; return l; };
    for (const z of [-Z, Z]){ const n = par(z), c = z < 0 ? 'sul' : 'norte', o = { faixas: [1.6], vmax: 11, aprox: true, recuoIni: a ? 7 : 0, recuoFim: b ? 7 : 0 }; if (ladeira && z < 0) o.grupo = 1; const cv = z > 0 && curva(i, i + 1); if (cv){ o.travessa = true; o.vmax = 9; o.grupo = 1; o.semEsquerda = true; if (xs[i] === 571) o.recuoIni = 12; else o.recuoFim = 12; } const nm = z < 0 ? 'Paralela dos Jardins' : cv ? 'Rua Luís Coelho' : 'Paralela da Bela Vista'; liga(c + '+' + i, nm, n[i], n[i + 1], { ...o, pts: cv }); liga(c + '-' + i, nm, n[i + 1], n[i], { ...o, pts: cv && [...cv].reverse(), recuoIni: o.recuoFim, recuoFim: o.recuoIni }); } }
  XK.forEach((x, j0) => { if (FECHADAS.includes(x)) return; const k = XS.indexOf(x), i = j0 + 1;
    if (ladeira && x === 571){ const Q = ladeira.quadras, o = { vmax: 9, grupo: 1, aprox: false, zona: 'Augusta' }, m = { faixas: [1.7], ...o, vmax: 11, aprox: true, semEsquerda: true }, n = 'Rua Augusta', no = ['p' + i, 'n' + i, ...Q.slice(1).map((_, q) => `g${i}.${q + 2}`)], U = Q[Q.length - 1], fim = `g${i}.fim`, ultimo = no[Q.length];
      nos.push({ id: fim, x: U.no[0], z: U.z1 + 90, portal: true }); for (let q = 1; q < Q.length; q++) nos.push({ id: no[q + 1], x: Q[q].no[0], z: Q[q].z1, sinal: true });
      liga(`x${i}+0`, n, 'S' + i, 's' + i, { ...m, grupo: 0, recuoIni: 0, recuoFim: 7 }); liga(`x${i}+1`, n, 's' + i, 'p' + i, { ...m, recuoIni: 7, recuoFim: 23 }); liga(`x${i}-2`, n, 'p' + i, 's' + i, { ...m, grupo: 0, recuoIni: 23, recuoFim: 7 }); liga(`x${i}-3`, n, 's' + i, 'S' + i, { ...m, recuoIni: 7, recuoFim: 0 });
      Q.forEach((q, a) => { liga(`x${i}+${a + 2}`, n, no[a], no[a + 1], { faixas: [-q.off, q.off], ...o, grupo: 0, semEsquerda: true, pts: q.desce, recuoIni: a ? 9.5 : 23, recuoFim: 9.5 }); liga(`x${i}-g${a}`, n, no[a + 1], no[a], { faixas: [0], ...o, grupo: a ? 0 : 1, semEsquerda: true, pts: q.sobe, recuoIni: 9.5, recuoFim: a ? 9.5 : 23 }); });
      const d = U.desce[U.desce.length - 1], s = U.sobe[0]; liga(`x${i}+9`, n, ultimo, fim, { faixas: [-U.off, U.off], ...o, pts: [d, [d[0] - 2, d[1] + 90]], recuoIni: 9.5, recuoFim: 0 }); liga(`x${i}-g9`, n, fim, ultimo, { faixas: [0], ...o, grupo: 0, semEsquerda: true, pts: [[s[0] - 2, s[1] + 90], s], recuoIni: 0, recuoFim: 9.5 });
      ladeira.travessas.slice(1).forEach((t, a) => { const c = no[a + 2], P = t.pontos, A = `t${i}.${a}o`, B = `t${i}.${a}l`, e = { faixas: [1.7], vmax: 8, grupo: 1, semEsquerda: true, zona: 'Augusta', travessa: true }, oe = P.filter((p) => p[0] < t.x - 2), le = P.filter((p) => p[0] > t.x + 2); nos.push({ id: A, x: P[0][0] - 70, z: P[0][1], portal: true }, { id: B, x: P[P.length - 1][0] + 70, z: P[P.length - 1][1], portal: true }); const O = [[P[0][0] - 70, P[0][1]], ...oe, [t.x, t.z]], E = [[t.x, t.z], ...le, [P[P.length - 1][0] + 70, P[P.length - 1][1]]];
        liga(`x${i}t${a}a`, t.nome, A, c, { ...e, pts: O, recuoFim: 12 }); liga(`x${i}t${a}b`, t.nome, c, B, { ...e, pts: E, recuoIni: 12 }); liga(`x${i}t${a}c`, t.nome, B, c, { ...e, pts: [...E].reverse(), recuoFim: 12 }); liga(`x${i}t${a}d`, t.nome, c, A, { ...e, pts: [...O].reverse(), recuoIni: 12 }); }); return; }
    const desce = k % 2 === 0, l = desce ? ['S', 's', 'p', 'n', 'N'] : ['N', 'n', 'p', 's', 'S'], r = { S: 0, N: 0, s: 7, n: 7, p: 16 };
    for (let j = 0; j < 4; j++) liga(`x${i}-${j}`, NOMES_X[k], l[j] + i, l[j + 1] + i, { faixas: [-1.5, 1.5], vmax: 11, grupo: 1, aprox: true, zona: NOMES_X[k] === 'Augusta' ? 'Augusta' : 'Paulista', recuoIni: r[l[j]], recuoFim: r[l[j + 1]] }); });
  const pontos = PONTOS_AV.filter(([x]) => x > x0 + 30 && x < x1 - 30).map(([x, lado]) => { const i = xs.findIndex((a, k) => x >= a && x < xs[k + 1]), ini = i === 0 ? 0 : 13.4, fim = i === xs.length - 2 ? 0 : 13.4; return { via: (lado > 0 ? 'av+' : 'av-') + i, s: lado > 0 ? x - xs[i] - ini : xs[i + 1] - x - fim, x, z: lado * 15.6 }; });
  return criaMapa({ nome: 'Paulista', nos, vias, pontos });
}
