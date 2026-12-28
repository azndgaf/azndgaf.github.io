import {NodeIO,Logger,Verbosity} from '@gltf-transform/core'; import {ALL_EXTENSIONS} from '@gltf-transform/extensions'; import {weld,meshopt,prune,normals} from '@gltf-transform/functions'; import {MeshoptEncoder,MeshoptSimplifier,MeshoptDecoder} from 'meshoptimizer';
// simplifica com peso nas normais (reflexo liso) e orçamento repartido por importância do material
await MeshoptEncoder.ready; await MeshoptSimplifier.ready; const [,,ent,sai,alvoS,nivS]=process.argv, alvo=+alvoS, niv=+nivS;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder}); const d=await io.read(ent); d.setLogger(new Logger(Verbosity.ERROR)); await d.transform(weld({}));
const PESO={pintura:3.2,vidro:1.6,lente:1.5,lanterna:1.5,lente_re:1.4,refletor:1.1,cromado:1.3,calota:1.3,aro:1.4,aco:1.3,pneu:.9,pneu_lado:1.,banda:.8,plastico:1.,borracha:.6,painel:.7,couro:.9,tecido:.45,tecido2:.45,forro:.4,carpete:.4,mostrador:.6,ponteiro:.4,marca:.25,motor_bloco:.45,motor_tampa:.5,radiador:.4,preto:.45};
const ps=[]; for(const m of d.getRoot().listMeshes()) for(const p of m.listPrimitives()){const n=p.getIndices().getCount()/3; const nm=p.getMaterial().getName(); let w=(PESO[nm]??.7); if(niv>=2&&['pneu','pneu_lado','banda','calota','aro','aco'].includes(nm)) w*=niv===2?3.4:2.6; if(niv>=2&&['tecido','tecido2','forro','carpete','painel','preto','couro'].includes(nm)) w*=.35; if(niv<2&&/emblema/.test(m.getName())) w*=6; ps.push({p,n,w,s:Math.pow(n,.80)*w})}
let resta=alvo, vivos=[...ps]; for(const q of ps) q.t=0; for(let k=0;k<12&&vivos.length;k++){const S=vivos.reduce((a,q)=>a+q.s,0); let sobra=0; const prox=[]; for(const q of vivos){const v=resta*q.s/S; if(q.t+v>=q.n){sobra+=q.t+v-q.n;q.t=q.n}else{q.t+=v;prox.push(q)}} resta=sobra; vivos=prox; if(sobra<20)break}
let tot=0; const ERR=[.004,.02,.08,.35,1][niv];
const orig=ps.map(q=>new Uint32Array(q.p.getIndices().getArray()));
for(let volta=0,fe=1;volta<9;volta++,fe*=1.7){tot=0;
for(let qi=0;qi<ps.length;qi++){const q=ps[qi];const p=q.p, I=orig[qi], P=new Float32Array(p.getAttribute('POSITION').getArray()), N=new Float32Array(p.getAttribute('NORMAL').getArray()); const al=Math.max(niv<3?6:3,Math.floor(q.t)*3); let r=I;
 if(I.length>al){const w=niv<2?.55:.25; [r]=MeshoptSimplifier.simplifyWithAttributes(I,P,3,N,3,[w,w,w],null,al,ERR*fe*(q.p.getMaterial().getName()==='pintura'?.6:1),niv<3?[]:['Prune']); if(r.length>al*1.25&&niv>=2){[r]=MeshoptSimplifier.simplifySloppy(I,P,3,null,al,1)}}
 q.r=r; tot+=r.length/3}
 if(tot<=alvo*1.03)break}
for(const q of ps){if(!q.r.length)q.p.dispose(); else q.p.getIndices().setArray(q.r)}
for(const m of d.getRoot().listMeshes()) if(!m.listPrimitives().length) m.dispose();
await d.transform(prune({keepAttributes:true,keepLeaves:false}),meshopt({encoder:MeshoptEncoder,level:'high'})); await io.write(sai,d); console.log('NIVEL',tot);
