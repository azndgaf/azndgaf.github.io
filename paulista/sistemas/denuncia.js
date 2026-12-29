// Denúncia: quem viu, de onde, com que clareza, se teve coragem de ligar, quanto demorou e o que descreveu.
// Módulo puro. A descrição só tem o que muda de um dia para o outro: roupa, altura, acessório, carro e placa.
// Pele, traço, origem e religião NÃO entram: `APARENCIA` é a lista fechada, e qualquer outro campo é ignorado.
import { criaSorte, criaFila, lim, dist2 } from './base.js?v=72';

// peso: quanto o item conta na semelhança. ate: distância (m) em que uma pessoa de vista boa, de dia, ainda acerta o item.
export const APARENCIA = {
  sexo: { peso: .6, ate: 60 }, altura: { peso: .5, ate: 50 }, corCima: { peso: 1.6, ate: 70, cor: true }, corBaixo: { peso: 1.0, ate: 55, cor: true },
  peca: { peso: .9, ate: 45 }, bone: { peso: .7, ate: 45 }, mochila: { peso: .5, ate: 45 }, capacete: { peso: .6, ate: 70 }, rostoCoberto: { peso: .3, ate: 35 }, tatuagem: { peso: .8, ate: 9 } };
export const CARRO = { tipo: { peso: .8, ate: 120 }, modelo: { peso: 1.6, ate: 60 }, cor: { peso: 1.5, ate: 110, cor: true }, marca: { peso: 1.0, ate: 18 } };
const PLACA = { peso: 4, ate: 22 };

// gravidade 0 a 1, estrelas de partida, pânico (raio em m) e quanto o crime chama atenção de quem não estava olhando
export const CRIMES = {
  dano:            { nome: 'dano a carro ou objeto', grav: .15, estrela: 1, panico: 0, chama: .5 },
  ameaca:          { nome: 'ameaça', grav: .3, estrela: 1, panico: 4, chama: .5 },
  agressao:        { nome: 'agressão', grav: .45, estrela: 1, panico: 8, chama: .7 },
  furto:           { nome: 'furto', grav: .3, estrela: 1, panico: 0, chama: .2 },
  roubo:           { nome: 'roubo', grav: .55, estrela: 2, panico: 10, chama: .7 },
  furto_loja:      { nome: 'furto em loja', grav: .22, estrela: 1, panico: 0, chama: .3 },
  invasao:         { nome: 'invasão de casa', grav: .5, estrela: 2, panico: 0, chama: .5 },
  furto_casa:      { nome: 'furto em casa', grav: .4, estrela: 1, panico: 0, chama: .3 },
  furto_carro:     { nome: 'furto de carro', grav: .4, estrela: 1, panico: 0, chama: .35 },
  roubo_carro:     { nome: 'roubo de carro', grav: .65, estrela: 2, panico: 12, chama: .85 },
  atropelamento:   { nome: 'atropelamento', grav: .7, estrela: 2, panico: 12, chama: 1 },
  arma_a_mostra:   { nome: 'pessoa armada', grav: .6, estrela: 2, panico: 18, chama: .8 },
  tiro:            { nome: 'disparo', grav: .8, estrela: 3, panico: 45, chama: 1 },
  morte:           { nome: 'morte', grav: 1, estrela: 3, panico: 35, chama: 1 },
  agride_policial: { nome: 'agressão a policial', grav: .9, estrela: 3, panico: 20, chama: 1 },
};

// cor lembrada errado: a vizinha provável. De noite e de longe, escuro vira preto e claro vira branco.
const VIZINHA = { preto: ['azul-escuro', 'cinza'], 'azul-escuro': ['preto', 'azul'], cinza: ['prata', 'preto'], prata: ['cinza', 'branco'], branco: ['prata', 'bege'], bege: ['branco', 'amarelo'], vermelho: ['vinho', 'laranja'], vinho: ['vermelho', 'preto'], azul: ['azul-escuro', 'verde'], verde: ['azul', 'cinza'], amarelo: ['bege', 'laranja'], laranja: ['vermelho', 'amarelo'], marrom: ['preto', 'vinho'], rosa: ['vermelho', 'bege'], roxo: ['azul-escuro', 'vinho'] };
const RGB = { preto: [18, 18, 20], cinza: [95, 98, 104], prata: [178, 182, 188], branco: [240, 240, 238], bege: [205, 190, 158], vermelho: [190, 28, 32], vinho: [92, 22, 32], azul: [40, 90, 180], 'azul-escuro': [28, 44, 84], verde: [38, 92, 58], amarelo: [226, 184, 32], laranja: [222, 110, 30], marrom: [96, 62, 42], rosa: [222, 130, 160], roxo: [96, 50, 120] };
export const CORES = Object.keys(RGB);
// "#7E1B22" vira "vinho": é assim que a testemunha fala
export function nomeDaCor(hex){ const n = parseInt(String(hex).replace('#', ''), 16), a = [n >> 16 & 255, n >> 8 & 255, n & 255]; let m = 'cinza', d = 1e9; for (const k of CORES){ const b = RGB[k], q = 3 * (a[0] - b[0]) ** 2 + 4 * (a[1] - b[1]) ** 2 + 2 * (a[2] - b[2]) ** 2; if (q < d){ d = q; m = k; } } return m; }

// clareza de 0 a 1 de um olhar: distância, luz, chuva, vista da pessoa, ângulo e tempo olhando
export function clareza({ d, luz = 1, chuva = 0, visao = 1, angulo = 0, seg = 2, alcance = 60 }){
  if (angulo > 1.75) return 0; const alc = alcance * visao * (.42 + .58 * luz) * (1 - .3 * chuva); if (d >= alc) return 0;
  const perto = 1 - (d / alc) ** 1.6, lado = angulo < .9 ? 1 : 1 - (angulo - .9) / 1.1; return lim(perto * lado * (.45 + .55 * lim(seg / 3, 0, 1)), 0, 1); }

const parecidas = (a, b) => a === b ? 1 : (VIZINHA[a] || []).includes(b) ? .45 : 0;
// semelhança de 0 a 1 entre o que foi descrito e quem está na frente. certeza = quanto da descrição deu para comparar
export function semelhanca(desc, ap){
  let soma = 0, peso = 0; const conta = (tab, D, A) => { if (!D || !A) return; for (const k in tab){ const v = D[k]; if (v === undefined || A[k] === undefined) continue; const w = tab[k].peso * (D.certo && D.certo[k] !== undefined ? D.certo[k] : 1); let s; if (tab[k].cor) s = parecidas(v, A[k]); else if (k === 'altura') s = lim(1 - Math.abs(v - A[k]) / .14, 0, 1); else s = v === A[k] ? 1 : 0; soma += w * s; peso += w; } };
  conta(APARENCIA, desc.pessoa, ap.pessoa);
  if (desc.carro && ap.carro){ conta(CARRO, desc.carro, ap.carro); if (desc.carro.placa && ap.carro.placa){ let n = 0, b = 0; for (let i = 0; i < 7; i++) if (desc.carro.placa[i] !== '?'){ n++; if (desc.carro.placa[i] === ap.carro.placa[i]) b++; } if (n){ const w = PLACA.peso * n / 7; soma += w * (b === n ? 1 : b / n > .7 ? .4 : 0); peso += w; } } }
  // foi visto de carro e agora está a pé (ou o contrário): só dá para comparar a pessoa, com menos certeza
  const so = !!desc.carro !== !!ap.carro ? .8 : 1; return { valor: peso > 0 ? soma / peso * so : 0, certeza: lim(peso / 5, 0, 1) };
}
// junta duas descrições: em cada item fica a de quem viu melhor
export function junta(a, b){ if (!a) return b; if (!b) return a; const une = (x, y) => { if (!x) return y; if (!y) return x; const o = { ...x, certo: { ...x.certo } }; for (const k in y){ if (k === 'certo' || k === 'placa') continue; if (o[k] === undefined || (y.certo[k] || 0) > (o.certo[k] || 0)){ o[k] = y[k]; o.certo[k] = y.certo[k]; } }
    if (x.placa || y.placa){ const p = x.placa || '???????', q = y.placa || '???????'; o.placa = [...p].map((c, i) => c === '?' ? q[i] : c).join(''); } return o; };
  return { pessoa: une(a.pessoa, b.pessoa), carro: une(a.carro, b.carro), qualidade: Math.max(a.qualidade, b.qualidade) }; }

// o que uma testemunha com essa clareza guardou de quem viu
export function descreve(ap, { d, luz = 1, clar, visao = 1, r }){
  const alc = .45 + .55 * luz, pega = (tab, A) => { const o = { certo: {} }; let n = 0; for (const k in tab){ if (A[k] === undefined || A[k] === null) continue; const p = lim(1.25 - d / (tab[k].ate * alc * visao), 0, 1) * (.35 + .65 * clar); if (r() > p) continue; let v = A[k]; const cert = lim(.35 + .65 * p, 0, 1);
      if (tab[k].cor && r() > .62 + .38 * p * (.6 + .4 * luz)) v = (VIZINHA[v] || [v])[luz < .4 ? 0 : r() < .6 ? 0 : 1] || v; if (k === 'altura') v = Math.round((v + (r() - .5) * .16 * (1.3 - p)) * 100) / 100; o[k] = v; o.certo[k] = cert; n++; } return n ? o : null; };
  const pessoa = ap.pessoa ? pega(APARENCIA, ap.pessoa) : null; let carro = ap.carro ? pega(CARRO, ap.carro) : null;
  if (ap.carro && ap.carro.placa){ const p = lim(1.15 - d / (PLACA.ate * alc * visao), 0, 1) * clar; let s = '', n = 0; for (const c of ap.carro.placa) if (r() < p * .9){ s += c; n++; } else s += '?'; if (n >= 2){ carro = carro || { certo: {} }; carro.placa = s; } }
  const itens = (pessoa ? Object.keys(pessoa.certo).length : 0) + (carro ? Object.keys(carro.certo).length * 1.3 : 0) + (carro && carro.placa ? 7 - carro.placa.split('?').length + 1 : 0) * .7;
  return { pessoa, carro, qualidade: lim(clar * .45 + itens / 14, 0, 1) }; }

// texto que a atendente lê no rádio
export function frase(desc){ const p = desc.pessoa || {}, c = desc.carro, l = []; if (p.sexo) l.push(p.sexo === 'm' ? 'homem' : 'mulher'); else if (desc.pessoa) l.push('uma pessoa'); if (p.altura) { const o = p.sexo === 'm' ? 'o' : 'a'; l.push(p.altura > 1.79 ? 'alt' + o : p.altura < 1.63 ? 'baix' + o : 'de altura média'); }
  if (p.capacete) l.push('de capacete'); else if (p.bone) l.push('de boné'); if (p.peca || p.corCima) l.push(`com ${p.peca || 'roupa'}${p.corCima ? ' ' + p.corCima : ''} em cima`); if (p.corBaixo) l.push(`${p.corBaixo} embaixo`); if (p.mochila) l.push('de mochila'); let s = l.join(', ');
  if (c){ const q = ['em', c.modelo ? 'um ' + c.modelo : ({ 0: 'um hatch', 1: 'um sedã', 2: 'um SUV', 4: 'uma moto', 5: 'uma picape', 6: 'uma van' })[c.tipo] || 'um carro']; if (c.cor) q.push(c.cor); if (c.placa) q.push('placa ' + [...c.placa].map((x) => x === '?' ? '…' : x).join('').replace(/…+/g, '… ').trim()); s += (s ? ', ' : '') + q.join(' '); } return s || 'sem descrição'; }

export function criaDenuncia({ semente = 3, cameras = [], raio = 90 } = {}){
  const r = criaSorte(semente), fila = criaFila(), crimes = [], test = [], leituras = new Map(); let prox = 1, t = 0, cameraLista = cameras; const est = { crimes: 0, viram: 0, ligaram: 0, filmaram: 0, interrompidas: 0, denuncias: 0 };
  const cega = (amb, ax, az, bx, bz) => amb.cega ? amb.cega(ax, az, bx, bz) : false;
  const ang = (p, x, z) => { const ux = p.ux ?? 1, uz = p.uz ?? 0, dx = x - p.x, dz = z - p.z, n = Math.hypot(dx, dz) || 1; return Math.acos(lim((dx * ux + dz * uz) / n, -1, 1)); };

  // um crime aconteceu agora. autor: { id, aparencia: { pessoa, carro } }. barulho: raio em m em que se ouve
  function crime({ tipo, x, z, autor, vitima = null, barulho = 0, arma = false }, amb){
    const T = CRIMES[tipo]; if (!T) throw new Error('crime desconhecido: ' + tipo); const c = { id: prox++, tipo, x, z, t, autor: autor.id, ap: autor.aparencia, vitima, arma, grav: T.grav, nViram: 0, nLigando: 0, policial: false }; crimes.push(c); if (crimes.length > 60) crimes.shift(); est.crimes++;
    const novos = [], R = Math.max(raio, barulho);
    for (const p of amb.pessoas || []){ if (p.id === autor.id || p.fora || p.desacordado) continue; const d2 = dist2(p.x, p.z, x, z); if (d2 > R * R) continue; const d = Math.sqrt(d2);
      // quem ouviu vira a cabeça: tira boa parte do ângulo, mas perde o começo
      const ouviu = d < Math.max(barulho, T.chama * 14), a = ang(p, x, z), aa = ouviu ? a * .35 : a, tampado = cega(amb, p.x, p.z, x, z);
      const cl = p.id === vitima ? lim(.9 * (.6 + .4 * (amb.luz ?? 1)), 0, 1) : tampado ? 0 : clareza({ d, luz: amb.luz ?? 1, chuva: amb.chuva || 0, visao: p.visao ?? 1, angulo: aa, seg: ouviu && a > 1 ? 1 : 2.4 });
      if (p.policial){ if (cl > .12){ c.policial = true; est.viram++; fila.poe({ tipo: 'policial_viu', crime: c.id, quem: p.id, autor: c.autor, crimeTipo: tipo, x, z, desc: descreve(c.ap, { d, luz: amb.luz ?? 1, clar: Math.max(cl, .6), visao: 1.2, r }) }); } else if (barulho > d) fila.poe({ tipo: 'policial_ouviu', quem: p.id, x: x + (r() - .5) * d * .5, z: z + (r() - .5) * d * .5, crimeTipo: tipo }); continue; }
      const viu = cl > .08 && (p.id === vitima || r() < T.chama + (1 - T.chama) * lim(1.4 - d / 22, 0, 1)); if (!viu && !(barulho > d)) continue;
      const ja = test.find((q) => q.p === p && q.autor === c.autor && !q.fim); if (ja){ if (cl > ja.clar){ ja.clar = cl; ja.d = d; } ja.grav = Math.max(ja.grav, T.grav); if (viu){ ja.desc = junta(ja.desc, descreve(c.ap, { d, luz: amb.luz ?? 1, clar: cl, visao: p.visao ?? 1, r })); ja.crimeTipo = T.grav >= CRIMES[ja.crimeTipo].grav ? tipo : ja.crimeTipo; } continue; }
      if (viu){ c.nViram++; est.viram++; } novos.push({ p, crime: c, crimeTipo: tipo, autor: c.autor, clar: viu ? cl : 0, d, grav: T.grav, so_ouviu: !viu, desc: viu ? descreve(c.ap, { d, luz: amb.luz ?? 1, clar: cl, visao: p.visao ?? 1, r }) : null, fase: 'susto', tf: r.entre(.6, 2.4), fim: false, video: 0 }); }
    const n = novos.length; for (const w of novos){ w.grupo = n; test.push(w); } for (const k of cameraLista) camera(k, c, amb);
    fila.poe({ tipo: 'crime', id: c.id, crimeTipo: tipo, x, z, autor: c.autor, viram: c.nViram, panico: T.panico }); return c.id;
  }
  // câmera de loja: grava quem passa no cone, e a imagem leva minutos para chegar à polícia
  function camera(k, c, amb){ if (k.tipo === 'radar') return; const dx = c.x - k.x, dz = c.z - k.z, d = Math.hypot(dx, dz); if (d > (k.alcance || 18) || (d > 1 && (dx * k.ux + dz * k.uz) / d < Math.cos(k.abre || .9)) || cega(amb, k.x, k.z, c.x, c.z)) return;
    const q = (k.qualidade ?? .6) * (.55 + .45 * (amb.luz ?? 1)) * (1 - d / (k.alcance || 18) * .4); test.push({ camera: k, crime: c, crimeTipo: c.tipo, autor: c.autor, clar: q, d, grav: c.grav, desc: descreve(c.ap, { d: d * 1.1, luz: Math.max(.5, amb.luz ?? 1), clar: q, visao: .8, r }), fase: 'gravou', tf: r.entre(100, 320), fim: false }); }
  // radar: lê a placa de quem passa. Só vira alerta se a placa estiver na lista de procurados (quem decide é a polícia)
  function radar(v){ for (const k of cameraLista){ if (k.tipo !== 'radar') continue; const d2 = dist2(v.x, v.z, k.x, k.z); if (d2 > 14 * 14) continue; const ch = v.id + '|' + k.id; if (leituras.get(ch) > t - 30) continue; leituras.set(ch, t); if (leituras.size > 300) leituras.delete(leituras.keys().next().value); fila.poe({ tipo: 'radar', camera: k.id, id: v.id, placa: v.placa, modelo: v.modelo, cor: v.cor, x: k.x, z: k.z, kmh: Math.round(v.v * 3.6), multa: v.v > (k.limite || 13.9) * 1.07 }); } }

  // o que ela faz: pela coragem, medo e curiosidade DELA, pela gravidade, pela distância e por quanta gente já está olhando
  function decide(w, amb){ const p = w.p, cor = p.coragem ?? .5, medo = p.medo ?? .5, cur = p.curioso ?? .5; if (p.crianca) return ['foge', 1]; const vitima = p.id === w.crime.vitima, arma = w.crime.arma || w.crimeTipo === 'tiro';
    // policial que ELA mesma esteja vendo, e perto
    let pol = null; for (const q of amb.pessoas || []) if (q.policial && dist2(q.x, q.z, p.x, p.z) < 45 * 45 && ang(p, q.x, q.z) < 1.7 && !cega(amb, p.x, p.z, q.x, q.z)){ pol = q; break; }
    const outros = lim(1.15 - .06 * w.grupo, .45, 1.1) * (w.crime.nLigando > 2 ? .12 : 1);                                       // muita gente olhando: cada um acha que o outro liga; e quem vê três já ao telefone guarda o seu
    const op = [['ignora', w.so_ouviu ? 1.3 : lim(.9 - w.grav, .03, .8) * (vitima ? .1 : 1)], ['liga', (w.grav * 1.5 + (vitima ? 1.4 : 0)) * (.3 + cor) * outros * (w.so_ouviu ? .35 : 1) * (p.celular === false ? 0 : 1)], ['filma', w.so_ouviu || vitima ? 0 : cur * .75 * (arma && w.d < 15 ? .15 : 1) * (w.clar > .2 ? 1 : .3) * (p.celular === false ? 0 : 1)], ['grita', w.grav * (.25 + (1 - medo) * .4) * (w.d < 20 ? 1 : .2) + (vitima ? .3 : 0)], ['foge', (arma ? 1.3 : .35) * medo * (w.d < 30 ? 1.2 : .5)], ['corre_policial', pol ? w.grav * 2.2 * (.4 + cor) : 0]];
    const a = r.peso(op); w.pol = pol; return [a]; }
  function liga(w, atraso = 0){ w.fase = 'pega_celular'; w.tf = r.entre(2, 4) + atraso; w.crime.nLigando++; est.ligaram++; }
  function entrega(w, parte = 1, por = '190'){ w.fim = true; est.denuncias++; const e = w.d * .12 + (w.so_ouviu ? 35 : 3) + (1 - parte) * 25, d = w.desc && { ...w.desc, qualidade: w.desc.qualidade * (.5 + .5 * parte) };
    fila.poe({ tipo: 'denuncia', crime: w.crime.id, crimeTipo: w.so_ouviu ? 'tiro' : w.crimeTipo, autor: w.autor, por, quem: w.p ? w.p.id : w.camera.id, x: w.crime.x + (r() - .5) * 2 * e, z: w.crime.z + (r() - .5) * 2 * e, erro: e, desc: d, qualidade: d ? d.qualidade : 0, atraso: t - w.crime.t, texto: d ? frase(d) : 'ouviu disparo, não viu ninguém' }); }
  // o celular caiu, foi tomado, ou a pessoa desmaiou. Se já tinha dito metade, a denúncia sai pela metade
  function interrompe(id){ let n = 0; for (const w of test) if (!w.fim && w.p && w.p.id === id){ if (w.fase === 'falando' && w.dito > .5) entrega(w, w.dito); else if (['pega_celular', 'chamando', 'falando', 'filmando'].includes(w.fase)){ est.interrompidas++; fila.poe({ tipo: 'interrompida', quem: id, crime: w.crime.id }); } w.fim = true; n++; } return n; }

  function passo(dt, amb = {}){ if (amb.t !== undefined) t = amb.t; else t += dt; if (amb.veiculos) for (const v of amb.veiculos) radar(v); if (!test.length) return;
    for (const w of test){ if (w.fim) continue; if (w.p && (w.p.desacordado || w.p.fora)){ interrompe(w.p.id); continue; }
      // continua olhando: quem está perto e parado melhora a descrição enquanto o autor está à vista
      const au = w.p && w.fase !== 'susto' && amb.autores ? amb.autores.get(w.autor) : null; if (au && !w.so_ouviu && (w.olha = (w.olha || 0) - dt) <= 0){ w.olha = .7; const d = Math.sqrt(dist2(w.p.x, w.p.z, au.x, au.z)); if (d < 70 && !cega(amb, w.p.x, w.p.z, au.x, au.z)){ const cl = clareza({ d, luz: amb.luz ?? 1, chuva: amb.chuva || 0, visao: (w.p.visao ?? 1) * (w.fase === 'filmando' ? 1.25 : 1), seg: 3 }); if (cl > .1) w.desc = junta(w.desc, descreve(au.aparencia, { d, luz: amb.luz ?? 1, clar: cl, visao: w.p.visao ?? 1, r })); if (w.fase === 'filmando') w.video = Math.max(w.video, cl); if (d < 6 && w.fase !== 'corre' && au.v > 1.5 && (w.p.coragem ?? .5) < .8){ if (w.fase !== 'foge'){ fila.poe({ tipo: 'reacao', quem: w.p.id, acao: 'foge', x: au.x, z: au.z }); if (w.fase !== 'susto') est.interrompidas++; w.fase = 'foge'; w.tf = r.entre(6, 12); w.depois = r() < .5; } } } }
      if ((w.tf -= dt) > 0){ if (w.fase === 'falando') w.dito = 1 - w.tf / w.dura; if (w.fase === 'corre'){ if (!w.pol || dist2(w.p.x, w.p.z, w.pol.x, w.pol.z) < 9){ entrega(w, 1, 'policial'); } } continue; }
      switch (w.fase){
        case 'susto': { const [a] = decide(w, amb); fila.poe({ tipo: 'reacao', quem: w.p.id, acao: a, x: w.crime.x, z: w.crime.z, px: w.pol && w.pol.x, pz: w.pol && w.pol.z }); if (a === 'liga') liga(w); else if (a === 'filma'){ w.fase = 'filmando'; w.tf = r.entre(8, 35); est.filmaram++; } else if (a === 'foge'){ w.fase = 'foge'; w.tf = r.entre(6, 14); w.depois = !w.p.crianca && r() < .25 + (w.p.coragem ?? .5) * .5; } else if (a === 'corre_policial'){ w.fase = 'corre'; w.tf = 25; } else w.fim = true; break; }
        case 'foge': if (w.depois && w.p.celular !== false) liga(w, r.entre(2, 8)); else w.fim = true; break;       // longe do perigo, alguns ainda ligam
        case 'pega_celular': w.fase = 'chamando'; w.tf = r.entre(3, 9); fila.poe({ tipo: 'ligando', quem: w.p.id, crime: w.crime.id, x: w.p.x, z: w.p.z }); break;
        case 'chamando': w.fase = 'falando'; w.dura = w.tf = r.entre(10, 20); w.dito = 0; fila.poe({ tipo: 'falando', quem: w.p.id, dura: w.dura }); break;
        case 'falando': entrega(w); break;
        case 'filmando': w.desc = w.desc && { ...w.desc, qualidade: lim(w.desc.qualidade + w.video * .3, 0, 1) }; if (r() < .45 + w.grav * .3){ w.fase = 'publica'; w.tf = r.entre(50, 200); } else w.fim = true; break;
        case 'publica': fila.poe({ tipo: 'video', quem: w.p.id, crime: w.crime.id }); entrega(w, 1, 'video'); break;
        case 'gravou': entrega(w, 1, 'camera'); break;
        default: w.fim = true; } }
    let k = 0; for (const w of test) if (!w.fim) test[k++] = w; test.length = k; }

  // quem já respondeu pelo crime não volta a ser procurado por ele: a câmera de cinco minutos atrás e quem ainda ia ligar
  function esquece(id){ for (const w of test) if (w.autor === id) w.fim = true; fila.le(); }
  return { crime, passo, interrompe, esquece, fila, est, frase, get testemunhas(){ return test; }, set cameras(l){ cameraLista = l; },
    // para o minimapa e a tela: quem está ligando agora
    ligando(){ const l = []; for (const w of test) if (!w.fim && w.p && (w.fase === 'chamando' || w.fase === 'falando')) l.push({ id: w.p.id, x: w.p.x, z: w.p.z, falta: w.fase === 'falando' ? w.tf : w.tf + 15, progresso: w.fase === 'falando' ? w.dito : 0 }); return l; },
    // o que mostrar no corpo de uma pessoa
    gesto(id){ const w = test.find((q) => q.p && q.p.id === id && !q.fim); return w ? ({ susto: 'susto', pega_celular: 'pega_celular', chamando: 'celular_na_orelha', falando: 'celular_na_orelha', filmando: 'filma', foge: 'corre', corre: 'corre' })[w.fase] || null : null; } };
}

// câmeras da avenida: na porta dos lugares com loja, viradas para a calçada, e um radar por sentido. Posição estimada.
export function camerasDaAvenida(pois){ const l = []; pois.forEach(([x, lado, cat], i) => { if (cat === 0 || cat === 2 || cat === 8 || i % 3 === 0) l.push({ id: 'cam' + i, tipo: 'loja', x, z: lado * 23.2, ux: 0, uz: -lado, abre: 1, alcance: cat === 0 ? 24 : 16, qualidade: cat === 0 ? .8 : .55 }); }); l.push({ id: 'radar1', tipo: 'radar', x: 200, z: 8, limite: 13.9 }, { id: 'radar2', tipo: 'radar', x: 330, z: -8, limite: 13.9 }, { id: 'radar3', tipo: 'radar', x: -200, z: 8, limite: 13.9 }, { id: 'radar4', tipo: 'radar', x: 760, z: -8, limite: 13.9 }); return l; }
