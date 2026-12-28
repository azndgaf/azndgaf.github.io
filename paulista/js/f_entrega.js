// ENTREGA DE MOTO: moto.js e corpo.js prontos para o jogo usar em poucas linhas. Não depende do Jolt nem de ?fisica=nova: tem o seu próprio mundo pequeno em volta da moto.
//   const T = terrenoDoJogo(shared), E = new Entrega({ ter: T.ter, batidas: T.batidas, modelo: 'trilha160', bau: { massa: 9 }, piloto: { sexo: 'm', massa: 74 } });
//   E.poe(x, z, yaw);  E.passo(dt, { w, s, a, d, espaco }, veiculos, molhado);  desenha(E.estado());  for (const e of E.eventos.splice(0)) ...
// veiculos: [{ id, x, z, yaw, v (ou vx, vz), len, larg, alt }] de qualquer tamanho; só os que estão a menos de 45 m entram na conta. yaw e eixos do jogo (+X frente, +Z direita)
import { Moto, fichaMoto } from './f_moto.js?v=68'; import { Pessoa } from './f_corpo.js?v=68'; import { Carro } from './f_carro.js?v=68'; import { ficha } from './f_fichas.js?v=68'; import { Terreno } from './f_terreno.js?v=68'; import { Batidas } from './f_batida.js?v=68'; import { Mundo } from './f_mundo.js?v=68'; import { doJogo } from './f_ponte-jolt.js?v=68'; import { lim, suave } from './f_nucleo.js?v=68';
const DT = 1 / 120, APOIOS = { mao: [.30, 1.09, .33], pe: [-.05, .40, .17] };

// chão e obstáculos do jogo, iguais aos de js/dirigir.js. S = shared.js; aug = { x0, x1, z0, z1 } da ladeira (campo/obra: FAIXA e Z0), quando existe
export function terrenoDoJogo(S, aug = null){
  const { L } = S, E = 470, F = 1090, na = (x, z) => aug && z > aug.z0 && z < aug.z1 && x > aug.x0 && x < aug.x1, ter = new Terreno({ altura: aug ? (x, z) => na(x, z) ? S.groundH(x, z) : 0 : null }), batidas = new Batidas();
  for (const s of [1, -1]){ const cortes = S.STREETS.filter(([, , sd]) => sd === 0 || sd === s).map(([x, hw]) => [x - hw, x + hw]).sort((a, b) => a[0] - b[0]); let x0 = -E;
    for (const [a, b] of [...cortes, [F, F]]){ if (a > x0){ if (s < 0 || !aug || a <= aug.x0 || x0 >= aug.x1) ter.laje(x0, a, s > 0 ? L.CURB : -260, s > 0 ? 260 : -L.CURB, L.SWH); else { ter.laje(x0, a, L.CURB, aug.z0, L.SWH); if (x0 < aug.x0) ter.laje(x0, aug.x0, aug.z0, 260, L.SWH); if (a > aug.x1) ter.laje(aug.x1, a, aug.z0, 260, L.SWH); } } x0 = Math.max(x0, b); } }
  { let x0 = -E; for (const [a, b] of [...S.XS.map((x) => [x - 13.5, x + 13.5]).sort((a, b) => a[0] - b[0]), [F, F]]){ if (a > x0) ter.laje(x0, a, -L.MED, L.MED, L.MEDH); x0 = Math.max(x0, b); } }
  for (const b of S.boxes){ if ((b[5] || 0) > 2.2 || b[4] - Math.min(0, b[5] || 0) < .3 || b[1] - b[0] < .05 || b[3] - b[2] < .05) continue; batidas.poe({ x: (b[0] + b[1]) / 2, z: (b[2] + b[3]) / 2, hx: (b[1] - b[0]) / 2, hz: (b[3] - b[2]) / 2, y0: b[5] || 0, y1: Math.min(b[4], 12) }); }
  for (const t of S.trees) batidas.poe({ tipo: 'poste', x: t[0], z: t[1], r: .22, y1: 4 });
  return { ter, batidas };
}

// yaw, depois arfagem, depois inclinação: a mesma ordem de moto.js
export function giro(yaw, arf, fi, q = [0, 0, 0, 1]){ const sa = Math.sin(yaw / 2), ca = Math.cos(yaw / 2), sb = Math.sin(arf / 2), cb = Math.cos(arf / 2), se = Math.sin(fi / 2), ce = Math.cos(fi / 2), zx = sa * sb, zy = sa * cb, zz = ca * sb, zw = ca * cb; q[0] = zw * se + zx * ce; q[1] = zy * ce + zz * se; q[2] = zz * ce - zy * se; q[3] = zw * ce - zx * se; return q; }
const ponto = (q, x, y, z, o) => { const [a, b, c, d] = q, tx = 2 * (b * z - c * y), ty = 2 * (c * x - a * z), tz = 2 * (a * y - b * x); return [o[0] + x + d * tx + b * tz - c * ty, o[1] + y + d * ty + c * tx - a * tz, o[2] + z + d * tz + a * ty - b * tx]; };

export class Entrega {
  constructor({ ter, batidas = null, modelo = 'trilha160', bau = null, piloto = {}, ajuda = 1 } = {}){
    this.M = new Mundo({ terreno: ter || new Terreno() }); if (batidas) this.M.batidas = batidas; this.ter = this.M.ter; this.modelo = modelo; this.quem = { sexo: 'm', massa: 74, altura: 1.74, ...piloto };
    if (this.quem.crianca) throw new Error('criança não pilota'); this.moto = this.M.poeMoto(new Moto(fichaMoto(modelo, this.quem.massa, bau))); this.moto.ajuda = ajuda; this.p = null; this.modo = 'montado'; this.eventos = []; this.sobra = 0; this.fora = new Map(); this.fichas = new Map(); this.corredor = null; this.ergueT = 0; this.k = {}; }
  // troca a carga com a moto parada ou andando: pegou o pedido, entregou o pedido
  carrega(bau){ const m = this.moto; m.f = fichaMoto(this.modelo, this.quem.massa, bau); if (m.eix && !m.caida){ m.N0 = m.f.N0; } return this; }
  poe(x, z, yaw, v = 0){ this.moto.poe(x, this.ter.em(x, z, {}).y, z, yaw); this.moto.lado0 = this.moto.gT = this.moto.fT = 0; if (v) this.moto.embala(v); this.moto.eventos.length = 0; this.tiraPiloto(); this.modo = 'montado'; return this; }
  tiraPiloto(){ if (this.p){ this.M.tira(this.p); this.p = null; } }
  // carro do trânsito visto pela moto e pelo piloto caído: um carro.js parado na conta, levado de fora
  veiculo(v){ let c = this.fora.get(v.id); if (!c){ const k = `${v.len.toFixed(1)} ${v.larg.toFixed(1)} ${v.alt.toFixed(1)}`; let f = this.fichas.get(k); if (!f){ const xe = v.len * .3, r = v.len > 7 ? .5 : v.len < 2.6 ? .3 : .3, z = v.larg / 2 - .13; f = ficha(doJogo({ id: k, tipo: 0, len: v.len, larg: v.larg, alt: v.alt }, [[xe, r, -z, r], [xe, r, z, r], [-xe, r, -z, r], [-xe, r, z, r]], { massa: v.massa || (v.len > 7 ? 11000 : v.len < 2.6 ? 200 : 900 + (v.len - 3.6) * 420), cv: 80, torque: 110, rpmMax: 6000, tracao: 'd' }), {}); this.fichas.set(k, f); } c = new Carro(f); c.idFora = v.id; this.fora.set(v.id, c); }
    const cy = Math.cos(v.yaw), sy = Math.sin(v.yaw), w = v.v !== undefined; c.x = v.x + cy * c.cgx; c.z = v.z - sy * c.cgx; c.y = (v.y ?? this.ter.em(v.x, v.z, this._o ||= {}).y) + c.f.h; c.qx = c.qz = 0; c.qy = Math.sin(v.yaw / 2); c.qw = Math.cos(v.yaw / 2); c.matriz(); c.vx = c.vx0 = w ? cy * v.v : v.vx || 0; c.vz = c.vz0 = w ? -sy * v.v : v.vz || 0; c.vy = c.wx = c.wy = c.wz = 0; c.dorme = false; c.visto = this.M.n; return c; }
  passo(dt, k = {}, veiculos = [], molhado){
    if (molhado !== undefined) this.ter.molhado = lim(molhado, 0, 1); this.k = k; const M = this.M, m = this.moto, P = this.p || m; M.n++; M.carros.length = 0; for (const v of veiculos) if ((v.x - P.x) ** 2 + (v.z - P.z) ** 2 < 2025) M.carros.push(this.veiculo(v)); if (this.fora.size > 90) for (const [id, c] of this.fora) if (c.visto !== M.n) this.fora.delete(id);
    this.sobra = Math.min(this.sobra + dt, .1); M.foco = { x: P.x, z: P.z }; while (this.sobra >= DT){ this.sobra -= DT; this.um(DT); for (const c of M.carros){ c.x += c.vx0 * DT; c.z += c.vz0 * DT; } } return this; }
  um(dt){ const M = this.M, m = this.moto, k = this.k; M.t += dt;
    if (this.modo === 'montado'){ let lado = (k.d ? 1 : 0) - (k.a ? 1 : 0); const q = this.corredor = m.corredor(M.carros); this.noCorredor = q.esq + q.dir < 1.7 && m.v > 1.5;
      m.comando(!!k.w, !!k.s, lado, !!k.espaco, dt);
      if (this.noCorredor && !lado && m.ajuda && q.esq + q.dir > .06) m.lado = this.segueCorredor(q); }      // entre carros e sem a mão no guidão: o piloto se mantém no meio
    else { m.comandos(0, .4, .4, 0); }
    if (this.modo === 'ergue'){ this.ergueT += dt; if (this.ergueT > 1.5){ this.modo = 'montado'; this.eventos.push({ tipo: 'montou' }); } }
    // moto parada no descanso não gasta conta; caída continua escorregando até parar
    const motos = M.motos; if (this.modo === 'a_pe' && !m.caida) M.motos = []; if (this.modo === 'ergue') M.motos = []; M.nivelGente(); M.passoGente(dt); M.motos = motos;
    for (const c of M.carros){ const jx = (c.vx - c.vx0) * c.f.massa, jz = (c.vz - c.vz0) * c.f.massa; if (jx * jx + jz * jz > 900) this.eventos.push({ tipo: 'bateu_no_carro', id: c.idFora, jx, jz }); c.vx = c.vx0; c.vz = c.vz0; c.vy = c.wx = c.wy = c.wz = 0; c.eventos.length = 0; }      // quem anda o carro é o trânsito: recebe o empurrão em N·s
    for (const e of m.eventos.splice(0)){ if (e.tipo === 'queda'){ this.modo = 'caindo'; const p = this.p = M.poePessoa(Pessoa.doPiloto(e, this.quem)); p.capacete = 1; this.eventos.push({ tipo: 'queda', causa: e.causa, v: e.v }); } else this.eventos.push({ ...e, alvo: e.alvo ? e.alvo.idFora : null }); }
    const p = this.p; if (p){ for (const e of p.eventos.splice(0)) this.eventos.push({ ...e, tipo: 'piloto_' + e.tipo, carro: e.carro ? e.carro.idFora : undefined }); if (this.modo === 'caindo' && p.modo === 'de_pe'){ this.modo = 'a_pe'; this.eventos.push({ tipo: 'de_pe', x: p.x, z: p.z, rumo: p.rumo, lesao: { ...p.lesao } }); } } }
  // volta ao meio sem serpentear: aceleração de lado pedida pela distância ao meio e pelo rumo em relação aos carros (1,1 rad/s, bem amortecido)
  segueCorredor(q){ const m = this.moto; let sx = 0, sz = 0; for (const c of this.M.carros){ if ((c.x - m.x) ** 2 + (c.z - m.z) ** 2 > 196) continue; const l = Math.hypot(c.r00, c.r20) || 1, u = c.r00 / l, w = c.r20 / l, s = u * Math.cos(m.yaw) - w * Math.sin(m.yaw) < 0 ? -1 : 1; sx += u * s; sz += w * s; } const l = Math.hypot(sx, sz) || 1, desvio = (Math.cos(m.yaw) * -sz - Math.sin(m.yaw) * sx) / l, W = 1.1, a = W * W * q.centro - 2 * W * m.v * desvio; return lim(Math.atan(a / 9.81) / (m.fiMax || .7), -.45, .45); }
  // a pé quem anda é o jogo: diga onde a pessoa está
  segue(x, z, rumo, vx = 0, vz = 0){ if (this.p) this.p.segue(x, this.ter.em(x, z, {}).y, z, rumo, vx, vz); }
  desce(){ const m = this.moto; if (this.modo !== 'montado' || Math.abs(m.v) > .8) return null; m.v = 0; this.modo = 'a_pe'; const cy = Math.cos(m.yaw), sy = Math.sin(m.yaw); return { x: m.x - sy * .75, z: m.z - cy * .75, rumo: m.yaw + Math.PI / 2 }; }      // sai pela esquerda
  podeMontar(x, z){ const m = this.moto; return this.modo === 'a_pe' && Math.abs(m.v) < .4 && (x - m.x) ** 2 + (z - m.z) ** 2 < 3.2; }
  // caída: ergue em 1,5 s e monta. Em pé no descanso: monta na hora
  monta(){ const m = this.moto; if (this.modo !== 'a_pe') return false; this.tiraPiloto(); if (!m.caida){ this.modo = 'montado'; this.eventos.push({ tipo: 'montou' }); return true; } this.ladoCaido = m.corpo.r12 > 0 ? -1 : 1; m.levanta(this.ter); this.modo = 'ergue'; this.ergueT = 0; return true; }
  // tudo o que o desenho precisa. origem: ponto do chão no meio do modelo, com eixoTras = x da roda de trás no modelo (moto-bros: -0,64)
  estado(eixoTras = -.64){ const m = this.moto, e = m.estado(); let fi = e.inclina; if (this.modo === 'ergue') fi = this.ladoCaido * 1.35 * (1 - suave(.1, 1, this.ergueT / 1.5)); else if (this.modo === 'a_pe' && !m.caida) fi = -.19;
    const q = e.q || giro(e.yaw, e.arfagem, fi), o = ponto(q, -(eixoTras + m.f.b), 0, 0, [e.x, e.y, e.z]); return { ...e, inclina: fi, q, origem: o, modo: this.modo, corredor: this.noCorredor ? this.corredor : null, piloto: this.pilotoPose(q, e), apoios: this.modo === 'montado' ? this.apoios(q, o) : null }; }
  // onde mão e pé encostam, no mundo. medidas do modelo moto-bros: x à frente do meio do modelo, y do chão, z para o lado
  apoios(q, o){ const A = APOIOS, p = (n, s) => ponto(q, A[n][0], A[n][1], A[n][2] * s, o); return { maoE: p('mao', -1), maoD: p('mao', 1), peE: this.moto.pe ? null : p('pe', -1), peD: p('pe', 1) }; }
  // 16 peças { nome, p, q }, os mesmos nomes de corpo.js: sentado, voando, no chão ou levantando. null quando o jogo é que anda com a pessoa
  pilotoPose(q, e){ if (this.p && this.modo !== 'montado') return this.modo === 'caindo' ? this.p.pose(this.ter) : null; if (this.modo !== 'montado') return null; const M = (this.corpoM ||= new Pessoa(this.quem).M), hp = this.moto.f.assento + .10, b = ponto(q, -.22, hp, 0, [e.x, e.y, e.z]), S = Pessoa.sentado(M, { x: b[0], y: b[1], z: b[2], yaw: e.yaw, inclina: e.inclina * .92 }, undefined, lim(Math.abs(e.v) * .5, 0, 9)); return M.pecas.map((p, i) => ({ nome: p.nome, p: S.pos[i], q: S.D[i] })); }
}
