// O coice por física: a arma empurra a mão, a mão segura a arma. Uma conta só; o que muda é a arma. Números do jogo.
// J: empurrão do tiro (N·s) | m: peso (kg) | h: altura do cano acima do ponto que gira (m) | I: preguiça de girar (kg·m²) | tempo: ferrolho no fundo e fechando (s) | partes: quanto do empurrão chega em cada hora | ombro: tem coronha | macio: quanto a arma escorrega na carne
export const ARMAS = {
  v9: { J: 3.5, m: .90, h: .093, I: .018, tempo: [.018, .062], partes: [.22, .96, -.18], ombro: 0, macio: 1 },          // três toques: empurrão, tranco do ferrolho, mergulho
  revolver: { J: 2.8, m: .95, h: .108, I: .017, tempo: [], partes: [1], ombro: 0, macio: 1.35 },                       // um tapa só, de uma vez, e a arma rola na palma
  doze: { J: 14.6, m: 3.3, h: .085, I: .52, tempo: [], partes: [1], ombro: 1, macio: .5 },                             // empurra o ombro e o tronco inteiro; as mãos só acompanham
  fuzil: { J: 7.2, m: 3.9, h: .050, I: .50, tempo: [.028, .070], partes: [.55, .60, -.15], ombro: 1, macio: .4 } };   // curto no ombro, e a tremida do ferrolho pesado
const pi2 = Math.PI * 2, lim = (x, a, b) => Math.min(b, Math.max(a, x));
export class Coice {
  constructor(nome = 'v9') { this.troca(nome); }
  troca(nome) { this.a = ARMAS[nome]; Object.assign(this, { th: 0, om: 0, el: 0, elv: 0, x: 0, v: 0, y: 0, vy: 0, fo: 0, fov: 0, fx: 0, fxv: 0, tr: 0, trv: 0, musc: 0, ordem: 0, t: 0, fila: [], aperto: .35, estica: 0 }); }
  tiro(maos = 2) { this.maos = maos; const a = this.a, t = this.t; a.partes.forEach((p, i) => this.fila.push([t + (i ? a.tempo[i - 1] : 0), 'J', p]));
    this.fila.push([t + .032, 'M', .30], [t + .058, 'M', .75], [t + .110, 'M', .55], [t + .20, 'M', .12]); } // o músculo esticado responde: reflexo curto, reflexo longo, vontade
  soco(p) { const a = this.a, d = 2 / (this.maos || 2), pg = a.J * p; // aqui o empurrão vira movimento
    if (a.ombro) { this.v += pg / 9; this.om += pg * a.h / a.I; this.trv += pg / 15; this.elv += pg * .011; }
    else { const I = a.I * (this.maos === 1 ? 2.45 : 4.0), M = this.maos === 1 ? 2.5 : 3.9; this.om += pg * a.h / I; this.v += pg / M; this.vy += pg * .036 * d; this.elv += pg * .16 * d ** .6; this.trv += pg / 34; }
    this.fov += pg * a.macio * .95; this.fxv += pg * a.macio * .072; this.bate = Math.abs(p); }
  passo(dt, aperto, maos) { this.maos = maos; this.aperto += (aperto - this.aperto) * (1 - Math.exp(-dt * 16)); this.t += dt; this.bate = 0;
    this.fila = this.fila.filter(([q, k, p]) => { if (q > this.t) return 1; if (k === 'J') this.soco(p); else this.ordem = Math.max(this.ordem, p); return 0; });
    this.ordem *= Math.exp(-dt * 14); this.musc += (this.ordem - this.musc) * (1 - Math.exp(-dt / (this.ordem > this.musc ? .014 : .120)));
    // quem segura o pulo é o aperto que já estava lá; o reflexo chega quando a arma já subiu e serve para trazer de volta
    const g = this.aperto, m = this.musc, k = maos === 1 ? .74 : 1, o = this.a.ombro, mola = (x, v, f, z, al = 0) => v + (-((pi2 * f) ** 2) * (x - al) - 2 * z * pi2 * f * v) * dt;
    this.om = mola(this.th, this.om, (o ? 1.7 + 1.1 * g + .8 * m : 2.9 + 2.7 * g + 1.0 * m) * k, .50 + .16 * g + .12 * m); this.th += this.om * dt;
    this.elv = mola(this.el, this.elv, 1.9 + .7 * m, .74); this.el += this.elv * dt;
    this.v = mola(this.x, this.v, o ? 3.4 : 2.6 + .9 * g + .6 * m, .66); this.x += this.v * dt; this.vy = mola(this.y, this.vy, 1.8, .70); this.y += this.vy * dt;
    this.fov = mola(this.fo, this.fov, 11 + 7 * g, .42 + .2 * g); this.fo += this.fov * dt; this.fxv = mola(this.fx, this.fxv, 12 + 6 * g, .5); this.fx += this.fxv * dt;
    this.trv = mola(this.tr, this.trv, 1.5, .72); this.tr += this.trv * dt; this.estica = lim(Math.abs(this.th) * 6 + Math.abs(this.x) * 9, 0, 1); }
  get giro() { return this.th + this.el * .14; } // quanto o cano subiu, em radianos
}
