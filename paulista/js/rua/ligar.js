// A rua viva numa chamada só. Leia LIGAR.md. Sem Three e sem DOM: devolve listas prontas para desenhar.
import { criaCidade } from './cidade.js?v=71';
import { criaCiclovia, ritmo, TRECHO } from './ritmo.js?v=71';
import { sinal } from './mapa.js?v=71';
import { luzDaHora } from './base.js?v=71';
export { TRECHO };

// parede simples, para quando o jogo ainda não tem a dele: cada quarteirão é cheio, só se enxerga ao longo da rua, da avenida e do vão do MASP
export function quadras(mapa, vao = [-37, 37]){ const xs = [...new Set(mapa.vias.filter((v) => v.id.startsWith('x')).map((v) => v.de.x))], cheio = (x, z) => { const a = Math.abs(z); if (a < 25 || a > 142) return false; if (z > 0 && x > vao[0] && x < vao[1] && z < 70) return false; for (const q of xs) if (Math.abs(x - q) < 9) return false; return true; };
  return (ax, az, bx, bz) => { if (Math.abs(az) < 25 && Math.abs(bz) < 25) return false; const n = Math.ceil(Math.hypot(bx - ax, bz - az) / 3); for (let i = 1; i < n; i++) if (cheio(ax + (bx - ax) * i / n, az + (bz - az) * i / n)) return true; return false; }; }

const TIPO = ['hatch', 'seda', 'suv', 'onibus', 'moto', 'picape', 'furgao', 'cupe', 'caminhao'];
export function ligaRua({ catalogo, extras = [], semente = 1, hora = 18.3, dia = 3, trecho = TRECHO, maxCarros = 260, maxPessoas = 450, parte = 1, minutosPorHora = 2, parados = .5, cheia = 1, patrulhas = 4, frota = null, augusta = null }){
  const cid = criaCidade({ catalogo, extras, semente, trecho, maxCarros, maxPessoas, parte, parados, cheia, patrulhas, frota, augusta }), ciclo = criaCiclovia({ semente, x0: trecho.x0, x1: trecho.x1, parte }), LC = [], LP = [], LB = [], S = { t: 0, hora, dia, carros: LC, pessoas: LP, bicis: LB, eventos: [], sinal: { avenida: 'verde', transversal: 'vermelho' }, policia: { nivel: 0 }, jogador: cid.jogador, ms: 0 };
  const alt = new Map([...catalogo, ...extras].filter((c) => c.medidas_mm).map((c) => [c.id, c.medidas_mm.altura / 1000])); const parede = quadras(cid.mapa); let t = 0; cid.povoa({ hora, dia });
  // as listas e os objetos são sempre os mesmos: nada é criado por quadro. Quem quiser guardar, copie
  const vaga = (l, i) => l[i] || (l[i] = {});
  // só monta quando alguém lê: o jogo desenha direto da regra e não paga por estas listas
  let velho = true; const lista = (l) => ({ enumerable: true, get(){ if (velho) monta(); return l; } }); Object.defineProperties(S, { carros: lista(LC), pessoas: lista(LP), bicis: lista(LB) });
  function monta(){ velho = false; let n = 0;
    for (const c of cid.transito.veics){ if (c.fora) continue; const o = vaga(LC, n++); o.id = c.id; o.modelo = c.carro.modelo || c.carro.id; o.tipo = c.carro.tipo; o.forma = TIPO[c.carro.tipo] || 'seda'; o.cor = c.carro.cor; o.placa = c.carro.placa; o.x = c.x; o.z = c.z; o.rumo = Math.atan2(c.ux, c.uz); o.v = c.v; o.len = c.len; o.larg = c.larg; o.alt = alt.get(o.modelo) || (c.moto ? 1.15 : 1.45); o.freio = c.freio; o.pisca = c.pisca; o.sirene = c.sirene; o.batido = c.estado === 'batido'; o.servico = c.servico; o.gente = c.gente; o.podeTomar = !c.servico && !c.onibus && !c.carro.crianca && c.v < 1; }
    LC.length = n; n = 0;
    const poe = (p, policial) => { const o = vaga(LP, n++); o.id = p.id; o.x = p.x; o.z = p.z; o.rumo = Math.atan2(p.ux, p.uz); o.v = p.v || 0; o.altura = (p.aparencia && p.aparencia.pessoa ? p.aparencia.pessoa.altura : p.aparencia && p.aparencia.altura) || (p.crianca ? 1.2 : 1.7); o.crianca = !!p.crianca; o.idoso = !!p.idoso; o.policial = policial; o.estado = p.desacordado ? 'caido' : p.reacao || p.estado; o.guarda = !!p.guarda; o.pose = p.estado === 'fica' ? p.pose || null : null; o.gesto = p.gesto ? p.gesto.nome : null; o.olha = p.gesto && p.gesto.x !== undefined ? p.gesto : null; o.celular = p.cel || null; o.aparencia = p.aparencia; o.calcada = Math.abs(p.z) > 14.4; };
    for (const p of cid.rotina.pessoas) poe(p, false); for (const p of cid.policia.aPe()) poe(p, true); LP.length = n; n = 0;
    for (const b of ciclo.bicis){ const o = vaga(LB, n++); o.id = b.id; o.x = b.x; o.z = b.z; o.rumo = Math.atan2(b.ux, b.uz); o.v = b.v; o.entrega = b.entrega; } LB.length = n;
  }
  function marca(){ velho = true; S.sinal.avenida = sinal(t, 0); S.sinal.transversal = sinal(t, 1); S.policia = cid.policia.tela('eu'); }
  marca();
  return Object.assign(S, { cidade: cid, parede,
    // dt: segundos desde o quadro anterior. amb: { hora, dia, chuva } do jogo; sem hora, o relógio daqui anda sozinho
    passo(dt, amb = {}){ const a = performance.now(); dt = Math.min(dt, .25); if (amb.hora !== undefined) S.hora = amb.hora; else if ((S.hora += dt / 60 / minutosPorHora) >= 24){ S.hora -= 24; S.dia = (S.dia + 1) % 7; } if (amb.dia !== undefined) S.dia = amb.dia; const chuva = amb.chuva || 0, n = Math.max(1, Math.ceil(dt / .05)), h = dt / n;
      if (amb.t !== undefined) t = amb.t - dt;      // o relógio do sinal é o do jogo
      for (let i = 0; i < n; i++){ t += h; cid.passo(h, { t, hora: S.hora, dia: S.dia, chuva, luz: luzDaHora(S.hora), cega: amb.cega || parede, caminho: amb.caminho, obst: amb.obst, foco: amb.foco || cid.jogador, foco2: amb.foco2 }); ciclo.passo(h, { h: S.hora, dia: S.dia, t, chuva }); } S.t = t; marca(); S.eventos = cid.eventos(); S.ms = performance.now() - a; return S; },
    // depois de um corte de tempo (prisão, hospital, viagem): a rua daquela hora
    pula(h, d){ S.hora = h; S.dia = d; cid.povoa({ hora: h, dia: d }); ciclo.bicis.length = 0; cid.eventos(); marca(); S.eventos = []; },
    ritmo: () => ritmo(S.dia, S.hora) }); }
