import initJolt from 'jolt-physics/wasm-compat';
const Jolt = await initJolt(); const NM = 0, MV = 1;
const s = new Jolt.JoltSettings(); { const f = new Jolt.ObjectLayerPairFilterTable(2); f.EnableCollision(NM, MV); f.EnableCollision(MV, MV); const bp = new Jolt.BroadPhaseLayerInterfaceTable(2, 2); bp.MapObjectToBroadPhaseLayer(NM, new Jolt.BroadPhaseLayer(0)); bp.MapObjectToBroadPhaseLayer(MV, new Jolt.BroadPhaseLayer(1));
  s.mObjectLayerPairFilter = f; s.mBroadPhaseLayerInterface = bp; s.mObjectVsBroadPhaseLayerFilter = new Jolt.ObjectVsBroadPhaseLayerFilterTable(bp, 2, f, 2); }
const jolt = new Jolt.JoltInterface(s); const ps = jolt.GetPhysicsSystem(), bi = ps.GetBodyInterface();
const corpo = (shape, x, y, z, tipo, camada, massa) => { const cs = new Jolt.BodyCreationSettings(shape, new Jolt.RVec3(x, y, z), new Jolt.Quat(0, 0, 0, 1), tipo, camada); if (massa){ cs.mOverrideMassProperties = Jolt.EOverrideMassProperties_CalculateInertia; cs.mMassPropertiesOverride.mMass = massa; } cs.mAllowSleeping = false; const b = bi.CreateBody(cs); bi.AddBody(b.GetID(), Jolt.EActivation_Activate); return b; };
const torax = corpo(new Jolt.BoxShape(new Jolt.Vec3(.17, .2, .1)), 0, 1.4, 0, Jolt.EMotionType_Static, NM);
const braco = corpo(new Jolt.CapsuleShape(.11, .045), .22, 1.42, 0, Jolt.EMotionType_Dynamic, MV, 2.13);
const cs = new Jolt.SwingTwistConstraintSettings(); cs.mSpace = Jolt.EConstraintSpace_WorldSpace;
cs.mPosition1 = cs.mPosition2 = new Jolt.RVec3(.22, 1.57, 0); cs.mTwistAxis1 = cs.mTwistAxis2 = new Jolt.Vec3(0, -1, 0); cs.mPlaneAxis1 = cs.mPlaneAxis2 = new Jolt.Vec3(1, 0, 0);
cs.mNormalHalfConeAngle = 1.6; cs.mPlaneHalfConeAngle = 1.4; cs.mTwistMinAngle = -1.2; cs.mTwistMaxAngle = 1.2;
for (const m of [cs.mSwingMotorSettings, cs.mTwistMotorSettings]){ m.mSpringSettings.mFrequency = 6; m.mSpringSettings.mDamping = 1; m.mMinTorqueLimit = -60; m.mMaxTorqueLimit = 60; }
const j = Jolt.castObject(cs.Create(torax, braco), Jolt.SwingTwistConstraint); ps.AddConstraint(j);
j.SetSwingMotorState(Jolt.EMotorState_Position); j.SetTwistMotorState(Jolt.EMotorState_Position);
const ang = () => Math.acos(Math.max(-1, Math.min(1, braco.GetWorldTransform().GetAxisY().GetY()))) * 57.2958, passo = (n) => { for (let k = 0; k < n; k++) jolt.Step(1 / 120, 1); };
console.log('estado', j.GetSwingMotorState(), j.GetTwistMotorState(), 'freq', j.GetSwingMotorSettings().mSpringSettings.mFrequency, 'torque', j.GetSwingMotorSettings().mMaxTorqueLimit);
for (const [nome, q] of [['y', [0, .5, 0, .866]], ['z', [0, 0, .5, .866]], ['x', [.5, 0, 0, .866]]]){ j.SetTargetOrientationCS(new Jolt.Quat(...q)); passo(240); const p = braco.GetPosition(); console.log('alvo 60 graus em torno do eixo', nome, 'da junta ->', ang().toFixed(1), 'graus; centro do braço', p.GetX().toFixed(2), p.GetY().toFixed(2), p.GetZ().toFixed(2)); }
