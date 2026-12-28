// Decisor de prova, no formato do FORMATO.md. O da Física entra no lugar deste, com a mesma assinatura:
//   decide(obstaculo, { v, x, z, sexo, cansaco }) -> plano, ou null se não há movimento
// obstaculo = { base: [x, y, z], rumo, alt, fundo, depois, queda, borda: [x0, x1] } (borda: meia largura para cada lado da base)
export const TABELA = [ // altura mínima, máxima, velocidade mínima, movimento
  ['sobe_120', 1.05, 1.55, 0], ['muro_200', 1.60, 2.10, 0], ['parede_1', 2.10, 2.80, 3.6], ['parede_2', 2.80, 3.30, 4.0], ['grade_mao', .80, 1.12, 2.4], ['desce_pendurado', 1.9, 3.4, 0], ['cai_agacha', 1.2, 2.4, 0], ['rola', 2.4, 3.5, 2.4] ];
export function decide(o, e, F){ let mov = null; const h = o.alt, v = e.v;
  if (o.queda){ mov = o.pendura ? 'desce_pendurado' : h > 2.4 ? 'rola' : 'cai_agacha'; } else if (o.fundo < .30 && h <= 1.12) mov = 'grade_mao'; else for (const [m, a, b, vm] of TABELA.slice(0, 4)) if (h >= a - 1e-6 && h <= b && v >= vm){ mov = m; break; }
  if (!mov) return null; const f = F[mov], g = f.contatos.filter((q) => q.tipo === 'gancho' || q.tipo === 'palma'), s = Math.sin(o.rumo), c = Math.cos(o.rumo), B = o.base, anc = {}; if (!o.queda || o.pendura) for (const m of ['mao_e', 'mao_d']){ const q = g.find((x) => x.m === m && x.tipo === 'gancho') || g.find((x) => x.m === m); if (q){ const x = q.b[0], z = q.tipo === 'gancho' ? 0 : q.b[2]; anc[m] = [B[0] + x * c + z * s, B[1] + h, B[2] - x * s + z * c]; } }
  return { mov, base: B, rumo: o.rumo, alt: h, depois: o.depois || 0, sai: f.sai, v, cansaco: e.cansaco || 0, atrito: 1, ancoras: f.contatos.some((q) => q.tipo === 'gancho') ? anc : {}, desiste: null }; }
