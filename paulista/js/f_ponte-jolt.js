// PONTE com o jogo de hoje (Jolt 1.1.2, js/veiculo.js). Mesma cara da classe Carro de lá: entrada, comando, estado, poe, tranco, tira, v, freiaRodas, corpo, rodas, F, repouso.
// O Jolt continua dono do mundo (prédio, peça solta, boneco). O carro anda com carro.js e a lataria amassa com batida.js; no Jolt ele é uma caixa MENOR (sem a zona que amassa), que só serve de última barreira e de corpo para as peças e pessoas baterem.
import { Carro as Fisico } from './f_carro.js?v=68'; import { ficha } from './f_fichas.js?v=68'; import { Terreno } from './f_terreno.js?v=68'; import { Batidas, carcaca, casca } from './f_batida.js?v=68'; import { lim } from './f_nucleo.js?v=68'; import { Mundo } from './f_mundo.js?v=68';
const KGFM = 9.80665;
// ficha antiga do jogo (FICHAS do veiculo.js) -> formato do catálogo. Serve para os modelos que ainda não têm carro nosso
export function doJogo(info, rodas, F){
  const o = [...rodas].sort((a, b) => b[0] - a[0]), xf = (o[0][0] + o[1][0]) / 2, xt = (o[2][0] + o[3][0]) / 2, L = xf - xt, bt = Math.abs(o[0][2] - o[1][2]), raio = o.reduce((s, r) => s + r[3], 0) / 4, wP = F.rpmMax * .92, pesado = F.massa > 5000;
  return { id: info.id, tipo: info.tipo ?? 0, ano: F.abs ? 2016 : 2004, massa: F.massa, massa_uso: F.massa, cv: F.cv, rpm_cv: wP, torque: F.torque / KGFM, rpm_torque: wP * (pesado ? .6 : .62), tracao: F.tracao === 't' ? 'traseira' : 'dianteira', marchas: (F.marchas || [0, 0, 0, 0, 0]).length, abs: !!F.abs, esp: false, cx: F.cx ? F.cx / (.82 * info.larg * info.alt) : .36, final_kmh: pesado ? 95 : 170, classe: pesado ? 'onibus' : undefined,
    pneu: pesado ? '275/80 R22.5' : `175/${Math.round((raio * 2 - .3556) / 2 / .175 * 100)} R14`, medidas_mm: { comprimento: info.len * 1000, largura: info.larg * 1000, altura: info.alt * 1000, entre_eixos: L * 1000, balanco_diant: (info.len / 2 - xf) * 1000, balanco_tras: (info.len / 2 + xt) * 1000, altura_solo: pesado ? 280 : 140, bitola_diant: bt * 1000, bitola_tras: bt * 1000 }, xm: (xf + xt) / 2 };
}
// liga(mundoV): chame UMA vez, logo depois de new MundoV(Jolt) e ANTES de monta() criar chão, laje e prédio. Guarda uma cópia analítica de tudo.
export function liga(mv, opcoes = {}){
  if (mv.fis) return mv.fis; const ter = opcoes.terreno || new Terreno(), bat = new Batidas(), carros = [], est = mv.estatico.bind(mv), laje = mv.laje.bind(mv), cil = mv.cilindro.bind(mv), passo = mv.passo.bind(mv); let dentro = 0;
  const M = new Mundo({ terreno: ter }); M.batidas = bat; mv.fis = { ter, bat, carros, eventos: bat.eventos, mundo: M, depois: [], get contatos(){ return bat.contatos; } };      // mundo.poePessoa e mundo.poeMoto funcionam aqui também
  mv.estatico = (x0, x1, y0, y1, z0, z1, at) => { if (!dentro && y1 > .45 && y0 < 1.2) bat.poe({ x: (x0 + x1) / 2, z: (z0 + z1) / 2, hx: (x1 - x0) / 2, hz: (z1 - z0) / 2, y0, y1 }); return est(x0, x1, y0, y1, z0, z1, at); };
  mv.laje = (x0, x1, z0, z1, h, b) => { dentro++; ter.laje(x0, x1, z0, z1, h); const r = laje(x0, x1, z0, z1, h, b); dentro--; return r; };
  mv.cilindro = (x, z, r, h) => { bat.poe({ tipo: 'poste', x, z, r, y1: h }); return cil(x, z, r, h); };
  // carro contra carro é da batida.js. As caixas internas do Jolt, se se tocassem, erguiam um carro em cima do outro e ele ficava parado de bico no ar
  mv.fis.ids = new Set(); if (mv.ouvinteC){ const J = mv.J, num = (q) => J.wrapPointer(q, J.Body).GetID().GetIndexAndSequenceNumber(); mv.ouvinteC.OnContactValidate = (a, b) => mv.fis.ids.has(num(a)) && mv.fis.ids.has(num(b)) ? J.ValidateResult_RejectAllContactsForThisBodyPair : J.ValidateResult_AcceptAllContactsForThisBodyPair; }
  mv.passo = (dt = 1 / 120) => { for (const c of carros) c.leJolt(); const fs = carros.map((c) => c.fis); M.carros = fs; bat.passo(dt, fs); M.corposNoChao(); for (const c of carros){ carcaca(c.fis, ter, dt); c.fis.passo(dt, ter, c.jogador || !c.longe ? 2 : 1); c.poeJolt(dt); } if (M.gente.length || M.motos.length){ M.nivelGente(); M.passoGente(dt); for (const c of carros) c.poeJolt(dt); } if (mv.fis.depois.length){ for (const f of mv.fis.depois) f(dt); for (const c of carros) c.poeJolt(dt); } passo(dt); };
  return mv.fis;
}
export class Carro {
  constructor(mundo, info, rodas, x, y, z, yaw, extra){
    const J = this.J = mundo.J, W = this.w = liga(mundo); this.m = mundo; this.info = info; const cat = (extra && extra.catalogo) || info.catalogo || doJogo(info, rodas, { ...(extra && extra.F || info.F), ...extra }); this.cat = cat; this.f = ficha(cat, (extra && extra.ajuste) || info.ajuste || {}); this.F = { massa: this.f.massa, cv: cat.cv, ...(info.F || {}), ...extra };
    this.rodas = [...rodas].sort((a, b) => b[0] - a[0] || a[2] - b[2]); this.xm = cat.xm ?? (this.rodas[0][0] + this.rodas[2][0]) / 2; this.fis = new Fisico(this.f); this.fis.casca = casca(this.f); this.repouso = .2; this.carga = [0, 0, 0, 0]; this.pesado = this.f.massa > 5000;
    const f = this.f, forma = this.forma();
    this.poeFis(x, y, z, yaw); const b = this.fis, cs = new J.BodyCreationSettings(forma, new J.RVec3(b.x, b.y, b.z), new J.Quat(b.qx, b.qy, b.qz, b.qw), J.EMotionType_Dynamic, 1); cs.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = f.massa; cs.mFriction = .3; cs.mRestitution = 0; cs.mLinearDamping = cs.mAngularDamping = 0; cs.mAllowSleeping = false; cs.mGravityFactor = 0; if (J.EMotionQuality_LinearCast !== undefined) cs.mMotionQuality = J.EMotionQuality_LinearCast;
    this.corpo = mundo.bi.CreateBody(cs); J.destroy(cs); mundo.bi.AddBody(this.corpo.GetID(), J.EActivation_Activate); this.v3 = new J.Vec3(0, 0, 0); this.w3 = new J.Vec3(0, 0, 0); this.dado = null; W.carros.push(this); W.ids.add(this.corpo.GetID().GetIndexAndSequenceNumber());
    // rodas vistas como no Jolt, para quem lê vc.GetWheel(i).SetAngularVelocity / GetSteerAngle
    this.vc = { GetWheel: (i) => ({ SetAngularVelocity: (w) => { this.fis.rodas[i].w = w; }, GetAngularVelocity: () => this.fis.rodas[i].w, GetSteerAngle: () => -this.fis.rodas[i].est, HasContact: () => this.fis.rodas[i].chao, GetRotationAngle: () => this.fis.rodas[i].giro, GetSuspensionLength: () => .2 - (this.fis.rodas[i].comp - this.f.sobe) }) };
  }
  // caixa do Jolt sem a zona que amassa, com o centro de massa onde ele está agora (a carga muda)
  forma(){ const J = this.J, f = this.f, c = this.fis, C = c.casca, frente = C.cx + C.hl - C.max.f, tras = C.cx - C.hl + C.max.t, hx = (frente - tras) / 2, y0 = Math.max(.30, f.solo + .12), y1 = f.alt * .80, hz = f.larg / 2 - .16; this.off = [(frente + tras) / 2 - c.cgx, (y0 + y1) / 2 - c.f.h, 0];
    const cx = new J.BoxShapeSettings(new J.Vec3(hx, (y1 - y0) / 2, hz), .05), rt = new J.RotatedTranslatedShapeSettings(new J.Vec3(this.off[0], this.off[1], 0), new J.Quat(0, 0, 0, 1), cx), oc = new J.OffsetCenterOfMassShapeSettings(new J.Vec3(-this.off[0], -this.off[1], 0), rt); return oc.Create().Get(); }
  // peso levado: [{ massa, x, y, z }] na origem do modelo. Pode mudar com o carro andando
  poeCarga(itens){ const J = this.J, c = this.fis, id = this.corpo.GetID(); if (!this.dado) this.leJolt(); c.poeCarga(itens); this.F.massa = c.m; const forma = this.forma(); this.m.bi.SetShape(id, forma, false, J.EActivation_Activate); this.corpo.GetMotionProperties().SetInverseMass(1 / c.m); const p = new J.RVec3(c.x, c.y, c.z), q = new J.Quat(c.qx, c.qy, c.qz, c.qw); this.m.bi.SetPositionAndRotation(id, p, q, J.EActivation_Activate); J.destroy(p); J.destroy(q); return this; }
  poeFis(x, y, z, yaw){ this.fis.poe(x + Math.cos(yaw) * this.xm, y, z - Math.sin(yaw) * this.xm, yaw); }
  // o que o Jolt mudou por conta própria (peça, boneco, prédio encostando na caixa interna, velocidade posta por fora) entra na física do carro
  leJolt(){
    const b = this.corpo, c = this.fis, d = this.dado, p = b.GetCenterOfMassPosition(), q = b.GetRotation(), l = b.GetLinearVelocity(), a = b.GetAngularVelocity(), lx = l.GetX(), ly = l.GetY(), lz = l.GetZ(), ax = a.GetX(), ay = a.GetY(), az = a.GetZ(), px = p.GetX(), py = p.GetY(), pz = p.GetZ();
    c.qx = q.GetX(); c.qy = q.GetY(); c.qz = q.GetZ(); c.qw = q.GetW(); c.x = px; c.y = py; c.z = pz; c.matriz();
    if (!d){ c.vx = lx; c.vy = ly; c.vz = lz; c.wx = ax; c.wy = ay; c.wz = az; const v = c.v; for (const r of c.rodas) if (Math.abs(r.w * r.Rr - v) > 3) r.w = v / r.Rr; c.sentido = v < -.5 ? -1 : 1; c.marcha = v < -.5 ? -1 : c.melhorMarcha(v, .5); for (const r of c.rodas) r.cubo = ly; return; }
    c.vx = d[6] + lx - d[0]; c.vy = d[7] + ly - d[1]; c.vz = d[8] + lz - d[2]; c.wx = d[9] + ax - d[3]; c.wy = d[10] + ay - d[4]; c.wz = d[11] + az - d[5];
  }
  poeJolt(dt){ const c = this.fis, p = this.corpo.GetCenterOfMassPosition(), d = this.dado ||= new Float64Array(12); d[0] = Math.fround((c.x - p.GetX()) / dt); d[1] = Math.fround((c.y - p.GetY()) / dt); d[2] = Math.fround((c.z - p.GetZ()) / dt); d[3] = Math.fround(c.wx); d[4] = Math.fround(c.wy); d[5] = Math.fround(c.wz); d[6] = c.vx; d[7] = c.vy; d[8] = c.vz; d[9] = c.wx; d[10] = c.wy; d[11] = c.wz; this.v3.Set(d[0], d[1], d[2]); this.w3.Set(d[3], d[4], d[5]); this.m.bi.SetLinearAndAngularVelocity(this.corpo.GetID(), this.v3, this.w3); for (let i = 0; i < 4; i++) this.carga[i] = c.rodas[i].N; }
  get v(){ if (!this.dado) this.leJolt(); return this.fis.v; }
  get absAtivo(){ return this.fis.absAtivo; } get freio(){ return this.fis.pressao; } get deriva(){ return this.fis.deriva; } get dir(){ return this.fis.dir; } get sentido(){ return this.fis.sentido; } get pedal(){ return this.fis.pedal || 0; } get solta(){ return this.fis.mao ? 1 : 0; } get queima(){ return this.fis.rodas.some((r) => r.esc > .5 && this.fis.gas > .8); } get golpes(){ return this.fis.casca.golpes; }
  // piso do jogo: 1 seco, 0,7 molhado. Se quiser poça de verdade, use mundo.fis.ter.poca(x, z, raio, mm)
  set piso(k){ this.w.ter.molhado = lim((1 - k) / .3, 0, 1); } get piso(){ return 1 - .3 * this.w.ter.molhado; }
  entrada(frente, lado, freio, mao, dt = 1 / 120){ const c = this.fis; if (frente < -.02) c.sentido = -1; else if (frente > .02) c.sentido = 1; c.gas = Math.abs(frente); c.freio = freio; c.mao = mao ? 1 : 0; c.guia(lado, mao, dt); }
  comando(w, s, lado, mao, dt){ this.fis.comando(w, s, lado, mao, dt); }
  freiaRodas(){}
  estado(){ const e = this.fis.estado(), c = this.fis; e.x -= c.r00 * this.xm; e.y -= c.r10 * this.xm; e.z -= c.r20 * this.xm; return e; }
  poe(x, y, z, yaw){ const J = this.J; this.poeFis(x, y, z, yaw); const c = this.fis, p = new J.RVec3(c.x, c.y, c.z), q = new J.Quat(c.qx, c.qy, c.qz, c.qw), o = this.off; void o; this.m.bi.SetPositionAndRotation(this.corpo.GetID(), p, q, J.EActivation_Activate); this.v3.Set(0, 0, 0); this.m.bi.SetLinearAndAngularVelocity(this.corpo.GetID(), this.v3, this.v3); J.destroy(p); J.destroy(q); this.dado = null; }
  tranco(s){ const c = this.fis; if (!this.dado) this.leJolt(); this.dado[6] += c.r00 * 1.6 * s; this.dado[7] += 1.3; this.dado[8] += c.r20 * 1.6 * s; }
  tira(){ const m = this.m, l = this.w.carros, i = l.indexOf(this); if (i >= 0) l.splice(i, 1); this.w.ids.delete(this.corpo.GetID().GetIndexAndSequenceNumber()); if (m.cala) m.cala(this.corpo); m.bi.RemoveBody(this.corpo.GetID()); m.bi.DestroyBody(this.corpo.GetID()); this.J.destroy(this.v3); this.J.destroy(this.w3); }
}
