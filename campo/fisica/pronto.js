// CARRO PRONTO (campo/carros/prontos/<id>.json) -> medidas de verdade na física e no encaixe. O arquivo da Direção usa +Z frente e +X esquerda; aqui tudo sai nos eixos do jogo: +X frente, +Y cima, +Z direita.
// Quem manda: rodas, bitola, entre-eixos, comprimento, largura e altura vêm do modelo 3D (é o que a pessoa vê encostar); massa, motor, câmbio e pneu vêm do catálogo.
export const doGLB = (v) => [v[2], v[1], -v[0]], paraGLB = (v) => [-v[2], v[1], v[0]];
export const RODAS = ['roda_f_e', 'roda_f_d', 'roda_t_e', 'roda_t_d'];          // a mesma ordem de carro.rodas
const mapa = (o, f) => Object.fromEntries(Object.entries(o || {}).map(([k, v]) => [k, f(v)]));
export function lePronto(p){
  for (const n of RODAS) if (!p.rodas?.[n]) throw new Error(`${p.id}.json: falta ${n}`);
  const rodas = RODAS.map((n) => [...doGLB(p.rodas[n].centro), p.rodas[n].raio]), m = p.malas, o = { id: p.id, tipo: p.tipo, len: p.len, larg: p.larg, alt: p.alt, meio: p.centro_z || 0, rodas, largRoda: p.rodas.roda_f_e.largura, aro: p.rodas.roda_f_e.aro, pivos: mapa(p.pivos, doGLB), olho: p.olho && doGLB(p.olho), eixoVolante: p.eixo_volante && doGLB(p.eixo_volante), abre: p.abre || {}, sobeComATampa: p.sobe_com_a_tampa || [] };
  // porta-malas: caixa em x (tras, frente), y (piso, teto) e meia largura. A frente do vão é a primeira arma ou bolsa mais o que falta para o comprimento
  if (m){ const zs = [...(m.encaixe_arma || []), ...(m.encaixe_bolsa || [])].map((v) => v[2]), meio = zs.length ? (Math.min(...zs) + Math.max(...zs)) / 2 : p.centro_z - p.len / 2 + m.comp / 2 + .12;
    o.malas = { litros: m.litros, x0: meio - m.comp / 2, x1: meio + m.comp / 2, y0: m.piso_z, y1: m.piso_z + m.alt, meia: m.larg / 2, meiaMin: (m.larg_min || m.larg) / 2, boca: m.boca, acesso: m.acesso || 'tras', bolsas: (m.encaixe_bolsa || []).map(doGLB), armas: (m.encaixe_arma || []).map(doGLB), armaMax: m.arma_max }; }
  return o;
}
// item do catálogo com as medidas do modelo por cima. Devolve cópia; o catálogo não muda
export function comPronto(cat, P){
  const eF = (P.rodas[0][0] + P.rodas[1][0]) / 2, eT = (P.rodas[2][0] + P.rodas[3][0]) / 2, L = eF - eT, mm = (x) => Math.round(x * 1e4) / 10;
  return { ...cat, roda: { raio: P.rodas[0][3], larg: P.largRoda, aro: P.aro }, xm: (eF + eT) / 2, medidas_mm: { ...cat.medidas_mm, comprimento: mm(P.len), largura: mm(P.larg), altura: mm(P.alt), entre_eixos: mm(L), balanco_diant: mm(P.meio + P.len / 2 - eF), balanco_tras: mm(P.len / 2 - P.meio + eT), bitola_diant: mm(P.rodas[1][2] - P.rodas[0][2]), bitola_tras: mm(P.rodas[3][2] - P.rodas[2][2]) } };
}
// TUDO que o jogo precisa para pôr o carro no mundo: new Carro(mundo, info, info.rodas, x, y, z, yaw)
export function infoDoPronto(cat, json, calibrado = {}){ const P = lePronto(json); if (cat.id !== P.id) throw new Error(`ficha de ${cat.id} com modelo de ${P.id}`); return { id: P.id, nome: json.nome || cat.nome, tipo: P.tipo, len: P.len, larg: P.larg, alt: P.alt, rodas: P.rodas, catalogo: comPronto(cat, P), ajuste: calibrado[P.id] || {}, pronto: P }; }
// diferença entre o modelo e o catálogo, para achar erro de medida antes de o carro entrar no jogo
export function confere(cat, json){ const a = cat.medidas_mm, b = comPronto(cat, lePronto(json)).medidas_mm, l = []; for (const k in b) if (typeof a[k] === 'number' && Math.abs(a[k] - b[k]) > Math.max(5, a[k] * .01)) l.push({ medida: k, catalogo: a[k], modelo: b[k] }); return l; }
// onde vai cada roda do GLB neste quadro, nos eixos do GLB: posição, giro do volante e giro da roda (rad). e = carro.estado()
export function rodasGLB(P, e){ return e.rodas.map((r, i) => { const c = P.rodas[i]; return { nome: RODAS[i], p: [-c[2], c[1] + e.repouso - r.sus, c[0]], esterco: r.esterco, giro: r.giro }; }); }
