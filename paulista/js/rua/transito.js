// Trânsito com motorista de verdade: cada um tem jeito, pressa, atenção e paciência. Batida não é sorteada: nasce de distração.
// Módulo puro, sem Three.js e sem DOM. Eixos do jogo. Velocidade em m/s, distância em m, tempo em s.
// Cada veículo guarda `via`, `f` (faixa; a última é o corredor) e `s`, a posição do PARA-CHOQUE DA FRENTE.
// s negativo quer dizer que ele ainda está atravessando o cruzamento anterior.
import { criaSorte, criaFila, lim, placaDe } from './base.js?v=72';
import { sinal, restoAmarelo } from './mapa.js?v=72';
import { ruaAberta } from './ritmo.js?v=72';

// v0: fração do limite; T: tempo de seguimento; a, b: arranque e freada confortáveis; paciencia: s até buzinar; seta: chance de dar;
// distrai: distrações por hora; pavio: 0 calmo a 1 estourado; troca: vontade de mudar de faixa. ESTIMADOS, para calibrar jogando.
export const PERFIS = {
  comum:      { v0: .95, T: 1.3, a: 1.5, b: 2.2, paciencia: 7, seta: .7, distrai: 2, pavio: .35, troca: .35, amarelo: .4 },
  apressado:  { v0: 1.18, T: .85, a: 2.3, b: 3.0, paciencia: 2.5, seta: .35, distrai: 3, pavio: .75, troca: .9, amarelo: .95 },
  tiozinho:   { v0: .68, T: 2.0, a: 1.0, b: 1.7, paciencia: 25, seta: .5, distrai: 3, pavio: .2, troca: .05, amarelo: .05 },
  novato:     { v0: .75, T: 2.1, a: 1.0, b: 1.8, paciencia: 40, seta: .97, distrai: 2.5, pavio: .1, troca: .1, amarelo: .1 },
  taxi:       { v0: 1.0, T: 1.0, a: 1.8, b: 2.6, paciencia: 4, seta: .45, distrai: 1.5, pavio: .55, troca: .6, amarelo: .7 },
  app:        { v0: .92, T: 1.3, a: 1.5, b: 2.2, paciencia: 9, seta: .65, distrai: 4, pavio: .3, troca: .45, amarelo: .4 },
  entregador: { v0: 1.0, T: 1.1, a: 1.4, b: 2.3, paciencia: 6, seta: .4, distrai: 2.5, pavio: .5, troca: .5, amarelo: .6 },
  motoboy:    { v0: 1.2, T: .7, a: 3.0, b: 3.6, paciencia: 2, seta: .3, distrai: 1, pavio: .6, troca: .8, amarelo: .9 },
  motociclista: { v0: 1.0, T: 1.0, a: 2.4, b: 3.0, paciencia: 6, seta: .7, distrai: 1, pavio: .35, troca: .5, amarelo: .4 },
  onibus:     { v0: .82, T: 1.5, a: 1.0, b: 1.6, paciencia: 10, seta: .85, distrai: .6, pavio: .4, troca: .1, amarelo: .3 },
  viatura:    { v0: .9, T: 1.2, a: 2.6, b: 3.4, paciencia: 60, seta: .8, distrai: 0, pavio: .2, troca: .5, amarelo: .2 },
  ambulancia: { v0: .95, T: 1.2, a: 2.0, b: 3.0, paciencia: 60, seta: .9, distrai: 0, pavio: .1, troca: .5, amarelo: .2 },
};
// quem dirige o carro comum, por hora do dia. O jeito nunca sai da aparência: é sorteio próprio.
const MISTURA = [['comum', .5], ['apressado', .17], ['tiozinho', .12], ['novato', .06], ['app', .15]];
// quantos dos carros estão na rua a cada hora (fração do máximo). ESTIMADO, no formato da curva de lentidão da cidade: picos às 8 h e às 18 h.
export const CARROS_HORA = {
  util:    [.22, .16, .12, .1, .12, .22, .5, .88, 1, .92, .82, .8, .82, .8, .78, .8, .88, .98, 1, .95, .75, .58, .45, .32],
  sabado:  [.35, .28, .22, .18, .15, .16, .22, .32, .45, .58, .68, .75, .78, .74, .7, .68, .68, .7, .72, .72, .68, .62, .58, .48],
  domingo: [.38, .32, .26, .2, .15, .13, .15, .2, .28, .38, .46, .52, .55, .55, .52, .5, .52, .56, .58, .55, .48, .4, .32, .25] };

// rodízio: final de placa por dia útil, das 7 às 10 e das 17 às 20. Moto, táxi, ônibus e serviço não entram.
const RODIZIO = { 1: [1, 2], 2: [3, 4], 3: [5, 6], 4: [7, 8], 5: [9, 0] };
export const noRodizio = (dia, h, final) => !!RODIZIO[dia] && ((h >= 7 && h < 10) || (h >= 17 && h < 20)) && RODIZIO[dia].includes(Number(final));

// Frota: lê o catálogo (campo/carros/catalogo/carros.json) e diz que carro aparece em cada zona e hora.
export function criaFrota(catalogo, extras = []){
  if (!Array.isArray(catalogo) || !catalogo.length) throw new Error('catálogo vazio');
  const onibus = extras.find((e) => e.tipo === 3);
  const peso = (c, zona, h, dia) => {
    let w = c.peso_no_transito || .001; if (!(c.zonas || []).includes(zona)) w *= .12;          // aparece fora da zona dele, mas pouco
    const pico = dia >= 1 && dia <= 5 && ((h >= 7 && h < 10) || (h >= 17 && h < 20));
    if (c.raridade >= 3) w *= pico ? .4 : dia === 0 || dia === 6 ? 2.6 : h >= 19 ? 1.6 : .8;      // clássico sai no fim de semana e à noite, não na hora do rush
    if (c.tipo === 8 || c.tipo === 6) w *= h >= 9 && h < 17 && dia !== 0 ? 1.7 : .4;             // furgão e caminhão no horário de entrega
    return w; };
  const memo = new Map(), lista = (zona, h, dia) => { const k = zona + (h | 0) + '.' + dia; let l = memo.get(k); if (!l) memo.set(k, l = catalogo.map((c) => [c, peso(c, zona, h, dia)])); return l; };
  return { catalogo, chance(id, zona, h, dia){ const l = lista(zona, h, dia); let t = 0, m = 0; for (const [c, w] of l){ t += w; if (c.id === id) m = w; } return m / t; },
    sorteia(r, { zona = 'Paulista', h = 15, dia = 3, perfil = 'comum' } = {}){
      if (perfil === 'motoboy' || perfil === 'motociclista') return { modelo: 'moto', nome: 'Moto', tipo: 4, cor: r.um(['#101114', '#8a1216', '#d8d9db', '#1c2e52']), corNome: '', estado: null, ano: r.int(2008, 2026), len: 2, larg: .8, massa: 140, placa: placaDe(r), crianca: false };
      if (perfil === 'onibus' && onibus) return { modelo: onibus.id, nome: onibus.nome, tipo: 3, cor: r.um(['#8b1a1a', '#1b4f8a', '#a87412', '#1f6b3a']), corNome: '', estado: null, ano: onibus.ano, len: onibus.medidas_mm.comprimento / 1000, larg: onibus.medidas_mm.largura / 1000, massa: onibus.massa, placa: placaDe(r), crianca: false };
      const c = r.peso(lista(zona, h, dia)), cor = r.um(c.cores), m = c.medidas_mm; let est = null, x = r() * 100; for (const e of c.estado_tipico || []) if ((x -= e.chance_pct) <= 0){ est = e.estado; break; }
      let placa = placaDe(r); if (perfil !== 'taxi' && noRodizio(dia, h, placa[6]) && r() > .06) while (noRodizio(dia, h, placa[6])) placa = placaDe(r);      // quase todo mundo deixa o carro em casa; uns 6% arriscam
      const escola = dia >= 1 && dia <= 5 && ((h >= 6.5 && h < 8) || (h >= 11.5 && h < 13.5) || (h >= 17 && h < 18.5)), pc = perfil === 'app' || perfil === 'taxi' ? .01 : /família|escola|cadeirinha/.test(est || '') ? .35 : escola ? .12 : .04;
      return { modelo: c.id, nome: c.nome, tipo: c.tipo, cor: cor.hex, corNome: cor.nome, estado: est, ano: c.ano, len: m.comprimento / 1000, larg: m.largura / 1000, massa: c.massa || c.peso_kg, placa, crianca: r() < pc }; } };
}

const S0 = 2.0, AP = 13;                                   // folga parado; teto da freada de susto
// fluxo: de criaFluxo (ritmo.js). Com ele, os carros chegam na média contada pela CET; sem ele, vale a curva antiga até `max`
export function criaTransito({ mapa, frota, semente = 7, max = 80, fluxo = null }){
  const r = criaSorte(semente), fila = criaFila(), veics = [], obst = [], ab = [0, 0, 0, 0], bb = [0, 0, 0, 0];
  const faixas = mapa.vias.map((v) => Array.from({ length: v.nf + 1 }, () => ({ l: [], saindo: [], reserva: 0, saiu: null })));
  let prox = 1, t = 0, hora = 15, dia = 3, chuva = 0, nServico = 0, tFluxo = 0, sirenes = 0, alvoN = null, fechada = false; const est = { criados: 0, batidas: 0, sairam: 0, buzinas: 0, fechadas: 0, furouRodizio: 0, semCausa: 0, viagens: 0 };
  const F = (v, f) => faixas[v.i][f], buzina = (c, f = .6) => { if (t < c.proxBuzina) return; c.proxBuzina = t + r.entre(4, 12); est.buzinas++; fila.poe({ tipo: 'buzina', id: c.id, x: c.x, z: c.z, f }); };

  function insere(c, v, f, s){ c.via = v; c.f = f; c.s = s; const l = F(v, f).l; let k = l.length; while (k > 0 && l[k - 1].s > s) k--; l.splice(k, 0, c); }
  function tira(c){ const l = F(c.via, c.f).l, k = l.indexOf(c); if (k >= 0) l.splice(k, 1); }
  function solta(c){ if (c.no){ const g = c.no.dentro, n = (g.get(c.grupo) || 1) - 1; if (n > 0) g.set(c.grupo, n); else g.delete(c.grupo); c.no.total = Math.max(0, c.no.total - 1); c.no = null; } }
  // devolve a vez no cruzamento e a vaga do outro lado
  function cancela(c){ if (!c.reservou) return; if (c.no && c.no === c.via.para) solta(c); if (c.prometido){ F(c.vai, c.vaiF).reserva -= c.prometido; c.prometido = 0; } c.reservou = false; }
  // lugar que sobra na faixa contando quem já tem vaga prometida: é o que impede de fechar o cruzamento
  function cabe(v, f, precisa){ const F0 = F(v, f), l = F0.l; let fim = v.len, n = 0; for (let i = l.length - 1; i >= 0; i--){ const c = l[i]; if (c.trava){ fim = c.s - c.len; n = 0; } else n += c.len + S0 + .4; } for (const o of obst) if (o.via === v && !o.gente && Math.abs(o.lat - v.off[f]) < o.meia + 1) { const k = o.s - o.len / 2; if (k < fim){ fim = k; n = 0; for (const c of l) if (c.s < k + 1) n += c.len + S0 + .4; } } return fim - n - F0.reserva >= precisa; }
  const base = (p) => PERFIS[p] || PERFIS.comum;

  function criaVeic(perfil, o = {}){
    const p = base(perfil), k = r.entre(.92, 1.08), m = o.carro || frota.sorteia(r, { zona: o.via ? o.via.zona : 'Paulista', h: hora, dia, perfil });
    const c = { id: prox++, perfil, carro: m, len: m.len, larg: m.larg, alt: m.alt || [1.48, 1.45, 1.66, 3.1, 1.15][m.tipo] || 1.5, moto: m.tipo === 4, onibus: m.tipo === 3, servico: !!o.servico, sirene: false, v0: p.v0 * k, T: p.T * k, a: p.a, b: p.b, paciencia: p.paciencia * k, seta: p.seta, distrai: p.distrai, pavio: lim(p.pavio + r.entre(-.2, .2), 0, 1), querTroca: p.troca, amarelo: p.amarelo,
      via: null, f: 0, s: 0, v: 0, ac: 0, lat: 0, x: 0, z: 0, ux: 1, uz: 0, antes: null, antesLat: 0, C: 0, no: null, grupo: 0, vai: null, vaiF: 0, giro: 0, pisca: 0, freio: false, reservou: false, rota: null, dest: null, chegou: false, fora: 0, foraVia: null,
      estado: 'anda', trava: false, tEst: 0, tParado: 0, tAtras: 0, distraido: 0, abre: 0, proxBuzina: 0, proxTroca: r() * 2, pontoFeito: -1, tPonto: 0, trocou: 0, causa: null, gente: perfil === 'onibus' ? r.int(5, 40) : m.crianca ? 2 : r() < .3 ? 2 : 1 };
    est.criados++; return c;
  }
  function poe(c, v, f, s, vel){ insere(c, v, f, s); c.lat = v.off[f]; c.v = vel; escolhe(c); posiciona(c); veics.push(c); if (c.servico) nServico++; return c; }
  function sorteiaPerfil(){ const h = hora, almoco = h >= 11 && h < 14.5 || h >= 18 && h < 22; return r.peso([['onibus', h >= 5 ? .06 : .02], ['motoboy', almoco ? .14 : .08], ['motociclista', .05], ['taxi', .05], ['entregador', h >= 8 && h < 18 ? .06 : .01], ['carro', .68]].map(([k, w]) => [k === 'carro' ? r.peso(MISTURA) : k, w])); }
  const faixaDe = (c, v) => c.onibus && v.bus >= 0 ? v.bus : c.moto && v.nf > 1 ? v.cor : r.int(0, (v.bus >= 0 ? v.bus : v.nf) - 1);

  // próxima via: serviço segue a rota; os outros seguem reto quase sempre
  function escolhe(c){ c.reservou = false; c.giro = 0; c.vai = null;
    if (c.rota && !c.rota.includes(c.via)){ const q = c.dest && mapa.rota(c.via, Math.max(0, c.s), c.dest.via, c.dest.s); c.rota = q ? q.vias : null; if (!q) c.dest = null; }      // mudou de destino no meio do cruzamento: refaz daqui
    if (c.rota){ const k = c.rota.indexOf(c.via); if (k >= 0 && k < c.rota.length - 1) c.vai = c.rota[k + 1]; const o = c.vai && c.via.sai.find((q) => q.via === c.vai); if (o) c.giro = o.giro; return; }
    const l = fechada ? c.via.sai.filter((q) => !q.via.id.startsWith('av')) : c.via.sai; if (!l.length) return; const o = r.peso(l.map((q) => [q, q.giro === 0 ? (c.onibus ? 50 : 5) : c.onibus && q.via.bus < 0 ? .01 : c.moto ? .7 : 1])); c.vai = o.via; c.giro = o.giro; }
  // faixa certa para a conversão (-1 = qualquer uma serve)
  const faixaDaCurva = (c) => c.giro === 0 || c.via.nf < 2 ? -1 : c.giro > 0 ? c.via.nf - 1 : 0;
  function faixaDestino(c){ const v = c.vai, u = v.bus >= 0 ? v.bus : v.nf; if (c.sirene) return v.cor; if (c.onibus && v.bus >= 0) return v.bus; if (c.giro > 0) return u - 1; if (c.giro < 0) return 0; if (c.f === c.via.cor && c.via.nf > 1) return v.nf > 1 && cabe(v, v.cor, c.len + S0 + .4) ? v.cor : 0; return Math.min(c.f, u - 1); }

  function posiciona(c){
    const d = c.s - c.len / 2; let dir;
    if (d >= 0 || !c.antes) mapa.ponto(c.via, Math.max(d, -c.via.ini), c.lat, ab), c.x = ab[0], c.z = ab[1], c.ux = ab[2], c.uz = ab[3];
    else if (d < -c.C) mapa.ponto(c.antes, c.antes.len + d + c.C, c.antesLat, ab), c.x = ab[0], c.z = ab[1], c.ux = ab[2], c.uz = ab[3];
    else { const q = (d + c.C) / c.C, p = 1 - q; mapa.ponto(c.antes, c.antes.len, c.antesLat, ab); mapa.ponto(c.via, 0, c.lat, bb); const k = c.C * .45, x1 = ab[0] + ab[2] * k, z1 = ab[1] + ab[3] * k, x2 = bb[0] - bb[2] * k, z2 = bb[1] - bb[3] * k;
      c.x = p * p * p * ab[0] + 3 * p * p * q * x1 + 3 * p * q * q * x2 + q * q * q * bb[0]; c.z = p * p * p * ab[1] + 3 * p * p * q * z1 + 3 * p * q * q * z2 + q * q * q * bb[1];
      const dx = p * p * (x1 - ab[0]) + 2 * p * q * (x2 - x1) + q * q * (bb[0] - x2), dz = p * p * (z1 - ab[1]) + 2 * p * q * (z2 - z1) + q * q * (bb[1] - z2), n = Math.hypot(dx, dz) || 1; c.ux = dx / n; c.uz = dz / n; }
    if (c.rumoLat){ const g = lim(c.rumoLat, -.2, .2), co = Math.cos(g), se = Math.sin(g), ux = c.ux; c.ux = ux * co - c.uz * se; c.uz = ux * se + c.uz * co; }
  }
  const conexao = (a, la, b, lb) => { mapa.ponto(a, a.len, la, ab); mapa.ponto(b, 0, lb, bb); const d = Math.hypot(ab[0] - bb[0], ab[1] - bb[1]), cos = ab[2] * bb[2] + ab[3] * bb[3]; return Math.max(1, d * (cos > .5 ? 1 : 1.12)); };

  const grupoNo = (no, c) => no.sinal ? 'g' + c.via.grupo : c.via.id;
  // pode passar da linha? sinal, cruzamento vazio de quem cruza, lugar do outro lado e pedestre na faixa
  function podeEntrar(c, dist, faixaOcupada){
    const no = c.via.para; if (!c.vai) return true;
    if (c.fora || c.cede > t) return false;
    if (no.portal) return true;
    const comSirene = c.sirene || (no.sirene > t && no.sireneVia === c.via && c.f === c.via.cor);      // quem está na frente da sirene, no corredor, tem de sair da frente
    if (no.sirene > t && !comSirene) return false;
    const g = grupoNo(no, c);
    if (no.sinal && !comSirene){ const s = sinal(t, c.via.grupo); if (s === 'vermelho' && !(c.foge > t && no.total === 0)) return false; if (s === 'amarelo' && c.v * c.v / (2 * (c.amarelo > .6 ? 2.6 : 3.4)) < dist) return false; if (s === 'amarelo' && dist > c.v * (restoAmarelo(t, c.via.grupo) + .4) && c.v * c.v / 9 < dist) return false; }
    if (no.total > (no.dentro.get(g) || 0)) return false;                                     // tem alguém cruzando
    if (!no.sinal && !c.sirene && no.espera && no.espera !== c.via.id && t - no.tEspera > 3 && (no.dentro.get(g) || no.total) > 0) return false;      // esquina sem sinal: um de cada lado
    if (faixaOcupada && (c.giro !== 0 || c.via.travessa) && faixaOcupada(no, c.vai, t)) return false;
    c.vaiF = faixaDestino(c); if (c.tParado > 5 && c.via.nf > 1 && c.vai.nf > 1 && !c.sirene && !cabe(c.vai, c.vaiF, c.len + S0 + .4)) for (const f of [c.vaiF + 1, c.vaiF - 1]) if (f >= 0 && f < c.vai.nf && cabe(c.vai, f, c.len + S0 + .4)){ c.vaiF = f; break; }      // a faixa da frente está fechada: entra pela do lado
    if (c.giro === 0 && c.vaiF !== c.f && !c.sirene && c.via.nf > 1 && !(c.f === c.via.cor && c.vaiF === c.vai.cor)){ const q = F(c.vai, c.vaiF), u = q.l[0]; if (dist > 12 || q.reserva > 0 || (u && u.s - u.len < 1)) return false; }      // duas faixas virando uma: um de cada vez
    if (c.sirene && !cabe(c.vai, c.vaiF, c.len + 1)) for (let f = 0; f < c.vai.nf; f++) if (cabe(c.vai, f, c.len + 1)){ c.vaiF = f; break; }
    if (!cabe(c.vai, c.vaiF, c.len + (c.sirene ? 1 : S0 + .4))) return false;
    return true;
  }
  function reserva(c){ const no = c.via.para, g = grupoNo(no, c); c.reservou = true; c.entrou = false; if (no.portal) return; if (c.no) solta(c); c.no = no; c.grupo = g; no.dentro.set(g, (no.dentro.get(g) || 0) + 1); no.total++; if (no.espera === c.via.id) no.espera = null; F(c.vai, c.vaiF).reserva += c.len + S0 + .4; c.prometido = c.len + S0 + .4; }

  const idm = (v, v0, T, a, b, gap, dv) => { const q = v / v0, qq = q * q, ss = S0 + Math.max(0, v * T + v * dv / (2 * Math.sqrt(a * b))), g = Math.max(gap, .1); return a * (1 - qq * qq - (gap < 1e8 ? (ss / g) * (ss / g) : 0)); };

  function trocaFaixa(c, f, motivo){
    const v = c.via, de = F(v, c.f); let livre = true, moto = null; if (Math.abs(c.lat - c.abre - v.off[c.f]) > .4) return false;      // uma troca de cada vez
    for (const o of F(v, f).saindo) if (o.s > c.s - c.len - 5 && o.s - o.len < c.s + 4) return false;                     // alguém ainda está saindo daquele lugar
    { const o = F(v, f).saiu; if (o && !o.fim && o.antes === v && o.via !== v && v.len + o.s + o.C - o.len < c.s + 3) return false; }
    for (const o of F(v, f).l){ const df = o.s - o.len - c.s, dt = c.s - c.len - o.s; if (df > -(o.len + c.len) && df < 3 + c.v * .35 + (c.v > o.v && v.id.startsWith('av') ? (c.v * c.v - o.v * o.v) / 8 : 0) + (motivo === 'curva' ? 0 : 3)){ livre = false; break; } if (dt > -(o.len + c.len) && dt < (o.v < 1 ? 1.2 : 3) + o.v * (motivo === 'curva' ? .5 : .8)){ livre = false; break; } }
    if (!livre && motivo === 'curva' && c.v < 2 && !c.moto){ const q = F(v, f); if (!q.pede || q.pede.ate < t || q.pede.c.fim) q.pede = { c, ate: t + 3.5 }; }      // parado querendo entrar: pede a vez, e o próximo da outra fila cede
    if (!livre || (v.len - c.s < c.v * 2.4 + 3 && !c.moto && !v.para.portal && motivo !== 'curva')) return false; for (const o of obst) if (o.via === v && Math.abs(o.lat - v.off[f]) < o.meia + 1.1 && o.s > c.s - c.len - 4 && o.s - o.len / 2 < c.s + 10 + c.v * c.v / 4) return false;
    // quem muda atravessando o corredor precisa olhar a moto. Distraído não olha: é a fechada
    if (!c.moto && v.nf > 1 && (v.off[c.f] - v.off[v.cor]) * (v.off[f] - v.off[v.cor]) < 0) for (const o of F(v, v.cor).l){ const d = c.s - c.len - o.s; if (d < 3 + o.v * 1.1 && d > -(c.len + 3 + Math.max(0, c.v - o.v) * 2.5)){ moto = o; break; } }
    if (moto){ if (!(c.distraido > 0)) return false; est.fechadas++; fila.poe({ tipo: 'fechada', id: c.id, vitima: moto.id, x: c.x, z: c.z }); buzina(moto, .7); const d = c.s - c.len - moto.s; if (d < .3 && d > -c.len && moto.v > 4){ bate(moto, c, Math.max(2, Math.abs(moto.v - c.v) + 1.5), 'mudou de faixa sem olhar', c); return false; } moto.susto = 1.2; }
    if (r() < c.seta || motivo === 'curva') c.pisca = Math.sign(v.off[f] - v.off[c.f]); tira(c); de.saindo.push(c); if (v.nf > 1 && !c.moto && c.f < 2 && f < 2) F(v, v.cor).saindo.push(c); c.trocou = t; insere(c, v, f, c.s); return true;
  }
  // batida: a é quem bate, b quem leva. Os dois param; o jogo recebe a pancada e, depois, a conversa entre os motoristas
  function bate(a, b, dv, causa, culpado = a){
    if ((a.estado !== 'anda' && b.estado !== 'anda') || (a.servico && b.servico)) return; if (!causa && (a.servico || b.servico)) causa = 'freou por causa da sirene'; est.batidas++; if (!causa) est.semCausa++; const grave = dv > (a.moto || b.moto ? 5 : 8), meio = a.s - a.len < 0 || b.s - b.len < 0, T = meio ? r.entre(12, 25) : grave ? 150 : r.entre(25, 70);      // no meio do cruzamento os dois saem logo do caminho
    for (const c of [a, b]){ if (c.servico) continue; c.estado = 'batido'; c.trava = true; c.tEst = T; c.grave = grave; c.outro = c === a ? b : a; c.falou = false; } const m = Math.min(a.v, b.v); a.v = Math.min(a.v, m); if (b.v > a.v) b.v = a.v;
    fila.poe({ tipo: 'batida', a: a.id, b: b.id, culpado: culpado.id, dv, causa, grave, x: (a.x + b.x) / 2, z: (a.z + b.z) / 2, f: lim(dv / 12, .1, 1) }); }
  function conversa(a){ const b = a.outro; a.falou = true; if (!b || b.falou || b.estado !== 'batido') return; b.falou = true; const q = a.pavio + b.pavio + (a.grave ? .2 : 0) + r.entre(-.3, .3), tom = a.grave ? 'ajuda' : q < .6 ? 'troca_telefone' : q < 1.15 ? 'bate_boca' : r() < .12 ? 'empurra' : 'bate_boca_forte';
    fila.poe({ tipo: 'discussao', a: a.id, b: b.id, tom, dura: a.tEst, x: a.x, z: a.z, comeca: a.pavio > b.pavio ? a.id : b.id }); }

  function some(c, k){ tira(c); solta(c); if (c.prometido && c.reservou){ F(c.vai, c.vaiF).reserva -= c.prometido; } if (c.servico) nServico--; c.fim = true; if (k === undefined) k = veics.indexOf(c); if (k >= 0){ veics[k] = veics[veics.length - 1]; veics.pop(); } }

  function nasce(v, p){ const c = criaVeic(p, { via: v }), f = faixaDe(c, v), l = F(v, f).l; if (l.length && l[0].s - l[0].len < 6 + c.len){ est.criados--; return false; } if (noRodizio(dia, hora, c.carro.placa[6]) && !c.moto && !c.onibus && p !== 'taxi') est.furouRodizio++; poe(c, v, f, c.len, Math.min(v.vmax * .7, l.length ? Math.max(3, l[0].v + 1) : 99)); c.proxTroca = t + 3; return true; }
  function novo(force){ const v = r.peso(mapa.entradas.map((q) => [q, q.nf * (q.id.startsWith('av') ? 3 : 1)])), p = sorteiaPerfil(); if (p === 'onibus' && v.bus < 0) return false; const c = criaVeic(p, { via: v }), f = faixaDe(c, v), l = F(v, f).l; if (l.length && l[0].s - l[0].len < 9 + c.len) { est.criados--; return false; } if (noRodizio(dia, hora, c.carro.placa[6]) && !c.moto && !c.onibus && p !== 'taxi') est.furouRodizio++; poe(c, v, f, c.len, v.vmax * .7); return true; }

  function passo(dt, amb = {}){
    if (amb.t !== undefined) t = amb.t; else t += dt; if (amb.hora !== undefined) hora = amb.hora; if (amb.dia !== undefined) dia = amb.dia; if (amb.chuva !== undefined) chuva = amb.chuva; const faixaOcupada = amb.faixaOcupada, molha = 1 - chuva * .22, junto = fluxo ? .82 : 1;      // na avenida cheia anda-se mais colado
    // entra e sai carro pelas pontas do mapa, conforme a hora
    fechada = !!fluxo && (ruaAberta(dia, hora) || (fechada && amb.povo > 0));      // às 16h o carro só volta depois que o último sai do asfalto
    if (fluxo){ for (const [id, q] of fluxo.chega(dt, hora, dia, mapa.entradas)) if (fechada && id.startsWith('av')) q.length = 0; else if (q.length && veics.length - nServico < max && nasce(mapa.via(id), q[0])) q.shift(); }
    else if ((tFluxo += dt) > .4){ tFluxo = 0; const alvo = alvoN ?? alvoPorHora(); if (veics.length - nServico < alvo) for (let k = 0; k < 3; k++) if (novo()) break; }
    if (sirenes) abreCaminho(); else for (const c of veics) c.abre = 0;
    for (let vi = 0; vi < faixas.length; vi++){ const v = mapa.vias[vi], FS = faixas[vi];
      for (let f = 0; f < FS.length; f++){ const FX = FS[f], l = FX.l; if (FX.saindo.length) FX.saindo = FX.saindo.filter((c) => c.via === v && c.f !== f && !c.fim && Math.abs(c.lat - v.off[f]) < 1.88);
        for (let i = l.length - 1; i >= 0; i--){ const c = l[i];
          if (c.fora){ c.fora -= dt; if (c.fora <= 0){ c.fora = 0; } c.v = 0; continue; }
          if (c.estado === 'batido'){ c.v = Math.max(0, c.v - 7 * dt); c.freio = true; if (!c.falou && c.tEst > 0 && c.v === 0) conversa(c); if ((c.tEst -= dt) <= 0 && !c.segura){ c.estado = 'anda'; c.trava = false; c.outro = null; if (c.grave){ c.guincho = true; } } continue; }
          let v0 = v.vmax * c.v0 * molha; const T = c.T * (1 + chuva * .35) * junto; let alvo = 1e9, dv = 0, lead = null;
          if (c.sirene) v0 = Math.min(v.vmax * 1.45, 19); else if (c.furado) v0 = Math.min(v0, 4.5); else if (c.foge > t) v0 = Math.min(v.vmax * 1.35, 17);      // pneu no chão: anda devagar. Fugindo de tiro: pisa fundo, sem passar por cima de ninguém
          const ld = l[i + 1]; if (ld){ alvo = ld.s - ld.len - c.s; dv = c.v - ld.v; lead = ld; }
          else if (FX.saiu && !FX.saiu.fim && FX.saiu.antes === v && FX.saiu.via !== v){ const o = FX.saiu, d = v.len - c.s + (o.s + o.C) - o.len; if (o.s + o.C < o.len + 3 + (c.reservou ? 60 : 0)){ alvo = d; dv = c.v - o.v; lead = o; } else if (!c.reservou) FX.saiu = null; }
          let acc = idm(c.v, v0, T, c.a, c.b, alvo, dv);
          for (const o of FX.saindo) if (o !== c && o.s > c.s){ const g = o.s - o.len - c.s; if (g > -c.len && g < 40) acc = Math.min(acc, idm(c.v, v0, T, c.a, c.b, Math.max(g, .5), c.v - o.v)); }
          const cont = c.contorna > t; if (cont) v0 = Math.min(v0, 2);
          for (const o of obst) if (o.via === v && o.s > c.s - c.len && (Math.abs(o.lat - c.lat) < o.meia + c.larg / 2 + (c.moto ? .08 : .25) || !cont && Math.abs(o.lat - v.off[f]) < o.meia + c.larg / 2 + .05) && !(c.servico && o.policia)){ const g = o.s - o.len / 2 - c.s; if (g < 70){ acc = Math.min(acc, idm(c.v, v0, T, c.a, c.b, Math.max(g - (o.gente ? cont ? -S0 + .7 : 1.5 : 0), .1), c.v - (o.v || 0))); if (g < 6){ c.presoEm = o; if (o.gente && !c.chegou && !(c.distraido > 0)){ if (c.tParado > 1.6 && g < 5.5) buzina(c, .4 + c.pavio * .5); if (c.tParado > 6 + c.paciencia * .4) desvia(c, o); else if (cont) c.contorna = Math.max(c.contorna, t + 4); } } } }
          if (FX.pede && FX.pede.ate > t && FX.pede.c !== c && !c.servico){ const o = FX.pede.c, g = o.s - o.len - c.s; if (o.via === v && o.f !== f && g > -o.len * .5 && g < 14 && c.v < 7) acc = Math.min(acc, idm(c.v, v0, T, c.a, c.b, Math.max(g, .1), c.v)); }
          // no meio da troca de faixa: enquanto a lateral não livrou, quem está à frente na faixa velha (ou a moto no corredor) ainda conta
          if (c.trocou && t - c.trocou < 3.6 && !c.moto && v.id.startsWith('av')) for (let f = 0; f < 5; f++){ const l = F(v, f)?.l; if (!l) continue; for (const o of l){ if (o === c || o === ld) continue; const g = o.s - o.len - c.s; if (o.s <= c.s + .2 || g > 12 || Math.abs(o.lat - c.lat) > (o.larg + c.larg) / 2 + .12) continue; if (g > -.6) acc = Math.min(acc, g < .9 && c.v > o.v ? -7 : idm(c.v, v0, .5, c.a, 5, Math.max(g, .3), c.v - o.v)); else if (c.v > .6) acc = Math.min(acc, -4); } }
          if (c.gentePerto > t) acc = Math.min(acc, -6.5);      // tem gente bem na frente (contato.js)
          if (c.susto > 0){ c.susto -= dt; acc = Math.min(acc, -4); }
          const resta = v.len - c.s;
          // fim da rota do serviço
          if (c.dest && c.dest.via === v){ const g = c.dest.s - c.s; if (g > -8){ acc = Math.min(acc, idm(c.v, v0, T, c.a, c.b, Math.max(g + S0, .1), c.v)); if (g < 3 && c.v < .6 && !c.chegou){ c.chegou = true; c.trava = true; fila.poe({ tipo: 'chegou', id: c.id, x: c.x, z: c.z }); } } if (c.chegou) acc = -4; }
          // ponto de ônibus
          if (c.onibus && f === v.bus){ for (let k = 0; k < v.pontos.length; k++){ if (c.pontoFeito === k + vi * 10) continue; const g = v.pontos[k].s - c.s; if (g < -2 || g > 60) continue; acc = Math.min(acc, idm(c.v, v0, T, c.a, c.b, g + S0, c.v)); if (g < 3 && c.v < .4){ if (c.tPonto <= 0){ c.tPonto = r.entre(10, 22); fila.poe({ tipo: 'onibus_no_ponto', id: c.id, x: v.pontos[k].x, z: v.pontos[k].z, dura: c.tPonto }); } else if ((c.tPonto -= dt) <= 0){ c.pontoFeito = k + vi * 10; c.tPonto = 0; } } break; } }
          // cruzamento: decide quando a distância de freada chega na linha
          if (c.giro !== 0 && resta < 45){ const vc = c.moto ? 6.5 : c.onibus ? 4 : 5.2; acc = Math.min(acc, (vc * vc - c.v * c.v) / (2 * Math.max(resta, 2))); if (!c.sirene && r() < 1) c.pisca = c.seta > .5 || c.id % 3 ? c.giro : 0; }
          if (!c.reservou && c.vai){ const fr = c.v * c.v / (2 * 2.4) + 5; if (resta < fr + 2){ const fc = faixaDaCurva(c); const reta = Math.abs(c.lat - c.abre - v.off[f]) < .9; let ok = (fc < 0 && reta) || c.sirene || (f === fc && reta);
              if (!ok && resta < 9 && (c.tCurva = (c.tCurva || 0) + dt) > 4){ c.tCurva = 0; const reto = v.sai.find((o) => o.giro === 0); if (reto && !c.rota){ c.vai = reto.via; c.giro = 0; ok = true; } else if (c.rota && reto){ c.vai = reto.via; c.giro = 0; c.refaz = true; ok = true; } else ok = true; }
              if (ok && (reta || c.sirene) && !ld && podeEntrar(c, resta, faixaOcupada)) reserva(c); else { acc = Math.min(acc, idm(c.v, v0, T, c.a, Math.max(c.b, 2.4), Math.max(resta + S0 - .8, .1), c.v)); if (!ld && v.para.espera === null && !v.para.sinal){ v.para.espera = v.id; v.para.tEspera = t; } } } }
          // fechou o sinal e ainda dá para parar: devolve a vaga e para
          if (c.reservou && c.no && c.no === v.para && v.para.sinal && !c.sirene && resta > 0 && sinal(t, v.grupo) !== 'verde' && (c.v * c.v / 8.5 + .4 < resta || c.v < 1)) cancela(c);
          c.tVez = c.reservou && resta > 0 && c.v < .3 ? (c.tVez || 0) + dt : 0; if (c.tVez > 8 && !c.sirene){ cancela(c); c.cede = t + 4; c.tVez = 0; }      // pediu a vez e não conseguiu sair do lugar: passa para outro
          if (c.reservou && ld && resta > 0) cancela(c);      // alguém entrou na frente: a vez passa a ser dele
          if (c.s < 0 && c.giroEnt) acc = Math.min(acc, ((c.moto ? 6.5 : c.onibus ? 4 : 5.2) - c.v) * 1.5);
          // reta para o corredor: moto só passa um pouco mais depressa que a fila ao lado
          if (f === v.cor && v.nf > 1 && !c.sirene){ const viz = Math.min(vizinha(v, 0, c), vizinha(v, 1, c)), teto = viz + 6.5; if (c.v > teto) acc = Math.min(acc, (teto - c.v) * 1.2); }
          if (f === v.cor && c.sirene){ const viz = estreito(v, c); if (viz < 25) acc = Math.min(acc, (5 - c.v) * .9); }
          if (c.abre && v.nf === 1) acc = Math.min(acc, -1.5);
          // distração: por um instante o motorista não reage e segue como estava
          if (c.distraido > 0){ c.distraido -= dt; acc = Math.min(Math.max(acc, c.v > 1 ? -.3 : acc), .3); } else if (c.v > 3 && r() < c.distrai / 3600 * dt * (fluxo ? .1 : 1.5))      // com a rua cheia, uma batida leve de vez em quando
            c.distraido = r.entre(.9, 2.6);
          acc = lim(acc, -(lead && alvo < c.v * .7 ? AP * molha * .6 : 6.5), c.a); c.ac += (acc - c.ac) * Math.min(1, dt * 9); if (acc < c.ac) c.ac = acc; c.freio = c.ac < -.5 || c.v < .1; const va = c.v; c.v = Math.max(0, c.v + c.ac * dt); c.s += (va + c.v) / 2 * dt;
          for (const o of FX.saindo) if (o !== c && o.s > c.s && c.s > o.s - o.len && va - o.v > .8){ c.s = Math.max(o.s - o.len - .02, c.s - 3 * dt); if (va - o.v > 2) bate(c, o, va - o.v, 'distração'); else c.v = Math.min(c.v, o.v); }      // encostar devagar não é batida: freia e segue
          // parou colado: dá uma rezinha, se houver espaço atrás
          if (ld && c.v < .25 && ld.v < .25 && c.estado === 'anda' && !c.moto){ const g = ld.s - ld.len - c.s; if (g < .8 && g > -1.5){ const l = F(v, c.f).l, b = l[l.indexOf(c) - 1], tras = b ? c.s - c.len - b.s : c.s - c.len; if (tras > Math.max(g, 0) + .15) c.s -= .4 * dt; } }
          if (ld && c.s > ld.s - ld.len){ const dvb = Math.max(.5, va - ld.v); c.s = Math.max(ld.s - ld.len - .02, c.s - 3 * dt); if (t - c.trocou > 2.5 && t - ld.trocou > 2.5 && dvb > .8) bate(c, ld, dvb, c.distraido > -.6 && c.distrai ? 'distração' : ld.estado === 'batido' ? 'freou tarde' : null); c.v = Math.min(c.v, ld.v); }
          if (!ld && lead && alvo < .3 && c.v > lead.v) c.v = lead.v;
          if (c.v < .3){ c.tParado += dt; const verde = !v.para.sinal || sinal(t, v.grupo) === 'verde'; if (ld && ld.v < .3 && verde && alvo < 6 && !c.sirene && !ld.servico) { if ((c.tAtras += dt) > c.paciencia){ c.tAtras = r.entre(-6, 0); buzina(c, .35 + c.pavio * .5); } } } else { c.tParado = 0; c.tAtras = Math.max(0, c.tAtras - dt); c.presoEm = null; }
        } } }
    // mudança de via, de faixa e posição na tela
    for (let k = veics.length - 1; k >= 0; k--){ const c = veics[k]; if (c.fora) continue; const v = c.via;
      if (c.s >= v.len && !v.para.portal && c.vai && c.reservou){ const C = conexao(v, c.lat, c.vai, c.vai.off[c.vaiF]), so = c.s - v.len; F(v, c.f).saiu = c; tira(c); F(c.vai, c.vaiF).reserva -= c.prometido; c.prometido = 0; c.antes = v; c.antesLat = c.lat; c.C = C; c.giroEnt = c.giro; c.pisca = 0; c.entrou = true; insere(c, c.vai, c.vaiF, so - C); c.lat = c.via.off[c.f]; est.viagens++; if (c.refaz){ c.refaz = false; if (c.dest) destino(c.id, c.dest.via, c.dest.s); else c.rota = null; } escolhe(c); }
      else if (c.s >= v.len){ if (c.rota && c.vai){ c.fora = mapa.voltaFora(v, c.vai); const w = c.vai; tira(c); insere(c, w, w.nf > 1 ? 0 : 0, c.len); c.lat = w.off[c.f]; c.antes = null; c.v = 0; escolhe(c); posiciona(c); continue; } if (c.servico){ fila.poe({ tipo: 'saiu', id: c.id }); } est.sairam++; some(c, k); continue; }
      if (c.guincho){ if ((c.tGuincho = (c.tGuincho || 0) + dt) > (c.s - c.len < 0 ? 3 : 20)){ fila.poe({ tipo: 'guincho', id: c.id, x: c.x, z: c.z }); some(c, k); continue; } c.v = 0; c.trava = true; c.estado = 'batido'; c.tEst = 1; c.falou = true; }
      if (c.no && c.entrou && c.s - c.len >= 0) solta(c); if (c.s > c.len + 1) c.giroEnt = 0;
      if (t > c.proxTroca && c.estado === 'anda' && c.s > c.len && !c.reservou) pensaFaixa(c);
      const alvoL = c.via.off[c.f] + c.abre + (c.contorna > t ? c.latDesvio : 0), d = alvoL - c.lat; if (Math.abs(d) > .02){ const vl = lim(d * 1.4, -1.1, 1.1) * Math.min(1, .25 + c.v / 4); c.lat += vl * dt; c.rumoLat = Math.atan2(vl, Math.max(c.v, 2.5)); } else { c.rumoLat = 0; if (c.pisca && c.giro === 0) c.pisca = 0; }
      posiciona(c); }
  }
  // pessoa parada na frente: depois de buzinar, sai para o lado que tiver asfalto, a 45 cm dela, devagar, e só anda para a frente quando já está fora do corpo dela.
  // Sem lugar dos dois lados, ou com carro vindo ali, continua parado
  function desvia(c, o){ const v = c.via, w = o.meia + c.larg / 2 + .45, base = v.off[c.f], um = v.nf === 1, op = v.oposta, a = Math.min(...v.off.slice(0, v.nf)) - (um ? op && v.zona === 'Augusta' ? 3.2 : 1.2 : .5), b = Math.max(...v.off.slice(0, v.nf)) + (um ? .9 : .5); let m = null;
    for (const s of [Math.sign(c.lat - o.lat) || 1, -(Math.sign(c.lat - o.lat) || 1)]){ const l = o.lat + s * w; if (l < a || l > b) continue; let livre = true; for (let f = 0; f < v.nf; f++) if (f !== c.f && Math.abs(v.off[f] - l) < 2.1) for (const q of F(v, f).l) if (q.s > c.s - c.len - 6 - q.v * 1.5 && q.s - q.len < c.s + 14) livre = false;
      if (livre && um && op && l - c.larg / 2 < a + 2.4 - (v.zona === 'Augusta' ? 0 : 9)) for (let f = 0; f < op.nf; f++) for (const q of F(op, f).l){ const d = op.len - q.s - c.s; if (d > -8 && d < 30 + q.v * 3) livre = false; } if (livre){ m = l; break; } }
    if (m === null) return; c.latDesvio = m - base; c.contorna = t + 10; c.lado = Math.sign(c.latDesvio) || 1; }
  function vizinha(v, f, c){ let m = v.vmax; for (const o of F(v, f).l) if (o.s > c.s - 3 && o.s - o.len < c.s + 14) m = Math.min(m, o.v); return m; }
  function estreito(v, c){ let m = 99; for (let f = 0; f < Math.min(2, v.nf); f++) for (const o of F(v, f).l) if (o.s > c.s - 1 && o.s - o.len < c.s + 25 && Math.abs(o.lat - v.off[v.cor]) - o.larg / 2 < c.larg / 2 + .1) m = Math.min(m, o.s - o.len - c.s); return m; }
  function pensaFaixa(c){
    c.proxTroca = t + r.entre(.6, 1.2); const v = c.via, L0 = F(v, c.f).l, ld = L0[L0.indexOf(c) + 1], resta = v.len - c.s;
    if (c.sirene){ if (c.f !== v.cor) trocaFaixa(c, v.cor, 'curva'); return; }
    if (v.nf < 2) { if (c.f === v.cor) trocaFaixa(c, 0, 'curva'); return; } if (c.onibus && c.f === v.bus) return;
    const fc = faixaDaCurva(c); if (fc >= 0 && resta < 130 && c.f !== fc){ const p = c.f === v.cor ? (fc === 0 ? 0 : 1) : c.f + Math.sign(fc - c.f); if (p !== v.bus || resta < 70) trocaFaixa(c, p, 'curva'); return; }
    if (c.moto && c.f !== v.cor && fc < 0 && !c.presoEm){ trocaFaixa(c, c.f < 2 ? v.cor : c.f - 1, 'curva'); return; }
    if (c.f === v.cor){ if (!c.moto || c.presoEm || (ld && ld.trava)) trocaFaixa(c, r() < .5 ? 0 : 1, 'curva'); return; }
    if (c.f === v.bus && fc !== v.bus && !c.onibus){ trocaFaixa(c, v.bus - 1, 'curva'); return; }
    const preso = (ld && ld.trava && ld.s - ld.len - c.s < 25) || c.presoEm, lento = ld && ld.v < v.vmax * c.v0 - 1.5 && ld.s - ld.len - c.s < 28 && c.v > 3;
    if (!preso && !(lento && r() < c.querTroca) || (fc >= 0 && resta < 130)) return; if (t - c.trocou < (preso ? 2 : 9)) return;
    const u = v.bus >= 0 && !preso ? v.bus : v.nf, ops = [c.f - 1, c.f + 1].filter((f) => f >= 0 && f < u); if (r() < .5) ops.reverse(); for (const f of ops) if (trocaFaixa(c, f, preso ? 'curva' : 'pressa')) { c.presoEm = null; return; }
  }
  // sirene: quem está na frente abre para os lados e a ambulância passa pelo meio; o cruzamento segura os outros
  function abreCaminho(){ for (const c of veics) c.abre = 0;
    for (const e of veics){ if (!e.sirene || e.chegou || e.fora) continue; const v = e.via; if (v.len - e.s < 70 && !v.para.portal && e.tParado < 6) v.para.sirene = t + 1.2, v.para.sireneVia = v;
      const marca = (q, de, ate) => { for (let f = 0; f < Math.min(2, q.nf); f++) for (const o of F(q, f).l) if (!o.sirene && o.s > de && o.s - o.len < ate) o.abre = q.nf === 1 ? .95 : f === 0 ? -.55 : .55; if (q.nf > 1) for (const o of F(q, q.cor).l) if (!o.sirene && o.s > de && o.s - o.len < ate) trocaFaixa(o, r() < .5 ? 0 : 1, 'curva'); };
      marca(v, e.s - e.len - 3, e.s + 65); if (v.nf === 1 && v.oposta) marca(v.oposta, v.len - e.s - 65, v.len - e.s + e.len + 10); if (e.vai && v.len - e.s < 40) marca(e.vai, -30, 35 - (v.len - e.s) + 15); if (e.s < e.len + 5 && e.antes) marca(e.antes, e.antes.len - 10, e.antes.len + 5); } }
  const alvoPorHora = () => { const T = dia === 0 ? CARROS_HORA.domingo : dia === 6 ? CARROS_HORA.sabado : CARROS_HORA.util, h = Math.floor(hora) % 24, f = hora - Math.floor(hora); return Math.round(max * (T[h] + (T[(h + 1) % 24] - T[h]) * f)); };
  function destino(id, via, s){ const c = acha(id); if (!c) return null; const q = mapa.rota(c.via, Math.max(0, c.s), via, lim(s, 6, via.len - 2)); if (!q) return null; c.rota = q.vias; c.dest = { via, s: lim(s, 6, via.len - 2) }; c.chegou = false; if (c.estado === 'anda') c.trava = false; if (!c.reservou) escolhe(c); return q; }
  const acha = (id) => { for (const c of veics) if (c.id === id) return c; return null; };

  return { veics, est, fila, mapa, passo, acha, destino, alvoPorHora, get t(){ return t; },
    // enche a rua de uma vez, no volume da hora
    povoa({ hora: h = hora, dia: d = dia, n } = {}){ hora = h; dia = d; for (const c of [...veics]) if (!c.servico) some(c); fechada = !!fluxo && ruaAberta(dia, hora);
      if (fluxo && n === undefined){ for (const [v, p] of fluxo.enche(mapa.vias, hora, dia)) for (let k = 0; k < 12 && veics.length - nServico < max; k++){ const c = criaVeic(p, { via: v }), f = faixaDe(c, v), s = r.entre(c.len + 1, v.len - 8); if (F(v, f).l.some((o) => Math.abs(o.s - s) < 6 + Math.max(o.len, c.len)) || !cabe(v, f, c.len + 5)){ est.criados--; continue; } poe(c, v, f, s, v.vmax * .45); break; } return veics.length; } const alvo = n ?? alvoPorHora(); let falha = 0; const pv = mapa.vias.map((v) => [v, v.len * v.nf * (v.id.startsWith('av') ? 2 : .6)]);
      while (veics.length - nServico < alvo && falha < 400){ const v = r.peso(pv), p = sorteiaPerfil(); if (p === 'onibus' && v.bus < 0){ falha++; continue; } const c = criaVeic(p, { via: v }), f = faixaDe(c, v), s = r.entre(c.len + 1, v.len - 8); if (F(v, f).l.some((o) => Math.abs(o.s - s) < 7 + Math.max(o.len, c.len)) || !cabe(v, f, c.len + 5)){ falha++; est.criados--; continue; } poe(c, v, f, s, v.vmax * .5); } return veics.length; },
    set alvo(n){ alvoN = n; },
    // veículo de serviço (viatura, ambulância, guincho): entra onde se pedir e só anda para onde mandarem
    cria({ perfil = 'viatura', via, s = 10, f, carro }){ const c = criaVeic(perfil, { via, servico: true, carro }); f = f ?? 0; let k = 0; while (F(via, f).l.some((o) => o.s > s - c.len - 1 && o.s - o.len < s + 1) && k++ < 40) s += 6; if (s > via.len) s = via.len - 1; poe(c, via, f, s, 0); return c; },
    remove(id){ const c = acha(id); if (c){ if (c.sirene) sirenes--; some(c); } },
    sirene(id, on){ const c = acha(id); if (c && c.sirene !== !!on){ c.sirene = !!on; sirenes += on ? 1 : -1; } },
    patrulha(id){ const c = acha(id); if (c){ c.rota = null; c.dest = null; c.chegou = false; c.trava = false; if (!c.reservou) escolhe(c); } },
    // para onde está, assim que der, e devolve a vez do cruzamento
    para(id){ const c = acha(id); if (!c || c.chegou) return; const f = Math.max(c.v * c.v / 6 + 1.5, 26 - c.s); if (c.s < 0 || c.s + f > c.via.len - .5) return; if (c.dest && c.rota && c.rota.length === 1 && c.dest.s <= c.s + f + 3) return; cancela(c); c.rota = [c.via]; c.vai = null; c.giro = 0; c.dest = { via: c.via, s: c.s + f }; },
    // tiro por perto. 'foge' acelera e fura o sinal se o cruzamento estiver vazio; 'abaixa' freia e fica; 'para' encosta de vez, porque quem dirige não está em condição
    assusta(id, como = 'foge', dura = 12){ const c = acha(id); if (!c || c.servico || c.estado !== 'anda' || c.fora) return null; if (como === 'para'){ c.estado = 'batido'; c.trava = true; c.tEst = 150; c.grave = true; c.falou = true; c.outro = null; c.foge = 0; } else if (como === 'abaixa'){ c.susto = Math.max(c.susto || 0, Math.min(dura, 8)); c.foge = 0; } else { c.foge = t + dura; c.susto = 0; } return como; },
    libera(id){ const c = acha(id); if (c && c.estado === 'batido') c.tEst = 0; },
    // carro que volta para a rua onde está (o jogador largou, ou a batida acabou)
    volta({ carro, x, z, ux, uz, perfil = 'comum' }){ const q = mapa.viaPerto(x, z, [ux, uz]); if (!q || q.d > 14 || q.s < carro.len + 1 || q.s > q.via.len - 2) return null; const f = q.via.off.slice(0, q.via.nf).reduce((m, o, i, l) => Math.abs(o - q.lat) < Math.abs(l[m] - q.lat) ? i : m, 0); if (F(q.via, f).l.some((o) => o.s > q.s - carro.len - 2 && o.s - o.len < q.s + 2)) return null; const c = criaVeic(perfil, { via: q.via, carro }); poe(c, q.via, f, q.s + carro.len / 2, 0); c.lat = q.lat; posiciona(c); return c; },
    // tira um carro do trânsito e devolve a ficha dele: é o que o jogo chama quando o jogador assume o volante
    toma(id){ const c = acha(id); if (!c || c.carro.crianca) return null; some(c); return c; },
    // coisas na pista que os carros respeitam: o carro do jogador, gente, cone, bloqueio. Refaça a lista a cada quadro. { x, z, ux, uz, len, larg, v, gente, policia }
    obstaculos(l){ obst.length = 0; for (const o of l){ const m = mapa.viaPerto(o.x, o.z, o.v > 1 && o.ux !== undefined ? [o.ux, o.uz] : null); if (!m || m.d > 18) continue; const u = o.ux === undefined ? 1 : o.ux; mapa.ponto(m.via, m.s, 0, ab); const al = Math.abs(u * ab[2] + (o.uz || 0) * ab[3]), L0 = o.len || .5, W = o.larg || .5; obst.push({ via: m.via, s: m.s + (o.len || .5) / 2 * 0, lat: m.lat, len: L0 * al + W * (1 - al), meia: (W * al + L0 * (1 - al)) / 2, v: (o.v || 0) * al, gente: !!o.gente, policia: !!o.policia }); if (m.via.oposta && Math.abs(m.lat) < 1.5 + W / 2) obst.push({ via: m.via.oposta, s: m.via.oposta.len - m.s, lat: -m.lat, len: L0, meia: W / 2, v: 0, gente: !!o.gente, policia: !!o.policia }); } },
    // o que a tela mostra de um motorista: gesto sem ofensa, olhar e pressa
    gesto(c){ return c.estado === 'batido' ? 'fora_do_carro' : c.distraido > 0 ? 'olha_celular' : c.tAtras > c.paciencia * .7 ? (c.pavio > .6 ? 'abre_os_bracos' : 'batuca_no_volante') : 'dirige'; } };
}
