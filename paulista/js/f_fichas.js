// Do catálogo (campo/carros/catalogo/carros.json) para a ficha de física. Quem chama lê o JSON e passa o objeto: aqui não há fetch nem disco.
// O catálogo traz massa, potência, torque, pneu, tração, ABS e medidas. O resto (mola, amortecedor, relação de marcha, centro de massa) é ESTIMADO por classe e marcado em ficha.estimado.
import { G, GRAU, lim } from './f_nucleo.js?v=68';
import { novoPneu } from './f_pneu.js?v=68';
const CV = 735.5, KGFM = 9.80665, RPM = Math.PI / 30;
// jeito de cada classe. hz: frequência da mola [frente, trás]; am: amortecimento; rola: graus de inclinação por g; cg: altura do centro de massa / altura do carro; frente: fração do peso na frente;
// sub: quanto a roda da frente cede em curva (graus por g); vira: giro máximo da roda (graus); lento: segundos de batente a batente no teclado
export const CLASSES = {
  popular:      { hz: [1.20, 1.38], am: .36, rola: 7.0, cg: .368, frente: .60, sub: 2.6, vira: 36, lento: .62, curso: .16 },
  antigo:       { hz: [1.15, 1.32], am: .32, rola: 7.8, cg: .380, frente: .60, sub: 2.8, vira: 36, lento: .78, curso: .16 },
  seda:         { hz: [1.18, 1.32], am: .37, rola: 6.2, cg: .385, frente: .60, sub: 2.8, vira: 35, lento: .70, curso: .17 },
  moderno:      { hz: [1.35, 1.52], am: .40, rola: 5.2, cg: .365, frente: .61, sub: 2.4, vira: 35, lento: .55, curso: .16 },
  suv:          { hz: [1.38, 1.52], am: .40, rola: 6.4, cg: .392, frente: .59, sub: 2.9, vira: 36, lento: .60, curso: .20 },
  picape:       { hz: [1.35, 1.85], am: .36, rola: 6.2, cg: .378, frente: .62, sub: 3.0, vira: 34, lento: .64, curso: .20 },
  furgao:       { hz: [1.40, 1.55], am: .33, rola: 7.2, cg: .385, frente: .46, sub: 2.2, vira: 34, lento: 1.0, curso: .16 },
  motorAtras:   { hz: [1.15, 1.42], am: .31, rola: 7.4, cg: .368, frente: .41, sub: 1.4, vira: 34, lento: .75, curso: .15 },
  tracaoTras:   { hz: [1.12, 1.26], am: .33, rola: 7.4, cg: .390, frente: .54, sub: 2.0, vira: 37, lento: .74, curso: .17 },
  eletrico:     { hz: [1.38, 1.48], am: .40, rola: 4.4, cg: .335, frente: .55, sub: 2.2, vira: 36, lento: .56, curso: .16 },
  esportivo:    { hz: [1.60, 1.72], am: .42, rola: 3.6, cg: .355, frente: .53, sub: 1.8, vira: 34, lento: .50, curso: .13 },
  onibus:       { hz: [1.05, 1.15], am: .30, rola: 6.0, cg: .350, frente: .36, sub: 2.5, vira: 45, lento: 1.7, curso: .20 },
};
const MOTOR_ATRAS = new Set(['fofoca', 'trambolho', 'taguatinga']);
export const ehEletrico = (c) => c.motorizacao === 'eletrico' || /^elétrico/i.test(c.motor || '');
export function classeDe(c){
  if (c.classe) return c.classe; if (ehEletrico(c)) return 'eletrico'; if (c.tipo === 3 || c.massa > 5000) return 'onibus'; if (c.tipo === 6 || c.tipo === 8) return 'furgao'; if (MOTOR_ATRAS.has(c.id)) return 'motorAtras';
  if (c.tracao === 'traseira' && c.ano < 1995) return 'tracaoTras'; if (c.tipo === 2) return 'suv'; if (c.tipo === 5) return 'picape'; if (c.tipo === 7) return 'esportivo'; if (c.ano >= 2018) return 'moderno'; if (c.tipo === 1) return 'seda'; return c.ano < 2000 ? 'antigo' : 'popular';
}
// "175/70 R13" -> largura, flanco e raio em metros
export function medidaPneu(s){ const m = /(\d+)\/([\d.]+)\s*R?\s*([\d.]+)/i.exec(s || '') || [0, 175, 70, 13], larg = m[1] / 1000, flanco = larg * m[2] / 100; return { larg, flanco, aro: +m[3], raio: m[3] * .0254 / 2 + flanco }; }

// ajuste: calibração por carro (calibrado.json): { rend, mu, lat, jeito }. jeito: qualquer campo de CLASSES, mais barraF (parte da barra na frente), troca (s), baixo (torque que falta em baixa, 0 a 1) e respira (atraso do acelerador, s)
// quantos cilindros: pelo texto do motor no catálogo (V8, 3 cil, L4); sem isso, 4
export function cilindrosDe(c){ const t = String(c.motor || ''), q = t.match(/\bV\s?(6|8|10|12)\b/i) || t.match(/(\d+)\s*(?:cil|em linha)/i) || t.match(/\b[LI](3|4|5|6)\b/); return q ? +q[1] : /tr[eê]s cil/i.test(t) ? 3 : 4; }
export function ficha(c, ajuste = {}){
  const cl = classeDe(c), K = { ...CLASSES[cl], ...(c.jeito || {}), ...(ajuste.jeito || {}) }, d = c.medidas_mm, pn = c.roda ? { larg: c.roda.larg, raio: c.roda.raio, flanco: c.roda.raio - c.roda.aro, aro: c.roda.aro * 2 / .0254 } : medidaPneu(c.pneu), eletrico = ehEletrico(c), cvt = !eletrico && c.marchas === 1, pesado = cl === 'onibus';
  const L = d.entre_eixos / 1000, larg = d.largura / 1000, alt = d.altura / 1000, bf = (d.bitola_diant || d.largura * .855) / 1000, bt = (d.bitola_tras || d.largura * .855) / 1000;
  const massa = (c.massa_uso || c.massa) + (c.massa_uso ? 0 : 90);                      // ordem de marcha + motorista e aparelho do teste
  const mu4 = pesado ? [420, 780] : [massa * .030, massa * .029], h = alt * K.cg, a = L * (1 - K.frente), b = L * K.frente;             // a: do centro de massa ao eixo da frente
  const Nf = massa * G * K.frente / 2, Nt = massa * G * (1 - K.frente) / 2, Mf = Nf / G - mu4[0], Mt = Nt / G - mu4[1], kf = Mf * (2 * Math.PI * K.hz[0]) ** 2, kt = Mt * (2 * Math.PI * K.hz[1]) ** 2, ms = 2 * (Mf + Mt);
  // barra estabilizadora: o que falta de rigidez para a inclinação por g da classe
  const rcF = cl === 'motorAtras' ? .06 : .05, rcT = cl === 'motorAtras' ? .22 : c.tracao === 'traseira' || cl === 'picape' ? .20 : .12, rc = rcF * K.frente + rcT * (1 - K.frente), braco = h - rc, quer = ms * G * braco / (K.rola * .92 * GRAU) + ms * G * braco, tem = .5 * kf * bf * bf + .5 * kt * bt * bt, falta = Math.max(0, quer - tem);
  const divF = K.barraF || (cl === 'motorAtras' ? .8 : .72);
  const ano = c.ano || 2015, muAno = pesado ? .80 : cl === 'esportivo' ? 1.08 : ano < 1985 ? .90 : ano < 2003 ? .92 : c.abs ? 1.0 : .95, mu = ajuste.mu || muAno;
  const Tmax = c.torque * KGFM, wT = Math.max(c.rpm_torque, 1000) * RPM, wP = c.rpm_cv * RPM, Pmax = c.cv * CV, vmax = (c.final_kmh || 150) / 3.6, n = cvt ? 6 : c.marchas || 5, R = pn.raio * .975, auto = !!c.automatico || cvt || (c.marchas === 6 && ano > 2015 && cl !== 'esportivo');
  // relações: última marcha chega à velocidade máxima perto do giro de potência; primeira para o carro arrancar cheio e cobrir até uns 45 km/h
  let marchas; if (eletrico) marchas = [c.reducao || 10.5]; else if (cvt){ const v1 = 38 / 3.6; marchas = [wP * R / v1, wP * R / vmax * .55]; } else { const ult = wP * R / vmax * (n >= 6 ? .72 : n === 5 && ano > 2000 ? .93 : 1), v1 = (n === 4 ? 38 : c.cv / massa > .085 ? 50 : 43) / 3.6, pri = wP * 1.05 * R / v1; marchas = []; for (let i = 0; i < n; i++){ const t = i / (n - 1), p = 1 - (1 - t) ** 1.28; marchas.push(pri * (ult / pri) ** p); } }
  const area = .82 * larg * alt, bc = lim((b + .85 * h) / L + .015, .5, .86);
  const f = {
    id: c.id, classe: cl, ano, massa, ms, h, a, b, L, len: d.comprimento / 1000, larg, alt, solo: (d.altura_solo || 140) / 1000, ed: d.balanco_diant / 1000, et: d.balanco_tras / 1000, bitola: [bf, bt], rc: [rcF, rcT], anti: [.12, .22],
    Ix: ms * (larg * larg * .13 + h * h * .22), Iy: massa * a * b * (cl === 'motorAtras' ? 1.0 : .93), Iz: ms * a * b * .92, mu4, k: [kf, kt], c: [2 * K.am * Math.sqrt(kf * Mf), 2 * K.am * Math.sqrt(kt * Mt)], arb: [2 * falta * divF / (bf * bf), 2 * falta * (1 - divF) / (bt * bt)],
    sobe: K.curso * .5, desce: K.curso * .5, Nest: [Nf, Nt], Nmola: [Mf * G, Mt * G], pneuMed: pn, R: pn.raio, larguraPneu: pn.larg, kPneu: pesado ? 900e3 : 150e3 + pn.larg * 320e3, Iroda: pesado ? 11 : .45 + 25 * pn.raio ** 2 * .22 * (pn.aro / 13),
    pneu: novoPneu({ mu, lat: ajuste.lat || (ano < 1985 ? .90 : .92), N0: massa * G / 4, sulco: ano < 2000 ? 4.5 : 5.5, kPa: pesado ? 750 : cl === 'suv' || eletrico ? 230 : 205, deriva: ano < 1985 ? 1.2 : 1, Lx: pn.raio * .55, Ly: pn.raio * 1.35 }),
    vira: K.vira * GRAU, sub: K.sub * GRAU, lento: K.lento, tracao: c.tracao, abs: !!c.abs, esp: c.esp ?? (!!c.abs && ano >= 2018), cvt, tetoV: eletrico ? vmax : 0, blocante: c.blocante || 0,
    freioTotal: (massa + (cl === 'picape' || cl === 'furgao' ? 350 : 0)) * G * 1.28, valvula: cl === 'picape' || cl === 'furgao' || cl === 'onibus', freioFrente: bc, freioAtraso: pesado ? .3 : .08, mao: Nt * 2 * 1.05,
    motor: { eletrico, Tmax, wT, wP, TP: Pmax / wP, wMax: eletrico ? (c.rpm_max ? c.rpm_max * RPM : vmax * 1.015 / R * (c.reducao || 10.5)) : wP * 1.08, wMin: eletrico ? 0 : (pesado ? 600 : 850) * RPM, I: eletrico ? .03 : pesado ? 2.4 : .07 + Tmax * .00055, freio: eletrico ? .22 : .11, baixo: K.baixo ?? .42 },
    marchas, re: eletrico ? marchas[0] : marchas[0] * .97, auto, troca: eletrico ? 0 : cl === 'esportivo' ? .22 : auto ? .16 : K.troca || (ano < 1990 ? .55 : .42), respira: K.respira || 0, rend: ajuste.rend || .90, cilindros: eletrico ? 0 : c.cilindros || cilindrosDe(c), direcaoAssistida: c.direcao_assistida ?? (ano >= 2004 || pesado || cl === 'picape' && ano > 1995), CdA: (c.cx || .36) * area * (ajuste.ar || 1),
  };
  f.estimado = ['massa do teste (+90 kg)', 'distribuição de peso', 'altura do centro de massa', 'mola, amortecedor e barra', 'relações de marcha', 'inércias', ...((c.estimado && c.estimado.campos) || [])]; return f;
}
// torque do motor (N·m) no giro w, pedal de 0 a 1. Passa pelos dois pontos publicados (torque máximo e potência máxima)
export function torqueMotor(m, w, gas){
  if (m.eletrico){ const cheio = Math.min(m.Tmax, m.TP * m.wP / Math.max(w, 1)); return w > m.wMax ? 0 : gas > .02 ? cheio * gas : -m.freio * Math.min(cheio, w * 1.2); }
  let t; if (w < m.wT){ const x = (m.wT - w) / m.wT; t = m.Tmax * (1 - (m.baixo ?? .42) * x * x); } else { const x = (w - m.wT) / (m.wP - m.wT), q = (m.Tmax - m.TP) / m.Tmax; t = m.Tmax * (1 - q * Math.abs(x) ** 1.8); if (w > m.wP) t *= 1 - .8 * (w - m.wP) / m.wP; }
  const atrito = m.Tmax * m.freio * (.55 + .75 * w / m.wP); if (w > m.wMax) return -atrito; return gas * (t + atrito) - atrito;
}
// Dois veículos que o catálogo ainda não tem. Números de ficha de memória (ESTIMADO); os de desempenho têm fonte no RELATORIO
export const EXTRAS = [
  { id: 'eletrico-prova', nome: 'Elétrico de prova', tipo: 0, ano: 2024, motorizacao: 'eletrico', massa: 1405, cv: 95, rpm_cv: 3700, torque: 18.4, rpm_torque: 1000, rpm_max: 13250, reducao: 10.4, tracao: 'dianteira', marchas: 1, pneu: '195/60 R16', abs: true, esp: true, cx: .30, zero_a_cem: 12.3, final_kmh: 150,
    medidas_mm: { comprimento: 4125, largura: 1770, altura: 1570, entre_eixos: 2700, balanco_diant: 790, balanco_tras: 635, altura_solo: 130, bitola_diant: 1530, bitola_tras: 1530 }, fonte: 'estimado' },
];
