// Ponte: o que acontece dentro de loja e casa vira crime (denuncia.js) e chamado (policia.js), com o atraso de cada um. Sem DOM.
import { criaSorte } from './base.js';
import { descreve, frase, CRIMES } from './denuncia.js';
export function criaChamados({ denuncia, policia, semente = 9 }){
  const r = criaSorte(semente), espera = []; let prox = 1;
  const manda = (e) => { const desc = e.viu && e.ap ? descreve(e.ap, { d: 4, luz: .8, clar: .7, visao: 1, r }) : null, d = { tipo: 'denuncia', crime: e.crime ?? 'int' + prox++, crimeTipo: e.crimeTipo, autor: e.autor, por: e.por, quem: e.quem, x: e.x, z: e.z, erro: 4, desc, qualidade: desc ? desc.qualidade : 0, atraso: e.em || 0, texto: desc ? frase(desc) : CRIMES[e.crimeTipo].nome }; policia.denuncia(d); return d; };
  return { espera, manda,
    // eventos de loja.le() ou casa.le(). autor: { id, aparencia }; amb: o mesmo da denúncia. Devolve o que é da tela, do som e da animação
    recebe(eventos, autor, amb = {}){ const resto = []; let furto = null; for (const e of eventos){ if (e.tipo === 'crime'){ const id = denuncia.crime({ tipo: e.crimeTipo, x: e.x, z: e.z, autor, barulho: e.barulho || 0, arma: !!e.arma, vitima: e.vitima ?? null }, amb); if (e.crimeTipo === 'furto_loja') furto = { ...e, id }; if (e.em !== null && (e.crimeTipo === 'furto_loja' && e.percebeu || e.crimeTipo === 'roubo')) espera.push({ ...e, crime: id, ap: autor.aparencia, autor: autor.id, viu: true, por: 'loja', em: e.em ?? (e.crimeTipo === 'roubo' ? r.entre(4, 25) : r.entre(40, 150)) }); }
        else if (e.crimeTipo && e.em !== undefined || e.tipo === 'queixa') espera.push({ ...e, ap: autor.aparencia, autor: autor.id, por: e.tipo, em: e.em ?? 0 }); resto.push(e); } return resto; },
    // o morador que ligava foi interrompido (celular tomado, desmaiou): o chamado dele cai
    cancela(quem){ for (let i = espera.length - 1; i >= 0; i--) if (espera[i].quem === quem) espera.splice(i, 1); },
    passo(dt){ const foi = []; for (let i = espera.length - 1; i >= 0; i--){ const e = espera[i]; e.falta = (e.falta ?? e.em) - dt; if (e.falta <= 0){ espera.splice(i, 1); foi.push(manda(e)); } } return foi; } }; }
