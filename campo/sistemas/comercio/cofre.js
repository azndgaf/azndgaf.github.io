// O minijogo do cofre. ABSTRATO, irmão do da mixa: pontos escondidos, um depois do outro, e os mesmos dois sinais (clique e vibra).
// Nada aqui descreve como um cofre funciona. Sem mixa no bolso, sem ferramenta, sem nome de peça, sem número na porta.
import { criaMixa } from '../porta/mixa.js';
export const COFRE = { 1: { pontos: 2, tranca: 1, descanso: 20, auto: .55, autoSeg: 14 }, 2: { pontos: 3, tranca: 1, descanso: 30, auto: .42, autoSeg: 24 }, 3: { pontos: 4, tranca: 2, descanso: 45, auto: .28, autoSeg: 40 } };
// Errou todas as chances do ponto: o cofre fica mudo por "descanso" segundos e volta um ponto. Nunca para sempre: o que aperta é o relógio da rua
export function criaCofre({ semente, nivel = 1, habilidade = 0, r = Math.min }){
  const N = COFRE[nivel]; let i = 0, mudo = 0; const novo = () => criaMixa({ semente: semente * 17 + i * 101 + 5, tranca: N.tranca, habilidade }); let m = novo(); const nada = { clique: 0, vibra: 0, bate: false, livre: false, soltou: false, quebrou: false };
  const K = { nivel, pontos: N.pontos, get feitos(){ return i; }, get mudo(){ return mudo; }, get aberto(){ return i >= N.pontos; }, get angulo(){ return m.angulo; },
    gira(dt, quer){ if (mudo > 0){ mudo = Math.max(0, mudo - dt); return nada; } if (K.aberto) return nada; const s = m.gira(dt, quer); s.quebrou = false; return s; },
    forca(){ if (K.aberto) return 'abriu'; if (mudo > 0) return 'mudo'; const q = m.forca(); if (q === 'abriu'){ i++; if (K.aberto) return 'abriu'; m = novo(); return 'ponto'; } if (q === 'quebrou'){ mudo = N.descanso; i = Math.max(0, i - 1); m = novo(); return 'mudo'; } return 'errou'; },
    automatico(sorte){ return { ok: sorte() < N.auto && (i = N.pontos, true), seg: N.autoSeg }; } };
  Object.defineProperty(K, 'segredo', { value: () => m.segredo(), enumerable: false }); return K; }
