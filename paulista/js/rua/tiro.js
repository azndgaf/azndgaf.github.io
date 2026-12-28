// Mirar e atirar, a regra: a arma sai do porte, os acertos de armas.js, e o que a rua faz vem de cidade.js. Sem DOM e sem Three.
//   const T = criaTiro({ cid, porte, chao, parede });  T.mira(true); T.dispara([x, y, z], [dx, dy, dz]); T.passo(dt);
// Criança: a mira em cima dela, ou de carro com ela dentro, abaixa a arma. Nenhum projétil a acerta.
import { criaSorte } from './base.js?v=70';
import { ARMAS, usa, passoArma, recarrega, espalha, miraLivre } from './armas.js?v=70';

export function criaTiro({ cid, porte, chao = null, parede = null, semente = 1 }){
  const r = criaSorte(semente * 53 + 9), j = cid.jogador, gente = []; let mirando = false, tDisparo = 0, tVista = 0;
  const arma = () => { const a = porte.arma; return a && ARMAS[a.id] && ARMAS[a.id].tipo === 'tiro' ? a : null; }, quem = () => ({ id: 'eu', carro: j.noCarro ? j.carroId : undefined, v: j.v || 0, mirando });
  const pessoas = () => { gente.length = 0; for (const p of cid.rotina.pessoas) if (Math.abs(p.x - j.x) < 180) gente.push(p); for (const p of cid.policia.aPe()) gente.push(p); return gente; };
  return { get arma(){ return arma(); }, get mirando(){ return mirando && !!arma(); }, pessoas,
    mira(on){ mirando = !!on && !!arma(); return mirando; },
    // graus de abertura agora: é o tamanho da mira na tela
    abertura(){ const a = arma(); return a ? espalha(a, quem()) : 0; },
    // pode atirar para lá? A tela apaga a mira e a arma baixa quando não
    livre: (o, u) => { const a = arma(); return !!a && miraLivre(o, u, pessoas(), ARMAS[a.id].ate, cid.transito.veics, chao); },
    dispara(o, u){ const a = arma(); if (!a || !mirando) return { ok: false, motivo: 'sem_mira' }; const q = usa(a, o, u, { pessoas: pessoas(), carros: cid.transito.veics, chao, parede: parede || undefined }, r, quem()); if (!q.ok) return q;
      tDisparo = .7; j.atirando = true; cid.crime('tiro', { barulho: q.barulho, arma: true }); for (const e of q.acertos) if (e.tipo === 'pessoa' && e.alvo.policial) cid.crime('agride_policial', { x: e.alvo.x, z: e.alvo.z, arma: true }); cid.aplica(q, j, o); return { ...q, arma: a.id, automatica: ARMAS[a.id].automatica }; },
    recarrega(){ const a = arma(); return !!a && recarrega(a); },
    passo(dt){ const a = arma(); for (const p of ['curta1', 'curta2', 'longa1', 'longa2']){ const x = porte.em(p); if (x) passoArma(x, dt); } if (!a) mirando = false; if (tDisparo > 0 && (tDisparo -= dt) <= 0) j.atirando = false;
      // arma na mão à vista é crime por si, mas uma vez por aparição, e de novo a cada 25 s
      const v = porte.aVista(); j.armado = !!v.naMao && !j.noCarro; if (j.armado){ if ((tVista -= dt) <= 0){ tVista = 25; cid.crime('arma_a_mostra', { arma: true }); } } else tVista = Math.min(tVista, 1.2); } };
}
