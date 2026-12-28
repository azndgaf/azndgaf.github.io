// Esqueleto físico (etapa 1 do recado CD): o corpo de uma pessoa como 15 peças rígidas ligadas por juntas com limite anatômico, no motor de física Jolt
// (jolt-physics, licença MIT). Este arquivo só tem a física: roda igual no navegador e no teste sem tela. Quem desenha é js/boneco_tela.js.
// As medidas das peças vêm dos ossos do avatar de verdade (data/esqueleto.json, tirado do modelo); as massas, da tabela de Winter (frações do peso do corpo).
// Nesta etapa os músculos estão desligados: o boneco é solto, só com um atrito leve nas juntas. O objetivo é o esqueleto certo, que cai como gente e não explode.

// fração da massa do corpo em cada peça. Fonte: Winter, Biomechanics and Motor Control of Human Movement (dados de Dempster), como publicados na documentação
// do Visual3D (wiki.has-motion.com/Segment_Mass): cabeça e pescoço 0,081; tronco 0,497 = bacia 0,142 + tórax e abdômen 0,355; braço 0,028; antebraço 0,016;
// mão 0,006; coxa 0,100; perna 0,0465; pé 0,0145. A divisão de 0,355 em tórax 0,216 e abdômen 0,139 é a da mesma tabela de Winter, citada de memória (a conferir).
export const FRACAO = { bacia: .142, abdomen: .139, torax: .216, cabeca: .081, braco: .028, antebraco: .016, mao: .006, coxa: .100, perna: .0465, pe: .0145 };
export const SOMA_FRACOES = FRACAO.bacia + FRACAO.abdomen + FRACAO.torax + FRACAO.cabeca + 2 * (FRACAO.braco + FRACAO.antebraco + FRACAO.mao + FRACAO.coxa + FRACAO.perna + FRACAO.pe);
const G = Math.PI / 180;
// quantas vezes o motor repassa as juntas a cada passo (o padrão dele é 10 e 2): mais repasses seguram melhor o limite quando o corpo inteiro cai em cima de uma mão
export const AJUSTE = { passosV: 20, passosP: 6, colisoes: 2 }; let PASSOS_V = 20, PASSOS_P = 6;
// limites das juntas, em graus (valores de amplitude de movimento de referência de fisioterapia, arredondados; são alvos de projeto, não medição nossa).
// cone: [abre para os lados, abre para frente e para trás] em torno do eixo de descanso; torcao: giro ao longo do osso; atrito: resistência passiva da junta, em N·m
export const LIMITES = {
  cintura: { cone: [20, 25], torcao: 15, atrito: 6 }, peito: { cone: [20, 25], torcao: 20, atrito: 6 }, pescoco: { cone: [35, 40], torcao: 55, atrito: 2 },
  ombro: { cone: [80, 85], torcao: 70, atrito: 1.5, avanco: 0 }, cotovelo: { min: -8, max: 140, atrito: 1 }, punho: { cone: [25, 50], torcao: 15, atrito: .4 },
  quadril: { cone: [40, 70], torcao: 30, atrito: 3, avanco: 40 }, joelho: { min: -135, max: 4, atrito: 2 }, tornozelo: { cone: [15, 28], torcao: 10, atrito: 1 },
};
// as 15 peças: nome, peça-mãe, junta que liga as duas, fração de massa
// torque máximo por junta, em N·m, para 76 kg (partida do recado CZ: referência geral de biomecânica, a calibrar)
export const TORQUE = { quadril: 250, joelho: 220, tornozelo: 140, cintura: 250, peito: 250, pescoco: 40, ombro: 80, cotovelo: 70, punho: 15 };
export const PECAS = [
  ['bacia', null, null, 'bacia'], ['abdomen', 'bacia', 'cintura', 'abdomen'], ['torax', 'abdomen', 'peito', 'torax'], ['cabeca', 'torax', 'pescoco', 'cabeca'],
  ['bracoE', 'torax', 'ombro', 'braco'], ['antebracoE', 'bracoE', 'cotovelo', 'antebraco'], ['maoE', 'antebracoE', 'punho', 'mao'],
  ['bracoD', 'torax', 'ombro', 'braco'], ['antebracoD', 'bracoD', 'cotovelo', 'antebraco'], ['maoD', 'antebracoD', 'punho', 'mao'],
  ['coxaE', 'bacia', 'quadril', 'coxa'], ['pernaE', 'coxaE', 'joelho', 'perna'], ['peE', 'pernaE', 'tornozelo', 'pe'],
  ['coxaD', 'bacia', 'quadril', 'coxa'], ['pernaD', 'coxaD', 'joelho', 'perna'], ['peD', 'pernaD', 'tornozelo', 'pe'],
];
// contas pequenas de vetor e quatérnio em números simples (para não criar objetos do motor a cada quadro)
const sub = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], soma = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], esc = (a, k) => [a[0] * k, a[1] * k, a[2] * k], comp = (a) => Math.hypot(a[0], a[1], a[2]);
const uni = (a) => { const l = comp(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; }, cruz = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], ponto = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
export const qMul = (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
export const qInv = (q) => [-q[0], -q[1], -q[2], q[3]];
export const qGira = (q, v) => { const u = [q[0], q[1], q[2]], t = esc(cruz(u, v), 2); return soma(soma(v, esc(t, q[3])), cruz(u, t)); };
const qEixo = (e, ang) => { const s = Math.sin(ang / 2); return [e[0] * s, e[1] * s, e[2] * s, Math.cos(ang / 2)]; };
const qDeAte = (a, b) => { const d = ponto(a, b); if (d > .999999) return [0, 0, 0, 1]; if (d < -.999999){ const p = uni(cruz(a, Math.abs(a[0]) < .9 ? [1, 0, 0] : [0, 0, 1])); return [p[0], p[1], p[2], 0]; } const c = cruz(a, b), q = [c[0], c[1], c[2], 1 + d], l = Math.hypot(...q); return q.map((v) => v / l); };
const giraY = (p, yaw) => { const c = Math.cos(yaw), s = Math.sin(yaw); return [p[0] * c + p[2] * s, p[1], -p[0] * s + p[2] * c]; };

const PARADO = 0, MOVEL = 1;
export class Mundo {
  constructor(Jolt, { chao = 40 } = {}){
    this.J = Jolt; const s = new Jolt.JoltSettings(), f = new Jolt.ObjectLayerPairFilterTable(2); f.EnableCollision(PARADO, MOVEL); f.EnableCollision(MOVEL, MOVEL);
    const bp = new Jolt.BroadPhaseLayerInterfaceTable(2, 2); bp.MapObjectToBroadPhaseLayer(PARADO, new Jolt.BroadPhaseLayer(0)); bp.MapObjectToBroadPhaseLayer(MOVEL, new Jolt.BroadPhaseLayer(1));
    s.mObjectLayerPairFilter = f; s.mBroadPhaseLayerInterface = bp; s.mObjectVsBroadPhaseLayerFilter = new Jolt.ObjectVsBroadPhaseLayerFilterTable(bp, 2, f, 2);
    this.jolt = new Jolt.JoltInterface(s); Jolt.destroy(s); this.ps = this.jolt.GetPhysicsSystem(); this.bi = this.ps.GetBodyInterface();
    this.filtro = new Jolt.GroupFilterTable(PECAS.length); this.filtro.AddRef();       // dentro do mesmo boneco, peça-mãe e peça-filha não colidem (elas se encostam na junta); o resto colide
    PECAS.forEach(([n, pai], i) => { if (pai) this.filtro.DisableCollision(i, PECAS.findIndex((p) => p[0] === pai)); });
    for (const [a, b] of [['abdomen', 'coxaE'], ['abdomen', 'coxaD'], ['torax', 'cabeca'], ['coxaE', 'coxaD'], ['bacia', 'torax'], ['abdomen', 'bracoE'], ['abdomen', 'bracoD']]) this.filtro.DisableCollision(PECAS.findIndex((p) => p[0] === a), PECAS.findIndex((p) => p[0] === b));
    this.bonecos = []; this.soltos = []; this.t = 0; this.DT = 1 / 120;       // passo fixo de 120 por segundo (recado CD, item 7)
    this.chao = this.caixaParada([0, -.5, 0], [chao, .5, chao]);
  }
  _corpo(forma, pos, q, tipo, camada, massa, grupo, sub){
    const J = this.J, cs = new J.BodyCreationSettings(forma, new J.RVec3(pos[0], pos[1], pos[2]), new J.Quat(q[0], q[1], q[2], q[3]), tipo, camada);
    if (massa){ cs.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = massa; }
    cs.mFriction = .8; cs.mRestitution = .02; cs.mLinearDamping = .05; cs.mAngularDamping = .35;
    if (grupo !== undefined){ cs.mCollisionGroup.SetGroupFilter(this.filtro); cs.mCollisionGroup.SetGroupID(grupo); cs.mCollisionGroup.SetSubGroupID(sub); }
    const b = this.bi.CreateBody(cs); this.bi.AddBody(b.GetID(), J.EActivation_Activate); J.destroy(cs); return b;
  }
  caixaParada(pos, meio){ return this._corpo(new this.J.BoxShape(new this.J.Vec3(meio[0], meio[1], meio[2]), .01), pos, [0, 0, 0, 1], this.J.EMotionType_Static, PARADO); }
  caixaSolta(pos, meio, massa){ const b = this._corpo(new this.J.BoxShape(new this.J.Vec3(meio[0], meio[1], meio[2]), .01), pos, [0, 0, 0, 1], this.J.EMotionType_Dynamic, MOVEL, massa); this.soltos.push({ body: b, meio }); return b; }
  passo(n = 1){ for (let k = 0; k < n; k++){ this.jolt.Step(this.DT, AJUSTE.colisoes); this.t += this.DT; } }
  destroi(){ this.J.destroy(this.jolt); this.jolt = null; }       // cada mundo reserva memória do motor: quem cria vários (os testes) tem de devolver
  // um boneco de pé: juntas = posições das juntas do avatar na pose de descanso (metros, y para cima, frente em +z); massa total em kg
  boneco(juntas, massa, em = [0, 0, 0], yaw = 0){ const b = new Boneco(this, juntas, massa, em, yaw, this.bonecos.length + 1); this.bonecos.push(b); return b; }
}

export class Boneco {
  // tonus (0 a 1): fração do torque máximo de cada junta usada por um motor que puxa para a pose de descanso (0 = sem motor, corpo de pano; laboratório usa 0)
  constructor(mundo, Jt, massa, em, yaw, grupo, tonus = 0){
    PASSOS_V = AJUSTE.passosV; PASSOS_P = AJUSTE.passosP;
    const J = mundo.J; this.mundo = mundo; this.massa = massa; this.pecas = []; this.juntas = []; this.porNome = {}; this.em = em; this.yaw = yaw; this.Jt = Jt;
    this.juntaNoMundo = (n) => soma(giraY(Jt[n], yaw), em);       // onde uma junta do esqueleto estava quando o boneco nasceu
    const P = (n) => soma(giraY(Jt[n], yaw), em), frente = giraY([0, 0, 1], yaw), ladoE = giraY([1, 0, 0], yaw), qYaw = qEixo([0, 1, 0], yaw);
    const capsula = (a, b, raio) => { const d = sub(b, a), L = comp(d), meia = Math.max(.012, L / 2 - raio); return { forma: new J.CapsuleShape(meia, raio), pos: esc(soma(a, b), .5), q: qDeAte([0, 1, 0], uni(d)), eixo: uni(d), dim: { tipo: 'capsula', raio, meia } }; };
    const caixa = (centro, meio) => ({ forma: new J.BoxShape(new J.Vec3(meio[0], meio[1], meio[2]), .015), pos: centro, q: qYaw, eixo: [0, 1, 0], dim: { tipo: 'caixa', meio } });
    const yb = (n) => Jt[n][1], alto = (a, b, lx, lz) => caixa(soma(giraY([0, (a + b) / 2, (Jt.Spine2[2]) / 2], yaw), em), [lx, (b - a) / 2, lz]);
    const geo = {
      bacia: alto(yb('Pelvis') - .075, yb('Spine'), Jt.L_Thigh[0] + .075, .105),
      abdomen: alto(yb('Spine'), yb('Spine2'), Jt.L_Thigh[0] + .055, .1),
      torax: alto(yb('Spine2'), yb('Neck') - .005, Jt.L_UpperArm[0] - .035, .11),
      cabeca: { forma: new J.SphereShape(.103), pos: soma(P('Head'), giraY([0, .095, .012], yaw)), q: qYaw, eixo: [0, 1, 0], dim: { tipo: 'esfera', raio: .103 } },
    };
    for (const [s, L] of [['E', 'L'], ['D', 'R']]){
      geo['braco' + s] = capsula(P(L + '_UpperArm'), P(L + '_Forearm'), .046); geo['antebraco' + s] = capsula(P(L + '_Forearm'), P(L + '_Hand'), .038);
      { const a = P(L + '_Hand'), d = uni(sub(P(L + '_Finger2'), a)); geo['mao' + s] = capsula(a, soma(a, esc(d, .17)), .032); }
      geo['coxa' + s] = capsula(P(L + '_Thigh'), P(L + '_Calf'), .072); geo['perna' + s] = capsula(P(L + '_Calf'), P(L + '_Foot'), .05);
      { const t = Jt[L + '_Foot'], d = Jt[L + '_Toe0']; geo['pe' + s] = caixa(soma(giraY([(t[0] + d[0]) / 2, .042, (t[2] - .06 + d[2] + .075) / 2], yaw), em), [.048, .04, (d[2] + .075 - (t[2] - .06)) / 2]); }
    }
    PECAS.forEach(([nome, pai, junta, fr], i) => { const g = geo[nome], m = massa * FRACAO[fr], body = mundo._corpo(g.forma, g.pos, g.q, J.EMotionType_Dynamic, MOVEL, m, grupo, i);
      const p = { nome, pai, junta, massa: m, body, q0: g.q, pos0: g.pos, dim: g.dim, eixo: g.eixo }; this.pecas.push(p); this.porNome[nome] = p; });
    // onde fica cada junta (ponto do esqueleto do avatar) e para onde aponta o osso da peça-filha
    const onde = { abdomen: 'Spine', torax: 'Spine2', cabeca: 'Neck', bracoE: 'L_UpperArm', antebracoE: 'L_Forearm', maoE: 'L_Hand', bracoD: 'R_UpperArm', antebracoD: 'R_Forearm', maoD: 'R_Hand', coxaE: 'L_Thigh', pernaE: 'L_Calf', peE: 'L_Foot', coxaD: 'R_Thigh', pernaD: 'R_Calf', peD: 'R_Foot' };
    const V = (a) => new J.Vec3(a[0], a[1], a[2]), R = (a) => new J.RVec3(a[0], a[1], a[2]);
    for (const p of this.pecas){ if (!p.pai) continue; const mae = this.porNome[p.pai], L = LIMITES[p.junta], pt = P(onde[p.nome]); let c, info;
      // eixo do osso da filha: para cima no tronco e na cabeça; ao longo do membro nos braços e pernas; para baixo no pé (o tornozelo gira em torno da canela)
      const osso = /abdomen|torax|cabeca/.test(p.nome) ? [0, 1, 0] : /^pe/.test(p.nome) ? this.porNome[p.pai].eixo : p.eixo;
      if (L.min !== undefined){       // dobradiça (cotovelo e joelho): o eixo é perpendicular ao osso e à frente do corpo; ângulo positivo leva a ponta do osso para a frente
        const eixo = uni(cruz(mae.eixo, frente)), normal = uni(cruz(eixo, mae.eixo)), s = new J.HingeConstraintSettings(); s.mSpace = J.EConstraintSpace_WorldSpace;
        s.mPoint1 = s.mPoint2 = R(pt); s.mHingeAxis1 = s.mHingeAxis2 = V(eixo); s.mNormalAxis1 = s.mNormalAxis2 = V(normal); s.mLimitsMin = L.min * G; s.mLimitsMax = L.max * G; s.mMaxFrictionTorque = L.atrito * massa / 76; s.mNumVelocityStepsOverride = PASSOS_V; s.mNumPositionStepsOverride = PASSOS_P;
        if (tonus > 0){ const tq = (TORQUE[p.junta] || 40) * tonus * massa / 76, m = s.mMotorSettings; m.mSpringSettings.mFrequency = 4; m.mSpringSettings.mDamping = 1; m.mMinTorqueLimit = -tq; m.mMaxTorqueLimit = tq; }
        c = J.castObject(s.Create(mae.body, p.body), J.HingeConstraint); if (tonus > 0){ c.SetMotorState(J.EMotorState_Position); c.SetTargetAngle(0); } info = { tipo: 'dobradica', min: L.min, max: L.max }; J.destroy(s);
      } else {                        // balanço e torção: cone em torno do eixo de descanso, que no quadril fica 40 graus à frente da coxa (a perna vai muito mais para a frente do que para trás)
        const plano = uni(cruz(cruz(osso, ladoE), osso).some((v) => Math.abs(v) > 1e-6) ? sub(ladoE, esc(osso, ponto(ladoE, osso))) : frente);       // eixo de lado, perpendicular ao osso: girar em torno dele é ir para a frente e para trás
        const av = (L.avanco || 0) * G, eixo1 = av ? qGira(qEixo(plano, -av), osso) : osso;
        const s = new J.SwingTwistConstraintSettings(); s.mSpace = J.EConstraintSpace_WorldSpace; s.mPosition1 = s.mPosition2 = R(pt);
        s.mTwistAxis1 = V(eixo1); s.mTwistAxis2 = V(osso); s.mPlaneAxis1 = s.mPlaneAxis2 = V(plano);
        s.mPlaneHalfConeAngle = L.cone[0] * G; s.mNormalHalfConeAngle = L.cone[1] * G;       // no Jolt, o ângulo "do plano" é o giro em torno do eixo normal (para os lados) e o "normal" é o giro em torno do eixo do plano (frente e trás)
        s.mTwistMinAngle = -L.torcao * G; s.mTwistMaxAngle = L.torcao * G; s.mMaxFrictionTorque = L.atrito * massa / 76; s.mNumVelocityStepsOverride = PASSOS_V; s.mNumPositionStepsOverride = PASSOS_P;
        if (tonus > 0){ const tq = (TORQUE[p.junta] || 40) * tonus * massa / 76; for (const m of [s.mSwingMotorSettings, s.mTwistMotorSettings]){ m.mSpringSettings.mFrequency = 4; m.mSpringSettings.mDamping = 1; m.mMinTorqueLimit = -tq; m.mMaxTorqueLimit = tq; } }
        c = J.castObject(s.Create(mae.body, p.body), J.SwingTwistConstraint); if (tonus > 0){ c.SetSwingMotorState(J.EMotorState_Position); c.SetTwistMotorState(J.EMotorState_Position); const qi = new J.Quat(0, 0, 0, 1); c.SetTargetOrientationCS(qi); J.destroy(qi); } info = { tipo: 'cone', cone: L.cone, torcao: L.torcao }; J.destroy(s);
      }
      mundo.ps.AddConstraint(c); this.juntas.push({ nome: p.junta + (/[ED]$/.test(p.nome) ? p.nome.slice(-1) : ''), filha: p.nome, c, ...info });
    }
  }
  // tira o boneco do mundo (juntas e peças)
  tira(){ const m = this.mundo; for (const j of this.juntas) m.ps.RemoveConstraint(j.c); for (const p of this.pecas){ m.bi.RemoveBody(p.body.GetID()); m.bi.DestroyBody(p.body.GetID()); } this.pecas = []; this.juntas = []; }
  massaTotal(){ let m = 0; for (const p of this.pecas) m += 1 / p.body.GetMotionProperties().GetInverseMass(); return m; }
  // a maior velocidade entre as peças (m/s) e a menor altura de centro de peça (m)
  estado(){ let v = 0, y = 9, giro = 0; for (const p of this.pecas){ const b = p.body, l = b.GetLinearVelocity(), s = Math.hypot(l.GetX(), l.GetY(), l.GetZ()); if (s > v) v = s; const a = b.GetAngularVelocity(), w = Math.hypot(a.GetX(), a.GetY(), a.GetZ()); if (w > giro) giro = w; const py = b.GetPosition().GetY(); if (py < y) y = py; } return { v, y, giro }; }
  // quanto cada junta passa do seu limite, em graus (0 = dentro). Cone: ângulo de balanço medido contra a elipse do limite; dobradiça: ângulo atual contra mínimo e máximo
  excesso(){ let pior = 0, qual = '';
    for (const j of this.juntas){ let e = 0;
      if (j.tipo === 'dobradica'){ const a = j.c.GetCurrentAngle() / G; e = Math.max(0, j.min - a, a - j.max); }
      else { const q = j.c.GetRotationInConstraintSpace(), x = q.GetX(), y = q.GetY(), z = q.GetZ(), w = q.GetW(), tw = 2 * Math.atan2(x, w) / G, lt = Math.hypot(x, w) || 1, tq = [x / lt, 0, 0, w / lt], sw = qMul([x, y, z, w], qInv(tq));
        const sy = 2 * Math.asin(Math.max(-1, Math.min(1, sw[1]))) / G, sz = 2 * Math.asin(Math.max(-1, Math.min(1, sw[2]))) / G, k = Math.hypot(sy / j.cone[0], sz / j.cone[1]), ang = Math.hypot(sy, sz);
        const twn = ((tw + 540) % 360) - 180; e = Math.max(k > 1 ? ang - ang / k : 0, Math.abs(twn) - j.torcao); }
      if (e > pior){ pior = e; qual = j.nome; } }
    return { graus: pior, junta: qual }; }
  // posição e rotação de cada peça em números simples, para quem desenha
  pose(){ return this.pecas.map((p) => { const t = p.body.GetPosition(), r = p.body.GetRotation(); return { nome: p.nome, p: [t.GetX(), t.GetY(), t.GetZ()], q: [r.GetX(), r.GetY(), r.GetZ(), r.GetW()] }; }); }
  empurra(nome, impulso){ const b = this.porNome[nome].body; b.AddImpulse(new this.mundo.J.Vec3(impulso[0], impulso[1], impulso[2])); this.mundo.bi.ActivateBody(b.GetID()); }
}

// ---------- os testes da tecla T (metas de comportamento do recado CD, etapa 1). São alvos de projeto, não dado medido da vida real
export function testes(Jolt, ESQ, { rapido = false } = {}){
  const R = [], homem = ESQ.homem, mulher = ESQ.mulher, agora = () => (typeof performance !== 'undefined' ? performance.now() : Date.now());
  // 1) massas
  { const m = new Mundo(Jolt), casos = [[58, mulher], [76, homem], [96, homem]], lido = casos.map(([kg, e], i) => +m.boneco(e, kg, [i * 2, 0, 0]).massaTotal().toFixed(3));
    R.push({ nome: 'a soma das 15 peças dá a massa do personagem (58, 76 e 96 kg)', somaDasFracoes: +SOMA_FRACOES.toFixed(4), massasLidasKg: lido, ok: lido.every((v, i) => Math.abs(v - casos[i][0]) < .01) }); m.destroi(); }
  // 2) e 3) solto de pé, com um toque de 20 N·s no peito: cai, respeita os limites e para
  for (const [kg, e, nome] of [[76, homem, 'homem de 76 kg'], [58, mulher, 'mulher de 58 kg']]){ const m = new Mundo(Jolt), b = m.boneco(e, kg, [0, .01, 0]); let pior = { graus: 0, junta: '' }, vmax = 0, ymin = 9, tQueda = null, passosFora = 0;
    m.passo(12); b.empurra('torax', [0, 0, 20]);
    for (let k = 0; k < 120 * 8; k++){ m.passo(1); const x = b.excesso(); if (x.graus > pior.graus) pior = x; if (x.graus > 3) passosFora++; const s = b.estado(); if (s.v > vmax) vmax = s.v; if (s.y < ymin) ymin = s.y; if (tQueda === null && b.porNome.torax.body.GetPosition().GetY() < .45) tQueda = m.t; }
    const fim = b.estado(); R.push({ nome: `${nome} solto de pé cai e para`, caiuEmS: tQueda === null ? null : +tQueda.toFixed(2), velocidadeMaxNaQuedaMs: +vmax.toFixed(2), velocidadeDepoisDe8sMs: +fim.v.toFixed(3), alturaDoTroncoNoFimM: +b.porNome.torax.body.GetPosition().GetY().toFixed(2), menorAlturaM: +ymin.toFixed(3), ok: tQueda !== null && fim.v < .1 && ymin > 0 });
    R.push({ nome: `${nome}: nenhuma junta passa do limite em mais de 3 graus na queda`, piorExcessoGraus: +pior.graus.toFixed(2), junta: pior.junta, tempoAcimaDe3GrausS: +(passosFora / 120).toFixed(3), ok: pior.graus <= 3 }); m.destroi(); }
  // 4) pilha de 20 bonecos por 60 s: um novo a cada 1,5 s, solto a 1,7 m do chão sobre o mesmo ponto; depois a pilha tem de ficar parada
  { const m = new Mundo(Jolt), N = rapido ? 8 : 20, seg = rapido ? 24 : 60, bs = []; let vmax = 0, ymin = 9, pior = 0, qual = ''; const t0 = agora();
    for (let k = 0; k < 120 * seg; k++){ if (k % 180 === 0 && bs.length < N){ const i = bs.length; bs.push(m.boneco(i % 2 ? homem : mulher, [58, 76, 96][i % 3], [((i * 5) % 3) * .22 - .22, 1.7, ((i * 7) % 3) * .22 - .22], i * 1.3)); }
      m.passo(1); if (k % 4 === 0) for (const b of bs){ const s = b.estado(); if (s.v > vmax) vmax = s.v; if (s.y < ymin) ymin = s.y; } if (k % 12 === 0) for (const b of bs){ const x = b.excesso(); if (x.graus > pior){ pior = x.graus; qual = x.junta; } } }
    const ms = (agora() - t0) / (120 * seg), vfim = Math.max(...bs.map((b) => b.estado().v));
    R.push({ nome: `pilha de ${N} bonecos por ${seg} s sem explodir e parada no fim`, velocidadeMaxMs: +vmax.toFixed(1), menorAlturaDeCentroM: +ymin.toFixed(3), velocidadeNoFimMs: +vfim.toFixed(3), piorExcessoDeJuntaGraus: +pior.toFixed(1), junta: qual, msPorPassoEmMedia: +ms.toFixed(3), ok: vmax < 20 && ymin > 0 && vfim < .1 }); m.destroi(); }
  // 5) custo
  { const custo = {}; for (const n of [1, 6, 20]){ const m = new Mundo(Jolt); for (let k = 0; k < n; k++) m.boneco(homem, 76, [(k % 5) * 1.2, .02, Math.floor(k / 5) * 1.2], k); m.passo(30); for (const b of m.bonecos) b.empurra('torax', [3, 0, 12]); const t0 = agora(); m.passo(360); custo[n] = +((agora() - t0) / 360).toFixed(3); m.destroi(); }
    R.push({ nome: 'custo do passo de física (120 por segundo) com 1, 6 e 20 bonecos caindo', msPorPasso: custo, porSegundoDeJogoMs: Object.fromEntries(Object.entries(custo).map(([k, v]) => [k, +(v * 120).toFixed(1)])), ok: true }); }
  return R;
}
