// Portaria do Conjunto Palmeiral. Conhece quem mora, abre a cancela, anota a placa de quem não mora e chama a polícia.
// NUNCA tem arma, nunca corre atrás, nunca encosta em ninguém. Não lê aparência: conhece a PESSOA (id), a placa e o que ela faz.
import { criaSorte, lim } from '../base.js';
export const PORTARIAS = { blocos: { nome: 'Rua do Conjunto', principal: true }, casas: { nome: 'campo', principal: false } }, CANCELA = { abre: 2.2, fecha: 6, empena: .06 };
export const NUNCA = ['arma', 'persegue', 'agride', 'revista'];
// seis pessoas por dia: três das 6h às 18h, três das 18h às 6h. Quem está na ronda sai da principal
const EQUIPE = [['Seu Adão', 'dia', 'blocos'], ['Rosângela', 'dia', 'blocos'], ['Edmílson', 'dia', 'casas'], ['Seu Damião', 'noite', 'blocos'], ['Cícero', 'noite', 'blocos'], ['Vânia', 'noite', 'casas']];
const FALAS = { madrugada: 'boa_madrugada', manha: 'bom_dia_bom_servico', tarde: 'boa_tarde', noite: 'ja_jantou' }, parte = (h) => h < 5 ? 'madrugada' : h < 12 ? 'manha' : h < 18.5 ? 'tarde' : 'noite';
export function criaPortaria({ semente = 1, moradores = {} } = {}){ const S = { livro: [], visto: {}, liberado: {}, procurada: [], h: 12, d: 1, cancela: { blocos: 0, casas: 0 }, quebrada: { blocos: -1, casas: -1 } }, r = criaSorte(semente * 41 + 7), ev = [], poe = (e) => ev.push(e), anota = (o) => { const l = { d: S.d, h: Math.round(S.h * 60) / 60, ...o }; S.livro.push(l); if (S.livro.length > 300) S.livro.shift(); return l; };
  const mora = (id) => moradores[id], P = { estado: S, livro: S.livro,
    relogio(d, h){ S.d = d; S.h = h; }, turno: () => S.h >= 6 && S.h < 18 ? 'dia' : 'noite',
    // quem está onde. A ronda de bicicleta é das 20h às 5h: 25 min pedalando, 20 parado
    quem(){ const n = P.turno(), min = S.h * 60 % 45, ronda = (S.h >= 20 || S.h < 5) && min < 25; return EQUIPE.filter((e) => e[1] === n).map(([nome, , onde], i) => { const vai = ronda && i === (S.d % 2); const bl = Math.floor(S.h * 5 + i * 1.7); return { nome, portaria: onde, faz: vai ? 'ronda_de_bicicleta' : ['anota_no_livro', 'ouve_radio', 'olha_as_cameras', 'cumprimenta', 'toma_cafe', 'separa_encomenda'][(bl * 5 + i) % 6], onde: vai ? 'ronda' : 'guarita', trecho: vai ? min / 25 : null }; }); },
    get na(){ return Object.fromEntries(Object.keys(PORTARIAS).map((p) => [p, P.quem().filter((q) => q.portaria === p && q.onde === 'guarita').length])); },
    // chega alguém. q: { id, portaria, placa, coberto (rosto tapado), armaVisivel, carona: [ids], visita: 'id de quem mora' }
    chega(q){ const p = q.portaria || 'blocos', m = mora(q.id), carro = !!q.placa; if (!P.na[p]) return { acao: 'espera_voltar_da_ronda', seg: 20 };
      if (q.armaVisivel){ anota({ o: 'pessoa armada', placa: q.placa || null, portaria: p }); poe({ tipo: 'denuncia', crimeTipo: 'arma_a_mostra', em: Math.round(r.entre(6, 15)), por: 'portaria', placa: q.placa || null }); return { acao: 'recua_e_chama_a_policia', abre: false, fala: 'nada' }; }
      if (S.procurada.includes(q.placa)){ anota({ o: 'placa avisada pela polícia', placa: q.placa, portaria: p }); poe({ tipo: 'denuncia', crimeTipo: 'furto_carro', em: Math.round(r.entre(10, 25)), por: 'portaria', placa: q.placa }); return { acao: 'demora_e_chama_a_policia', abre: false, fala: 'um_minutinho', seg: 25 }; }
      if (m && !q.coberto){ const novo = carro && !(m.placas || []).includes(q.placa); S.visto[q.id] = (S.visto[q.id] || 0) + 1; if (novo) anota({ o: 'morador em carro que não é dele', quem: q.id, placa: q.placa, portaria: p }); P.abre(p); return { acao: 'abre', abre: true, fala: novo ? 'carro_novo' : FALAS[parte(S.h)], seg: carro ? CANCELA.abre : .8, encomenda: S.visto[q.id] % 9 === 4 }; }
      if (q.coberto) return { acao: 'pede_para_mostrar_o_rosto', abre: false, fala: 'tira_o_capacete' , seg: 4 };
      if (S.liberado[q.id] === S.d){ P.abre(p); return { acao: 'abre', abre: true, fala: 'pode_subir', seg: 2 }; }
      const l = anota({ o: carro ? 'carro de fora' : 'pessoa de fora', placa: q.placa || null, visita: q.visita || null, portaria: p }); if (!q.visita || !mora(q.visita)) return { acao: 'nao_abre', abre: false, fala: 'vai_na_casa_de_quem', anotou: l }; const atende = r() < (S.h >= 7 && S.h < 23 ? .85 : .5); if (atende){ S.liberado[q.id] = S.d; P.abre(p); } return { acao: atende ? 'interfona_e_abre' : 'interfona_e_ninguem_atende', abre: atende, fala: atende ? 'pode_subir' : 'nao_atende', seg: 12, anotou: l }; },
    abre(p){ if (S.quebrada[p] < S.d) S.cancela[p] = CANCELA.abre + CANCELA.fecha; }, passo(seg){ for (const p in S.cancela) S.cancela[p] = Math.max(0, S.cancela[p] - seg); }, aberta: (p) => S.quebrada[p] >= S.d || S.cancela[p] > 0 && S.cancela[p] < CANCELA.fecha + .01,
    // passou por cima da cancela, ou entrou a pé pelo canto. Ninguém vai atrás
    forca({ portaria = 'blocos', placa = null, aPe = false }){ if (!aPe){ S.quebrada[portaria] = S.d + 2; poe({ tipo: 'cancela_quebra', portaria }); } if (!P.na[portaria]) return { viu: false }; const l = anota({ o: aPe ? 'entrou sem se identificar' : 'quebrou a cancela', placa, portaria }); poe({ tipo: 'denuncia', crimeTipo: 'dano', em: Math.round(r.entre(12, 30)), por: 'portaria', placa }); return { viu: true, anotou: l, acao: 'sai_da_frente_e_chama_a_policia' }; },
    // ouviu tiro ou briga lá dentro
    ouve(crimeTipo, d){ if (d > 90) return false; anota({ o: 'barulho: ' + crimeTipo }); poe({ tipo: 'denuncia', crimeTipo, em: Math.round(r.entre(8, 20)), por: 'portaria' }); return true; },
    avisa(placa){ if (!S.procurada.includes(placa)) S.procurada.push(placa); }, consulta: (placa) => S.livro.filter((l) => l.placa === placa),      // a polícia pede o livro: é assim que a placa anotada volta
    le: () => ev.splice(0), salva: () => JSON.parse(JSON.stringify(S)), abreSave(d){ Object.assign(S, JSON.parse(JSON.stringify(d))); P.livro = S.livro; } };
  return P; }
