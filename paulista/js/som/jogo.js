// O som novo dentro do jogo do Victor. Entra por campo/som/ligar-som.mjs, só com ?som=novo.
// Lê o que o jogo já tem (life.vehicles, life.peds, dirigir, U.rain, câmera) e diz ao som.js onde está cada coisa. Funciona com e sem a rua viva do Sistemas.
// Enquanto os arquivos não chegam, ou se algo der errado, quadro() devolve false e o jogo segue com o som de antes.
import { criaSom } from './som.js?v=70';
import { criaRua, criaChuva } from './rua-eventos.js?v=70';
import { criaCambio, paredeDaAvenida, leito } from './escuta.js?v=70';
import { XS } from './mapa.js?v=70';
import { mistura } from '../som_pneu.js?v=70';
import { criaQuebra, sintomas, passoDe } from './quebra.js?v=70';
import { criaVida } from './vida.js?v=70';

const lim = (x, a, b) => x < a ? a : x > b ? b : x, LONGE = 8e3, BASE = "som/";
// carros da biblioteca antiga: o mesmo som do carro nosso que os substitui
const ANTIGO = { 'fiat-uno': 'fiasco-um', 'vw-voyage': 'bate-volta', 'hyundai-hb20': '421', 'renault-logan': 'taruma', 'honda-civic': 'racha', 'toyota-corolla-cross': 'cruzado', 'hyundai-creta': 'treta' };
// sons que o teste cego reprovou e que têm um aprovado para o lugar
const TROCA = { 'buzina-caminhao': 'buzina-onibus', 'buzina-sedan-segura': 'buzina-popular-segura' };
// 26 carros rolando juntos viravam chiado: no jogo, o juiz deu 2,3 e 5,6 com o pneu cheio e 7,0 com um quarto dele
const PNEU = .35;
const PISO = ['calcada', 'calcada', 'concreto-tenis', 'concreto-sapato', 'concreto-sapato', 'concreto-sapato', 'piso-chinelo'];
const ONIBUS = { motor: 'onibus', cambio: 'pesado', afina: 1, vol: 1.7, buzina: 'onibus', y: .8, frente: -.3 }, MOTO = [{ motor: 'moto160', cambio: 'moto160', afina: 1, vol: 1.1, buzina: 'moto', y: .5 }, { motor: 'scooter', cambio: 'scooter', afina: 1, vol: 1.1, buzina: 'scooter', y: .5 }];
// o que precisa estar na memória antes de tocar pela primeira vez, na ordem de quem faz mais falta
const PRIMEIRO = ['passo-calcada', 'passo-concreto-tenis', 'passo-concreto-corrida', 'passo-concreto-sapato'], DEPOIS = ['passo-piso-chinelo', 'passo-poca', 'passo-grama', 'porta-abre', 'porta-fecha', 'impacto-lataria', 'batida-3', 'batida-4', 'batida-5', 'vidro', 'buzina-popular', 'buzina-hatch', 'buzina-sedan', 'buzina-moto', 'buzina-scooter', 'buzina-van', 'buzina-onibus', 'buzina-antiga', 'freio-a-ar', 'pneu-chiado', 'pneu-canto', 'pneu-travada', 'pneu-arrasto', 'cabine-asfalto', 'partida-dificil', 'partida-popular', 'impacto-corpo'], CHUVA = ['chuva-asfalto', 'chuva-poca', 'chuva-bueiro', 'chuva-guarda-chuva', 'chuva-lata', 'chuva-teto-carro', 'pneu-molhado', 'pneu-abs-molhado', 'cabine-molhado', 'trovao', 'trovao-perto'];
const vao = (x, z, y = 0) => Math.abs(x) < 35 && z > 17 && z < 47 && y < 8;

export function criaSomDoJogo({ AC, destino, voz, life, dirigir, camera, P, U, situacao, PARK = [-45, 118], vendedores = [], chaoEm = null, leve = false }){
  let som = null, rua = null, chuva = null, quebra = null, vida = null, fichas = {}, pronto = false, falhas = 0, tFalha = 0, morto = false, tAnt = 0, tPronto = 0, tLugar = 0, tLeito = 0, tPontos = 0, tFala = 0, lugarQuer = '', evAnt = null, atropAnt = 0, choveu = false;
  const S = { calando: false, erro: '', cont: { quadros: 0, passos: 0, buzinas: 0, batidas: 0, ms: 0 }, get pronto(){ return pronto && !morto; }, get som(){ return som; }, get motores(){ return M.size; }, get meu(){ return eu; }, get rua(){ return rua; }, get quebra(){ return quebra; }, get vida(){ return vida; }, saida: AC.createGain() }; S.saida.connect(destino);
  const M = new Map(), gente = new Map(), L = new Map(), O = { x: 0, y: 1.6, z: 0, fx: 0, fz: -1, vx: 0, vy: 0, vz: 0, dentro: false, isola: .3 };
  const alcance = leve ? 90 : 150, maxMot = leve ? 12 : 26, aberto = (x, z) => z > 0 ? vao(x, z) : x > PARK[0] && x < PARK[1];
  const parede = (ax, ay, az, bx, by, bz) => aberto(ax, az) && Math.abs(bz) < 23 || aberto(bx, bz) && Math.abs(az) < 23 || aberto(ax, az) && aberto(bx, bz) ? 0 : paredeDaAvenida(ax, ay, az, bx, by, bz);

  // ---------- carga: o som novo assume quando o leito da hora, o motor popular e os passos já chegaram; o resto desce depois, um grupo por vez
  (async () => { try {
    const [s, f] = await Promise.all([criaSom(AC, { base: BASE, destino: S.saida, parede, ...(leve ? { vozes: 36, motoresVivos: 4, hrtf: 4, memoriaMB: 120 } : {}) }), fetch(BASE + 'carros-som.json').then((r) => r.json())]); som = s; fichas = f; rua = criaRua(som, { semente: 1 + Math.floor(Math.random() * 9e4) }); chuva = criaChuva(som, []); quebra = criaQuebra(som, { dirigir, life, pisoEm: (x, z) => pisoEm() ? nomeDo(x, z) : '', rpmDe: (c) => c === dirigir.meu ? dirigir.estado && dirigir.estado.rpm : (M.get(c) || {}).rpm }); vida = criaVida(som, { vendedores, lugares: () => { const R = ruaViva(), l = R && R.cidade; if (!l) return []; const lad = l.rotina && l.rotina.ladeira && l.rotina.ladeira.portas || []; return [...(l.rotina && l.rotina.lugares || []), ...lad]; } }); som.fachadas([{ eixo: 'z', em: -23 }, { eixo: 'z', em: 23 }]);
    const q = situacao(); await Promise.all([...Object.keys(leito(q.h, q.dia, U.rain.value / .85, P.x, P.z)), ...PRIMEIRO, ...som.lista.filter((a) => a.motor === 'popular').map((a) => a.id)].map((k) => som.carrega(k)).concat(som.preparaMotor('popular')));
    if (!som.lista.length) throw new Error('lista vazia'); pronto = true;
    const passa = async (l) => { for (let i = 0; i < l.length; i += 3) await Promise.all(l.slice(i, i + 3).map((k) => som.carrega(k))); };
    if (U.rain.value > .05){ choveu = true; await passa(CHUVA); } for (const t of ['popular-cabine', 'onibus', 'gasto', 'turbo', 'moto160', 'scooter', 'seis']){ await som.preparaMotor(t); await passa(som.lista.filter((a) => a.motor === t).map((a) => a.id)); }
    await passa(DEPOIS); await rua.prepara(q.h, q.dia); for (const k of LUGAR.keys()){ som.preparaLugar(LUGAR.get(k)); await new Promise((r) => setTimeout(r, 400)); } S.completo = true;
  } catch (e){ morre(e); } })();
  function morre(e){ S.erro = String(e && e.message || e); console.warn('O som novo parou; volta o de antes:', e); morto = true; pronto = false; try { if (som) som.calaTudo(); } catch (_) {} }
  // ouvido nas vozes do jogo: enquanto alguém fala, a rua abaixa um pouco
  let ouve = null, onda = null; if (voz){ ouve = AC.createAnalyser(); ouve.fftSize = 512; onda = new Float32Array(512); voz.connect(ouve); }

  const LUGAR = new Map([['avenida', { tipo: 'avenida' }], ['vao', { tipo: 'garagem', largura: 30, altura: 8, nivel: -2, aberto: .4 }], ['rua', { tipo: 'rua' }], ['parque', { tipo: 'parque' }]]);
  const ondeEsta = (x, z, y) => y > 60 ? 'parque' : vao(x, z, y) ? 'vao' : z < -27 && x > PARK[0] && x < PARK[1] ? 'parque' : Math.abs(z) > 26 ? 'rua' : 'avenida';
  // laço preso a um nome: nasce quando precisa, some quando o volume zera
  function laco(k, ev, vol, p = {}){ let f = L.get(k); if (f && f.ev !== ev){ f.f.para(.15); L.delete(k); f = null; } if (vol < .012){ if (f){ f.f.para(.2); L.delete(k); } return; } if (!f) L.set(k, f = { ev, f: som.fonte(ev, { ...p, vol: 0 }) }); f.f.poe({ ...p, vol }); }
  const toca = (ev, p) => som.toca(TROCA[ev] || ev, p);

  const ruaViva = () => life.rua && life.rua.rua || null, idDe = (c) => { const f = c.ficha || c.simAntes, m = life.cars && life.cars.modelos && life.cars.modelos[c.model]; return f && fichas[f.modelo] ? f.modelo : m ? ANTIGO[m.id] || m.id : ''; };
  function fichaDe(c, i){ if (c.type === 3) return ONIBUS; if (c.type === 4) return MOTO[i * 7 % 10 < 7 ? 0 : 1]; const f = fichas[idDe(c)], pesado = c.len > 6; return { motor: f ? f.motor : 'popular', cambio: pesado ? 'pesado' : f ? f.motor : 'popular', afina: f && f.afina || 1, abafa: f && f.abafa, vol: f && f.vol || 1, buzina: pesado ? 'caminhao' : f && f.buzina || 'popular', tom: f && f.buzina_tom || 1, partida: f && f.partida || 'partida-popular', y: .55 }; }
  const rumo = (c) => c.fora ? [c.ux ?? c.dir, c.uz ?? 0] : [c.rux ?? c.dir, c.ruz ?? 0];

  // ---------- trânsito: cada carro do jogo com o motor, a marcha e a buzina dele
  const lista = [], largados = new Set(); function transito(dt, molha){
    lista.length = 0; largados.clear(); for (const m of dirigir.batidos) if (m.estado === 'largado' || m.c.mec && m.c.mec.efeito.apagado) largados.add(m.c); const V = life.vehicles, meu = dirigir.meu;
    for (let i = 0; i < V.length; i++){ const c = V[i]; if (c === meu || c.x > LONGE || largados.has(c) || c.semMotorista) continue; const dx = c.x - O.x, dz = c.z - O.z, d = dx * dx + dz * dz; if (d < alcance * alcance) lista.push(c), c.__d = d, c.__i = i; }
    lista.sort((a, b) => a.__d - b.__d); if (lista.length > maxMot) lista.length = maxMot; const vivos = new Set(lista);
    for (const [c, m] of M) if (!vivos.has(c)){ m.m && m.m.para(.4); if (m.s) m.s.para(.5); if (m.w) m.w.para(.3); M.delete(c); }
    let nw = 0; for (const c of lista){ const quem = c.ficha || c.simAntes || c.model; let m = M.get(c); if (m && m.quem !== quem){ m.m && m.m.para(.2); if (m.w) m.w.para(.2); if (m.s) m.s.para(.2); m = null; } if (!m){ const F = fichaDe(c, c.__i); M.set(c, m = { quem, F, cx: criaCambio(F.cambio), v: c.v, ac: 0, parou: c.v < .3, m: null, w: null, s: null }); }
      const v = Math.abs(c.v || 0), [ux, uz] = rumo(c), F = m.F, a = (v - m.v) / Math.max(dt, .004); m.ac += (lim(a, -6, 4) - m.ac) * Math.min(1, dt * 5); m.v = v; const g = m.cx.passo(dt, v, Math.max(0, m.ac)), fr = c.len * (F.frente ?? .3), x = c.x + ux * fr, z = c.z + uz * fr, vx = ux * c.v, vz = uz * c.v;
      if (!(F.motor === 'eletrico' && v < .3)){ if (!m.m) m.m = som.motor(F.motor, { semente: c.__i + 1, afina: F.afina, abafa: F.abafa, pesoPneu: PNEU }); m.rpm = g.rpm; m.m.poe({ x, y: F.y, z, vx, vz, rpm: g.rpm, carga: g.carga, vol: F.vol, falha: morre4(c.mec) }); } else if (m.m){ m.m.para(.3); m.m = null; }
      if (molha > .15 && v > 1 && nw < (leve ? 5 : 10)){ nw++; if (!m.w) m.w = som.fonte('pneu-molhado', { x, y: .2, z, vol: 0 }); m.w.poe({ x: c.x, z: c.z, vx, vz, vol: lim(v / 15, 0, 1) * .7 * Math.min(1, molha * 1.6), tom: .82 + lim(v / 40, 0, .35) }); } else if (m.w){ m.w.para(.3); m.w = null; }
      if (c.sirene){ if (!m.s) m.s = som.fonte('sirene-uivo', { x, y: 1.6, z }); m.s.poe({ x, z, vx, vz }); } else if (m.s){ m.s.para(.5); m.s = null; }
      if (v > 2) m.parou = false; else if (v < .3 && !m.parou){ m.parou = true; if (c.type === 3 && c.__d < 4900) toca('freio-a-ar', { x: c.x, y: .5, z: c.z }); } } }

  // ---------- gente: o passo soa no instante em que o pé bate
  function passos(dt, molha){ const N = Math.min(life.peds.length, life.pessoasNaRua || life.peds.length), R2 = leve ? 200 : 576; for (let i = 0; i < N; i++){ const p = life.peds[i], dx = p.x - O.x, dz = p.z - O.z, d = dx * dx + dz * dz; let g = gente.get(p); if (d > R2){ if (g) gente.delete(p); continue; } if (!g){ gente.set(p, g = { x: p.x, z: p.z, anda: i * .37 % .7, pe: 1, piso: PISO[i * 5 % 7], peso: .45 + (i * 13 % 10) * .035 }); continue; }
      const ax = p.x - g.x, az = p.z - g.z, a = Math.hypot(ax, az); g.x = p.x; g.z = p.z; if (a > 1 || a < 1e-4 || p.caiT > 0) continue; const v = a / Math.max(dt, .004), q = lim(.42 + v * .23, .5, 1.25); g.anda += a; if (g.anda < q) continue; g.anda %= q; g.pe *= -1; S.cont.passos++;
      toca('passo-' + piso(p.x, p.z, v > 2.6, molha, g.piso), { x: p.x - az / a * .1 * g.pe, y: .03, z: p.z + ax / a * .1 * g.pe, vol: g.peso * (p.crianca ? .6 : 1), tom: p.crianca ? 1.15 : 1 }); if (d < 36) porCima(p.x, p.z, { x: p.x, y: .03, z: p.z, vol: g.peso }); } }
  // chão de cada ponto: window.__pisoEm (Física), se existir; senão o mapa da Obra, que devolve { fisica: nome }
  const pisoEm = () => typeof window !== 'undefined' && window.__pisoEm || chaoEm;
  const piso = (x, z, corre, molha, base) => pisoEm() && !corre && !(molha > .25 && Math.random() < .2) ? passoDe(nomeDo(x, z))[0] : z < -24.6 && x > PARK[0] && x < PARK[1] ? 'grama' : molha > .25 && !vao(x, z) && Math.random() < .2 ? 'poca' : corre ? 'concreto-corrida' : base;
  const nomeDo = (x, z) => { const q = pisoEm()(x, z); if (!q) return z < -24.6 && x > PARK[0] && x < PARK[1] ? 'grama' : Math.abs(z) < 13.9 && Math.abs(x) < 1e4 ? 'asfalto' : 'calcada'; return q.fisica || (q.piso ? q.piso + (q.sobre ? q.sobre + '7' : '') : q); }, porCima = (x, z, p) => { if (!pisoEm()) return; const c = passoDe(nomeDo(x, z))[1]; if (c) toca('passo-' + c, { ...p, vol: (p.vol || 1) * .7 }); };
  const pe = { x: 0, z: 0, anda: 0, l: 1 }; function meusPassos(dt, molha, aPe){ const ax = P.x - pe.x, az = P.z - pe.z, a = Math.hypot(ax, az); pe.x = P.x; pe.z = P.z; if (!aPe || a > 1.5 || a < 1e-4) return; const v = a / Math.max(dt, .004), q = lim(.42 + v * .23, .5, 1.35); pe.anda += a; if (pe.anda < q) return; pe.anda %= q; pe.l *= -1; S.cont.meus = (S.cont.meus || 0) + 1;
    toca('passo-' + piso(P.x, P.z, v > 3, molha, vao(P.x, P.z) ? 'concreto-tenis' : 'calcada'), { x: P.x - az / a * .1 * pe.l, y: P.y - 1.55, z: P.z + ax / a * .1 * pe.l, vol: v > 3 ? .85 : .6, meu: true }); porCima(P.x, P.z, { x: P.x, y: P.y - 1.55, z: P.z, vol: .8, meu: true }); }

  // ---------- meu carro
  let eu = null, dentroAnt = false, apagou = false, ultCarro = null; function meuCarro(dt, molha, chove){ const c = dirigir.meu, e = dirigir.estado, no = dirigir.dirigindo && c && e, mec = c && c.mec && c.mec.efeito, banco = !!dirigir.noBanco;
    if (no && !dentroAnt){ const F = fichaDe(c, 0); toca('porta-abre', { x: c.x, y: .9, z: c.z, meu: true, vol: .8, validade: 1 }); toca('porta-fecha', { x: c.x, y: .9, z: c.z, meu: true, vol: .8, atraso: .85, validade: 1.5 }); if (ultCarro === c) toca(F.partida, { x: c.x, y: .7, z: c.z, meu: true, atraso: 1.1, validade: 2 }); ultCarro = c; }
    if (!no && dentroAnt && ultCarro){ toca('porta-abre', { x: ultCarro.x, y: .9, z: ultCarro.z, vol: .8, validade: 1 }); toca('porta-fecha', { x: ultCarro.x, y: .9, z: ultCarro.z, vol: .8, atraso: .9, validade: 1.5 }); } dentroAnt = !!no;
    const vivo = no && !(mec && mec.apagado); if (no && apagou && !mec.apagado) toca('partida-dificil', { x: c.x, y: .7, z: c.z, meu: true, validade: 1 }); apagou = !!(mec && mec.apagado);
    const F = vivo ? fichaDe(c, 0) : null, tipo = F && (banco && F.motor === 'popular' ? 'popular-cabine' : F.motor), chave = F ? tipo + banco + idDe(c) : ''; if (eu && eu.chave !== chave){ eu.m.para(.12); eu = null; }
    if (F && !eu) eu = { chave, tipo, m: som.motor(tipo, { meu: true, semente: 4, afina: F.afina, abafa: banco && tipo !== 'popular-cabine' ? 2600 : F.abafa, pneu: !banco }) };
    if (!c || !e){ for (const k of LACOS) laco(k, k, 0); return; } const ux = c.ux ?? 1, uz = c.uz ?? 0, v = Math.abs(c.v || 0), px = { x: c.x + ux * 1.1, y: .6, z: c.z + uz * 1.1, vx: ux * c.v, vz: uz * c.v };
    if (eu){ const falha = morre4(c.mec); eu.rpm = e.rpm; eu.m.poe({ ...px, rpm: e.rpm, carga: Math.min(1, Math.abs(e.pedal || 0)), falha, vol: F.vol, cabine: banco }); }
    // pneu: seis pesos vindos da física de cada roda (som_pneu.js, recado da Física)
    const R = e.rodas, f = dirigir.fisSom || {}, abs = !!f.absAtivo, d = mistura(R.map((r, i) => ({ esc: r.esc, der: r.der, chao: r.chao, desliza: r.esc * v + Math.abs(Math.sin(r.der / 57.3) * c.v), carga: f.carga && f.F ? f.carga[i] * 4 / (9.81 * f.F.massa) || 1 : 1 })), { v, molhado: molha, abs }), q = { x: c.x, y: .15, z: c.z, vx: px.vx, vz: px.vz, tom: d.tom, meu: true }, g = d.g;
    laco('pneu-chiado', 'pneu-chiado', g.chiado * .7, q); laco('pneu-canto', 'pneu-canto', g.canto, q); laco('pneu-travada', 'pneu-travada', abs ? 0 : g.travada, q); laco('pneu-arrasto', 'pneu-arrasto', g.arrasto, q); laco('pneu-abs', molha > .4 ? 'pneu-abs-molhado' : 'pneu-abs-seco', abs ? Math.max(g.travada, .4) : 0, { ...q, tom: 1 }); laco('pneu-agua', 'pneu-molhado', g.agua * .8, { ...q, tom: .9 + v / 90 });
    const cv = banco ? lim(v / 25, 0, 1) : 0, cb = { dois: true, bus: 'cabine', meu: true, tom: .85 + .3 * lim(v / 30, 0, 1) }; laco('cabine', molha > .35 ? 'cabine-molhado' : 'cabine-asfalto', Math.pow(cv, 1.2) * .8, cb); laco('teto', 'chuva-teto-carro', banco && !vao(c.x, c.z) ? Math.pow(lim(chove, 0, 1), .8) * .6 : 0, { dois: true, bus: 'cabine', meu: true });
    laco('raspa', 'metal-arrasta', lim(dirigir.pecas && dirigir.pecas.raspando || 0, 0, 1) * .5, { ...q, tom: .85 + lim(v / 60, 0, .3) }); }
  const LACOS = ['pneu-chiado', 'pneu-canto', 'pneu-travada', 'pneu-arrasto', 'pneu-abs', 'pneu-agua', 'cabine', 'teto', 'raspa'];

  // ---------- batida, lata, vidro e buzina de quem foi atingido: a mesma fila que o jogo já enchia
  let tLata = 0; const seguras = []; function fila(dt){ const q = dirigir.sons; if (q) for (const s of q.splice(0, 8)){ const p = { x: s.x, y: .6, z: s.z }; S.cont.batidas++; if (quebra.fila(s)) continue;
      if (s.tipo === 'buzina'){ const f = som.fonte(Math.random() < .5 ? 'buzina-popular-segura' : 'buzina-hatch-segura', { ...p, vol: .8 }); seguras.push({ f, t: s.f || .7 }); }
      else if (s.tipo === 'vidro') toca('vidro', { ...p, vol: .6 + .4 * lim(s.f || .5, 0, 1) }); else if (s.tipo === 'batida'){ const f = lim(s.f / 9, .08, 1); if (f < .22) toca('impacto-lataria', { ...p, forca: f * 2 }); else toca(f < .5 ? 'batida-3' : f < .78 ? 'batida-4' : 'batida-5', { ...p, vol: .45 + .55 * f, validade: .6 }); }
      else if (tLata <= 0){ tLata = .07; toca('impacto-lataria', { ...p, forca: lim(s.f || .4, 0, 1), vol: .55 }); } }
    tLata -= dt; for (let i = seguras.length; i--;) if ((seguras[i].t -= dt) <= 0){ seguras[i].f.para(.05); seguras.splice(i, 1); }
    const n = life.atropelados || 0; if (n > atropAnt){ const c = dirigir.meu; if (c) toca('impacto-corpo', { x: c.x + (c.ux || 0) * 2, y: .8, z: c.z + (c.uz || 0) * 2 }); } atropAnt = n; }
  // buzina, batida e tiro que a rua viva do Sistemas avisa
  function avisos(){ const R = ruaViva(); if (!R || !R.eventos || R.eventos === evAnt) return; evAnt = R.eventos; for (const e of evAnt){ if (Math.hypot(e.x - O.x, e.z - O.z) > 350) continue; const p = { x: e.x, y: .7, z: e.z };
      if (e.tipo === 'buzina'){ const c = life.rua.vagaDe && life.rua.vagaDe(e.id), m = c && M.get(c), F = m ? m.F : c ? fichaDe(c, 0) : null; S.cont.buzinas++; toca('buzina-' + (F ? F.buzina : 'popular'), { ...p, vol: .5 + .5 * (e.f ?? .6), tom: F && F.tom || 1 }); }
      else if (e.tipo === 'batida'){ const f = lim((e.dv || 0) / 14, 0, 1); f < .2 ? toca('impacto-lataria', { ...p, forca: f * 2.5 }) : toca(f < .5 ? 'batida-3' : f < .78 ? 'batida-4' : 'batida-5', { ...p, vol: .5 + .5 * f }); } else if (e.tipo === 'policial_atira'){ som.tiro('pistola', { ...p, y: 1.4 }); vida.susto(e.x, e.z, 90); } else vida.aviso(e); } }

  // ---------- chuva em cada superfície. Poça e bueiro: posições estimadas ao longo da guia; carro parado e guarda-sol de ambulante vêm do jogo
  const guia = []; for (let x = -300; x < 960; x += 9){ const s = x % 2 ? 1 : -1; guia.push({ tipo: Math.round(x / 9) % 4 === 0 ? 'bueiro' : 'poca', x: x + (x * 7.7 % 4), y: .05, z: s * 13.7 }); } const parado = new WeakMap();
  function pontos(){ const l = guia.filter((p) => Math.abs(p.x - O.x) < 20); for (const v of vendedores) if (Math.abs(v[0] - O.x) < 20){ let p = parado.get(v); if (!p) parado.set(v, p = { tipo: 'toldo', x: v[0], y: 2.2, z: v[1] }); l.push(p); } for (const c of lista) if (c.__d < 256 && Math.abs(c.v) < .3 && c.type !== 4){ let p = parado.get(c); if (!p || Math.hypot(p.x - c.x, p.z - c.z) > .5) parado.set(c, p = { tipo: 'carro', x: c.x, y: 1.4, z: c.z }); l.push(p); } chuva.pontos = l; }

  // um cilindro morto já vale .5 na conta do Dano, e no ouvido um morto é uma explosão inteira a menos em cada quatro
  function morre4(m){ return m ? Math.min(1, sintomas(m).cilindro * 1.8) : 0; }
  S.quadro = ({ fly = false } = {}) => { if (!pronto || morto) return false; const t0 = performance.now(); try {
    if (AC.state !== 'running'){ tAnt = 0; return true; } const dt = tAnt ? lim((t0 - tAnt) / 1000, .001, .1) : .016; tAnt = t0; if (!tPronto){ tPronto = t0; atropAnt = life.atropelados || 0; } S.calando = t0 - tPronto < 1500; S.cont.quadros++;
    const e = camera.matrixWorld.elements, n = Math.hypot(e[8], e[10]) || 1, cp = camera.position, vx = (cp.x - O.x) / dt, vy = (cp.y - O.y) / dt, vz = (cp.z - O.z) / dt, k = Math.min(1, dt * 10), salto = Math.hypot(vx, vz) > 90; O.vx = salto ? 0 : O.vx + (vx - O.vx) * k; O.vy = salto ? 0 : O.vy + (vy - O.vy) * k; O.vz = salto ? 0 : O.vz + (vz - O.vz) * k; O.x = cp.x; O.y = cp.y; O.z = cp.z; O.fx = -e[8] / n; O.fz = -e[10] / n; O.dentro = !!dirigir.noBanco; O.isola = O.dentro && dirigir.meu && dirigir.meu.type === 2 ? .8 : .3; O.aberto = O.dentro && quebra.aberto || 0; som.ouvinte(O);
    const q = situacao(), chove = lim(U.rain.value / .85, 0, 1), molha = lim(Math.max(chove, U.wet.value), 0, 1); if (chove > .05 && !choveu){ choveu = true; CHUVA.forEach((c) => som.carrega(c)); }
    if ((tLugar -= dt) <= 0){ tLugar = .5; const l = ondeEsta(O.x, O.z, O.y); if (l === lugarQuer) som.lugar(LUGAR.get(l)); lugarQuer = l; som.fachadas(l === 'avenida' ? [{ eixo: 'z', em: -23 }, { eixo: 'z', em: 23 }] : null); }
    if ((tLeito -= dt) <= 0){ tLeito = 1; const l = leito(q.h, q.dia, chove, O.x, O.z), alto = 1 / (1 + Math.max(0, O.y - 20) / 60), coberto = vao(O.x, O.z, O.y) ? .5 : 1; delete l['parque-folhas']; if (O.z > 24 && Math.abs(O.x - 571) < 45 && l['paulista-noite']){ const k = lim((O.z - 24) / 30, 0, 1); l['augusta-noite'] = l['paulista-noite'] * k * 1.1; l['paulista-noite'] *= 1 - k; } for (const c in l) l[c] *= alto * coberto; som.ambiente(l); }
    transito(dt, molha); passos(dt, molha); meusPassos(dt, molha, !fly && !dirigir.dirigindo); meuCarro(dt, lim(U.wet.value, 0, 1), chove); quebra.aberto = quebra.quadro(dt, O, { banco: O.dentro }).aberto; fila(dt); avisos(); vida.quadro(dt, O, { hora: q.h, dia: q.dia, chuva: chove, v: Math.hypot(O.vx, O.vz) });
    rua.quadro(dt, { x: O.x, z: O.z }, { hora: q.h, dia: q.dia, chuva: chove }); if ((tPontos -= dt) <= 0){ tPontos = 1; pontos(); } chuva.quadro({ x: O.x, z: O.z }, O.dentro || O.y > 12 ? 0 : chove);
    if (ouve && (tFala -= dt) <= 0){ tFala = .15; ouve.getFloatTimeDomainData(onda); let r = 0; for (let i = 0; i < 512; i++) r += onda[i] * onda[i]; if (Math.sqrt(r / 512) > .02) som.falando(.35); }
    som.quadro(dt); falhas = 0; const m = performance.now() - t0; S.cont.ms += (m - S.cont.ms) * .05; return true; } catch (e){ if (!falhas) tFalha = t0; if (++falhas > 20 || falhas > 2 && t0 - tFalha > 1500) morre(e); /* por quadro ou por tempo: máquina lenta não pode ficar muda */ else if (falhas === 1) console.warn('Som novo, um quadro falhou:', e); return pronto; } };
  // raio: atraso é o tempo entre o clarão e agora; o som anda a 343 m/s, então ele diz a que distância caiu
  S.trovao = (atraso = 2) => { if (!pronto || morto) return false; const d = lim(atraso, .5, 4) * 343, a = Math.random() * 6.283; som.toca(d < 520 ? 'trovao-perto' : 'trovao', { x: O.x + Math.cos(a) * d, y: 260, z: O.z + Math.sin(a) * d, semAtraso: true, semParede: true, validade: 4 }); return true; };
  S.tiro = (arma, p) => pronto && !morto ? (som.tiro(arma, p), vida.susto(p && p.x !== undefined ? p.x : O.x, p && p.z !== undefined ? p.z : O.z, 90), true) : false;      // para as armas da missão
  return S; }
