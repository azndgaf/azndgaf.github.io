// Núcleo da gente de Cr1me Hed1ondo: ficha -> forma, pose, esqueleto. Sem Three.js e sem DOM: roda no navegador e no Node.
// Cabeça: ICT-FaceKit (USC-ICT, MIT). Corpo e controles: MakeHuman (CC0). Ossos: Biped do jogo.
export const clamp=(x,a,b)=>x<a?a:x>b?b:x, mix=(a,b,t)=>a+(b-a)*t, sm=(a,b,x)=>{x=clamp((x-a)/(b-a),0,1);return x*x*(3-2*x);};
export function sorteio(s){let a=(s*2654435761)>>>0||1;return()=>{a=(a+0x6D2B79F5)|0;let t=Math.imul(a^(a>>>15),1|a);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296;};}
/* ---------- vetores e quatérnios em lista ---------- */
const V={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mul:(a,s)=>[a[0]*s,a[1]*s,a[2]*s],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cr:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],len:a=>Math.hypot(a[0],a[1],a[2]),nor:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l];},mix:(a,b,t)=>[mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)]};
const Q={mul:(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]],inv:a=>[-a[0],-a[1],-a[2],a[3]],nor:a=>{const l=Math.hypot(...a)||1;return a.map(x=>x/l);},
 rot:(q,v)=>{const u=[q[0],q[1],q[2]],t=V.mul(V.cr(u,v),2);return V.add(V.add(v,V.mul(t,q[3])),V.cr(u,t));},
 de:(a,b)=>{a=V.nor(a);b=V.nor(b);const d=V.dot(a,b);if(d<-.9999)return[0,1,0,0];const c=V.cr(a,b);return Q.nor([c[0],c[1],c[2],1+d]);},
 base:(p,s)=>{const x=V.nor(p),z=V.nor(V.cr(x,s)),y=V.cr(z,x);const m=[x[0],y[0],z[0],x[1],y[1],z[1],x[2],y[2],z[2]],t=m[0]+m[4]+m[8];let q;if(t>0){const k=.5/Math.sqrt(t+1);q=[(m[7]-m[5])*k,(m[2]-m[6])*k,(m[3]-m[1])*k,.25/k];}else if(m[0]>m[4]&&m[0]>m[8]){const k=2*Math.sqrt(1+m[0]-m[4]-m[8]);q=[.25*k,(m[1]+m[3])/k,(m[2]+m[6])/k,(m[7]-m[5])/k];}else if(m[4]>m[8]){const k=2*Math.sqrt(1+m[4]-m[0]-m[8]);q=[(m[1]+m[3])/k,.25*k,(m[5]+m[7])/k,(m[2]-m[6])/k];}else{const k=2*Math.sqrt(1+m[8]-m[0]-m[4]);q=[(m[2]+m[6])/k,(m[5]+m[7])/k,.25*k,(m[3]-m[1])/k];}return Q.nor(q);},
 sl:(a,b,t)=>{let d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];const s=d<0?-1:1;return Q.nor([0,1,2,3].map(i=>a[i]*(1-t)+b[i]*s*t));}};
export {V as vec,Q as quat};
/* ---------- dados ---------- */
export function abre(buf){
  const n=new Uint32Array(buf,0,1)[0],H=JSON.parse(new TextDecoder().decode(new Uint8Array(buf,4,n))),o0=4+n,TA={f4:Float32Array,u2:Uint16Array,u1:Uint8Array,i2:Int16Array,u4:Uint32Array};
  const le=a=>a&&new TA[a[2]](buf,o0+a[0],a[1]);
  const esp=e=>{ if(!e)return null; const di=le(e[1]),b=le(e[2]),m=di.length,i=new Uint32Array(m),d=new Int16Array(m*3);let a=0;for(let k=0;k<m;k++){a+=di[k];i[k]=a;} const h=m*3;for(let c=0;c<3;c++){let v=0;for(let k=0;k<m;k++){const q=c*m+k;v=(v+((b[q]|b[h+q]<<8)<<16>>16))<<16>>16;d[k*3+c]=v;}} return{s:e[0],i,d}; };
  const D={H,nI:H.nI,nPele:H.nPele,nB:H.nB,nT:H.nT,ossos:H.ossos,base:le(H.base),wi:le(H.wi),ww:le(H.ww),dv:le(H.dv),du:le(H.du),anel:H.anel.map(le),pesc:le(H.pesc),uI:le(H.uI),uM:le(H.uM),tri:{},alvos:{},macro:{},expr:{},repouso:H.repouso,le};
  for(const k in H.tri)D.tri[k]=le(H.tri[k]); for(const k in H.alvos)D.alvos[k]=H.alvos[k].map(esp); for(const k in H.macro)D.macro[k]=esp(H.macro[k]); for(const k in H.expr)D.expr[k]=esp(H.expr[k]); D.ident=H.ident.map(esp);
  D.jv=Object.fromEntries(H.juntas.map((k,i)=>[k,H.nB+i])); D.oi=Object.fromEntries(H.ossos.map((k,i)=>[k,i]));
  // a base guardada é a média jovem; tiro as formas médias uma vez só
  D.zero=Float32Array.from(D.base); for(const [k,w] of H.refM) soma(D.zero,D.macro[k],-w);
  return D; }
export async function carrega(url){ const r=await fetch(url); if(!r.ok)throw new Error('gente.bin '+r.status); let b=await r.arrayBuffer(); const u=new Uint8Array(b,0,2); if(u[0]===31&&u[1]===139)b=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return abre(b); }
function soma(P,e,w){ if(!e||!w)return; const s=e.s*w,I=e.i,d=e.d,n=I.length; for(let k=0,j=0;k<n;k++,j+=3){const q=I[k]*3;P[q]+=d[j]*s;P[q+1]+=d[j+1]*s;P[q+2]+=d[j+2]*s;} }
/* ---------- o que a idade muda ---------- */
export const IDD=S=>{const a=S.idade,h=1-S.sexo;return{jovem:1-sm(18,28,a),meia:sm(30,55,a),velho:sm(48,82,a),linhas:Math.pow(sm(26,80,a),1.15),entradas:clamp(h*(S.cabelo.calvicie??.35)*1.15*sm(24,66,a),0,1.1),calvo:clamp(h*((S.cabelo.calvicie??.35)*1.6-.4)*sm(32,72,a),0,1),ralo:sm(45,84,a)*mix(.45,.3,S.sexo),gris:clamp(Math.pow(sm(32,76,a),1.2),0,1)};};
/* ---------- limites: nada sai do que existe em gente ---------- */
const LIMV=[[/^(cab_|f_)/,.38],[/^testa_/,.42],[/^olho_(tam|dist|alt)/,.36],[/^olho_/,.5],[/^sobr_/,.5],[/^nariz_(tam|desvio)/,.38],[/^(nariz|ponte|meio|base|narina)/,.46],[/^(labio|boca|arco|filtro|covinha|marca)/,.46],[/^mand_progn/,.26],[/^(queixo|mand)/,.42],[/^orelha/,.4],[/^(pesc|papada)/,.4],[/^boch/,.42],[/^c_seio/,.8],[/^c_/,.75]];
export const limite=k=>(LIMV.find(q=>q[0].test(k))||[0,.5])[1];
const REG=k=>/^(cab_|f_|testa)/.test(k)?'c':/^(olho|sobr)/.test(k)?'o':/^(nariz|ponte|meio|base|narina)/.test(k)?'n':/^(labio|boca|arco|filtro|covinha|marca)/.test(k)?'b':/^c_/.test(k)?'k':'q',TETO={c:.8,o:.95,n:1,b:.95,q:1.15,k:3};
const ASM=[['as_brown-1',.7],['as_cheek-1',-.6],['as_ear-1',.7],['as_eye-1',.55],['as_jaw-1',.8],['as_jaw-3',-.5],['as_mouth-1',.7],['as_mouth-2',-.5],['as_nose-1',.8],['as_nose-3',-.4],['as_temple-1',.6],['as_top-1',.5]];
export function raioOlho(c){ return 1+.060*sm(.86,.985,c); }           // c = cosseno do ângulo com a frente do olho; a córnea sobressai
/** correção medida contra o ANSUR II (fabrica/medidas.py): r engrossa em volta do osso, a alonga; u aumenta por igual */
export const MEDIDA={f:{Spine2:1.0778,Spine:1.2285,Pelvis:1.0672,Thigh:1.0196,Calf:1.0695,UpperArm:1.1367,Forearm:1.2623,punho:1.5173,Neck:1.55,clavicula:1.162,mao:1.1089,pe:1.1549,Spine1:1.1532},m:{Spine2:1.0459,Spine:1.3564,Pelvis:1.1287,Thigh:1.1107,Calf:1.0401,UpperArm:1.0703,Forearm:1.1543,punho:1.3655,Neck:0.9129,clavicula:1.0629,mao:0.9414,pe:1.0123,Spine1:1.2012}};
export class Pessoa{
  constructor(D){ this.D=D; this.M=new Float32Array(D.nT*3); this.P=new Float32Array(D.nB*3); this.N=new Float32Array(D.nB*3); this.olho=[{c:[0,0,0],r:0},{c:[0,0,0],r:0}]; }
  soma(e,w){ soma(this.M,e,w); }
  alvo(k,x){ const a=this.D.alvos[k]; if(a&&Math.abs(x)>1e-3)soma(this.M,a[x<0?0:1],Math.abs(x)); }
  /** soma tudo que a ficha pede, na pose do MakeHuman, em decímetros */
  molda(S,expr){ const D=this.D,M=this.M; M.set(D.zero); const fe=S.sexo,ve=clamp((S.idade-26)/62,0,1)**1.12,t=S.af+S.as+S.eu||1,I=IDD(S);
    const pe=clamp(S.peso,-1,1),mu=clamp(S.musc,-1,1),forte=Math.max(0,Math.min(pe,mu));
    const exa=.46*sm(.5,1,fe),exm=.10*sm(.5,0,fe); // marca um pouco mais a diferença entre os sexos: a base do ICT é quase neutra
    for(const [sx,ws] of [['male',1-fe-exa+exm],['female',fe+exa-exm]])for(const [a,wa] of [['young',1-ve],['old',ve]]){const w=ws*wa;if(Math.abs(w)<1e-4)continue; for(const [e,x] of [['african',S.af],['asian',S.as],['caucasian',S.eu]])this.soma(D.macro[`${e}-${sx}-${a}`],w*x/t);
      const u=`u-${sx}-${a}-`,p2=Math.abs(pe)-forte,m2=Math.abs(mu)-forte,ga=pe>0?1+1.35*p2:1+.15*p2; this.soma(D.macro[u+'average-average'],w*(1-p2*ga-m2-forte)); this.soma(D.macro[u+(pe<0?'average-min':'average-max')],w*p2*ga);this.soma(D.macro[u+(mu<0?'min-average':'max-average')],w*m2);this.soma(D.macro[u+'max-max'],w*forte);}
    if(S.id)for(let i=0;i<S.id.length&&i<D.ident.length;i++)this.soma(D.ident[i],S.id[i]);
    const am=S.asm??.45; for(const [k,q] of ASM)this.alvo(k,q*am);
    this.alvo('cab_velho',I.velho*.22-I.jovem*.12);this.alvo('nariz_tam',I.velho*.10);this.alvo('nariz_ponta_alt',-I.velho*.18);this.alvo('orelha_tam',I.velho*.26);this.alvo('orelha_lobo',I.velho*.45);this.alvo('labio_cima_vol',-I.velho*.35+I.jovem*.08);this.alvo('labio_baixo_vol',-I.velho*.22+I.jovem*.06);this.alvo('boca_cantos',-I.velho*.18);this.alvo('papada',I.meia*.08+I.velho*.22);this.alvo('olho_bolsa',I.meia*.12+I.velho*.30+(S.pele?.bolsa||0)*.4);this.alvo('testa_temp',-I.velho*.15);
    const c={};for(const k in S.f){const g=REG(k);c[g]=(c[g]||0)+Math.abs(S.f[k])*limite(k);} for(const k in S.f){const g=REG(k);this.alvo(k,clamp(S.f[k],-1,1)*limite(k)*Math.min(1,TETO[g]/(c[g]||1)));}
    {const g=Math.max(0,pe)-forte*.6;this.alvo('c_barriga',g*mix(1.0,.62,fe)*(.75+.5*I.meia)+I.velho*.12);this.alvo('papada',g*.42);this.alvo('cab_gord',g*.42+Math.min(0,pe)*.20);this.alvo('boch_vol',g*.30+Math.min(0,pe)*.22);this.alvo('c_braco',g*.55);this.alvo('c_coxa',g*.55);this.alvo('c_quadril',g*fe*.5);this.alvo('pesc_larg',g*.35);}
    {const f=sm(.5,1,fe);if(f)for(const [k,x] of [['mand_ossos',-.42],['queixo_larg',-.20],['queixo_frente',-.12],['sobr_frente',-.45],['sobr_alt',.10],['nariz_tam',-.20],['nariz_larg',-.10],['labio_cima_vol',.20],['labio_baixo_vol',.16],['pesc_larg',-.30],['olho_tam',.12],['cab_gord',.10],['boch_vol',.10]])this.alvo(k,x*f*(1-I.velho*.5));}
    if(expr)for(const k in expr)this.soma(D.expr[k],expr[k]);
    this.altura(S,fe,ve); return this; }
  /** acerta a altura em metros: formas de alto e baixo do MakeHuman e, no que sobrar, escala */
  altura(S,fe,ve){ const D=this.D,M=this.M; let topo=0,ty=-1e9,pe=0,py=1e9; for(let i=0;i<D.nB;i++){const y=M[i*3+1];if(y>ty){ty=y;topo=i;}if(y<py){py=y;pe=i;}} const alvo=(S.altura||mix(1.74,1.61,fe))*10,h=ty-py; let tot=0; const sg=alvo<h?'min':'max',L=[];
    for(const [sx,ws] of [['male',1-fe],['female',fe]])for(const [a,wa] of [['young',1-ve],['old',ve]]){const e=D.macro[`h-${sx}-${a}-${sg}`],w=ws*wa;if(!e||w<1e-4)continue;let a1=0,a2=0;const f=(v)=>{let lo=0,hi=e.i.length-1;while(lo<hi){const m=(lo+hi)>>1;if(e.i[m]<v)lo=m+1;else hi=m;}return e.i[lo]===v?e.d[lo*3+1]*e.s:0;};a1=f(topo);a2=f(pe);tot+=w*(a1-a2);L.push([e,w]);}
    const x=tot?clamp((alvo-h)/tot,0,.8):0; for(const [e,w] of L)this.soma(e,w*x); let a=-1e9,b=1e9;for(let i=0;i<D.nB;i++){const y=M[i*3+1];if(y>a)a=y;if(y<b)b=y;} this.escala=alvo/(a-b); }
  J(k){ const q=this.D.jv[k]*3,M=this.M; return[M[q],M[q+1],M[q+2]]; }
  /** põe na pose de repouso do jogo e calcula o esqueleto com a rotação local intacta */
  poe(S){ const D=this.D,M=this.M,rep=D.repouso[S.sexo<.5?'homem':'mulher'],R0={},T0={},pai={}; const mundo=n=>{if(n==='Bip01')return[-.5,-.5,-.5,.5];if(R0[n])return R0[n];const b=rep.find(x=>x[0]===n);return R0[n]=Q.nor(Q.mul(mundo(b[1]),Q.nor(b[3])));}; for(const b of rep){mundo(b[0]);T0[b[0]]=b[4];pai[b[0]]=b[1];}
    const pm=Object.fromEntries(rep.map(b=>[b[0],b[2]])),dir=(a,b)=>V.sub(pm['Bip01 '+b],pm['Bip01 '+a]);
    const J=k=>this.J(k),e=.1*this.escala,pos={},rot={},J0={};const med=k=>{const a=MEDIDA.m[k]??1,b=MEDIDA.f[k]??1;return mix(a,b,S.sexo);}; const m=(a,b)=>V.mul(V.add(a,b),.5),id=[0,0,0,1];
    const hip=m(J('upperleg01.L____head'),J('upperleg01.R____head')),pes=J('neck01____head'),esp=[hip,J('spine04____head'),J('spine03____head'),J('spine02____head'),J('spine01____head'),pes]; const em=y=>{for(let i=0;i<esp.length-1;i++)if(y<=esp[i+1][1]||i===esp.length-2){const t=clamp((y-esp[i][1])/(esp[i+1][1]-esp[i][1]||1),0,1);return V.mix(esp[i],esp[i+1],t);}};
    const yr=n=>mix(hip[1],pes[1],(pm['Bip01 '+n][1]-pm['Bip01 Pelvis'][1])/(pm['Bip01 Neck'][1]-pm['Bip01 Pelvis'][1]));
    const fixo=(b,j)=>{J0[b]=j;pos[b]=j;rot[b]=id;}; fixo('Pelvis',hip);for(const b of['Spine','Spine1','Spine2'])fixo(b,em(yr(b)));fixo('Neck',pes);fixo('Head',J('head____head'));
    for(const s of['L','R']){ const g=(b,j,p,r)=>{b=s+' '+b;J0[b]=j;rot[b]=r;pos[b]=p?V.add(pos[p],Q.rot(rot[p],V.mul(V.sub(j,J0[p]),/Finger/.test(b)?med('mao'):/Toe/.test(b)?med('pe'):/UpperArm/.test(b)?med('clavicula'):1))):j;};
      const jc=J(`clavicle.${s}____head`),ju=J(`upperarm01.${s}____head`),jf=J(`lowerarm01.${s}____head`),jt=J(`lowerarm02.${s}____head`),jh=J(`wrist.${s}____head`),F=(k,q)=>q<3?J(`finger${k+1}-${q+1}.${s}____head`):J(`finger${k+1}-3.${s}____tail`),N=(k,q)=>`Finger${k}${q||''}`;
      g('Clavicle',jc,null,id); g('UpperArm',ju,s+' Clavicle',Q.de(V.sub(jf,ju),dir(s+' UpperArm',s+' Forearm'))); const rf=Q.de(V.sub(jh,jf),dir(s+' Forearm',s+' Hand')); g('Forearm',jf,s+' UpperArm',rf);
      const b0=Q.base(V.sub(F(2,0),jh),V.sub(F(1,0),F(4,0))),b1=Q.base(dir(s+' Hand',s+' Finger2'),dir(s+' Finger4',s+' Finger1')),rh=Q.mul(b1,Q.inv(b0)); g('Hand',jh,s+' Forearm',rh); g('Torce',jf,s+' UpperArm',Q.mul(torce(Q.mul(rh,Q.inv(rf)),dir(s+' Forearm',s+' Hand'),.5),rf));
      for(let k=0;k<5;k++)for(let q=0;q<3;q++){const a=V.sub(F(k,q+1),F(k,q)); const d=q<2?dir(s+' '+N(k,q),s+' '+N(k,q+1)):dir(s+' '+N(k,1),s+' '+N(k,2)); const ra=q?rot[s+' '+N(k,q-1)]:rh; g(N(k,q),F(k,q),q?s+' '+N(k,q-1):s+' Hand',Q.mul(Q.de(Q.rot(ra,a),d),ra));}
      const jq=J(`upperleg01.${s}____head`),jk=J(`lowerleg01.${s}____head`),ja=J(`foot.${s}____head`),jo=J(`toe3-1.${s}____head`); g('Thigh',jq,null,Q.de(V.sub(jk,jq),dir(s+' Thigh',s+' Calf')));g('Calf',jk,s+' Thigh',Q.de(V.sub(ja,jk),dir(s+' Calf',s+' Foot')));
      const pf=V.sub(jo,ja),gi=dir(s+' Foot',s+' Toe0'),a0=Math.atan2(pf[0],pf[2]),a1=Math.atan2(gi[0],gi[2]),h=(a1-a0)/2; g('Foot',ja,s+' Calf',[0,Math.sin(h),0,Math.cos(h)]);g('Toe0',jo,s+' Foot',[0,Math.sin(h),0,Math.cos(h)]); }
    // malha
    const no=D.ossos.length,mt=new Float32Array(no*12); D.ossos.forEach((b,i)=>{const q=rot[b],p=pos[b],j=J0[b],c0=[Q.rot(q,[1,0,0]),Q.rot(q,[0,1,0]),Q.rot(q,[0,0,1])]; const l=b.replace(/^[LR] /,''),sd=b.slice(0,2); let ax=[0,1,0],r=1,a=1;const eix=(f)=>V.nor(V.sub(J0[sd+f],j));
      if(/^(Pelvis|Spine\d?)$/.test(l)){r=med(l);}else if(l==='Neck')r=med('Neck');else if(l==='Clavicle'){ax=eix('UpperArm');a=med('clavicula');}else if(l==='UpperArm'){ax=eix('Forearm');r=med(l);}else if(l==='Forearm'||l==='Torce'){ax=eix('Hand');r=l==='Torce'?mix(med('Forearm'),med('punho'),.5):med('Forearm');}else if(l==='Thigh'){ax=eix('Calf');r=med(l);}else if(l==='Calf'){ax=eix('Foot');r=med(l);}else if(l==='Hand'||/Finger/.test(l))r=a=med('mao');else if(l==='Foot'||l==='Toe0')r=a=med('pe');
      const est=v=>{const d=V.dot(v,ax);return V.add(V.mul(v,r),V.mul(ax,d*(a-r)));},c=[est([1,0,0]),est([0,1,0]),est([0,0,1])].map(v=>Q.rot(q,v)),t=V.sub(p,Q.rot(q,est(j))); for(let r=0;r<3;r++){mt[i*12+r*4]=c[0][r];mt[i*12+r*4+1]=c[1][r];mt[i*12+r*4+2]=c[2][r];mt[i*12+r*4+3]=t[r];}});
    const P=this.P,wi=D.wi,ww=D.ww; let y0=1e9; for(let i=0;i<D.nB;i++){const x=M[i*3],y=M[i*3+1],z=M[i*3+2];let X=0,Y=0,Z=0;for(let k=0;k<4;k++){const w=ww[i*4+k];if(!w)continue;const o=wi[i*4+k]*12,f=w/255;X+=f*(mt[o]*x+mt[o+1]*y+mt[o+2]*z+mt[o+3]);Y+=f*(mt[o+4]*x+mt[o+5]*y+mt[o+6]*z+mt[o+7]);Z+=f*(mt[o+8]*x+mt[o+9]*y+mt[o+10]*z+mt[o+11]);}P[i*3]=X;P[i*3+1]=Y;P[i*3+2]=Z;if(Y<y0)y0=Y;}
    const z0=hip[2],so=this.sola||0; for(let i=0;i<D.nB*3;i+=3){P[i]*=e;P[i+1]=(P[i+1]-y0)*e+so;P[i+2]=(P[i+2]-z0)*e;} const fim=p=>[p[0]*e,(p[1]-y0)*e+so,(p[2]-z0)*e];
    for(const [k,n] of [[0,'olhoE'],[1,'olhoD']]){const c=J(n),r=J(n+'_r');this.olho[k]={c:fim(c),r:V.len(V.sub(r,c))*e};}
    // esqueleto: só a translação local muda
    const W={Bip01:fim(pos.Pelvis)}; this.ossos=[{n:'Bip01',p:-1,t:[0,W.Bip01[1],W.Bip01[2]],r:[-.5,-.5,-.5,.5]}]; const cab=.1*this.escala*V.len(V.sub(J('head____tail'),J('head____head')))/.1/V.len([0,.17,0])*.1; const ix={Bip01:0};
    const poeOsso=b=>{const n=b[0]; if(ix[n]!==undefined)return; if(ix[b[1]]===undefined){const q=rep.find(x=>x[0]===b[1]);if(q)poeOsso(q);} const c=n.slice(6); let t; if(pos[c]){W[n]=fim(pos[c]);t=Q.rot(Q.inv(mundo(b[1])),V.sub(W[n],W[b[1]]));}else{t=b[4].slice();W[n]=V.add(W[b[1]],Q.rot(mundo(b[1]),t));} ix[n]=this.ossos.length;this.ossos.push({n,p:ix[b[1]],t,r:b[3],m:W[n],q:mundo(n)});}; rep.forEach(poeOsso);
    this.ossos[0].m=W.Bip01;this.ossos[0].q=[-.5,-.5,-.5,.5];this.ix=ix;
    this.palpebra(); this.normais(); return this; }
  /** a pálpebra encosta no olho e nunca entra nele */
  palpebra(){ const P=this.P; for(const k of[0,1]){const {c,r}=this.olho[k];for(const i of this.D.anel[k]){const q=i*3,x=P[q]-c[0],y=P[q+1]-c[1],z=P[q+2]-c[2],l=Math.hypot(x,y,z),m=r*raioOlho(z/l)*1.012;if(l<m&&l>r*.6){const f=m/l;P[q]=c[0]+x*f;P[q+1]=c[1]+y*f;P[q+2]=c[2]+z*f;}}} }
  normais(P=this.P,N=this.N){ N.fill(0); const {tri,dv}=this.D; for(const k in tri){const T=tri[k];for(let j=0;j<T.length;j+=3){const a=dv[T[j]]*3,b=dv[T[j+1]]*3,c=dv[T[j+2]]*3,ux=P[b]-P[a],uy=P[b+1]-P[a+1],uz=P[b+2]-P[a+2],wx=P[c]-P[a],wy=P[c+1]-P[a+1],wz=P[c+2]-P[a+2],x=uy*wz-uz*wy,y=uz*wx-ux*wz,z=ux*wy-uy*wx;N[a]+=x;N[a+1]+=y;N[a+2]+=z;N[b]+=x;N[b+1]+=y;N[b+2]+=z;N[c]+=x;N[c+1]+=y;N[c+2]+=z;}} for(let i=0;i<N.length;i+=3){const l=1/(Math.hypot(N[i],N[i+1],N[i+2])||1);N[i]*=l;N[i+1]*=l;N[i+2]*=l;} }
  faz(S,expr){ return this.molda(S,expr).poe(S); }
}
function torce(q,eixo,f){ const a=V.nor(eixo),d=V.dot([q[0],q[1],q[2]],a); let g=2*Math.atan2(d,q[3]); if(g>Math.PI)g-=2*Math.PI; if(g<-Math.PI)g+=2*Math.PI; const s=Math.sin(g*f/2); return[a[0]*s,a[1]*s,a[2]*s,Math.cos(g*f/2)]; }
