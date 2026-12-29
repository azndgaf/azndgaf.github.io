// A porta: estado do dia, bolinha, abrir, mixa e arrombar. Sem tela, sem Math.random. Parte de invasao.js: a casa é quem ouve, acorda, late e liga.
// CRIANÇA em casa: sem bolinha para quem não é da casa, e nada na porta responde. Se uma chega no meio, tudo para.
// O perfil do lugar muda tranca e chance. Nunca muda quem é suspeito: aqui não entra aparência de ninguém.
import { criaSorte, lim } from '../base.js';
import { criaMixa, PONTO, aprende } from './mixa.js';

export const VISTA = { some: 2.8, bolinha: 2.5, opcoes: 1, fechaOpcoes: 1.2, cone: .82, coneSai: .70 };      // metros da maçaneta; cosseno do olhar
export const PARTIDA = { trancada: .80, fechada: .14, encostada: .06 };
// perfil: pontos somados ao "trancada" e peso das trancas comum, reforçada, multiponto
export const PERFIL = { rico: { pontos: .08, trancas: [.05, .35, .60] }, medio: { pontos: 0, trancas: [.50, .40, .10] }, popular: { pontos: -.12, trancas: [.80, .18, .02] } };
export const LUGAR = { casa: 0, apartamento: 0, portaria: 0, vila: -.08, cortico: -.18 }, PORTEIRO = .04, MADRUGADA = .10;
// arrombar: golpes que a porta aguenta e raio do barulho de cada golpe, em m. Aço e portão não cedem
export const ARROMBA = { 1: { golpes: [2, 4], raio: 16 }, 2: { golpes: [4, 7], raio: 19 }, 3: { golpes: [8, 12], raio: 22 } }, CADENCIA = 1.4, CEDE = { madeira: true, aco: false, portao: false };
export const BARULHO = { abre: 1.5, macaneta: 3.5, quebraMixa: 3 }, CONSERTO = [2, 4];      // dias até o dono consertar
const VIRA = 6;      // o dia da porta vira às 6h: quem está na porta à meia-noite não vê o estado mudar

export function chanceTrancada({ perfil = 'medio', lugar = 'casa', porteiro = false, hora = 12 }){ return lim(PARTIDA.trancada + PERFIL[perfil].pontos + (LUGAR[lugar] || 0) + (porteiro ? PORTEIRO : 0) + (hora < 5 ? MADRUGADA : 0), .2, .93); }

export function criaPorta({ id, semente = 1, perfil = 'medio', lugar = 'casa', material = 'madeira', porteiro = false, tranca, casa = null, x = 0, y = 1, z = 0, guardado = null } = {}){
  const fixo = criaSorte(semente * 7 + 1); { const [a, b, c] = PERFIL[perfil].trancas; tranca = casa ? casa.tranca : tranca ?? fixo.peso([[1, a], [2, b], [3, c]]); } const aguenta = fixo.int(...ARROMBA[tranca].golpes);
  let S = guardado ? { ...guardado } : { dia: null, estado: null, tentou: false, golpes: 0, quebradaAte: null, visto: false }, hora = 12, dia = 1, diaP = 1, vendo = false, aberto = false, mx = null, quem = null, bolsoDe = null, golpeEm = 0, pedacos = 0, foi = []; const poe = (e) => foi.push({ porta: id, x, z, ...e }), r = criaSorte(semente * 101 + 7);
  const crianca = () => !!casa && casa.quem().some((q) => q.m.crianca), daCasa = (a) => { if (!casa) return false; const e = casa.entradas(a); return e.chave.ok || e.convite.ok; };
  // sorteia na primeira vez que alguém precisa saber, e guarda até as 6h do outro dia
  function estado(){ if (S.quebradaAte !== null){ if (diaP < S.quebradaAte) return 'quebrada'; S.quebradaAte = null; S.golpes = 0; S.dia = null; poe({ tipo: 'porta_consertada' }); }
    if (S.dia !== diaP){ const s = criaSorte(semente * 1013 + diaP * 7919), t = chanceTrancada({ perfil, lugar, porteiro, hora }), u = s(); S = { ...S, dia: diaP, tentou: false, visto: false, estado: u < t ? 'trancada' : u < t + (1 - t) * .7 ? 'fechada' : 'encostada' }; mx = null; } return S.estado; }
  const solta = () => { if (casa) casa.para(); quem = null; }, ruido = (raio, forte) => { if (casa) casa.barulhoNaPorta(raio, forte); poe({ tipo: 'som_da_porta', raio }); };
  const pode = (a) => daCasa(a) || !crianca();
  function abriu(a, como, forcou = 0){ S.estado = como === 'arrombou' ? S.estado : 'aberta'; if (casa){ if (daCasa(a)){ casa.para(); } else if (!casa.entrou(a, forcou)) return { ok: false, motivo: 'nao' }; } poe({ tipo: 'porta_abre', como }); return { ok: true, como }; }
  const P = { id, x, y, z, tranca, material, lugar, perfil, get estado(){ return estado(); }, get mixa(){ return mx; }, get marcada(){ return S.golpes > 0; }, get pedacos(){ return pedacos; },
    relogio(h, d){ hora = h; dia = d; diaP = h < VIRA ? d - 1 : d; if (casa) casa.relogio(h, ((d % 7) + 7) % 7); },
    // j: { id, x, z, ox, oz (para onde olha, no chão), ve (nada na frente) }. bolso: criaBolso(). Devolve o que a tela mostra, e só isso
    olha(j, bolso = null){ const dx = x - j.x, dz = z - j.z, d = Math.hypot(dx, dz), c = d < .05 ? 1 : (dx * j.ox + dz * j.oz) / d, some = { bolinha: 0, opcoes: [] }; if (j.ve === false || !pode(j.id)){ vendo = aberto = false; return some; } const e = estado();
      vendo = d < (vendo ? VISTA.some : VISTA.bolinha) && c > (vendo ? VISTA.coneSai : VISTA.cone); aberto = vendo && d < (aberto ? VISTA.fechaOpcoes : VISTA.opcoes); if (!vendo) return some;
      const o = []; if (aberto){ if (e === 'aberta' || e === 'quebrada') o.push('entrar'); else { o.push('abrir'); if (e === 'trancada' && S.tentou && !daCasa(j.id)){ if (bolso && bolso.mixas > 0) o.push('mixa'); if (CEDE[material]) o.push('arrombar'); } } } return { bolinha: lim((VISTA.some - d) / .4, 0, 1), opcoes: o }; },
    abrir(a){ if (!pode(a)) return { ok: false, motivo: 'nao' }; const e = estado(); if (casa && !daCasa(a)) casa.mexe(a); quem = a; if (e === 'trancada' && !daCasa(a)){ S.tentou = true; ruido(BARULHO.macaneta); return { ok: false, motivo: 'trancada' }; } ruido(e === 'encostada' ? 0 : BARULHO.abre); return abriu(a, daCasa(a) ? 'da_casa' : e); },
    // ---- mixa
    comecaMixa(a, bolso){ if (!pode(a) || estado() !== 'trancada' || !S.tentou) return { ok: false, motivo: 'nao' }; if (!bolso || bolso.mixas < 1) return { ok: false, motivo: 'sem_mixa' }; if (casa) casa.mexe(a); quem = a; bolsoDe = bolso; mx = mx || criaMixa({ semente: semente * 1013 + S.dia * 7919, tranca, habilidade: bolso.habilidade }); return { ok: true, mixa: mx }; },
    // quebrou de cansada: sai do bolso aqui mesmo, sem esperar o jogador forçar
    gira(dt, quer, chuva = 0){ if (!mx || quem === null || (bolsoDe && bolsoDe.mixas < 1)) return { clique: 0, vibra: 0, bate: false, livre: false, soltou: false, quebrou: false }; const s = { ...mx.gira(dt, quer, chuva) }; if (s.quebrou && bolsoDe && pode(quem)) resolve(quem, bolsoDe, 'quebrou'); return s; },
    forcaMixa(a, bolso){ if (!mx || quem !== a || !pode(a)) return { ok: false, motivo: 'nao' }; const q = mx.forca(); return resolve(a, bolso, q); },
    // acessibilidade: sem giro, chance fixa. A mesma conta de erros e o mesmo gasto
    mixaAutomatica(a, bolso){ const c = P.comecaMixa(a, bolso); if (!c.ok) return c; const T = PONTO[tranca], deu = r() < lim(T.auto * (1 + .4 * bolso.habilidade), 0, .8); autoErros = deu ? 0 : autoErros + 1; const q = deu ? 'abriu' : autoErros >= T.erros ? 'quebrou' : 'entortou'; if (q === 'quebrou') autoErros = 0; return { ...resolve(a, bolso, q), seg: T.autoSeg }; },
    // ---- arrombar: um golpe por vez, a cada 1,4 s. chuva abafa um pouco. O estrago fica guardado na porta
    golpe(a, { chuva = 0, forca = 1 } = {}){ if (!pode(a) || estado() !== 'trancada') return { ok: false, motivo: 'nao' }; if (!CEDE[material]) return { ok: false, motivo: 'nao_cede' }; if (golpeEm > 0) return { ok: false, motivo: 'espera' }; golpeEm = CADENCIA; quem = a; if (casa) casa.mexe(a); S.golpes += forca; ruido(ARROMBA[tranca].raio * (1 - .3 * chuva), true);
      if (S.golpes < aguenta) return { ok: false, motivo: 'aguentou', racha: lim(S.golpes / aguenta, 0, 1) }; S.quebradaAte = diaP + r.int(...CONSERTO); poe({ tipo: 'porta_quebra' }); return abriu(a, 'arrombou', ARROMBA[tranca].raio); },
    larga: solta,
    // quem passa na rua e vê a porta arrebentada. Uma pessoa liga, no máximo, por porta
    passanteVe(){ if (S.quebradaAte === null || S.visto || r() > .12) return false; S.visto = true; poe({ tipo: 'passante_ve', em: Math.round(r.entre(20, 90)), crimeTipo: 'invasao', viu: false }); return true; },
    fecha(){ if (estado() === 'aberta') S.estado = 'fechada'; },
    passo(dt, j){ golpeEm = Math.max(0, golpeEm - dt); if (quem !== null && !pode(quem)){ mx = null; solta(); poe({ tipo: 'para_tudo' }); } if (casa) casa.passo(dt, j); },
    le(){ const l = casa ? [...foi, ...casa.le()] : foi; foi = []; return l; }, salva: () => ({ ...S }) };
  let autoErros = 0;
  function resolve(a, bolso, q){ if (q === 'abriu'){ aprende(bolso, tranca, true); mx = null; return abriu(a, 'mixa'); } if (q === 'quebrou'){ bolso.mixas--; pedacos++; aprende(bolso, tranca, false); ruido(BARULHO.quebraMixa); poe({ tipo: 'mixa_quebra' }); if (mx) mx.novaMixa(); return { ok: false, motivo: 'quebrou', restam: bolso.mixas }; } return { ok: false, motivo: 'entortou' }; }
  return P; }
