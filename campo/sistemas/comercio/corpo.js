// Vida, vigor e foco: o que comer, beber e fumar faz no corpo. Sem tela. Nada aqui vira número para o jogador: vira fôlego, mão, passo e rosto.
// Uma hora de jogo são 2 minutos de verdade. seg: segundos de verdade. h: hora corrida do jogo (dia * 24 + hora). Tudo ESTIMADO.
import { lim } from '../base.js';
export const FOME_H = 12, TREME = { doses: 7, janela: 3, dura: 1.5 }, ALCOOL_POR_H = .9;      // energético conta cerca de 3: três seguidos tremem; dois, não
export function criaCorpo({ vida = 100, vigor = 100, foco = 60 } = {}){
  const S = { vida, vigor, foco, saciado: 50, comeu: 0, alcool: 0, cafeina: [], fumou: 0, diaFumo: 0, forma: 0, treino: 0, h: 0, remedio: -9 }, fila = [], ev = [];
  const teto = () => lim(100 - S.fumou * 1.5 - (S.h - S.comeu > FOME_H ? 12 : 0) - Math.max(0, S.forma) * 8 + S.treino * 6, 55, 106), bebado = () => lim((S.alcool - 1) / 6, 0, 1), treme = () => S.cafeina.reduce((a, [h, d]) => a + (S.h - h < TREME.janela ? d : 0), 0) > TREME.doses;
  const C = { estado: S, get teto(){ return teto(); }, get enchendo(){ return fila.length > 0; },
    // o que a tela, a câmera, a direção e a animação leem. De 0 a 1
    efeitos(){ const b = bebado(); return { bebado: b, maoTreme: treme() ? 1 : b * .4, atrasoDirigir: b * .45, balanco: b, folego: S.vigor / 100, mira: lim(.35 + S.foco / 100 * .65 - b * .5 - (treme() ? .35 : 0), 0, 1), cheio: S.saciado > 95, fome: S.h - S.comeu > FOME_H, corpo: S.forma, forca: 1 + S.treino * .15 - Math.max(0, S.forma) * .05 }; },
    // parte: quanto da porção foi comido, de 0 a 1. Quem larga no meio fica com o que comeu
    consome(p, parte = 1){ const f = p.faz; if (!f) return { ok: false, motivo: 'nao_se_come' }; if (f.enche && S.saciado + f.enche * parte > 125) return { ok: false, motivo: 'cheio' };
      if (f.remedio && S.h - S.remedio < 4) return { ok: false, motivo: 'agora_nao' }; if (f.remedio) S.remedio = S.h;      // remédio não se soma: um a cada 4 horas de jogo, e o jogo não diz dose
      const sobra = f.enche ? lim((100 - S.saciado) / f.enche, .3, 1) : 1; fila.push({ vida: f.vida * parte * sobra, vigor: f.vigor * parte * (f.vigor > 0 ? sobra : 1), foco: f.foco * parte, falta: f.seg * parte || .1, seg: f.seg * parte || .1 });
      if (f.enche){ const antes = S.saciado; S.saciado = Math.min(120, S.saciado + f.enche * parte); if (S.saciado > 100) S.forma = lim(S.forma + (S.saciado - Math.max(100, antes)) / 2400, -1, 1); S.comeu = S.h; } if (f.alcool) S.alcool += f.alcool * parte; if (f.cafeina) S.cafeina.push([S.h, f.cafeina * parte]); if (f.fumaca) S.fumou = Math.min(12, S.fumou + f.fumaca * parte); return { ok: true, seg: f.seg * parte }; },
    treina(qual = 1){ if (S.vigor < 15) return { ok: false, motivo: 'sem_folego' }; S.vigor -= 25 * qual; S.treino = lim(S.treino + .012 * qual, 0, 1); S.forma = lim(S.forma - .01 * qual, -1, 1); return { ok: true }; },
    dorme(horas){ const k = lim(horas / 8, 0, 1); S.vida = Math.min(100, S.vida + 45 * k); S.vigor = Math.max(S.vigor, teto() * k); S.foco = Math.max(S.foco, 80 * k); S.saciado = Math.max(15, S.saciado - horas * 3); C.passo(0, S.h + horas); return { ok: true, salva: horas >= 3 }; },
    dano(v){ S.vida = Math.max(0, S.vida - v); return S.vida; }, gasta(v){ S.vigor = Math.max(0, S.vigor - v); },
    // seg de verdade e hora corrida do jogo
    passo(seg, h){ const dh = Math.max(0, h - S.h); if (Math.floor(h / 24) > Math.floor(S.h / 24)){ S.fumou *= .4; S.treino *= .995; S.forma *= .995; } S.h = h; const era = bebado(), tr = S.tremia; S.saciado = Math.max(0, S.saciado - dh * 6); S.alcool = Math.max(0, S.alcool - dh * ALCOOL_POR_H); S.cafeina = S.cafeina.filter(([q]) => h - q < TREME.janela + TREME.dura);
      for (let i = fila.length - 1; i >= 0; i--){ const f = fila[i], k = Math.min(seg, f.falta) / f.seg; S.vida = lim(S.vida + f.vida * k, 0, 100); S.vigor = lim(S.vigor + f.vigor * k, 0, 106); S.foco = lim(S.foco + f.foco * k, 0, 100); if ((f.falta -= seg) <= 0) fila.splice(i, 1); }
      S.vigor = Math.min(S.vigor + seg * (S.h - S.comeu > FOME_H ? 1.2 : 2), Math.max(teto(), 0)); S.foco += (50 - S.foco) * lim(dh * .25, 0, 1); S.tremia = treme(); if (S.tremia && !tr) ev.push({ tipo: 'mao_treme' }); if (bebado() >= .35 && era < .35) ev.push({ tipo: 'bebado' }); },
    le: () => ev.splice(0), salva: () => JSON.parse(JSON.stringify(S)), abre(d){ Object.assign(S, JSON.parse(JSON.stringify(d))); } };
  return C; }
