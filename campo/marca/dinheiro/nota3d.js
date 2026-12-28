// Cédula do Tesouro da Garoa em três dimensões. Unidade: metro. Serve para a página e para o jogo.
// folha(T,{dobra,curva,onda,torce}) dá a geometria; material(T,pasta,valor,estado) dá frente e verso.
export const L=.156,A=.066;
// pega:[s,v] põe na origem o ponto por onde a nota é segurada, já de frente.
// perfil: ângulo da folha (rad) em cada ponto do comprimento s (0..1). A folha só curva, não estica.
export function folha(T,{dobra=0,curva=0,onda=0,torce=0,nx=120,ny=20,fase=0,raio=.0011,pega=null}={}){
  const g=new T.BufferGeometry(),P=[],U=[],I=[],X=[0],Z=[0];
  // passo mais fino perto da dobra
  const S=[];for(let i=0;i<=nx;i++){const q=i/nx*2-1;S.push(.5+.5*(dobra?Math.sign(q)*Math.pow(Math.abs(q),2.2):q))}
  const th=s=>{const d=(s-.5)*L;return -dobra/2*Math.tanh(d/raio)+curva*(.5-s)+onda*Math.sin(s*9+fase)};
  for(let i=1;i<=nx;i++){const n=6;let x=X[i-1],z=Z[i-1],ds=(S[i]-S[i-1])*L/n;for(let k=0;k<n;k++){const a=th(S[i-1]+(S[i]-S[i-1])*(k+.5)/n);x+=Math.cos(a)*ds;z+=Math.sin(a)*ds}X.push(x);Z.push(z)}
  const m=nx/2,x0=X[m],z0=Z[m];
  for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const v=j/ny,y=(v-.5)*A,a=th(S[i]),b=torce*(S[i]-.5)*(v-.5)*A*2;P.push(X[i]-x0-Math.sin(a)*b,y,Z[i]-z0+Math.cos(a)*b);U.push(S[i],v)}
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;I.push(a,a+1,a+nx+2,a,a+nx+2,a+nx+1)}
  if(pega){const[s0,v0]=pega,a=th(s0),cx=Math.cos(a),sx=Math.sin(a);let i=0;while(i<nx&&S[i+1]<s0)i++;const k=(s0-S[i])/(S[i+1]-S[i]),ox=X[i]+(X[i+1]-X[i])*k-x0,oz=Z[i]+(Z[i+1]-Z[i])*k-z0,b=torce*(s0-.5)*(v0-.5)*A*2,px=ox-sx*b,pz=oz+cx*b,py=(v0-.5)*A;
    for(let q=0;q<P.length;q+=3){const x=P[q]-px,z=P[q+2]-pz;P[q]=x*cx+z*sx;P[q+1]-=py;P[q+2]=-x*sx+z*cx}}
  g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('uv',new T.Float32BufferAttribute(U,2));g.setIndex(I);g.computeVertexNormals();return g}
const cache={};
function tex(T,u,cor){return cache[u]??=(()=>{const t=new T.TextureLoader().load(u);if(cor)t.colorSpace=T.SRGBColorSpace;t.anisotropy=16;return t})()}
// dados: R relevo, G brilho (tinta que muda de cor, fio, durex, água), B marca-d'água
export function material(T,pasta,valor,estado){
  const faz=(lado)=>{const f=lado==='frente',u=`${pasta}/${valor}-${estado}-${lado}`,m=new T.MeshPhysicalMaterial({map:tex(T,u+'.webp',true),bumpMap:tex(T,u+'-dados.webp'),bumpScale:estado==='nova'?.9:2.2,roughness:.82,metalness:0,alphaTest:.5,side:f?T.FrontSide:T.BackSide,envMapIntensity:.6});
    const muda=f&&estado!=='durex'&&estado!=='molhada';
    m.onBeforeCompile=s=>{if(!f){s.vertexShader=s.vertexShader.replace('#include <uv_vertex>','#include <uv_vertex>\n vMapUv.x=1.-vMapUv.x; vBumpMapUv.x=1.-vBumpMapUv.x;')}
      s.fragmentShader=s.fragmentShader.replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
        vec3 dn=texture2D(bumpMap,vBumpMapUv).rgb; roughnessFactor=mix(roughnessFactor,.24,dn.g);`)
      .replace('#include <opaque_fragment>',`
        ${muda?`float ang=clamp(dot(normalize(vViewPosition),normal),0.,1.); float lum=dot(diffuseColor.rgb,vec3(.3,.6,.1)); vec3 ir=mix(vec3(.03,.10,.42),vec3(.02,.30,.12),smoothstep(.55,.97,ang)); outgoingLight=mix(outgoingLight,outgoingLight/max(vec3(.02),diffuseColor.rgb)*ir*(.55+lum),dn.g*step(.2,dn.g)*(1.-smoothstep(.10,.34,lum)));`:''}
        #if NUM_DIR_LIGHTS > 0
        float contra=max(0.,-dot(normal,directionalLights[0].direction)); outgoingLight+=directionalLights[0].color*contra*pow(diffuseColor.rgb,vec3(1.5))*(.16+.85*(dn.b-.5));
        #endif
        #include <opaque_fragment>`)};
    m.customProgramCacheKey=()=>lado+muda;return m};
  return[faz('frente'),faz('verso')]}
export function nota(T,pasta,valor,estado,forma={}){const G=folha(T,forma),[a,b]=material(T,pasta,valor,estado),o=new T.Group();for(const m of[a,b]){const x=new T.Mesh(G,m);x.castShadow=m===a;x.receiveShadow=true;o.add(x)}return o}

// ---- volume
const corte=T=>cache.corte??=(()=>{const c=document.createElement('canvas');c.width=512;c.height=256;const x=c.getContext('2d');let s=9;const r=()=>(s=s*16807%2147483647)/2147483647;x.fillStyle='#cfc6b4';x.fillRect(0,0,512,256);for(let y=0;y<256;y+=1.25){const k=150+r()*85;x.fillStyle=`rgb(${k},${k*.95},${k*.86})`;x.fillRect(0,y,512,.9);for(let i=0;i<5;i++){const q=90+r()*120;x.fillStyle=`rgba(${q},${q*.93},${q*.82},.5)`;x.fillRect(r()*512,y,r()*120,.9)}}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t})();
const azar=(n)=>()=>(n=n*16807%2147483647)/2147483647;
// maço de 100 com cinta de papel
export function maco(T,pasta,valor,semente=7){const r=azar(semente),o=new T.Group(),h=.0112,[fr,ve]=material(T,pasta,valor,'circulada'),n=26;
  for(let i=0;i<n;i++){const g=folha(T,{nx:2,ny:1}),x=(r()-.5)*.0013,y=(r()-.5)*.0011,z=-h/2+h*(i+.5)/n+.00012;if(i===n-1||i===0)for(const m of[fr,ve]){const q=new T.Mesh(g,m);q.position.set(x,y,i?h/2+.00016:-h/2-.00016);q.castShadow=q.receiveShadow=true;o.add(q)}
    const b=new T.Mesh(new T.BoxGeometry(L-.0006,A-.0006,h/n*.96),new T.MeshStandardMaterial({map:corte(T),roughness:.9}));b.position.set(x,y,z-.00026);b.castShadow=b.receiveShadow=true;o.add(b)}
  const c=document.createElement('canvas');c.width=256;c.height=1024;const x=c.getContext('2d');x.fillStyle='#d8cdb2';x.fillRect(0,0,256,1024);for(let i=0;i<2600;i++){const k=r();x.fillStyle=`rgba(${k>.5?255:90},${k>.5?250:74},${k>.5?235:50},.10)`;x.fillRect(r()*256,r()*1024,1+r()*9,1)}x.fillStyle='#5b2a1c';x.fillRect(14,0,3,1024);x.fillRect(239,0,3,1024);x.save();x.translate(128,512);x.rotate(-Math.PI/2);x.textAlign='center';x.font='600 46px Georgia,serif';x.fillText('TESOURO DA GAROA',0,-24);x.font='600 60px Georgia,serif';x.fillText('100 × '+valor,0,42);x.font='26px Georgia,serif';x.fillText('maço de jogo · sem valor',0,86);x.restore();
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;const lisa=new T.MeshStandardMaterial({color:'#cfc4a9',roughness:.85}),imp=new T.MeshStandardMaterial({map:t,roughness:.85}),ci=new T.Mesh(new T.BoxGeometry(.030,A+.0022,h+.0014),[lisa,lisa,lisa,lisa,imp,lisa]);ci.position.x=-.004;ci.castShadow=ci.receiveShadow=true;o.add(ci);o.userData.altura=h+.001;return o}
// pilha torta de notas soltas
export function pilha(T,pasta,valores,n=24,semente=5){const r=azar(semente),o=new T.Group(),E=['circulada','surrada','circulada','nova','durex'];for(let i=0;i<n;i++){const q=nota(T,pasta,valores[Math.floor(r()*valores.length)],E[Math.floor(r()*E.length)],{curva:-.13-.02*r(),onda:.012,fase:1,torce:(r()-.5)*.02,nx:40,ny:6});q.position.set((r()-.5)*.022,(r()-.5)*.018,.0013+i*.00062);q.rotation.z=(r()-.5)*.42+(r()<.22?Math.PI:0);o.add(q)}return o}
// bolo dobrado ao meio, uma nota dentro da outra
export function bolo(T,pasta,valores,n=7,pega=[.80,.2]){const o=new T.Group();for(let i=0;i<n;i++){const e=(n-1-i)*.00042,g=nota(T,pasta,valores[i%valores.length],i%3===1?'surrada':'circulada',{dobra:3.0,curva:.22,raio:.0009+e*1.6,nx:120,ny:8,pega:[pega[0]+i*.006,pega[1]+(i%2)*.012]});g.position.set(i*.0014,0,-i*.00055);o.add(g)}return o}
// moedas: valor em centavos
const MOEDA={5:[.0185,.0017],10:[.0205,.0018],25:[.0225,.0019],50:[.025,.0021],100:[.027,.0021]};
export function moeda(T,pasta,v){const[d,e]=MOEDA[v],o=new T.Group(),cor={5:'#80604c',10:'#80604c',25:'#96938c',50:'#96938c',100:'#94835e'}[v];const f=(l)=>{const u=`${pasta}/moeda-${v}-${l}`,D=tex(T,u+'-dados.webp');const m=new T.MeshStandardMaterial({map:tex(T,u+'.webp',true),bumpMap:D,bumpScale:1.7,roughnessMap:D,roughness:1.25,metalness:1,envMapIntensity:1.6});return m};
  const g=new T.CircleGeometry(d/2*.994,96),a=new T.Mesh(g,f('valor')),b=new T.Mesh(g,f('bicho'));a.position.z=e/2;b.position.z=-e/2;b.rotation.y=Math.PI;
  const n=140,s=new T.CylinderGeometry(d/2,d/2,e,n*2,1,true),p=s.attributes.position;if(v>=25)for(let i=0;i<p.count;i++){const k=i%2?.9955:1;p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k)}s.computeVertexNormals();const c=new T.Mesh(s,new T.MeshStandardMaterial({color:cor,roughness:.42,metalness:1,envMapIntensity:1.4}));c.rotation.x=Math.PI/2;for(const m of[a,b,c]){m.castShadow=m.receiveShadow=true;o.add(m)}o.userData={d,e};return o}
