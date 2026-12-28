// CORPO DE QUEM DIRIGE: balanço do tronco e da cabeça pela aceleração REAL do banco, cinto, volante, marcha e pedais. Sem Three, sem alocar por passo.
// const m = new Motorista({ dono: 'marina', jeito: 'duas' }); por quadro: m.doCarro(dt, c)  (c = Carro da Física)  ou  m.passo(dt, { vx, vy, vz, yaw })  (trânsito simples); ler m.sai
// Sinais em graus: lado + = pende para a DIREITA do carro; frente + = vai para a frente; cima em metros (+ = sai do banco). Cabeça é relativa ao tronco.
import { lim, suave, G } from './f_nucleo.js?v=70';
// jeito: quanto o corpo cede e onde ficam as mãos. ESTIMADO, para cada um dirigir de um jeito
export const JEITOS_MAO = { duas: { mole: 1, maos: [-60, 60] }, umdedo: { mole: 1.25, maos: [null, 10] }, janela: { mole: 1.15, maos: [null, 45] }, curvado: { mole: .75, maos: [-35, 35] } };
class Mola { constructor(hz, z, teto){ this.w = 2 * Math.PI * hz; this.z = z; this.teto = teto; this.x = 0; this.v = 0; }
  passo(h, alvo){ const w = this.w, a = w * w * (alvo - this.x) - 2 * this.z * w * this.v; this.v += a * h; this.x += this.v * h; if (this.x > this.teto){ this.x = this.teto; if (this.v > 0) this.v *= -.15; } else if (this.x < -this.teto){ this.x = -this.teto; if (this.v < 0) this.v *= -.15; } return this.x; } }
export class Motorista {
  constructor({ jeito = 'duas', cinto = true, airbag = false, manual = true, banco = [-.15, .35, -.36], semente = 1 } = {}){
    this.j = JEITOS_MAO[jeito] || JEITOS_MAO.duas; this.cinto = cinto; this.airbag = airbag; this.manual = manual; this.b = banco; this.semente = semente;
    // ressonância do tronco sentado: 1 Hz de lado e 2,2 Hz para a frente com encosto; 5 Hz na vertical (fontes no RELATORIO)
    this.L = new Mola(1.05, .42, 24); this.F = new Mola(2.0, .45, 40); this.C = new Mola(5.0, .32, .12); this.cl = new Mola(1.9, .5, 30); this.cf = new Mola(2.4, .42, 55); this.p = [0, 0, 0]; this.a = [0, 0, 0]; this.tem = false; this.trava = 0; this.bateu = 0; this.vol = 0; this.mE = 0; this.mD = 0; this.marcha = 1; this.tM = 9; this.dM = .6; this.olha = 0;
    this.sai = { lado: 0, frente: 0, cima: 0, cabLado: 0, cabFrente: 0, olha: 0, volante: 0, maoE: this.j.maos[0], maoD: this.j.maos[1], trocaMao: 0, maoMarcha: 0, embreagem: 0, acelerador: 0, freio: 0, cinto: 0, airbag: 0, largou: false, g: 0 }; }
  // aceleração do banco no referencial do carro, já com o peso (carro inclinado também pende o corpo)
  _sente(dt, vx, vy, vz, r00, r10, r20, r01, r11, r21, r02, r12, r22){ const p = this.p; if (!this.tem){ this.tem = true; p[0] = vx; p[1] = vy; p[2] = vz; } const x = (vx - p[0]) / dt, y = (vy - p[1]) / dt + G, z = (vz - p[2]) / dt; p[0] = vx; p[1] = vy; p[2] = vz; const T = 60 * G, a = this.a; a[0] = lim(x * r00 + y * r10 + z * r20, -T, T); a[1] = lim(x * r01 + y * r11 + z * r21 - G, -T, T); a[2] = lim(x * r02 + y * r12 + z * r22, -T, T); }
  passo(dt, e){ const c = Math.cos(e.yaw || 0), s = Math.sin(e.yaw || 0); this._sente(dt, e.vx, e.vy || 0, e.vz, c, 0, -s, 0, 1, 0, s, 0, c); return this._anda(dt, e); }
  doCarro(dt, c){ const [bx, by, bz] = this.b, x = c.r00 * bx + c.r01 * by + c.r02 * bz, y = c.r10 * bx + c.r11 * by + c.r12 * bz, z = c.r20 * bx + c.r21 * by + c.r22 * bz;
    this._sente(dt, c.vx + c.wy * z - c.wz * y, c.vy + c.wz * x - c.wx * z, c.vz + c.wx * y - c.wy * x, c.r00, c.r10, c.r20, c.r01, c.r11, c.r21, c.r02, c.r12, c.r22);
    return this._anda(dt, { dir: c.dir, vira: c.f.vira, gas: c.gas, freio: c.freio, marcha: c.marcha, proxima: c.trocaT > 0 ? c.proxima : 0, ré: c.marcha < 0, treme: (c.S ? c.S.sai.tremeVolante : 0) + (c.V ? c.V.sai.treme : 0), puxa: c.dano.puxa, hz: c.S && c.S.sai.tremeVolante > .3 ? c.S.sai.hzVolante : c.V ? c.V.sai.hz : 0, manual: !c.f.auto && !c.f.motor.eletrico, t: c.t }); }
  _anda(dt, e){
    const A = this.a, s = this.sai, k = this.j.mole, g = Math.hypot(A[0], A[2]) / G; s.g = g;
    // cinto: a bobina trava com 0,45 g (UN R16) e segura o tronco; sem cinto, o volante para o peito
    if (g > .45) this.trava = .4; else this.trava = Math.max(0, this.trava - dt); s.cinto = this.cinto ? suave(0, .15, this.trava) : 0; if (g > 6){ this.bateu = 2.5; if (this.airbag && A[0] < -8 * G) s.airbag = 1; } this.bateu = Math.max(0, this.bateu - dt); s.largou = this.bateu > 1.2;
    const segura = 1 + .9 * s.cinto, h = dt / Math.ceil(dt * 240); this.F.teto = this.cinto ? 24 : 40;
    // o quanto pende parado na curva: 11° por g de lado, 8,5° por g de frente; com o encosto, para trás quase não vai
    const aL = -A[2] / G * 11 * k, aF = -A[0] / G * (A[0] > 0 ? 3.5 : 8.5 * k / segura), aC = lim(A[1], -G, 4 * G) / (this.C.w * this.C.w), cL = -aL * .55 + lim(-A[2] / G * 5, -14, 14), cF = -A[0] / G * (A[0] > 0 ? 7 : 9);
    for (let t = 0; t < dt - 1e-9; t += h){ this.L.passo(h, lim(aL, -26, 26)); this.F.passo(h, lim(aF, -9, this.cinto ? 60 : 400)); this.C.passo(h, -aC); this.cl.passo(h, lim(cL, -32, 32)); this.cf.passo(h, lim(cF, -48, 60)); }
    s.lado = this.L.x; s.frente = this.F.x; s.cima = Math.max(-.045, this.C.x); s.cabLado = this.cl.x; s.cabFrente = this.cf.x;
    // volante: 16 voltas de volante para uma de roda. A mão acompanha até 90° e aí troca
    const ant = this.vol, v = s.volante = (e.dir || 0) * (e.vira || .61) * 57.3 * 16 + (e.puxa || 0) * 16 + (e.treme ? e.treme * Math.sin((this.fase = ((this.fase || 0) + dt * 6.283 * Math.min(e.hz || 8, 18)))) : 0), d = v - ant; this.vol = v; this.mE += d; this.mD += d; s.trocaMao = Math.max(0, s.trocaMao - dt / .28); const [E0, D0] = this.j.maos;
    if (Math.abs(this.mE) > 90){ this.mE = v > 0 === this.mE > 0 ? -30 * Math.sign(this.mE) : 0; s.trocaMao = 1; } if (Math.abs(this.mD) > 105){ this.mD = v > 0 === this.mD > 0 ? -15 * Math.sign(this.mD) : 0; s.trocaMao = 1; } if (Math.abs(v) < 6){ const q = Math.exp(-dt * 5); this.mE *= q; this.mD *= q; }
    s.maoE = E0 === null ? null : E0 + this.mE; s.maoD = D0 + this.mD;
    // marcha: a mão sai do volante e o pé esquerdo afunda a embreagem na hora em que a Física troca
    const man = e.manual ?? this.manual, p = e.proxima || 0; if (man && p && this.tM > this.dM * .55 && p !== this.alvoM){ this.tM = 0; this.alvoM = p; } if (!p) this.alvoM = 0; this.tM += dt; const u = this.tM / this.dM; s.maoMarcha = man ? suave(0, .22, u) * (1 - suave(.75, 1.15, u)) : 0; s.embreagem = man ? suave(0, .15, u) * (1 - suave(.55, 1, u)) : 0;
    const T = Math.exp(-dt * 14); s.acelerador += ((e.gas || 0) * (1 - s.embreagem) - s.acelerador) * (1 - T); s.freio += ((e.freio || 0) - s.freio) * (1 - T);
    // olhar: entra na curva antes do corpo; espelho a cada 6 a 11 s
    const tt = (this.tt = (this.tt || this.semente * 3.7) + dt), ciclo = 6 + (this.semente * 2.7) % 5, esp = tt % ciclo < .55 && Math.abs(v) < 40 ? (Math.floor(tt / ciclo) % 3 ? 32 : -38) : 0; this.olha += (lim(v * .16, -38, 38) + esp - this.olha) * (1 - Math.exp(-dt * 9)); s.olha = this.olha; return s; }
}
