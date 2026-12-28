// Malha de ruas: nós (cruzamentos e pontas) e vias (um sentido cada). Dá posição, rota, semáforo e a via mais próxima.
// Eixos do jogo: x ao longo da avenida, z atravessa. Quem anda para +x tem a direita em +z.
import { lim } from './base.js?v=66';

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
    V.push({ i: V.length, id: v.id, nome: v.nome, de: a, para: b, pts: p, ac, ini, len, off: [...off, cor], nf, cor: nf, vmax: v.vmax ?? 11, bus: v.bus ?? -1, grupo: v.grupo ?? 0, semEsquerda: !!v.semEsquerda, zona: v.zona || 'Paulista', pontos: [], oposta: null, sai: [], aprox: !!v.aprox });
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
  xs.forEach((x, i) => { const ponta = i === 0 || i === xs.length - 1; nos.push({ id: 'p' + i, x, z: 0, portal: ponta, sinal: !ponta }, { id: 's' + i, x, z: -Z, portal: ponta }, { id: 'n' + i, x, z: ladeira && x === 571 ? 178 : Z, portal: ponta }); if (!ponta && !FECHADAS.includes(x)) nos.push({ id: 'S' + i, x, z: -P, portal: true }, { id: 'N' + i, x, z: P, portal: true }); });
  const liga = (id, nome, de, para, o) => vias.push({ id, nome, de, para, ...o });
  for (let i = 0; i < xs.length - 1; i++){ const a = i === 0 ? 0 : 13.4, b = i === xs.length - 2 ? 0 : 13.4, av = { faixas: FAIXAS_AV, vmax: 13.9, bus: 3, grupo: 0, semEsquerda: true };
    liga('av+' + i, 'Avenida Paulista', 'p' + i, 'p' + (i + 1), { ...av, recuoIni: a, recuoFim: b }); liga('av-' + i, 'Avenida Paulista', 'p' + (i + 1), 'p' + i, { ...av, recuoIni: b, recuoFim: a });
    for (const z of [-Z, Z]){ const n = par(z), c = z < 0 ? 'sul' : 'norte', o = { faixas: [1.6], vmax: 11, aprox: true, recuoIni: a ? 7 : 0, recuoFim: b ? 7 : 0 }; liga(c + '+' + i, z < 0 ? 'Paralela dos Jardins' : 'Paralela da Bela Vista', n[i], n[i + 1], o); liga(c + '-' + i, z < 0 ? 'Paralela dos Jardins' : 'Paralela da Bela Vista', n[i + 1], n[i], { ...o, recuoIni: o.recuoFim, recuoFim: o.recuoIni }); } }
  XK.forEach((x, j0) => { if (FECHADAS.includes(x)) return; const k = XS.indexOf(x), i = j0 + 1; if (ladeira && x === 571){ const G = ladeira, o = { vmax: 9, grupo: 1, aprox: true, zona: 'Augusta', semEsquerda: true }, m = { faixas: [1.7], ...o, vmax: 11 }, f = G.desce[G.desce.length - 1], q = G.sobe[0], n = 'Rua Augusta';
    liga(`x${i}+0`, n, 'S' + i, 's' + i, { ...m, recuoIni: 0, recuoFim: 7 }); liga(`x${i}+1`, n, 's' + i, 'p' + i, { ...m, recuoIni: 7, recuoFim: 23 }); liga(`x${i}+2`, n, 'p' + i, 'n' + i, { faixas: [-G.off, G.off], ...o, pts: [[G.desce[0][0], 0], ...G.desce, [f[0], 178]], recuoIni: 23, recuoFim: 178 - G.z1 + 1 }); liga(`x${i}+3`, n, 'n' + i, 'N' + i, { ...m, recuoIni: 7, recuoFim: 0 });
    liga(`x${i}-0`, n, 'N' + i, 'n' + i, { ...m, recuoIni: 0, recuoFim: 7 }); liga(`x${i}-1`, n, 'n' + i, 'p' + i, { faixas: [0], ...o, pts: [[q[0], 178], ...G.sobe, [G.sobe[G.sobe.length - 1][0], 0]], recuoIni: 178 - G.z1 + 1, recuoFim: 23 }); liga(`x${i}-2`, n, 'p' + i, 's' + i, { ...m, recuoIni: 23, recuoFim: 7 }); liga(`x${i}-3`, n, 's' + i, 'S' + i, { ...m, recuoIni: 7, recuoFim: 0 }); return; }
    const desce = k % 2 === 0, l = desce ? ['S', 's', 'p', 'n', 'N'] : ['N', 'n', 'p', 's', 'S'], r = { S: 0, N: 0, s: 7, n: 7, p: 16 };
    for (let j = 0; j < 4; j++) liga(`x${i}-${j}`, NOMES_X[k], l[j] + i, l[j + 1] + i, { faixas: [-1.5, 1.5], vmax: 11, grupo: 1, aprox: true, zona: NOMES_X[k] === 'Augusta' ? 'Augusta' : 'Paulista', recuoIni: r[l[j]], recuoFim: r[l[j + 1]] }); });
  const pontos = PONTOS_AV.filter(([x]) => x > x0 + 30 && x < x1 - 30).map(([x, lado]) => { const i = xs.findIndex((a, k) => x >= a && x < xs[k + 1]), ini = i === 0 ? 0 : 13.4, fim = i === xs.length - 2 ? 0 : 13.4; return { via: (lado > 0 ? 'av+' : 'av-') + i, s: lado > 0 ? x - xs[i] - ini : xs[i + 1] - x - fim, x, z: lado * 15.6 }; });
  return criaMapa({ nome: 'Paulista', nos, vias, pontos });
}
