// A Magrela, na ordem em que o Blueprint faz a conta. Cada bloco numerado é um bloco do LEIA. +X frente, +Y direita; inclina + = direita.
const g = 9.8, G = Math.PI / 180, cl = (v, a, b) => Math.max(a, Math.min(b, v)), vai = (de, a, passo) => de + cl(a - de, -passo, passo);
export function cria(J, o = {}) {
  const { corpo: B, andar: A, inclinar: I, ginga: W, parado: P, freio: F } = J, m = B.massa_bicicleta_kg + B.massa_gente_kg, E = B.entre_eixos_m;
  const C = { x: 0, y: 0, psi: 0, v: 0, f: 0, wf: 0, gu: 0, ped: 0, br: 0, tr: 0, der: 0, pe: 1, t: 0, pedal: 0, rpm: 0, molhado: !!o.molhado, rampa: o.rampa || 0 };   // rampa: subida em graus
  C.passo = (dt, e) => {                                                          // e: {w, s, shift, espaco, dir}
    C.t += dt; const kmh = C.v * 3.6;
    // 1. pedal e velocidade
    C.ped = vai(C.ped, e.w && !e.s && !e.espaco ? 1 : 0, dt / A.solta_a_tecla_s);
    const topo = (e.shift ? A.shift_kmh : A.normal_kmh) / 3.6, pot = e.shift ? A.potencia_shift_w : A.potencia_w;
    const perde = (C.v > .02 ? A.rolagem * g : 0) + .5 * A.ar_kg_m3 * A.arrasto_CdA_m2 * C.v * C.v / m + g * Math.sin(C.rampa * G);
    const quer = cl((topo - C.v) * A.chega_ganho_por_s, 0, A.arranque_m_s2) + (C.v < topo + .3 ? perde : 0);
    const emp = C.ped * cl(quer, 0, pot / m / Math.max(C.v, .5));
    // 2. freio
    C.br = vai(C.br, e.s ? 1 : 0, dt / F.sobe_s); C.tr = vai(C.tr, e.espaco ? 1 : 0, dt / F.sobe_s);
    const fr = Math.max(C.br * (C.molhado ? F.dois_molhado_m_s2 : F.dois_seco_m_s2), C.tr * (C.molhado ? F.tras_molhado_m_s2 : F.tras_seco_m_s2));
    const antes = C.v; C.v += (emp - perde) * dt; C.v = C.v > 0 ? Math.max(0, C.v - fr * dt) : (C.pe && !e.w ? 0 : Math.max(0, C.v)); C.a = (C.v - antes) / dt;
    // 3. inclinação pedida: a menor entre o guidão no batente e o limite do chão
    const lim = (C.molhado ? I.max_molhado_graus : I.max_seco_graus) * G, kGuidao = Math.tan(I.guidao_max_graus * G) / E;
    const kMax = Math.min(kGuidao, g * Math.tan(lim) / Math.max(C.v * C.v, .01)), alvo = e.dir * Math.atan(C.v * C.v * kMax / g);
    const w = I.rigidez_por_s, d0 = C.f - alvo, q = C.wf + w * d0, ex = Math.exp(-w * dt); C.f = cl(alvo + (d0 + q * dt) * ex, -lim, lim); C.wf = (C.wf - w * q * dt) * ex;   // conta fechada: igual em qualquer taxa de quadros
    // 4. quem vira: devagar o guidão, andando a inclinação
    const mist = cl((kmh - 6) / 6, 0, 1), kI = g * Math.tan(C.f) / Math.max(C.v * C.v, 1), kG0 = Math.tan(C.gu) / E;
    C.gu = vai(C.gu, Math.atan(E * (mist < 1 ? e.dir * kMax * (1 - mist) + kI * mist : kI)), dt * I.guidao_max_graus * G / I.guidao_tempo_s);
    const k = kG0 * (1 - mist) + kI * mist; C.k = k; C.r = C.v * k; C.psi += C.r * dt;
    // 5. roda de trás travada: a traseira abre para fora da curva e volta
    const abre = e.espaco && C.v > 1.5; C.der = abre ? cl(C.der + (Math.sign(C.f) * F.derrapa_graus_por_s * cl(Math.abs(C.f) / (8 * G), 0, 1) * dt), -F.derrapa_ate_graus, F.derrapa_ate_graus) : vai(C.der, 0, F.derrapa_ate_graus / F.volta_s * dt);
    C.travada = !!(e.espaco && C.v > .3);
    // 6. ginga e pé no chão (só no desenho)
    const gi = cl(1 - kmh / W.some_em_kmh, 0, 1) * (1 - C.pe), s = Math.sin(2 * Math.PI * W.ciclos_por_s * C.t);
    C.pe = vai(C.pe, kmh < P.pe_no_chao_abaixo_kmh && !e.w ? 1 : 0, dt / P.tempo_s);
    C.verInclina = C.f / G + gi * W.inclina_graus * s - C.pe * P.inclina_para_a_esquerda_graus; C.verGuidao = C.gu / G - gi * W.guidao_graus * s;
    C.verNariz = -fr * F.mergulho_graus_por_m_s2 * (C.v > 0 ? 1 : 0); C.verGuinada = C.psi / G + C.der;
    // 7. pedal e rodas: roda livre quando não empurra
    C.empurra = C.ped > .5 && C.v < topo + .3; C.rpm = C.empurra ? C.v / (2 * Math.PI * B.raio_roda_m) / B.voltas_da_roda_por_pedalada * 60 : 0; C.pedal += C.rpm * 6 * dt;
    C.x += Math.cos(C.psi) * C.v * dt; C.y += Math.sin(C.psi) * C.v * dt;
  };
  return C;
}
