// Conta do carro no jeito do Chaos Vehicle, refeita por nós (não é o código da Epic). SI por dentro. +X frente, +Y direita, +Z cima, guinada + = direita.
const lin = (t, x) => { if (x <= t[0][0]) return t[0][1]; for (let i = 1; i < t.length; i++) if (x <= t[i][0]) { const [a, b] = t[i - 1], [c, d] = t[i]; return b + (d - b) * (x - a) / (c - a); } return t.at(-1)[1]; };
const cl = (v, a, b) => Math.max(a, Math.min(b, v)), g = 9.8, G = Math.PI / 180;
export { lin, cl, g, G };
export function cria(J, o = {}) {
  const M = J.MovementComponent, E = J.EngineSetup, T = J.TransmissionSetup, F = J.RodaFrente, R = J.RodaTras, P = J.por_fora;
  const m = M.Mass, L = 2.464, a = M.CentroDeMassa_alvo_cm.atras_do_eixo_da_frente / 100, b = L - a, h = M.CentroDeMassa_alvo_cm.altura_do_chao / 100, tr = .7275;
  const Iz = m / 12 * (3.7 ** 2 + 1.6 ** 2), Iy = m / 12 * (3.7 ** 2 + 1.1), Ix = m / 12 * (1.6 ** 2 + 1.1);
  const rodas = [[a, -tr, F], [a, tr, F], [-b, -tr, R], [-b, tr, R]].map(([x, y, f]) => {
    const ms = m * (x > 0 ? b : a) / L / 2, k = f.SpringRate * 100;                 // campo x100 = N/m
    return { x, y, f, k, c: 2 * f.SuspensionDampingRatio * Math.sqrt(k * ms), c0: f.SuspensionMaxDrop / 100, N: ms * g, cp: f.SuspensionMaxDrop / 100 };
  });
  const C = { x: 0, y: 0, psi: 0, vx: 0, vy: 0, r: 0, z: 0, vz: 0, p: 0, wp: 0, q: 0, wq: 0, st: 0, th: 0, br: 0, marcha: 1, troca: 0, rpm: E.EngineIdleRPM, t: 0, ax: 0, ay: 0, rodas, atrito: o.atrito ?? 1, chao: o.chao || (() => 0), ajuda: o.ajuda ?? true, m, L };
  const re = F.WheelRadius / 100;
  C.passo = (dt, e) => {                                                            // e: {w, s, dir (-1..1), mao}
    const v = Math.hypot(C.vx, C.vy), kmh = Math.abs(C.vx) * 3.6;
    // teclas -> pedais e volante
    let ac = e.mao ? 0 : e.w, fr = e.s;
    if (C.marcha > 0 && fr && C.vx < 1) { C.marcha = -1; C.troca = 0; } if (C.marcha < 0 && ac && C.vx > -1) { C.marcha = 1; C.troca = 0; }
    if (C.marcha < 0) [ac, fr] = [fr, ac];
    C.th += cl(ac - C.th, -dt / .03, dt / P.acelerador_sobe_s); C.br += cl(fr - C.br, -dt / .03, dt / P.freio_sobe_s);
    const volta = e.dir === 0 || e.dir * C.st < 0, taxa = volta ? 1 / P.volante.s_volta_ao_centro : 1 / lin(P.volante.s_ate_o_maximo_por_kmh, kmh);
    C.st += cl(e.dir - C.st, -taxa * dt, taxa * dt);
    const max = F.MaxSteerAngle * lin(J.SteeringSetup.SteeringCurve_kmh_fracao, kmh) * G, del = C.st * max;
    // motor e câmbio
    const rel = C.marcha < 0 ? -T.ReverseGearRatios[0] * T.FinalRatio : T.ForwardGearRatios[C.marcha - 1] * T.FinalRatio;
    C.rpm = cl(Math.abs(C.vx / re * rel) * 30 / Math.PI, E.EngineIdleRPM, E.MaxRPM);
    if (C.troca > 0) C.troca -= dt; else if (C.marcha > 0) {
      if (C.rpm > T.ChangeUpRPM && C.marcha < T.ForwardGearRatios.length) { C.marcha++; C.troca = T.GearChangeTime; } else if (C.rpm < T.ChangeDownRPM && C.marcha > 1) { C.marcha--; C.troca = T.GearChangeTime; }
    }
    let tq = C.troca > 0 ? 0 : C.th * E.MaxTorque * lin(E.TorqueCurve_rpm_fracao, C.rpm) - (1 - C.th) * E.EngineBrakeEffect * E.MaxTorque * (C.rpm > E.EngineIdleRPM + 50 ? C.rpm / E.MaxRPM : 0);
    const trac = tq * rel * T.TransmissionEfficiency / 2, div = J.DifferentialSetup.DifferentialType === 'AllWheelDrive' ? J.DifferentialSetup.FrontRearSplit : 1;
    let Fx = 0, Fy = 0, Mz = 0, Mp = 0, Mq = 0, Fz = -m * g;
    const cs = Math.cos(C.psi), sn = Math.sin(C.psi);
    for (const w of rodas) {                                                        // mola
      const wx = C.x + cs * w.x - sn * w.y, wy = C.y + sn * w.x + cs * w.y;
      let alto = -9; for (let i = -4; i <= 4; i++) { const u = i / 4 * re * .98; alto = Math.max(alto, C.chao(wx + cs * u, wy + sn * u) - re + Math.sqrt(re * re - u * u)); }
      const cmp = w.c0 + alto - (C.z + C.p * w.x - C.q * w.y), curso = w.c0 + w.f.SuspensionMaxRaise / 100;
      w.vc = (cmp - w.cp) / dt; w.cp = cmp; w.cmp = cmp;
      w.N = cmp <= 0 ? 0 : Math.max(0, w.k * Math.min(cmp, curso) + w.c * cl(w.vc, -2, 2) + (cmp > curso ? (cmp - curso) * 2.5e5 : 0));
    }
    for (const [l, d] of [[0, 1], [2, 3]]) { const dif = (rodas[l].cmp - rodas[d].cmp) * rodas[l].k * rodas[l].f.RollbarScaling; rodas[l].B = dif; rodas[d].B = -dif; }
    const ack = (w) => { if (w.x < 0 || Math.abs(del) < 1e-4) return w.x < 0 ? 0 : del; const Rr = L / Math.tan(del); return Math.atan(L / (Rr - w.y)); };
    for (const w of rodas) {                                                        // pneu
      const d = ack(w), c = Math.cos(d), s = Math.sin(d), ux = C.vx - C.r * w.y, uy = C.vy + C.r * w.x, lx = c * ux + s * uy, ly = -s * ux + c * uy;
      const cabe = w.N * C.atrito * w.f.FrictionForceMultiplier, fre = (C.br * w.f.MaxBrakeTorque * 1 + (e.mao ? w.f.MaxHandBrakeTorque : 0)) / re;
      let dr = w.f.bAffectedByEngine ? trac * (w.x > 0 ? div : 1 - div) / re : 0, brk = fre; const freia = fre > Math.abs(dr);
      if (w.f.bABSEnabled && freia) brk = Math.min(brk, cabe); if (w.f.bTractionControlEnabled) dr = cl(dr, -cabe, cabe);
      const para = m / 4 * .4 / dt; let fl = freia ? -Math.sign(lx) * Math.min(brk, para * Math.abs(lx)) : dr;
      w.al = Math.atan2(Math.abs(ly), Math.abs(lx)); let ft = Math.min(Math.min(w.al, 8 * G) * w.f.CorneringStiffness * 100, para * Math.abs(ly)) * -Math.sign(ly);
      const tam = Math.hypot(fl, ft), clip = cabe / tam; w.solta = clip < 1; if (clip < 1) { fl *= clip; ft *= clip * Math.max(clip, w.f.SideSlipModifier); }
      if (!w.N) fl = ft = 0;
      const bx = c * fl - s * ft, by = s * fl + c * ft; Fx += bx; Fy += by; Mz += w.x * by - w.y * bx; const n = w.N + w.B; Fz += n; Mp += n * w.x; Mq -= n * w.y;
    }
    Mp += Fx * h; Mq -= Fy * h;
    const area = M.ChassisWidth * M.ChassisHeight / 1e4 * .85; Fx -= .5 * 1.2 * M.DragCoefficient * area * C.vx * Math.abs(C.vx) + 100 * cl(C.vx, -1, 1);
    // ajuda de guinada (por fora do Chaos)
    const U = P.guinada; C.beta = v > 2 ? Math.atan2(C.vy, Math.abs(C.vx)) : 0; let aj = 0;
    if (C.ajuda && v * 3.6 > U.comeca_kmh && C.marcha > 0) {
      const teto = U.aderencia_usada * C.atrito * 1.05 * g / v, alvo = cl(C.vx * Math.tan(del) / (L * (1 + U.subesterco_s2_m2 * C.vx * C.vx)), -teto, teto);
      const passou = Math.sign(C.beta) * Math.max(0, Math.abs(C.beta) - U.escorrega_livre_graus * G);
      const vai = e.mao ? U.mao_guinada_rad_s * C.st * (1 - Math.abs(C.beta) / (U.mao_segura_em_graus * G)) : alvo;
      aj = cl(U.ganho_por_s * (vai - C.r) + (e.mao ? 0 : U.segura_por_s2 * passou), -U.teto_rad_s2, U.teto_rad_s2) * cl((v * 3.6 - U.comeca_kmh) / (U.cheia_kmh - U.comeca_kmh), 0, 1);
    }
    C.aj = aj;
    C.ax = Fx / m; C.ay = Fy / m; C.vx += (C.ax + C.r * C.vy) * dt; C.vy += (C.ay - C.r * C.vx) * dt; C.r += (Mz / Iz + aj) * dt;
    C.vz += Fz / m * dt; C.wp += Mp / Iy * dt; C.wq += Mq / Ix * dt; C.z += C.vz * dt; C.p += C.wp * dt; C.q += C.wq * dt;
    C.psi += C.r * dt; C.x += (Math.cos(C.psi) * C.vx - Math.sin(C.psi) * C.vy) * dt; C.y += (Math.sin(C.psi) * C.vx + Math.cos(C.psi) * C.vy) * dt; C.t += dt; C.del = del; C.v = v;
  };
  return C;
}
