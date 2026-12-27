// Teste curto do Jolt (jolt-physics 1.1.2, MIT): ombro com junta de balanço e torção, limites anatômicos e motor levando o braço até uma pose. 120 passos por segundo.
import initJolt from 'jolt-physics/wasm-compat';
const t0 = performance.now(); const Jolt = await initJolt(); const tCarga = performance.now() - t0;
const NM = 0, MV = 1;
const s = new Jolt.JoltSettings(); { const f = new Jolt.ObjectLayerPairFilterTable(2); f.EnableCollision(NM, MV); f.EnableCollision(MV, MV); const bp = new Jolt.BroadPhaseLayerInterfaceTable(2, 2); bp.MapObjectToBroadPhaseLayer(NM, new Jolt.BroadPhaseLayer(0)); bp.MapObjectToBroadPhaseLayer(MV, new Jolt.BroadPhaseLayer(1));
  s.mObjectLayerPairFilter = f; s.mBroadPhaseLayerInterface = bp; s.mObjectVsBroadPhaseLayerFilter = new Jolt.ObjectVsBroadPhaseLayerFilterTable(bp, 2, f, 2); }
const jolt = new Jolt.JoltInterface(s); Jolt.destroy(s); const ps = jolt.GetPhysicsSystem(), bi = ps.GetBodyInterface();
const corpo = (shape, x, y, z, tipo, camada, massa) => { const cs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(x, y, z), new Jolt.Quat(0, 0, 0, 1), tipo, camada); if (massa){ cs.mOverrideMassProperties = Jolt.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = massa; } const b = bi.CreateBody(cs); bi.AddBody(b.GetID(), Jolt.EActivation_Activate); return b; };
// tórax parado no ar; braço de 76 kg x 2,8% = 2,13 kg, 30 cm, pendurado no ombro
const torax = corpo(new Jolt.BoxShape(new Jolt.Vec3(.17, .2, .1)), 0, 1.4, 0, Jolt.EMotionType_Static, NM);
const braco = corpo(new Jolt.CapsuleShape(.11, .045), .22, 1.42, 0, Jolt.EMotionType_Dynamic, MV, 2.13);       // cápsula ao longo de y: o braço pende para baixo
const cs = new Jolt.SwingTwistConstraintSettings(); cs.mSpace = Jolt.EConstraintSpace_WorldSpace;
cs.mPosition1 = cs.mPosition2 = new Jolt.RVec3(.22, 1.57, 0); cs.mTwistAxis1 = cs.mTwistAxis2 = new Jolt.Vec3(0, -1, 0); cs.mPlaneAxis1 = cs.mPlaneAxis2 = new Jolt.Vec3(1, 0, 0);
cs.mNormalHalfConeAngle = 1.6; cs.mPlaneHalfConeAngle = 1.4; cs.mTwistMinAngle = -1.2; cs.mTwistMaxAngle = 1.2;
for (const m of [cs.mSwingMotorSettings, cs.mTwistMotorSettings]){ m.mSpringSettings.mFrequency = 6; m.mSpringSettings.mDamping = 1; m.mMinTorqueLimit = -60; m.mMaxTorqueLimit = 60; }      // músculo: mola de 6 Hz, amortecimento crítico, no máximo 60 N·m
const j = Jolt.castObject(cs.Create(torax, braco), Jolt.SwingTwistConstraint); ps.AddConstraint(j); braco.SetAllowSleeping(false);
j.SetSwingMotorState(Jolt.EMotorState_Position); j.SetTwistMotorState(Jolt.EMotorState_Position);
const ang = () => { const col = braco.GetWorldTransform().GetAxisY(); return Math.acos(Math.max(-1, Math.min(1, col.GetY()))) * 57.2958; };       // ângulo do braço com a vertical para baixo
const passo = (n) => { for (let k = 0; k < n; k++) jolt.Step(1 / 120, 1); };
const R = {};
// 1) pose de repouso: alvo = identidade; o braço deve ficar pendurado sem tremer
j.SetTargetOrientationCS(new Jolt.Quat(0, 0, 0, 1)); passo(240); R.repousoGraus = +ang().toFixed(2); R.velRepouso = +braco.GetLinearVelocity().Length().toFixed(4);
// 2) levantar 60 graus para a frente (no espaço da junta: x é a torção ao longo do braço, z é o eixo que levanta o braço para a frente)
const a = 60 / 57.2958; bi.ActivateBody(braco.GetID()); braco.SetAllowSleeping(false); j.SetTargetOrientationCS(new Jolt.Quat(0, 0, Math.sin(a / 2), Math.cos(a / 2))); const curva = []; for (let k = 0; k < 8; k++){ passo(15); curva.push(+ang().toFixed(1)); } passo(120); R.subida60_aCada125ms = curva; R.final60 = +ang().toFixed(2);
// 3) empurrão: impulso de 15 N·s na mão; o motor cede e volta
braco.AddImpulse(new Jolt.Vec3(0, 0, -15)); bi.ActivateBody(braco.GetID()); let pior = 0; for (let k = 0; k < 60; k++){ passo(2); pior = Math.max(pior, Math.abs(ang() - 60)); } passo(240); R.desvioMaxDepoisDoEmpurraoGraus = +pior.toFixed(1); R.voltouPara = +ang().toFixed(2);
// 4) músculo frouxo: motor desligado, o braço cai e respeita o limite do cone
j.SetSwingMotorState(Jolt.EMotorState_Off); j.SetTwistMotorState(Jolt.EMotorState_Off); passo(360); R.frouxoGraus = +ang().toFixed(2);
// 5) custo: 20 bonecos de 15 peças equivalem a 300 corpos; aqui, 300 cápsulas soltas caindo numa caixa, 600 passos
const chao = corpo(new Jolt.BoxShape(new Jolt.Vec3(30, .5, 30)), 0, -.5, 0, Jolt.EMotionType_Static, NM); const caps = []; for (let k = 0; k < 300; k++) caps.push(corpo(new Jolt.CapsuleShape(.15, .06), (k % 10) * .25 - 1.1, .5 + Math.floor(k / 10) * .6, ((k * 7) % 10) * .25 - 1.1, Jolt.EMotionType_Dynamic, MV, 3));
const t1 = performance.now(); passo(600); R.msPorPassoCom300Corpos = +((performance.now() - t1) / 600).toFixed(3); passo(1200); R.maiorVelocidadeNoFim = +Math.max(...caps.map((c) => c.GetLinearVelocity().Length())).toFixed(3);
console.log('carga do motor (ms):', Math.round(tCarga)); console.log(JSON.stringify(R, null, 1));
