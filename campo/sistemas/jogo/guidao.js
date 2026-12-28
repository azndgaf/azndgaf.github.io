// O guidão. Acima de 20 km/h manda a física (contraesterço, inclinação, pneu). Abaixo de 18, a física de campo/fisica/moto.js perde o equilíbrio e vira para o lado contrário:
// aí a moto segue a conta simples de bicicleta (ângulo do guidão e entre-eixos), já com a inclinação que a curva pede, e entrega o estado pronto para a física assumir.
const lim = (v, a, b) => v < a ? a : v > b ? b : v;
export function passoMoto(m, dt, ter, gas, freio, lado, mao){ const v0 = Math.abs(m.v), L = m.f.L; m.lento = v0 < (m.lento ? 5.6 : 5) && !m.caida;
  if (!m.lento){ m.comando(gas, freio, lado * .64, mao, dt); m.passo(dt, ter); if (m.caida || !(Math.abs(m.v) < 5)) return; m.lento = true; m.guia = Math.atan(m.giro * L / Math.max(Math.abs(m.v), 1)); return; }
  const x = m.x, z = m.z, yaw = m.yaw, teto = Math.min(.6, Math.atan(L * 9.81 * .36 / Math.max(v0 * v0, .5))), quer = lado * teto; m.guia = lim((m.guia ?? 0) + lim(quer - (m.guia ?? 0), -dt * 2.4, dt * 2.4), -teto, teto);
  m.fi = m.dfi = m.est = m.vy = m.giro = m.alvo = 0; m.comando(gas, freio, 0, mao, dt); m.lado = m.lado0 = 0; m.passo(dt, ter); if (m.caida){ m.caida = false; m.v = 0; }
  const w = m.v * Math.tan(m.guia) / L; m.yaw = yaw - w * dt; const y = yaw - w * dt / 2; m.x = x + Math.cos(y) * m.v * dt; m.z = z - Math.sin(y) * m.v * dt; m.fi = m.alvo = Math.atan(m.v * w / 9.81); m.dfi = m.vy = 0; m.giro = w; m.est = m.guia; }
