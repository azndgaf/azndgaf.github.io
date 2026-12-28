// ligar.js: o dano inteiro em um carro do jogo, com duas chamadas por passo e uma por quadro. É o arquivo que o DEV importa.
//   const kit = await abreDano({ cena, base: 'campo/carros/prontos/tor-quintal', texturas: 'campo/carros/texturas/', cor: '#a9adb0', floco: 1 });      // na tela de carga
//   const o = kit.liga({ mundo, fis, semente: carro.id });        // fis = o Carro que o jogo já criou: o de hoje (js/veiculo.js) ou o da ponte (campo/fisica/ponte-jolt.js)
//   passo de física:   kit.antes(h);  mundo.contatos.length = 0;  mundo.passo(h);  kit.depois(h);
//   quadro:            kit.quadro(dt, chuva);
//   o.saude()  o.dano  o.mec  o.c (carro 3D)  o.ouve((tipo, d) => ...)  o.solta()  tira o carro
import * as THREE from 'three';
import { carrega, Carro } from './carro.js';
import { criaMateriais } from './materiais.js';
import { biblioteca } from './biblioteca.js';
import { Dano } from './dano.js';
import { criaMecanica } from './mecanica.js';
import { notas, massaDe } from './resistencia.js';
import { LigaDano, Soltas } from './colisao.js';
import { LigaReal } from './real.js';
import { Carga } from './malas.js';
import { Particulas } from './particulas.js';

const v3 = (a) => new THREE.Vector3(...a), mundoP = (c, p) => c.raiz.localToWorld(v3(p)), boca = new THREE.Vector3();
export const mecDe = (F, semente = 1, mais = {}) => criaMecanica({ xF: F.rodas.f_e.z, xR: F.rodas.t_e.z, len: F.comp, larg: F.larg, alt: F.alt, frente: F.frente, raio: F.rodas.f_e.raio, caixas: F.caixas, semente, ...(mais.id ? { notas: notas(mais.id, { idade: mais.idade ?? .2 }), massa: mais.massa ?? massaDe(mais.id) } : {}), ...mais });
// partículas de cada aviso do dano
export function efeitos(P, c, dano, vel){ dano.ouve((t, d) => { const v = vel(); if (t === 'tiro' && !/^(pneu|para)$/.test(d.em)){ const q = mundoP(c, d.p), n = c.raiz.localToWorld(new THREE.Vector3(...d.p).add(new THREE.Vector3(...d.n))).sub(q); if (/furo|metal/.test(d.em)){ P.faisca(q, [n.x * 3 + v[0], n.y * 3, n.z * 3 + v[2]], d.em === 'metal' ? 14 : 6); const k = c.mats.U.uCor.value; P.cacos(q, [n.x * 1.5 + v[0], .5, n.z * 1.5 + v[2]], 7, [k.r, k.g, k.b], .003, .02); } if (d.em === 'bala') P.cacos(q, [n.x * 1.8 + v[0], .6, n.z * 1.8 + v[2]], 18, [.78, .84, .83], .003, .03); } if (t === 'vidro' && d.est) P.vidro(c, d, v); if (t === 'farol') P.cacos(mundoP(c, d.p), v, 60, d.cor === 0xc01008 ? [.5, .02, .02] : [.75, .78, .8], .016, .16); if (t === 'batida' && d.forma !== 'corpo' && d.dv > 3){ const q = mundoP(c, d.p); P.poeira(q, Math.min(26, d.dv * 2)); const k = c.mats.U.uCor.value; P.cacos(q, v, Math.min(60, d.dv * 4), [k.r, k.g, k.b], .009, .3); P.cacos(q, v, Math.min(26, d.dv * 1.6), [.02, .02, .02], .026, .3); } if (t === 'arrasta') P.faisca(mundoP(c, d.p), v, d.metal ? 5 : 2); if (t === 'raspa' && d.f > .4) P.faisca(mundoP(c, d.p), v, 3); }); }
// pneu murcho rodando: a borracha voa em tiras; quando sobra o aro, faísca e sulco no asfalto
export function aroNoChao(P, c, dano, v, dt){ const m = dano.mec, a = Math.hypot(v[0], v[2]); if (!m.efeito.aro || a < 1.2) return; for (let i = 0; i < 4; i++){ const r = c.rodas[i], k = m.efeito.aro[i]; if (!r || !m.est.roda[i] || m.est.pneu[i] >= .15) { P.sulco && P.sulco.solta(c, i); continue; } boca.set(r.base.x, .02, r.base.z); c.raiz.localToWorld(boca); boca.y = P.chao(boca.x, boca.z) + .02;
    if (m.est.banda[i] > .02 && m.est.banda[i] < .93 && Math.random() < dt * a * 1.1) P.cacos(boca, [v[0] * .5, 1.5, v[2] * .5], 1 + (Math.random() * 3 | 0), [.012, .012, .012], .05, .08); if (k > .05){ const n = dt * a * 9 * k; for (let j = Math.random(); j < n; j++) P.faisca(boca, [v[0] * .55, 0, v[2] * .55], 1); P.sulco && P.sulco.risca(c, i, boca, v, k); } else P.sulco && P.sulco.solta(c, i); } }
// a tinta escurece, empola e descasca a partir de cima do motor
function queima(c, m){ const U = c.mats && c.mats.U, b = c.F.caixas && c.F.caixas.motor; if (U && U.uQueima) U.uQueima.value.set(b ? b.c[0] : 0, c.F.alt * .56, b ? b.c[2] : c.F.rodas.f_e.z + .13, m.est.queima || 0); }
export function fumega(P, c, dano, v, dt){ aroNoChao(P, c, dano, v, dt); const m = dano.mec, e = m.efeito.fumaca, F = c.F, p = dano.pecas.capo; queima(c, m); if (m.efeito.fogo){ P.incendio.passo(c, { S: dano.S, F, k: dano.k, capo: { ang: p && p.ang || 0, fora: !!(dano.semCapo || (p && p.est === 'fora')) }, M: c.raiz.matrixWorld, v, q: m.fogo.q, dt, fora: (n) => !!(dano.pecas[n] && dano.pecas[n].est === 'fora') }); return; } if (e.tipo === 'nenhuma' || e.q < .02) return; boca.set(0, F.alt * .62, F.rodas.f_e.z + (dano.semCapo ? .1 : .3)); c.raiz.localToWorld(boca); P.fumaca(boca, v, e.tipo, e.q, dt); }
// poça do que vaza
let TP = null; const manchaTex = () => TP || (TP = (() => { const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 10, 64, 64, 62); g.addColorStop(0, 'rgba(0,0,0,.85)'); g.addColorStop(.75, 'rgba(0,0,0,.7)'); g.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = g; for (let i = 0; i < 9; i++){ x.setTransform(1, 0, 0, .7 + i * .04, Math.cos(i * 2.4) * 12, Math.sin(i * 2.4) * 12 + 12); x.beginPath(); x.arc(64, 64, 46, 0, 7); x.fill(); } return new THREE.CanvasTexture(c); })());
export function poca(cena){ const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ map: manchaTex(), transparent: true, depthWrite: false, roughness: .06, color: 0x0a0a0a, polygonOffset: true, polygonOffsetFactor: -2 })); m.visible = false; m.vol = 0; cena.add(m); return m; }
export function escorre(m, c, dano, dt){ const e = dano.mec.efeito.vaza, q = e.agua * .5 + e.oleo * .8; if (q > .02 && m.vol < 1){ m.visible = true; if (m.vol < .02){ boca.set(.1, 0, c.F.frente - .45); c.raiz.localToWorld(boca); m.position.set(boca.x, boca.y + .008, boca.z); } m.vol = Math.min(1, m.vol + q * dt * .03); m.scale.setScalar(.2 + 1.3 * Math.sqrt(m.vol)); } }

export async function abreDano({ cena, base, texturas = '../texturas/', cor = '#a9adb0', floco = 1, nivel = 0, particulas = null, env = 1, altura = 900 }){
  const [mod, bib] = await Promise.all([carrega(`${base}-l${nivel}.glb`), biblioteca(texturas)]), P = particulas || new Particulas(cena), carros = [], porMundo = new Map(); let chaoY = 0;
  const kit = { mod, bib, P, carros,
    liga({ mundo, fis, semente = 1, cor: c1 = cor, floco: f1 = floco, malas = null, mecanica = {} }){
      const c = new Carro(mod, { materiais: criaMateriais({ cor: c1, floco: f1 }), completo: true, bib }); c.envI = env; c.junta.mc.env(env); cena.add(c.raiz); const dano = new Dano(c, { mec: mecDe(c.F, semente, mecanica), semente }), novo = !!fis.fis;
      if (mundo.tempo === undefined) mundo.tempo = 0; const f0 = Math.max(...fis.rodas.map((r) => r[0])), oz = novo ? 0 : Math.round((c.F.rodas.f_e.z - f0) * 1e4) / 1e4;      // o jogo pode centrar o carro no meio do comprimento ou na origem do ateliê: sai da posição da roda
      const liga = novo ? new LigaReal({ mundo, fis, dano, raiz: c.raiz }) : new LigaDano({ mundo, fis, dano, raiz: c.raiz, oz }); let st = porMundo.get(mundo); if (!st){ st = new Soltas(mundo, cena); st.carros = []; porMundo.set(mundo, st); } st.carros.push(liga);
      const o = { c, dano, mec: dano.mec, liga, fis, mundo, v: [0, 0, 0], poca: poca(cena), saude: () => dano.saude(), ouve: (g) => (dano.ouve(g), o), malhas: null,
        guarda(itens, malhas){ if (!c.F.malas) return itens; const K = new Carga(c.F.malas, semente), fora = K.poe(itens); K.malhas = malhas; for (const i of K.L){ const g = malhas.get(i.id); if (g) c.corpo.add(g); } dano.guarda(K); return fora; },
        solta(){ const i = carros.indexOf(o); if (i < 0) return; carros.splice(i, 1); st.carros.splice(st.carros.indexOf(liga), 1); cena.remove(c.raiz, o.poca); dano.libera(); } };
      if (kit.exato) dano.orcamento = Infinity; efeitos(P, c, dano, () => o.v); dano.ouve((t, d) => { if (t === 'solta' && liga.v0){ const u = liga.vel(); st.poe(d, [0, 1, 2].map((i) => (liga.v0[i] + u[i]) / 2)); } if (t === 'derruba' && dano.carga.malhas.get(d.id)) st.volume(d, o); }); carros.push(o); liga.quadro(0); return o; },
    antes(h){ for (const m of porMundo.keys()) m.tempo += h; for (const o of carros) o.liga.antes(h); },
    depois(h){ for (const o of carros) o.liga.depois(h); },
    quadro(dt, chuva = 0, alturaTela = altura){ for (const o of carros){ o.e = o.liga.quadro(dt, chuva); o.v = o.liga.vel().slice(0, 3); o.c.bateria = o.dano.mec.efeito.eletrica; o.c.raiz.updateMatrixWorld(true); if (o.dano.carga) for (const i of o.dano.carga.L) if (i.dentro){ const g = o.dano.carga.malhas.get(i.id); if (g){ g.position.set(...i.p); g.rotation.set(...i.a); } } fumega(P, o.c, o.dano, o.v, dt); escorre(o.poca, o.c, o.dano, dt); } for (const s of porMundo.values()) s.quadro(dt); P.quadro(dt, alturaTela); },
    limpa(){ for (const o of [...carros]) o.solta(); for (const s of porMundo.values()) s.limpa(); porMundo.clear(); P.limpa(); } };
  return kit; }
