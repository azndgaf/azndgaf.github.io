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
