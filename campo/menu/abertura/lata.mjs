import init from '/home/claude/fis/node_modules/jolt-physics/dist/jolt-physics.wasm-compat.js';import fs from 'fs';
const J=await init();const R=.033,H=.19;
function mundo(seed){let s=seed*7919+13;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;
 const st=new J.JoltSettings();const of=new J.ObjectLayerPairFilterTable(2);of.EnableCollision(0,1);of.EnableCollision(1,1);const bp=new J.BroadPhaseLayerInterfaceTable(2,2);bp.MapObjectToBroadPhaseLayer(0,new J.BroadPhaseLayer(0));bp.MapObjectToBroadPhaseLayer(1,new J.BroadPhaseLayer(1));st.mObjectLayerPairFilter=of;st.mBroadPhaseLayerInterface=bp;st.mObjectVsBroadPhaseLayerFilter=new J.ObjectVsBroadPhaseLayerFilterTable(bp,2,of,2);
 const j=new J.JoltInterface(st),ps=j.GetPhysicsSystem(),bi=ps.GetBodyInterface();
 const box=(x,y,z,a,b,c)=>{const cs=new J.BodyCreationSettings(new J.BoxShape(new J.Vec3(a,b,c),.001),new J.RVec3(x,y,z),new J.Quat(0,0,0,1),J.EMotionType_Static,0);cs.mFriction=.55;cs.mRestitution=.45;bi.AddBody(bi.CreateBody(cs).GetID(),J.EActivation_DontActivate);};
 box(0,-.1,0,20,.1,20);box(0,1,-.1,20,1.1,.1); // calçada e muro (face em z=0)
 const cs=new J.BodyCreationSettings(new J.CylinderShape(H/2,R,.003),new J.RVec3(3.05,1.12,.62),new J.Quat(0,0,0,1),J.EMotionType_Dynamic,1);cs.mFriction=.5;cs.mRestitution=.42;cs.mOverrideMassProperties=J.EOverrideMassProperties_CalculateInertia;cs.mMassPropertiesOverride.mMass=.21;cs.mAngularDamping=1.15;cs.mLinearDamping=.05;cs.mMotionQuality=J.EMotionQuality_LinearCast;
 const b=bi.CreateBody(cs);bi.AddBody(b.GetID(),J.EActivation_Activate);b.SetLinearVelocity(new J.Vec3(-1.1-rnd()*1.0,.5+rnd()*.5,.45+rnd()*.7));b.SetAngularVelocity(new J.Vec3((rnd()-.5)*8,(rnd()-.5)*6,(rnd()-.3)*14));
 const q=[],bat=[];let vy=0;for(let i=0;i<240*5;i++){j.Step(1/240,1);const v=b.GetLinearVelocity(),w=b.GetAngularVelocity();if(v.GetY()-vy>.35)bat.push([+(i/240).toFixed(3),+(v.GetY()-vy).toFixed(2)]);vy=v.GetY();if(i%4===0){const p=b.GetPosition(),r=b.GetRotation();q.push([p.GetX(),p.GetY(),p.GetZ(),r.GetX(),r.GetY(),r.GetZ(),r.GetW()].map(x=>+x.toFixed(4)));}}
 const f=q.at(-1),[x,y,z,a,B,c,d]=f,ax=[2*(a*B-d*c),1-2*(a*a+c*c),2*(B*c+d*a)];let para=q.length;for(let i=q.length-1;i>0;i--){if(Math.hypot(...[0,1,2].map(k=>q[i][k]-f[k]))>.004){para=i/60;break;}}
 J.destroy(j);return{seed,q,bat,ax,f,para};}
let me=null;for(let s=1;s<240;s++){const r=mundo(s);const ok=Math.abs(r.ax[1])<.05&&Math.abs(r.ax[0])>.86&&r.f[2]>.45&&r.f[2]<2.8&&r.para>1.3&&r.para<4.3;if(ok){const n=Math.abs(r.ax[0])+Math.min(r.bat.length,8)*.03+Math.min(r.para,2.6)*.12;if(!me||n>me.n)me={...r,n};}}
console.log(me.seed,'eixo',me.ax.map(x=>+x.toFixed(2)),'fim',me.f.slice(0,3),'para em',me.para,'batidas',me.bat.slice(0,8));
const n=Math.ceil((me.para+.3)*60);fs.writeFileSync('lata.json',JSON.stringify({q:me.q.slice(0,n).flat(),bat:me.bat.filter(b=>b[1]>.4&&b[0]>.05),ax:me.ax}));console.log(fs.statSync('lata.json').size);process.exit(0);
