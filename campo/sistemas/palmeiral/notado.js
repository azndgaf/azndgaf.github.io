// Ser notado na viela. O sistema só sabe de atenção, silêncio e educação. Não sabe, e não diz, o que acontece no fim dela:
// não há preço, produto, quantidade, compra, venda, método nem nome de grupo, aqui ou nos eventos.
// Não lê aparência. Nota o que a pessoa FAZ: filmar, correr, parar olhando, arma na mão, carro. Quem mora é conhecido pelo nome.
// CRIANÇA: brinca até a metade da viela. Com uma por perto, nada disto acontece.
import { lim } from '../base.js';
export const VIELA = { fim: 150, crianca: 75, comeca: 75, telheiro: 128 }, NIVEIS = ['ninguem', 'olham', 'assobio', 'silencio', 'abordam'];      // metros a contar do campo
const LIM = [0, .15, .35, .6, .85];
export function criaNotado({ conhecido = 0 } = {}){ const S = { a: 0, nivel: 0, conhecido: lim(conhecido, 0, 1), deveFavor: 0, encrenca: 0, parado: 0, ultimoM: 0, conversa: null, dia: 0 }, ev = [], poe = (tipo, o = {}) => ev.push({ tipo, ...o });
  const N = { estado: S, get nivel(){ return NIVEIS[S.nivel]; }, dia(d){ if (d > S.dia) S.encrenca = Math.max(0, S.encrenca - (d - S.dia) * .12); S.dia = d; },
    // m: metros na viela. j: { v (m/s), filma, arma, veiculo, encara, comMorador }. criancaPerto: alguma a menos de 25 m
    passo(seg, m, j = {}, { criancaPerto = false, h = 14 } = {}){ if (criancaPerto || m < VIELA.comeca){ S.a = Math.max(0, S.a - seg * .12); return fecha(); } const fundo = lim((m - VIELA.comeca) / (VIELA.telheiro - VIELA.comeca), 0, 1); S.parado = (j.v ?? 1.4) < .3 ? S.parado + seg : 0;
      const teto = lim(.2 + fundo * .75 - S.conhecido * .55 - (j.comMorador ? .3 : 0) + S.encrenca * .4 + (j.filma ? .5 : 0) + (j.arma ? .6 : 0) + (j.veiculo ? .2 : 0) + (j.v > 3.5 ? .15 : 0) + (S.parado > 8 ? .2 : 0) + (j.encara ? .15 : 0) + (h >= 22 || h < 5 ? .1 : 0), 0, 1); const passaReto = m < S.ultimoM && !j.filma && !j.arma; S.ultimoM = m; S.a += lim((passaReto ? Math.min(teto, S.a) - .1 : teto) - S.a, -seg * .1, seg * (j.filma || j.arma ? .3 : .09)); S.a = lim(S.a, 0, 1); return fecha(); },
    // o que ele pode fazer quando falam com ele
    opcoes: () => S.nivel < 4 ? [] : ['ir_embora', 'conversar', 'bater_boca', ...(S.conhecido > .4 ? ['dizer_de_quem_e_filho'] : [])],
    responde(q){ if (S.nivel < 4) return null; if (q === 'ir_embora'){ S.a = .5; poe('deixam_ir'); return 'deixam_ir'; } if (q === 'dizer_de_quem_e_filho'){ S.a = .1; S.conhecido = lim(S.conhecido + .05, 0, 1); poe('relaxam'); return 'relaxam'; } if (q === 'conversar'){ if (S.encrenca > .5){ poe('nao_querem_conversa'); return 'nao_querem_conversa'; } S.a = .3; S.conhecido = lim(S.conhecido + .08, 0, 1); if (S.conhecido > .5 && !S.deveFavor){ S.deveFavor = 1; poe('fica_devendo_um_favor'); return 'fica_devendo_um_favor'; } poe('conversa_curta'); return 'conversa_curta'; } S.encrenca = lim(S.encrenca + .45, 0, 1); S.a = 1; poe('encrenca', { grau: S.encrenca > .8 ? 2 : 1 }); return 'encrenca'; },
    // o favor é da história: aqui ele só existe ou não
    pagaFavor(){ if (!S.deveFavor) return false; S.deveFavor = 0; S.conhecido = lim(S.conhecido + .1, 0, 1); return true; },
    // o que o lugar sente: som, rádio, cachorro e gente na porta
    ambiente(){ const s = S.a; return { radio: 1 - lim((s - .3) / .3, 0, 1), conversa: 1 - lim((s - .2) / .35, 0, 1), cachorro: s > .25 && s < .7 ? 1 : 0, janelas: lim((s - .4) / .4, 0, 1), silencio: lim((s - .45) / .2, 0, 1) }; },
    le: () => ev.splice(0), salva: () => ({ ...S }), abre(d){ Object.assign(S, d); } };
  function fecha(){ let n = 0; for (let i = 1; i < LIM.length; i++) if (S.a >= LIM[i]) n = i; if (n < S.nivel && S.a > LIM[S.nivel] - .06) n = S.nivel; if (n > S.nivel) for (let i = S.nivel + 1; i <= n; i++) poe(NIVEIS[i]); S.nivel = n; return NIVEIS[n]; }
  return N; }
