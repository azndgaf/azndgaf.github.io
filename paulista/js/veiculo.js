// Carro do jogador no motor Jolt (jolt-physics, MIT): motor, câmbio automático, diferencial, suspensão e pneu por roda.
// Só física: roda no navegador e no Node (os testes de tools/testes/fisica usam este mesmo arquivo).
// Eixos do modelo: +x para a frente, +y para cima, +z para a DIREITA do carro. A origem do corpo é o centro do carro, no chão.
// FICHAS: números de partida por modelo. ESTIMADO, de memória, sem fonte conferida (massa em ordem de marcha + motorista, torque e giro do motor,
// relações de marcha típicas de câmbio de 5 marchas). Entram na conferência do recado AG (massa real por modelo, com fonte).
const CV = 735.5;
const M5 = [3.55, 1.96, 1.31, .97, .78], RE = [3.4];
export const FICHAS = {
  // massa = em ordem de marcha + motorista de 75 kg; cx = área de arrasto (m²); rend = quanto da força do motor chega ao chão; lat e lon = aderência de pico do pneu; arb = rigidez da barra estabilizadora
  // carro nosso, números do catálogo (campo/carros/catalogo): 934 kg + motorista, 10,6 kgfm, 72 cv a 5.250, sem ABS
  'tor-quintal':          { massa: 1010, torque: 104, rpmMax: 6300, final: 4.45, cv: 72,  tracao: 'd', cx: .67, rend: .9, lat: .60, lon: .92, arb: 135 },
  'fiat-uno':             { massa: 890,  torque: 90,  rpmMax: 6200, final: 4.36, cv: 66,  tracao: 'd', cx: .684, rend: .88, lat: .58, lon: .84, arb: 120 },
  'honda-civic':          { abs: 1, massa: 1300, torque: 171, rpmMax: 6600, final: 4.29, cv: 140, tracao: 'd', cx: .66, rend: .92, lat: .72, lon: 1.26, arb: 300 },
  'hyundai-hb20':         { abs: 1, massa: 1065, torque: 100, rpmMax: 6500, final: 4.60, cv: 80,  tracao: 'd', cx: .70, rend: .89, lat: .66, lon: 1.17, arb: 160 },
  'vw-voyage':            { abs: 1, massa: 1075, torque: 153, rpmMax: 6200, final: 4.19, cv: 104, tracao: 'd', cx: .67, rend: .94, lat: .65, lon: 1.17, arb: 140 },
  'renault-logan':        { abs: 1, massa: 1145, torque: 152, rpmMax: 6000, final: 4.21, cv: 106, tracao: 'd', cx: .765, rend: .91, lat: .62, lon: 1.12, arb: 130 },
  'toyota-corolla-cross': { abs: 1, massa: 1490, torque: 210, rpmMax: 6800, final: 4.2,  cv: 175, tracao: 'd', cx: .80, rend: .9, lat: .66, lon: 1.24, arb: 240 },
  'hyundai-creta':        { abs: 1, massa: 1375, torque: 172, rpmMax: 6200, final: 4.2,  cv: 120, tracao: 'd', cx: .82, rend: .9, lat: .64, lon: 1.21, arb: 190 },
  'onibus-ecoss':         { abs: 1, lat: .62, lon: .84, massa: 13500, torque: 1050, rpmMax: 2600, final: 5.6, cv: 280, tracao: 't', marchas: [6.6, 3.7, 2.2, 1.45, 1, .75], freio: 14000 },
  'micro-micruss':        { abs: 1, lat: .62, lon: .84, massa: 7200, torque: 560, rpmMax: 2800, final: 4.9, cv: 160, tracao: 't', marchas: [5.6, 3.1, 1.9, 1.3, 1, .78], freio: 8000 },
};
// Suspensão (recado DN, campo/dirigibilidade-e-motos.md, seção 1): curso total de 18 cm no carro de passeio e 22 cm no SUV, mola de 1,35 Hz, amortecimento de 0,5 do crítico,
// barra estabilizadora nos dois eixos, roda testada por cilindro. O carro parado fica com 10 cm de curso para cima e o resto para baixo (a mola tem pré-carga para isso).
export const AJUSTE = { hz: 1.35, amort: .5, susMin: .13, curso: .18, cursoAlto: .22, sobe: .1, esterco: .61, passos: 1, vySobe: .6, giraMax: .7 };
const assento = () => 9.81 / Math.pow(2 * Math.PI * AJUSTE.hz, 2);        // quanto a mola cederia só com o peso do carro, sem pré-carga (m)

// ADERÊNCIA DO PNEU (recado DR 3, campo/dirigibilidade-e-motos.md, 2 e 4). Lateral: ângulo de deriva em graus -> fração da aderência máxima: pico em 8 graus, 75% aos 25 e 65% aos 45.
// Longitudinal: escorregamento (0 = rolando, 1 = travada) -> pico em 12%, 80% travada. O Jolt combina pneu e chão pela raiz do produto; por isso o valor gravado é o quadrado dividido pelo atrito do chão (0,8).
export const PNEU = { lat: [[0, 0], [2, .27], [4, .54], [6, .82], [8, 1], [25, .75], [45, .65], [90, .6]], lon: [[0, 0], [.03, .4], [.07, .85], [.12, 1], [.4, .86], [1, .8]], mao: .2, volta: .35, contra: .6, mu: 1, arrasta: 1.7 };
function curva(c, pts, k){ c.Clear(); for (const [x, y] of pts){ const v = y * k; c.AddPoint(x, v * v / .8); } }
export class MundoV {
  constructor(Jolt){
    this.J = Jolt; const s = new Jolt.JoltSettings(), f = new Jolt.ObjectLayerPairFilterTable(4); f.EnableCollision(0, 3); f.EnableCollision(0, 1); f.EnableCollision(1, 1); f.EnableCollision(0, 2); f.EnableCollision(2, 2);      // 0 parado, 1 carros e gente, 2 peças arrancadas (batem no chão, na parede e entre si, mas não travam roda nenhuma)
    const bp = new Jolt.BroadPhaseLayerInterfaceTable(4, 2); bp.MapObjectToBroadPhaseLayer(3, new Jolt.BroadPhaseLayer(1)); bp.MapObjectToBroadPhaseLayer(0, new Jolt.BroadPhaseLayer(0)); bp.MapObjectToBroadPhaseLayer(1, new Jolt.BroadPhaseLayer(1)); bp.MapObjectToBroadPhaseLayer(2, new Jolt.BroadPhaseLayer(1));
    s.mObjectLayerPairFilter = f; s.mBroadPhaseLayerInterface = bp; s.mObjectVsBroadPhaseLayerFilter = new Jolt.ObjectVsBroadPhaseLayerFilterTable(bp, 2, f, 4);
    this.jolt = new Jolt.JoltInterface(s); Jolt.destroy(s); this.ps = this.jolt.GetPhysicsSystem(); this.bi = this.ps.GetBodyInterface(); this.nEst = 0; this.contatos = []; this.ouvidos = new Map(); this.escuta();
  }
  corpo(shape, x, y, z, yaw, tipo, camada, atrito = .8, q = null){
    const J = this.J, cs = new J.BodyCreationSettings(shape, new J.RVec3(x, y, z), q ? new J.Quat(q[0], q[1], q[2], q[3]) : new J.Quat(0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)), tipo, camada); cs.mFriction = atrito; cs.mRestitution = .05;
    const b = this.bi.CreateBody(cs); J.destroy(cs); this.bi.AddBody(b.GetID(), tipo === J.EMotionType_Static ? J.EActivation_DontActivate : J.EActivation_Activate); return b;
  }
  // escuta os toques dos corpos registrados em ouvidos (número do corpo -> dono): onde encostou, para que lado a chapa é empurrada, e com que velocidade os dois se aproximavam ANTES de o motor resolver a batida
  escuta(){ const J = this.J; if (!J.ContactListenerJS) return; const L = new J.ContactListenerJS(), num = (b) => b.GetID().GetIndexAndSequenceNumber();
    const toca = (p1, p2, pm, novo) => { if (!this.ouvidos.size || this.contatos.length > 90) return; const b1 = J.wrapPointer(p1, J.Body), b2 = J.wrapPointer(p2, J.Body), d1 = this.ouvidos.get(num(b1)), d2 = this.ouvidos.get(num(b2)); if (!d1 && !d2) return;
      const m = J.wrapPointer(pm, J.ContactManifold), nv = m.mWorldSpaceNormal, nx = nv.GetX(), ny = nv.GetY(), nz = nv.GetZ(), n = m.mRelativeContactPointsOn1.size(); let x = 0, y = 0, z = 0, x0 = 1e9, x1 = -1e9, y0 = 1e9, y1 = -1e9, z0 = 1e9, z1 = -1e9; if (!n) return;
      for (let i = 0; i < n; i++){ const p = m.GetWorldSpaceContactPointOn1(i), a = p.GetX(), b = p.GetY(), c = p.GetZ(); x += a; y += b; z += c; x0 = Math.min(x0, a); x1 = Math.max(x1, a); y0 = Math.min(y0, b); y1 = Math.max(y1, b); z0 = Math.min(z0, c); z1 = Math.max(z1, c); } x /= n; y /= n; z /= n;
      const vel = (b) => { const l = b.GetLinearVelocity(), lx = l.GetX(), ly = l.GetY(), lz = l.GetZ(), w = b.GetAngularVelocity(), wx = w.GetX(), wy = w.GetY(), wz = w.GetZ(), c = b.GetCenterOfMassPosition(), rx = x - c.GetX(), ry = y - c.GetY(), rz = z - c.GetZ(); return [lx + wy * rz - wz * ry, ly + wz * rx - wx * rz, lz + wx * ry - wy * rx]; };
      const v1 = vel(b1), v2 = vel(b2), rx = v1[0] - v2[0], ry = v1[1] - v2[1], rz = v1[2] - v2[2], vn = rx * nx + ry * ny + rz * nz, tx = rx - vn * nx, ty = ry - vn * ny, tz = rz - vn * nz, larg = Math.hypot(x1 - x0, z1 - z0), alt = y1 - y0;      // vn > 0: aproximando
      if (d1) this.contatos.push({ d: d1, outro: d2 || null, x, y, z, nx: -nx, ny: -ny, nz: -nz, vn, vt: Math.hypot(tx, ty, tz), larg, alt, novo }); if (d2) this.contatos.push({ d: d2, outro: d1 || null, x, y, z, nx, ny, nz, vn, vt: Math.hypot(tx, ty, tz), larg, alt, novo }); };
    L.OnContactValidate = () => J.ValidateResult_AcceptAllContactsForThisBodyPair; L.OnContactAdded = (a, b, m) => toca(a, b, m, true); L.OnContactPersisted = (a, b, m) => toca(a, b, m, false); L.OnContactRemoved = () => {}; this.ouvinteC = L; this.ps.SetContactListener(L); }
  ouve(corpo, dono){ this.ouvidos.set(corpo.GetID().GetIndexAndSequenceNumber(), dono); }
  cala(corpo){ this.ouvidos.delete(corpo.GetID().GetIndexAndSequenceNumber()); }
  // caixa parada alinhada aos eixos: chão, calçada, canteiro, prédio, banca, poste
  estatico(x0, x1, y0, y1, z0, z1, atrito = .8){ const J = this.J; this.nEst++; return this.corpo(new J.BoxShape(new J.Vec3((x1 - x0) / 2, (y1 - y0) / 2, (z1 - z0) / 2), Math.min(.05, (y1 - y0) / 4, (x1 - x0) / 4, (z1 - z0) / 4)), (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, 0, J.EMotionType_Static, 0, atrito); }
  // laje elevada (calçada, canteiro) com a guia chanfrada nas bordas pedidas ('x-', 'x+', 'z-', 'z+'): a parte de baixo da guia é reta e os 5 cm de cima são uma rampa de 45 graus, como a quina arredondada da guia de verdade
  laje(x0, x1, z0, z1, h, bordas = []){
    const J = this.J, c = Math.min(.05, h * .4), tem = (b) => bordas.includes(b), s = c * Math.SQRT1_2, k = Math.sin(Math.PI / 8), w = Math.cos(Math.PI / 8);
    this.estatico(x0 + (tem('x-') ? c : 0), x1 - (tem('x+') ? c : 0), -.5, h, z0 + (tem('z-') ? c : 0), z1 - (tem('z+') ? c : 0));
    for (const b of bordas){ const sn = b[1] === '-' ? 1 : -1;
      if (b[0] === 'x'){ const xe = sn > 0 ? x0 : x1; this.estatico(Math.min(xe, xe + sn * c), Math.max(xe, xe + sn * c), -.5, h - c, z0, z1); this.nEst++; this.corpo(new J.BoxShape(new J.Vec3(s, s, (z1 - z0) / 2), .005), xe + sn * c, h - c, (z0 + z1) / 2, 0, J.EMotionType_Static, 0, .8, [0, 0, k, w]); }
      else { const ze = sn > 0 ? z0 : z1; this.estatico(x0, x1, -.5, h - c, Math.min(ze, ze + sn * c), Math.max(ze, ze + sn * c)); this.nEst++; this.corpo(new J.BoxShape(new J.Vec3((x1 - x0) / 2, s, s), .005), (x0 + x1) / 2, h - c, ze + sn * c, 0, J.EMotionType_Static, 0, .8, [k, 0, 0, w]); } }
  }
  // tronco e poste: CAIXA de seção quadrada girada 45 graus, não cilindro. O cilindro do motor devolvia números inválidos quando o carro batia nele (era a tela preta ao bater em árvore, recado DO)
  cilindro(x, z, r, h){ const J = this.J; this.nEst++; return this.corpo(new J.BoxShape(new J.Vec3(r * .9, h / 2, r * .9), Math.min(.03, r * .3)), x, h / 2, z, Math.PI / 4, J.EMotionType_Static, 0); }
  // corpo levado pelo trânsito (não reage, mas empurra): os outros carros enquanto a colisão de verdade não entra
  cinematico(hx, hy, hz){ const J = this.J; return this.corpo(new J.BoxShape(new J.Vec3(hx, hy, hz), .05), 0, -50, 0, 0, J.EMotionType_Kinematic, 1, .6); }
  leva(b, x, y, z, yaw, dt){ const J = this.J, p = new J.RVec3(x, y, z), q = new J.Quat(0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)); this.bi.MoveKinematic(b.GetID(), p, q, Math.max(dt, 1e-3)); J.destroy(p); J.destroy(q); }
  poe(b, x, y, z, yaw){ const J = this.J, p = new J.RVec3(x, y, z), q = new J.Quat(0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)); this.bi.SetPositionAndRotation(b.GetID(), p, q, J.EActivation_DontActivate); J.destroy(p); J.destroy(q); }
  passo(dt = 1 / 120){ this.jolt.Step(dt, AJUSTE.passos); }
  destroi(){ this.J.destroy(this.jolt); }
}

// rodas: [[x, y, z, raio], ...] no eixo do modelo (as mesmas que o desenho usa); info: { id, len, larg, alt }
export class Carro {
  constructor(mundo, info, rodas, x, y, z, yaw, extra){
    const J = mundo.J, F = { ...(FICHAS[info.id] || FICHAS['hyundai-hb20']), ...extra }; this.m = mundo; this.info = info; this.F = F; this.J = J;
    const ord = [...rodas].sort((a, b) => b[0] - a[0] || a[2] - b[2]);                     // frente esquerda, frente direita, trás esquerda, trás direita
    this.rodas = ord; const raio = ord.reduce((s, r) => s + r[3], 0) / ord.length; this.raio = raio;
    // carroceria: caixa do assoalho (a 20 cm do chão) até 78% da altura, com o centro de massa baixo (perto de 0,55 m num carro de passeio)
    const alto = info.alt > 1.55, susMax = AJUSTE.susMin + (alto ? AJUSTE.cursoAlto : AJUSTE.curso), repouso = susMax - ((alto ? AJUSTE.cursoAlto : AJUSTE.curso) - AJUSTE.sobe); this.repouso = repouso;
    // o assoalho da caixa de colisão fica a 27 cm do chão (mais alto que guia e canteiro): quem encosta neles são as rodas, não a barriga do carro
    const y0 = Math.max(.27, raio * .85), y1 = info.alt * .78, hx = info.len / 2 - .06, hz = info.larg / 2 - .12, cm = F.massa > 5000 ? 1.05 : Math.min(.58, y0 + (y1 - y0) * .3);
    const caixa = new J.BoxShapeSettings(new J.Vec3(hx, (y1 - y0) / 2, hz), .05), pos = new J.Vec3(0, (y0 + y1) / 2, 0), q0 = new J.Quat(0, 0, 0, 1);
    const rt = new J.RotatedTranslatedShapeSettings(pos, q0, caixa), off = new J.Vec3(0, cm - (y0 + y1) / 2, 0), oc = new J.OffsetCenterOfMassShapeSettings(off, rt), forma = oc.Create().Get();
    const cs = new J.BodyCreationSettings(forma, new J.RVec3(x, y, z), new J.Quat(0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)), J.EMotionType_Dynamic, 1);
    cs.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = F.massa; cs.mFriction = .25; cs.mRestitution = .1; cs.mLinearDamping = 0; cs.mAngularDamping = .05; cs.mAllowSleeping = false;
    if (J.EMotionQuality_LinearCast !== undefined) cs.mMotionQuality = J.EMotionQuality_LinearCast;      // detecção contínua: o carro não atravessa tronco nem poste fino em velocidade
    this.corpo = mundo.bi.CreateBody(cs); J.destroy(cs); mundo.bi.AddBody(this.corpo.GetID(), J.EActivation_Activate);
    const vs = new J.VehicleConstraintSettings(); vs.mUp = new J.Vec3(0, 1, 0); vs.mForward = new J.Vec3(1, 0, 0); vs.mMaxPitchRollAngle = 1.2; vs.mWheels.clear();
    const pesado = F.massa > 5000, freio = F.freio || F.massa * 9.81 * raio * .5 * .74 * (F.lon || .95) * 1.18;
    ord.forEach((r, i) => { const w = new J.WheelSettingsWV(), frente = i < 2;
      w.mPosition = new J.Vec3(r[0], r[3] + repouso, r[2]); w.mSuspensionDirection = new J.Vec3(0, -1, 0); w.mSteeringAxis = new J.Vec3(0, 1, 0); w.mWheelUp = new J.Vec3(0, 1, 0); w.mWheelForward = new J.Vec3(1, 0, 0);
      w.mRadius = r[3]; w.mWidth = pesado ? .28 : .185; w.mSuspensionMinLength = AJUSTE.susMin; w.mSuspensionMaxLength = susMax; w.mSuspensionPreloadLength = Math.max(0, assento() - (susMax - repouso)); w.mSuspensionSpring.mFrequency = AJUSTE.hz; w.mSuspensionSpring.mDamping = AJUSTE.amort;
      w.mMaxSteerAngle = frente ? AJUSTE.esterco : 0; w.mMaxBrakeTorque = freio * (frente ? 1 : pesado ? .55 : F.abs ? .44 : .36); w.mMaxHandBrakeTorque = frente ? 0 : freio * 1.6; w.mInertia = pesado ? 9 : .9; w.mAngularDamping = .01; curva(w.mLateralFriction, PNEU.lat, F.lat || PNEU.mu); curva(w.mLongitudinalFriction, PNEU.lon, F.lon || PNEU.mu);
      vs.mWheels.push_back(w); });
    const c = new J.WheeledVehicleControllerSettings(); c.mEngine.mMaxTorque = F.torque * (F.rend || 1); c.mEngine.mMinRPM = pesado ? 600 : 850; c.mEngine.mMaxRPM = F.rpmMax; c.mEngine.mInertia = pesado ? 2.5 : .14; c.mEngine.mAngularDamping = .03;
    // curva de torque pelo giro (fração do torque máximo): fraca em baixa, cheia no meio, caindo no corte
    const cur = c.mEngine.mNormalizedTorque; cur.Clear(); for (const [gx, gy] of [[0, .6], [.15, .75], [.35, .92], [.7, 1], [.92, .94], [1, .85]]) cur.AddPoint(gx, gy);
    const tr = c.mTransmission; tr.mMode = J.ETransmissionMode_Auto; tr.mGearRatios.clear(); for (const g of (F.marchas || M5)) tr.mGearRatios.push_back(g); tr.mReverseGearRatios.clear(); tr.mReverseGearRatios.push_back(-(F.marchas ? F.marchas[0] : RE[0]));
    tr.mShiftUpRPM = F.rpmMax * .93; tr.mShiftDownRPM = F.rpmMax * .36; tr.mSwitchTime = .22; tr.mClutchReleaseTime = .18; tr.mSwitchLatency = .3; tr.mClutchStrength = pesado ? 60 : 12;
    c.mDifferentials.clear(); const d = new J.VehicleDifferentialSettings(); if (F.tracao === 'd'){ d.mLeftWheel = 0; d.mRightWheel = 1; } else { d.mLeftWheel = 2; d.mRightWheel = 3; } d.mDifferentialRatio = F.final; c.mDifferentials.push_back(d);
    vs.mAntiRollBars.clear(); for (const [a, b] of [[0, 1], [2, 3]]){ const ar = new J.VehicleAntiRollBar(); ar.mLeftWheel = a; ar.mRightWheel = b; ar.mStiffness = F.arb ?? F.massa * 5; vs.mAntiRollBars.push_back(ar); }
    vs.mController = c;
    this.vc = new J.VehicleConstraint(this.corpo, vs); this.testador = new J.VehicleCollisionTesterCastCylinder(3, .05); this.vc.SetVehicleCollisionTester(this.testador);
    mundo.ps.AddConstraint(this.vc); this.ouvinte = new J.VehicleConstraintStepListener(this.vc); mundo.ps.AddStepListener(this.ouvinte);
    this.ctl = J.castObject(this.vc.GetController(), J.WheeledVehicleController); this.pesado = pesado; this.solta = 0; this.piso = 1; this.kTras = 1; this.kPiso = 1; this.deriva = 0; this.dir = 0; this.sentido = 1; this.tmp = new J.Vec3(0, 0, 0);
    // arrasto do ar (0,5 x densidade x área de arrasto x v²) e resistência de rolagem (1,3% do peso): ESTIMADO por tipo de carroceria
    this.cda = F.cx ? F.cx : pesado ? (F.massa > 10000 ? 5.2 : 3.8) : (info.alt > 1.55 ? .85 : .7); this.wR = new J.Vec3(0, 0, 1); this.wU = new J.Vec3(0, 1, 0);
  }
  // velocidade para a frente do carro (m/s; negativa em ré)
  get v(){ const J = this.J, q = this.corpo.GetRotation(), l = this.corpo.GetLinearVelocity(), f = q.RotateAxisX(); return f.GetX() * l.GetX() + f.GetY() * l.GetY() + f.GetZ() * l.GetZ(); }
  // acel e freio de 0 a 1 (o pedal), lado de -1 (esquerda) a +1 (direita), mao = freio de mão. Quem chama decide a ré (ver comando()).
  entrada(frente, lado, freio, mao, dt = 1 / 120){
    const vel = Math.abs(this.v), lim0 = 1 / (1 + Math.pow(vel / 16, 2) * 1.15), lim = mao && vel > 6 ? Math.max(lim0, .75) : lim0;       // em velocidade o volante vira menos: 35 graus parado, perto de 8 a 100 km/h; com o freio de mão puxado, mais
    // deriva da carroceria: ângulo entre para onde o carro aponta e para onde ele vai (positivo = escorregando para a direita)
    const q0 = this.corpo.GetRotation(), l0 = this.corpo.GetLinearVelocity(), fx = q0.RotateAxisX(), rx = q0.RotateAxisZ(), vf = fx.GetX() * l0.GetX() + fx.GetZ() * l0.GetZ(), vl = rx.GetX() * l0.GetX() + rx.GetZ() * l0.GetZ(); this.deriva = Math.hypot(vf, vl) > 2 ? Math.atan2(vl, vf) : 0;
    const dn = this.dano; if (dn){ frente *= dn.torque; lado = Math.max(-1, Math.min(1, lado * dn.esterco + dn.puxa / 35 * Math.min(1, vel / 3))); }      // carro batido: motor fraco, direção que puxa para o lado torto (js/mecanica.js)
    this.solta = mao && vel > 3 ? 1 : Math.max(0, this.solta - dt / PNEU.volta);                      // traseira solta com o freio de mão; volta em 0,35 s
    { const kt = this.piso * (1 - (1 - PNEU.mao) * (this.pesado ? 0 : this.solta)); if (Math.abs(kt - this.kTras) > .02 || Math.abs(this.piso - this.kPiso) > .02 || (kt === this.piso && this.kTras !== kt) || (dn && dn.aderencia.some((a, i) => Math.abs(a - ((this.kAd ||= [1, 1, 1, 1])[i])) > .03))){ if (dn) this.kAd = [...dn.aderencia]; const ad = this.kAd || [1, 1, 1, 1]; for (let i = 0; i < 4; i++){ const ws = this.J.castObject(this.vc.GetWheel(i).GetSettings(), this.J.WheelSettingsWV); curva(ws.mLateralFriction, PNEU.lat, (this.F.lat || PNEU.mu) * (i > 1 ? kt : this.piso) * ad[i]); if (dn || Math.abs(this.piso - this.kPiso) > .02) curva(ws.mLongitudinalFriction, PNEU.lon, (this.F.lon || PNEU.mu) * this.piso * ad[i]); } this.kTras = kt; this.kPiso = this.piso; } }
    // contraesterço: sem o freio de mão, o volante busca sozinho 60% do que falta para apontar as rodas para onde o carro vai
    const ab = Math.abs(this.deriva), ajuda = !mao && vf > 5 && ab > .07 && ab < 1.6 ? PNEU.contra * Math.min(1, (ab - .07) / .1) * this.deriva / AJUSTE.esterco : 0;
    const alvo = Math.max(-1, Math.min(1, lado * lim + ajuda)), taxa = (ajuda ? 5 : Math.abs(alvo) < Math.abs(this.dir) ? 3.2 : mao ? 3.4 : 1.9) * dt; this.dir += Math.max(-taxa, Math.min(taxa, alvo - this.dir));
    // antitravamento nos modelos que têm: se a roda da frente escorrega mais de 18% freando, solta e aperta 12 vezes por segundo. Carro sem ele trava
    this.freiaRodas(freio, vel, dt);
    this.freio = freio; this.ctl.SetDriverInput(frente, this.dir, freio, mao ? 1 : 0); this.m.bi.ActivateBody(this.corpo.GetID());
    const lv = this.corpo.GetLinearVelocity(), vx = lv.GetX(), vz = lv.GetZ(), sp = Math.hypot(vx, vz);
    // limite de impulso vertical: a quina da guia nunca lança o carro para cima mais depressa do que 0,6 m/s até 50 km/h
    if (sp < 14){ // até 50 km/h a guia não pode jogar o nariz para cima nem deitar o carro de uma vez: o giro em torno dos eixos deitados tem teto (acima disso pode voar)
      const av = this.corpo.GetAngularVelocity(), wx = av.GetX(), wz = av.GetZ(), g = Math.hypot(wx, wz); if (g > AJUSTE.giraMax){ const k = AJUSTE.giraMax / g; this.tmp.Set(wx * k, av.GetY(), wz * k); this.m.bi.SetAngularVelocity(this.corpo.GetID(), this.tmp); } }
    if (lv.GetY() > AJUSTE.vySobe && sp < 14){ this.tmp.Set(vx, AJUSTE.vySobe, vz); this.m.bi.SetLinearVelocity(this.corpo.GetID(), this.tmp); }
    // saída sem chicote: abaixo de 10 graus de deriva, solta a mão, o giro que sobra morre depressa
    if (!mao && sp > 4 && this.solta < .5 && ab < .3 && Math.abs(lado) < .1){ const av = this.corpo.GetAngularVelocity(), k = Math.exp(-dt * 3.2 * (1 - ab / .3)); this.tmp.Set(av.GetX(), av.GetY() * k, av.GetZ()); this.m.bi.SetAngularVelocity(this.corpo.GetID(), this.tmp); }
    // giro que continua depois de soltar o freio de mão: os pneus arrastando de lado freiam a rotação
    if (!mao && sp > 2 && ab >= .3 && frente <= .2){ const av = this.corpo.GetAngularVelocity(), k = Math.exp(-dt * PNEU.arrasta); this.tmp.Set(av.GetX(), av.GetY() * k, av.GetZ()); this.m.bi.SetAngularVelocity(this.corpo.GetID(), this.tmp); }
    if (sp > .05){ const f = .6 * this.cda * sp * sp + this.F.massa * 9.81 * (.013 + (dn ? (dn.arrasto[0] + dn.arrasto[1] + dn.arrasto[2] + dn.arrasto[3]) * .11 : 0)) * Math.min(1, sp / .5); this.tmp.Set(-vx / sp * f, 0, -vz / sp * f); this.corpo.AddForce(this.tmp); }
  }
  // freio roda por roda. Com ABS, cada roda recebe no máximo o que o pneu dela segura com o peso que está em cima dela NAQUELE instante: a roda fica no limite e nunca trava, e o carro continua obedecendo ao volante. Sem ABS, passa do limite e trava, como num Uno de verdade.
  freiaRodas(freio, vel, dt){
    this.absAtivo = false; const F = this.F, dn = this.dano; this.carga ||= [0, 0, 0, 0];
    for (let i = 0; i < 4; i++){ const w = this.vc.GetWheel(i), ws = this.J.castObject(w.GetSettings(), this.J.WheelSettingsWV); this.tmax ||= []; this.tmax[i] ??= ws.mMaxBrakeTorque;
      const N = w.HasContact() ? w.GetSuspensionLambda() / dt : 0; this.carga[i] += (N - this.carga[i]) * Math.min(1, dt / .03); let t = this.tmax[i] * (dn ? dn.freio[i] : 1);
      if (F.abs && freio > .1 && vel > 2.2){ const e = 1 - w.GetAngularVelocity() * this.rodas[i][3] / this.v, cap = Math.sqrt((F.lon || .95) * this.piso) * this.carga[i] * this.rodas[i][3] * (e > .6 ? 0 : e > .3 ? .6 : e > .2 ? .85 : .97) / freio; if (cap < t){ t = cap; this.absAtivo = true; } }
      ws.mMaxBrakeTorque = t; }
  }
  // teclas W e S como num jogo: W acelera; S freia e, parado, engata a ré; W com o carro indo de ré freia
  comando(w, s, lado, mao, dt){
    const v = this.v; let frente = 0, freio = 0; this.queima = false;
    // trocar de sentido (recado EG 3): freia até parar de verdade, pisa na embreagem por um instante (a marcha entra), e só então puxa
    const quer = w && !s ? 1 : s && !w ? -1 : 0;
    if (quer){ if (v * quer < -.25){ freio = 1; this.embreagem = 0; } else if (this.sentido !== quer){ this.embreagem = (this.embreagem || 0) + dt; freio = .5; if (this.embreagem > (this.pesado ? .55 : .24)){ this.sentido = quer; this.embreagem = 0; } } else frente = quer; }
    else if (w && s){ // as duas teclas, parado: queima pneu, mas só em carro com força para isso (mais de 85 cv por tonelada)
      if (Math.abs(v) < 2.2 && this.sentido === 1 && !this.pesado && this.F.cv / this.F.massa > .085){ frente = 1; mao = true; this.queima = true; } else freio = 1; }
    // o pedal desce aos poucos: um toque freia leve, segurar freia tudo em cerca de 0,7 s
    this.pedal = freio ? Math.min(freio, Math.max(.35, (this.pedal || 0) + dt * 3.2)) : 0;
    this.entrada(frente, lado, freio ? this.pedal : 0, mao, dt);
  }
  // escorregamento da roda i: longitudinal (0 rolando, 1 travada ou patinando) e deriva em graus, pela velocidade do ponto da roda no chão
  escorrega(i, w){
    if (!w.HasContact()) return { esc: 0, der: 0, trav: false, vx: 0, vz: 0 }; const q = this.corpo.GetRotation(), l = this.corpo.GetLinearVelocity(), a = this.corpo.GetAngularVelocity().GetY(), f = q.RotateAxisX(), r = q.RotateAxisZ(), R = this.rodas[i], ox = f.GetX() * R[0] + r.GetX() * R[2], oz = f.GetZ() * R[0] + r.GetZ() * R[2], vx = l.GetX() + a * oz, vz = l.GetZ() - a * ox, e = -w.GetSteerAngle(), ce = Math.cos(e), se = Math.sin(e);
    const fx = f.GetX() * ce + r.GetX() * se, fz = f.GetZ() * ce + r.GetZ() * se, vf = vx * fx + vz * fz, vl = Math.abs(-vx * fz + vz * fx), giro = w.GetAngularVelocity() * R[3], v = Math.hypot(vx, vz);
    if (v < .6 && Math.abs(giro) < 1.5) return { esc: 0, der: 0, trav: false, vx, vz }; const esc = Math.min(1, Math.abs(giro - vf) / Math.max(1.5, Math.abs(vf), Math.abs(giro)));
    return { esc, der: v > 1.5 ? Math.atan2(vl, Math.abs(vf)) * 57.3 : 0, trav: Math.abs(giro) < .4 && v > 1.5, vx, vz };
  }
  estado(){
    const J = this.J, p = this.corpo.GetPosition(), q = this.corpo.GetRotation(), rodas = [];
    for (let i = 0; i < this.rodas.length; i++){ const w = this.vc.GetWheel(i); rodas.push({ giro: w.GetRotationAngle(), w: w.GetAngularVelocity(), esterco: w.GetSteerAngle(), sus: w.GetSuspensionLength(), chao: w.HasContact(), ...this.escorrega(i, w) }); }
    const eng = this.ctl.GetEngine(), tr = this.ctl.GetTransmission();
    return { x: p.GetX(), y: p.GetY(), z: p.GetZ(), q: [q.GetX(), q.GetY(), q.GetZ(), q.GetW()], v: this.v, rpm: eng.GetCurrentRPM(), marcha: tr.GetCurrentGear(), rodas, repouso: this.repouso };
  }
  poe(x, y, z, yaw){ const J = this.J, p = new J.RVec3(x, y, z), q = new J.Quat(0, Math.sin(yaw / 2), 0, Math.cos(yaw / 2)), z0 = new J.Vec3(0, 0, 0); this.m.bi.SetPositionAndRotation(this.corpo.GetID(), p, q, J.EActivation_Activate); this.m.bi.SetLinearAndAngularVelocity(this.corpo.GetID(), z0, z0); J.destroy(p); J.destroy(q); J.destroy(z0); }
  // tranco para desentalar: empurra para a frente (ou para trás) e um pouco para cima
  tranco(sentido){ const q = this.corpo.GetRotation(), f = q.RotateAxisX(), k = this.F.massa; this.tmp.Set(f.GetX() * k * 1.6 * sentido, k * 1.3, f.GetZ() * k * 1.6 * sentido); this.corpo.AddImpulse(this.tmp); this.m.bi.ActivateBody(this.corpo.GetID()); }
  tira(){ const m = this.m; m.cala(this.corpo); m.ps.RemoveStepListener(this.ouvinte); m.ps.RemoveConstraint(this.vc); m.bi.RemoveBody(this.corpo.GetID()); m.bi.DestroyBody(this.corpo.GetID()); }
}
