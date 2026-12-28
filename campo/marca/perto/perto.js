// Embalagens para ver de perto. Unidade: metro. Pousadas no chão (y = 0), frente para +z.
// const o=await cria(THREE,'copo','campo/marca/perto',{cheio:.8}); cena.add(o)
// ids: saco copo caixa sacola etiqueta tag. o.userData.solta() devolve a memória da placa.
let J;const M=.001;
const tex=(T,u,cor)=>new Promise((ok,er)=>new T.TextureLoader().load(u,t=>{if(cor)t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;ok(t)},undefined,er));
const ru=(x,y,s)=>Math.sin(x*1.7+s)*Math.cos(y*2.3-s*1.3)*.5+Math.sin(x*4.1-y*3.3+s*2.1)*.3+Math.sin(x*7.3+s*.7+y)*Math.sin(y*5.9-s+x*.6)*.16;
// malha de (nx,ny) a partir de f(u,v)->[x,y,z] em mm; uv dentro do retângulo r do atlas
function malha(T,nx,ny,f,r,gira){const P=[],U=[],I=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny,p=f(u,v);P.push(p[0]*M,p[1]*M,p[2]*M);const a=gira?v:u,b=gira?1-u:v;U.push(r[0]+(r[2]-r[0])*a,r[1]+(r[3]-r[1])*b)}
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;I.push(a,a+1,a+nx+2,a,a+nx+2,a+nx+1)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
const tubo=(T,pts,raio,seg=40)=>new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p=>new T.Vector3(p[0]*M,p[1]*M,p[2]*M))),seg,raio*M,8);
const suave=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
const FORMA={
 // saco de pão em pé: sanfona do lado, barriga cheia, boca aberta e mole
 saco(T,o,{m,liso}){const u=o.uv,W=180,D=100,H=330,meio=(y)=>{const b=1+.05*Math.sin(Math.min(1,y/200)*Math.PI);return[W/2*b*(1-.05*suave(200,330,y)),D/2*(1+.16*Math.sin(Math.min(1,y/230)*Math.PI))*(1-.16*suave(170,330,y))]};
  const solto=(x,y,s)=>ru(x/34,y/34,s)*(3.2+4.5*suave(180,330,y))*Math.min(1,y/18);const g=new T.Group();
  for(const q of[1,-1]){const f=(a,v)=>{const y=v*H,[mx,mz]=meio(y),k=a*2-1,x=k*mx*q,bar=(1-k*k)*9*Math.sin(Math.min(1,y/240)*Math.PI),n=solto(x,y,q)*(1-k**8);return[x,y-(1-k*k)*4*suave(290,330,y)*(q>0?1:0),q*(mz+bar+n)]};g.add(new T.Mesh(malha(T,54,80,f,q>0?u.frente:u.costas),m))}
  for(const q of[1,-1]){const f=(a,v)=>{const y=v*H,[mx,mz]=meio(y),k=a*2-1,d=(1-Math.abs(k))*(3+13*suave(120,330,y)),n=solto(k*30,y,q*3)*.5*(1-k**8);return[q*(mx-d+n*.6),y,-q*k*mz]};g.add(new T.Mesh(malha(T,24,80,f,u.lado),m))}
  const f=new T.Mesh(malha(T,1,1,(a,b)=>[(a-.5)*W,.4,(.5-b)*D],[u.costas[0]+.03,u.costas[1]+.01,u.costas[2]-.03,u.costas[1]+.05]),m);f.rotation.x=0;g.add(f);
  if(o.pao!==false){const c=new T.MeshStandardMaterial({vertexColors:true,roughness:.78});liso.push(c);
   // pão francês: ponta fina, pestana aberta com miolo claro e casca que racha
   const NX=60,NY=74,h2=(x,y)=>{const q=Math.sin(x*127.1+y*311.7)*43758.5453;return q-Math.floor(q)},vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=x-i,b=y-j,u=a*a*(3-2*a),v=b*b*(3-2*b);return(h2(i,j)*(1-u)+h2(i+1,j)*u)*(1-v)+(h2(i,j+1)*(1-u)+h2(i+1,j+1)*u)*v};
   const casca=(l,r,sd)=>{const cor=[],C=new T.Color(),A=new T.Color('#d9a052'),B=new T.Color('#a4622a'),E=new T.Color('#ecd39c'),X=new T.Color('#6d3a15');
    const G=malha(T,NX,NY,(a,v)=>{const t=a*Math.PI*2,k=v*2-1,R=r*Math.pow(Math.max(0,1-Math.abs(k)**2.5),.5),cx=Math.cos(t),sx=-Math.sin(t),d=(t-4.71+.10*Math.sin(k*5+sd))/(.34*Math.sqrt(Math.max(.02,1-(k/.86)**2))),fenda=Math.abs(k)<.86?Math.exp(-(d**4)):0,labio=Math.abs(k)<.86?Math.exp(-(((Math.abs(d)-1.25)/.28)**2)):0;
     const g=vn(cx*3+sd*9,k*7+sx*3),fi=vn(cx*16+sd*5,k*38+sx*16),mi=vn(cx*34+sd,k*70+sx*30),w=1+.05*(g-.5)+.012*(fi-.5)-.13*fenda+.07*labio+fenda*.035*(mi-.5)*2;
     C.copy(A).lerp(B,Math.min(1,.15+.75*g+.35*(fi-.5)+.25*Math.max(0,-sx))).lerp(X,labio*.45*fi+Math.max(0,fi-.72)*.9).lerp(E,fenda*(.65+.3*mi)+Math.max(0,mi-.8)*.6);cor.push(C.r,C.g,C.b);return[R*w*cx,k*l/2,R*w*.88*sx]},[0,0,1,1]);G.setAttribute('color',new T.Float32BufferAttribute(cor,3));return new T.Mesh(G,c)};
   const L=[[-44,274,2,.05,.05,1],[3,290,-2,-.05,-.04,2],[40,266,3,-.05,.05,3]];for(const[x,y,z,rz,rx,sd]of L){const p=casca(142,27.5,sd);p.position.set(x*M,y*M,z*M);p.rotation.set(rx,[0,-.5,.35,.6,-.2][sd],rz);g.add(p)}}
  return g},
 copo(T,o,{m,liso},{cheio=.82}={}){const u=o.uv,H=82,rb=24.5,rt=35.3,g=new T.Group(),R=v=>rb+(rt-rb)*v;g.add(new T.Mesh(malha(T,96,14,(a,v)=>{const t=(a-.5)*Math.PI*2+Math.PI*.5*0,r=R(v)+.25;return[r*Math.sin(t+Math.PI*.497),v*H,r*Math.cos(t+Math.PI*.497)]},u.lateral),m));
  const cru=new T.MeshStandardMaterial({color:'#efe6d3',roughness:.38,side:T.DoubleSide});liso.push(cru);const den=new T.Mesh(new T.CylinderGeometry((rt-.3)*M,(R(.07)-.3)*M,H*.93*M,96,1,true),cru);den.position.y=H*.535*M;den.material=cru;g.add(den);
  const b=new T.Mesh(new T.TorusGeometry((rt+.7)*M,1.35*M,14,120),cru);b.rotation.x=Math.PI/2;b.position.y=(H-.2)*M;g.add(b);
  const cen=q=>[(q[0]+q[2])/2,(q[1]+q[3])/2,(q[2]-q[0])/2,(q[3]-q[1])/2],disco=(q,k,cx)=>{const G=new T.CircleGeometry(k*M,72),V=G.attributes.uv,[x,y,w,h]=cen(q);for(let i=0;i<V.count;i++)V.setXY(i,x+(V.getX(i)*2-1)*w*cx,y+(V.getY(i)*2-1)*h*cx);return G};
  if(cheio>0){const c=new T.Mesh(disco(u.cafe,R(cheio)-.3,.955),m);c.rotation.x=-Math.PI/2;c.position.y=cheio*H*M;g.add(c)}else{const c=new T.Mesh(disco(u.fundo,R(.07),.9),m);c.rotation.x=-Math.PI/2;c.position.y=6*M;g.add(c)}
  return g},
 caixa(T,o,{m,liso}){const u=o.uv,g=new T.Group(),L=260,H=95,A=38,Lt=264,mol=(x,k)=>k*(1-(x/132)**2);
  for(let i=0;i<4;i++){const f=new T.Group();f.rotation.y=i*Math.PI/2;f.add(new T.Mesh(malha(T,16,4,(a,v)=>[(a-.5)*L,v*H,L/2+mol((a-.5)*264,1.2)*Math.sin(v*Math.PI)],u.lado),m));f.add(new T.Mesh(malha(T,30,3,(a,v)=>{const x=(a-.5)*Lt,b=Math.exp(-((x/2)**2));return[x,H+1.5-A*(1-v),Lt/2+mol(x,1.6)*(1-v)-b*1.1*v]},u.aba),m));g.add(f)}
  g.add(new T.Mesh(malha(T,44,44,(a,v)=>{const x=(a-.5)*Lt,z=(.5-v)*Lt,b=Math.exp(-((x/3)**2))+Math.exp(-((z/3)**2));return[x,H+1.5-1.8*(1-(x/132)**2)*(1-(z/132)**2)-Math.min(1,b)*.7,z]},u.tampa),m));
  // barbante de padaria: duas pernas torcidas, em cruz, com laço
  const co=document.createElement('canvas');co.width=16;co.height=32;const x=co.getContext('2d');x.fillStyle='#ece2cc';x.fillRect(0,0,16,32);x.fillStyle='#a63a28';x.beginPath();x.moveTo(0,0);x.lineTo(16,16);x.lineTo(16,28);x.lineTo(0,12);x.fill();const ct=new T.CanvasTexture(co);ct.colorSpace=T.SRGBColorSpace;ct.wrapS=ct.wrapT=T.RepeatWrapping;
  const fio=(p,n)=>{const t=ct.clone();t.repeat.set(n,1);t.rotation=Math.PI/2;t.repeat.set(1,n);t.needsUpdate=true;const c=new T.MeshStandardMaterial({map:t,roughness:.95});liso.push(c);const k=new T.Mesh(tubo(T,p,.95,Math.round(n*2)),c);g.add(k);return k};
  const e=Lt/2+1.1,y=H+1.6,volta=q=>{const P=[];const s=(a,b)=>q?[b,a]:[a,b];for(const[a,h]of[[-e,.6],[-e,H/2],[-e,y-2],[-e+2.5,y+.5],[-e/2,y],[-20,y-.6],[0,y-.2],[20,y-.6],[e/2,y],[e-2.5,y+.5],[e,y-2],[e,H/2],[e,.6]]){const[c,d]=s(a,0);P.push([c,h,d])}fio(P,170)};volta(0);volta(1);
  const no=new T.Mesh(new T.SphereGeometry(2.6*M,14,10),liso[liso.length-1]);no.position.y=(y+1.6)*M;no.scale.set(1.25,.75,1);g.add(no);
  fio([[0,y+2,0],[-14,y+9,6],[-34,y+9,15],[-44,y+2.2,15],[-36,y+1.5,7],[-16,y+4,2],[0,y+2,0]],44);fio([[0,y+2,0],[13,y+10,3],[33,y+10,11],[42,y+2.4,16],[33,y+1.4,17],[14,y+4,6],[0,y+2,0]],44);fio([[0,y+2,0],[-8,y+3,14],[-13,y+1,32],[-9,y,47]],26);fio([[0,y+2,0],[12,y+3,-9],[24,y+1,-24],[41,y,-29]],28);
  return g},
 sacola(T,o,{m,liso}){const u=o.uv,W=300,D=110,H=380,g=new T.Group(),mz=y=>D/2*(1-.30*suave(120,380,y)),mol=(x,y,s)=>ru(x/60,y/70,s)*2.2*Math.min(1,y/50);
  for(const q of[1,-1])g.add(new T.Mesh(malha(T,40,56,(a,v)=>{const k=a*2-1,y=v*H;return[q*k*W/2,y,q*(mz(y)+(1-k*k)*(2.5+4*suave(150,380,y))+mol(k*150,y,q*2)*(1-k**6))]},u.frente),m));
  for(const q of[1,-1])g.add(new T.Mesh(malha(T,20,56,(a,v)=>{const k=a*2-1,y=v*H,d=(1-Math.abs(k))*(1+30*suave(90,380,y));return[q*(W/2-d),y,-q*k*mz(y)]},u.lado),m));
  g.add(new T.Mesh(malha(T,1,1,(a,b)=>[(a-.5)*W,.5,(.5-b)*D],u.fundo,true),m));
  const p=new T.MeshStandardMaterial({color:'#19191a',roughness:.9});liso.push(p);const la=new T.MeshStandardMaterial({color:'#3a3a3b',roughness:.35,metalness:.8});
  for(const q of[1,-1]){const z=q*(mz(356)+6),c=q>0?1:.82;g.add(new T.Mesh(tubo(T,[[-55,352,z-q*4],[-55,356,z+q*2.6],[-54.5,372,z+q*3],[-50,356+64*c,z+q*(2-22*(1-c))],[-34,356+116*c,z-q*(1+60*(1-c))],[0,356+136*c,z-q*(4+80*(1-c))],[34,356+114*c,z-q*(1+60*(1-c))],[50,356+62*c,z+q*(2-22*(1-c))],[54.5,372,z+q*3],[55,356,z+q*2.6],[55,352,z-q*4]],2.6,90),p));for(const x of[-55,55]){const no=new T.Mesh(new T.SphereGeometry(4.6*M,14,10),p);no.position.set(x*M,356*M,(z-q*7)*M);g.add(no)}}
  return g},
 // etiqueta costurada na malha preta da camiseta
 etiqueta(T,o,{m}){const u=o.uv,g=new T.Group(),c=(x,z)=>1.6*Math.sin(x/21+z/40)+.9*Math.sin(z/13-x/50);g.add(new T.Mesh(malha(T,50,38,(a,v)=>{const x=(a-.5)*120,z=(.5-v)*90;return[x,c(x,z)+3,z]},u.malha),m));g.add(new T.Mesh(malha(T,40,20,(a,v)=>{const x=(a-.5)*60,z=(.5-v)*30,b=1-Math.max(Math.abs(v*2-1)**8,0);return[x,c(x,z)+3.35+.75*b+.25*Math.sin(x/4.2)*b*.5,z]},u.etiqueta),m));return g},
 tag(T,o,{m,liso}){const u=o.uv,g=new T.Group(),cv=(y)=>1.8*((y-47)/47)**2;g.add(new T.Mesh(malha(T,8,24,(a,v)=>[(a-.5)*50,v*95,cv(v*95)+.35],u.frente),m));g.add(new T.Mesh(malha(T,8,24,(a,v)=>[(.5-a)*50,v*95,cv(v*95)-.35],u.verso),m));const p=new T.MeshStandardMaterial({color:'#1b1b1c',roughness:.95});liso.push(p);const z=cv(86);g.add(new T.Mesh(tubo(T,[[0,83.6,z+1.0],[0,86,z],[.5,90,z-2.2],[2,100,z-2],[5,128,z],[3,160,z+1],[0,168,z],[-4,158,z-1],[-4,128,z],[-1.5,100,z+2.2],[0,90,z+2.4],[0,83.6,z+1.0]],.65,90),p));return g}
};
export async function cria(T,id,pasta='.',op={}){J??=await(await fetch(pasta+'/perto.json')).json();const o=J.objetos.find(q=>q.id===id);if(!o)throw Error('não existe: '+id);
  const[c,n,r]=await Promise.all([tex(T,`${pasta}/${id}.webp`,1),tex(T,`${pasta}/${id}-n.webp`),tex(T,`${pasta}/${id}-orm.webp`)]),m=new T.MeshStandardMaterial({map:c,normalMap:n,roughnessMap:r,metalnessMap:r,aoMap:r,aoMapIntensity:.8,roughness:1,metalness:1,side:T.DoubleSide,shadowSide:T.DoubleSide,alphaTest:o.recorte?.5:0}),liso=[],g=FORMA[id](T,{...o,pao:op.pao},{m,liso},op);
  g.name=o.nome;g.traverse(q=>{if(q.isMesh){q.castShadow=q.receiveShadow=true}});g.userData={id,marca:o.marca,solta(){g.traverse(q=>q.geometry?.dispose());for(const t of[c,n,r,m])t.dispose();for(const q of liso){q.map?.dispose();q.dispose()}}};return g}
