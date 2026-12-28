// O decisor da página é o da Física (campo/fisica/parkour.js); aqui só monto o obstáculo da prova no Cenario dela.
//   decide(obstaculo, { v, sexo, cansaco, molhado, sola, d }) -> plano no FORMATO.md, ou null. ultimo.porque diz o motivo da recusa
// obstaculo = { base: [x, y, z], rumo, alt, fundo, depois, queda, pendura, mat } (rumo: para dentro do muro; na queda sem pendurar, para fora)
import { Cenario, decide as fisica, paraClipe } from '../fisica/parkour.js';
const URLM = new URL('./movimentos.json', import.meta.url), M = URLM.protocol === 'file:' ? JSON.parse((await import('node:fs')).readFileSync(URLM, 'utf8')) : await (await fetch(URLM)).json();
export const MOVIMENTOS = M, ultimo = { porque: '', plano: null };
export function decide(o, e){
  const s = Math.sin(o.rumo), c = Math.cos(o.rumo), [bx, by, bz] = o.base, fora = o.queda && !o.pendura, meio = (fora ? -1 : 1) * o.fundo / 2, C = new Cenario({ chao: () => by }), v = e.v || 0;
  C.poe({ x: bx + s * meio, z: bz + c * meio, hx: 2.2, hz: o.fundo / 2, yaw: -o.rumo, y0: by, y1: by + o.alt, mat: o.mat || (o.fundo < .3 ? 'metal' : 'reboco') });
  const corpo = M.corpo[e.sexo || 'm'], longe = e.d ?? (o.queda ? (v > 1.5 ? .5 : .3) : Math.min(4, .5 + v * 1.1)), k = o.queda ? (o.pendura ? 1 : -1) : -1;
  const q = { x: bx + s * longe * k, y: by + (o.queda ? o.alt : 0), z: bz + c * longe * k, rumo: o.rumo + (o.pendura ? Math.PI : 0), v: o.pendura ? 0 : v, corpo, folego: 1 - (e.cansaco || 0), molhado: e.molhado || 0, sola: e.sola || 'tenis', quer: o.queda ? 'desce' : 'sobe' };
  const p = paraClipe(fisica(C, q), q, M); ultimo.plano = p; ultimo.porque = p ? p.porque || '' : 'nada à frente'; return p && p.ancoras ? { ...p, cansaco: e.cansaco || 0 } : null; }
