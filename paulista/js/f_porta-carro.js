// PORTA DE CARRO COM PESO: a maçaneta cede antes, o trinco solta, a borracha empurra, o limitador segura em dois pontos, o ar preso freia o fim e o trinco pega em um ou dois dentes.
// Ela só anda quando alguém ou alguma coisa a empurra: mão, gravidade na ladeira, vento, embalo do carro ou o que está ao lado.
//   const p = new PortaDoCarro(dobradicasDoCarro(info.pronto).porta_f_e, { vidros: 0 });
//   por passo:  p.maos = [{ em: 'macaneta', F: 30 }, { em: 'borda', F: 40, para: 'abre' }];  p.passo(dt, { g, vento: [vx, vz], limite })
//   p.sai: { macaneta (0 a 1), ang, vel, aberta (0 a 1), estado: 'fechada' | 'meio_trinco' | 'solta', forcaNaMao }      p.eventos: maçaneta, trinco, segurou, encostou, bateu, meio_trinco, trancada
import { lim, suave } from './f_nucleo.js?v=72';
// maçaneta comum: uns 24 N com o limitador de curso, 13 sem (patente US 10385602). O curso e o ponto em que o trinco solta são ESTIMADOS (o pedido da Animação fala em 2 a 3 cm)
export const TRINCO = { curso: .030, solta: .024, k: 24 / .024, pre: 3, volta: .12 };
const BORRACHA = { ate: .055, forca: 150 }, AR = { ate: .30, c: 13 }, DENTE = { meio: .040, cheio: 0, vMeio: .18, vCheio: .85 };      // ESTIMADO: borracha de volta inteira 150 N na fechadura; ar preso com os vidros fechados
export class PortaDoCarro {
  constructor(dob, { vidros = 0, trancada = false, crianca = false } = {}){ this.d = dob; this.vidros = vidros; this.trancada = trancada; this.travaCrianca = crianca; this.x = 0; this.maos = []; this.eventos = []; this.estado = dob.presa ? 'fechada' : 'solta'; this.R = dob.braco * 2; this.soltou = false; this.s = Math.sign(dob.eixo[1]) || 1; this.trava0 = dob.trava; dob.trava = null; dob.presa = false; this.presa = this.estado === 'fechada'; this.dente = this.presa ? 0 : null; this.sai = { macaneta: 0, ang: dob.a, vel: 0, aberta: 0, estado: this.estado, forcaNaMao: 0 }; }
  // onde cada pega fica, em metros da dobradiça
  braco(em){ return em === 'macaneta' ? this.R * .88 : em === 'borda' ? this.R * .97 : em === 'puxador' ? this.R * .62 : em === 'palma' ? this.R * .75 : this.R * .8; }
  passo(dt, { g = null, vento = null, limite } = {}){ const d = this.d, T = TRINCO; let puxa = 0, Tm = 0, fm = 0; for (const m of this.maos){ if (m.em === 'macaneta' || m.em === 'trinco_de_dentro'){ puxa = Math.max(puxa, m.F); if (!this.presa && m.para !== 'fecha') Tm += m.F * this.braco(m.em); } else { const s = m.para === 'fecha' ? -1 : 1; Tm += s * m.F * this.braco(m.em); } fm = Math.max(fm, m.F); }
    // a maçaneta anda primeiro, contra a mola dela; solta, volta em 0,12 s
    const alvo = lim((puxa - T.pre) / T.k, 0, T.curso), x0 = this.x; this.x += lim(alvo - this.x, -T.curso / T.volta * dt, .25 * dt); if (x0 < .002 && this.x >= .002) this.eventos.push({ tipo: 'maçaneta' });
    if (this.presa){ const dentro = this.maos.some((m) => m.em === 'trinco_de_dentro'); if (x0 < T.solta && this.x >= T.solta){ if (this.trancada || (dentro && this.travaCrianca) || d.emperrada) this.eventos.push({ tipo: d.emperrada ? 'emperrada' : 'trancada' }); else { this.presa = false; this.dente = null; this.livreT = 0; d.dorme = false; this.eventos.push({ tipo: 'trinco' }); } } if (this.presa){ d.w = 0; d.a = this.dente; this.sai.forcaNaMao = Math.max(puxa, fm); return this._sai(); } }
    this.livreT = (this.livreT || 0) + dt; const segura = this.x >= T.solta; /* com a maçaneta puxada o trinco não pega de novo */ let ex = Tm;
    // borracha: perto de fechada, empurra para fora. Ar preso: freia a porta que fecha com os vidros em cima
    if (d.a < BORRACHA.ate) ex += BORRACHA.forca * this.R * (1 - d.a / BORRACHA.ate) ** 1.4 * .5; if (d.w < 0 && d.a < AR.ate) ex -= d.w * AR.c * (1 - this.vidros) * (1 - d.a / AR.ate);
    // vento contra a folha: metade da densidade do ar x área x velocidade x a parte dela que bate de frente na folha, na metade do braço. vento: [frente, direita] no referencial do carro, já somado o andar do carro
    if (vento){ const an = d.a, nx = Math.sin(an), nz = this.s * Math.cos(an), vn = vento[0] * nx + vento[1] * nz, V = Math.hypot(vento[0], vento[1]), A = this.R * 1.05 * lim(an / .25, 0, 1); /* fechada, a lata do carro protege a folha */ ex += .6 * 1.1 * A * vn * V * this.R * .5; }
    d.F += ex; if (ex) d.dorme = false; d.limite = limite; const w0 = d.w, a0 = d.a; d.passo(dt, g, 0); if (!g && d.dorme && Math.abs(ex) > d.atrito){ d.dorme = false; }
    // trinco: dois dentes. Devagar demais, para no primeiro e a porta fica mal fechada
    const v = -Math.min(w0, d.w) * this.R; if (!segura && this.livreT > .05 && d.w <= 0 && a0 > DENTE.meio && d.a <= DENTE.meio && v < DENTE.vCheio && v >= DENTE.vMeio){ this._pega(DENTE.meio, v); } else if (!segura && this.livreT > .05 && d.a <= .004 && w0 < 0 && v >= DENTE.vMeio * .5){ this._pega(0, v); }
    for (const e of d.eventos.splice(0)) this.eventos.push(e); this.sai.forcaNaMao = Math.max(puxa, fm); return this._sai(); }
  _pega(a, v){ const d = this.d; this.presa = true; this.dente = a; d.a = a; const E = .5 * d.I * d.w * d.w; d.w = 0; d.dorme = true; d.eventos.length = 0; this.eventos.push({ tipo: a ? 'meio_trinco' : 'bateu', v, E, fechou: true }); }
  _sai(){ const s = this.sai, d = this.d; s.macaneta = this.x / TRINCO.curso; s.ang = d.a; s.vel = d.w; s.aberta = d.a / d.max; s.estado = this.estado = this.presa ? this.dente ? 'meio_trinco' : 'fechada' : 'solta'; return s; }
}
// quanto a mão puxa para levar a porta até um ângulo em um ritmo de gente. pega: 'macaneta' só até uns 12 graus; depois a mão troca para a 'borda'
export function maoQueLeva(p, alvo, { ritmo = 1.0, teto = 90, pega = null } = {}){ const d = p.d, em = pega || (d.a < .20 && alvo > d.a ? 'macaneta' : 'borda'), r = p.braco(em), falta = alvo - d.a, w = lim(falta * 5, -ritmo / r, ritmo / r), F = ((w - d.w) * d.I * 9 - d.passivo() + Math.sign(falta) * d.atrito) / r; if (p.presa) return [{ em: 'macaneta', F: suave(0, 1, 1) * 30 }]; const para = F < 0 ? 'fecha' : 'abre'; if (em === 'macaneta' && para === 'fecha') return []; return [{ em, F: Math.min(teto, Math.abs(F)), para }]; }
