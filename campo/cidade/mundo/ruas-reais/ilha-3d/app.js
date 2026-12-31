import * as T from 'three';
const M=window.META,q=new URLSearchParams(location.search),FOTO=q.get('foto'),$=s=>document.querySelector(s),cl=(x,a,b)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
async function abre(){
  const s=atob(window.DADOS);window.DADOS=null;const u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);
  const b=await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();const D={};let o=0;for(const[k,n]of M.partes){D[k]=b.slice(o,o+n);o+=n}
  const d=new Int16Array(D.z),W=M.W2,H=M.H2,z=new Float32Array(W*H);for(let j=0;j<H;j++){let a=0;for(let i=0;i<W;i++){a+=d[j*W+i];z[j*W+i]=a/50-40}}D.z=z;return D}
// x leste, z sul (y do mapa = -z)
let Z;const alt=(x,z)=>{const W=M.W2,H=M.H2,u=cl((x-M.x0)/M.g-.5,0,W-1.001),v=cl((M.y1+z)/M.g-.5,0,H-1.001),i=u|0,j=v|0,a=u-i,b=v-j,k=j*W+i;return(Z[k]*(1-a)+Z[k+1]*a)*(1-b)+(Z[k+W]*(1-a)+Z[k+W+1]*a)*b};
// viadutos: chapas em cima do chao
const DK=window.DECKS,HS=new Map();DK.forEach(([w,p],d)=>{for(let i=0;i<p.length-1;i++){const a=p[i],b=p[i+1];for(const[x,y]of[[a[0],a[1]],[b[0],b[1]]])for(let u=-1;u<2;u++)for(let v=-1;v<2;v++){const k=(Math.floor(x/16)+u)+','+(Math.floor(-y/16)+v);let l=HS.get(k);if(!l)HS.set(k,l=[]);if(l[l.length-1]!==d*4096+i)l.push(d*4096+i)}}});
const TU=window.TUN||[],HT=new Map();TU.forEach(([w,p],d)=>{for(let i=0;i<p.length-1;i++)for(const a of[p[i],p[i+1]])for(let u=-1;u<2;u++)for(let v=-1;v<2;v++){const k=(Math.floor(a[0]/16)+u)+','+(Math.floor(-a[1]/16)+v);let l=HT.get(k);if(!l)HT.set(k,l=[]);if(l[l.length-1]!==d*4096+i)l.push(d*4096+i)}});
const chapa=(M,S,x,z,fn)=>{const l=M.get(Math.floor(x/16)+','+Math.floor(z/16));if(l)for(const k of l){const[w,p]=S[k>>12],a=p[k&4095],b=p[(k&4095)+1],dx=b[0]-a[0],dz=-b[1]+a[1],L=dx*dx+dz*dz;if(L<.01)continue;const t=((x-a[0])*dx+(z+a[1])*dz)/L;if(t<-.12||t>1.12)continue;const la=Math.abs((x-a[0])*dz-(z+a[1])*dx)/Math.sqrt(L);if(la>w+.6)continue;const c=cl(t,0,1);fn(a[2]+(b[2]-a[2])*c,a[3]===undefined?0:a[3]+(b[3]-a[3])*c)}};
// o piso mais alto que nao passa do limite: chao, viaduto ou tunel
const piso=(x,z,lim)=>{const g=alt(x,z);let m=g<=lim?g:-1e9;chapa(HS,DK,x,z,h=>{if(h<=lim&&h>m)m=h});let tn=null;chapa(HT,TU,x,z,(h,c)=>{if(c>.12&&Math.abs(h-lim+1.5)<2.3&&(tn===null||h>tn))tn=h});if(tn!==null)return tn;return m<-1e8?g:m};
// parede do tunel e mureta do viaduto: devolve quanto o carro passou do limite
const muro=(x,z,y,g)=>{let b=null;for(const[M_,S,tu]of[[HS,DK,0],[HT,TU,1]]){const l=M_.get(Math.floor(x/16)+','+Math.floor(z/16));if(l)for(const k of l){const[w,p]=S[k>>12],a=p[k&4095],c=p[(k&4095)+1],dx=c[0]-a[0],dz=-c[1]+a[1],L=Math.hypot(dx,dz);if(L<.1)continue;const t=((x-a[0])*dx+(z+a[1])*dz)/L/L;if(t<-.05||t>1.05)continue;const q=cl(t,0,1),h=a[2]+(c[2]-a[2])*q;if(Math.abs(h-y)>1.6)continue;if(tu?a[3]<2.2:h-g<1.3)continue;const la=((x-a[0])*-dz+(z+a[1])*dx)/L;if(Math.abs(la)<w-1.05)return null;if(Math.abs(la)<w+2.5&&(!b||Math.abs(la)-w<b.f))b={f:Math.abs(la)-w,e:Math.abs(la)-w+1.05,s:Math.sign(la),nx:-dz/L,nz:dx/L,ux:dx/L,uz:dz/L}}}return b};
const noTunel=(x,z,y)=>{let r=null;chapa(HT,TU,x,z,(h,c)=>{if(c>4.6&&Math.abs(y-h)<3)r=h});return r};
abre().then(D=>{Z=D.z;monta(D)}).catch(e=>{$('#carrega').textContent='Não consegui abrir a ilha neste navegador. '+e.message});
function monta(D){
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance',preserveDrawingBuffer:!!FOTO});R.setPixelRatio(FOTO?1:Math.min(devicePixelRatio,1.5));R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.02;document.body.prepend(R.domElement);
const cena=new T.Scene(),cam=new T.PerspectiveCamera(55,1,.5,60000);
const tx=(d,w,h,f,t,l=T.LinearFilter)=>{const x=new T.DataTexture(d,w,h,f,t);x.minFilter=x.magFilter=l;x.unpackAlignment=1;x.needsUpdate=true;return x};
const fl=R.getContext().getExtension('OES_texture_float_linear');const h16=new Uint16Array(Z.length);for(let i=0;i<Z.length;i++)h16[i]=T.DataUtils.toHalfFloat(Z[i]);
const tz=fl?tx(Z,M.W2,M.H2,T.RedFormat,T.FloatType):tx(h16,M.W2,M.H2,T.RedFormat,T.HalfFloatType),tr=tx(new Uint8Array(D.rua),M.W,M.H,T.RedFormat,T.UnsignedByteType),ta=tx(new Uint8Array(D.av),M.W,M.H,T.RedFormat,T.UnsignedByteType),tm=tx(new Uint8Array(D.mata),M.mw,M.mh,T.RedFormat,T.UnsignedByteType),te=tx(new Uint8Array(D.areia),M.mw,M.mh,T.RedFormat,T.UnsignedByteType);
for(const t of[tr,ta]){t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=8}
const U={tz:{value:tz},tr:{value:tr},ta:{value:ta},tm:{value:tm},te:{value:te},ex:{value:new T.Vector4(M.x0,-M.y1,M.W2*M.g,M.H2*M.g)},er:{value:new T.Vector2(M.W*M.p,M.H*M.p)},sol:{value:new T.Vector3(-.74,.40,.42).normalize()},cs:{value:new T.Color(1,.86,.68)},ceu:{value:new T.Color(.55,.68,.84)},nev:{value:new T.Color(.74,.79,.84)},cam:{value:new T.Vector3()},cor:{value:0},hora:{value:0}};
const TG=new Float32Array(M.W2*M.H2*2);for(let i=0;i<TG.length;i+=2){TG[i]=-500;TG[i+1]=60}for(const[w,p]of TU)for(let i=0;i<p.length-1;i++){const a=p[i],b=p[i+1];for(let s=0;s<1;s+=.4){const x=mix(a[0],b[0],s),z=-mix(a[1],b[1],s),h=mix(a[2],b[2],s),c=mix(a[3],b[3],s);if(c<2.6)continue;const u=(x-M.x0)/M.g-.5,v=(M.y1+z)/M.g-.5;for(let dv=-4;dv<=4;dv++)for(let du=-4;du<=4;du++){const I=Math.round(u)+du,J=Math.round(v)+dv,k=(J*M.W2+I)*2,d=Math.hypot(I-u,J-v)*M.g-w;if(k>=0&&k<TG.length&&d<TG[k+1]){TG[k]=h;TG[k+1]=d}}}}
const H2_=new Uint16Array(TG.length);for(let i=0;i<TG.length;i++)H2_[i]=T.DataUtils.toHalfFloat(TG[i]);U.tt={value:tx(H2_,M.W2,M.H2,T.RGFormat,T.HalfFloatType)};
const COM=`uniform vec3 sol,cs,ceu,nev,cam;
vec3 bruma(vec3 c,vec3 p){float d=length(p-cam);vec3 v=(p-cam)/d;float h=exp(-max(0.,(p.y+cam.y)*.5)/900.);h=max(h,.2);float f=1.-exp(-pow(d*.000050*h,1.25));f=max(f,smoothstep(24000.,43000.,d));vec3 n=mix(nev,cs*1.05,pow(max(0.,dot(v,sol)),6.)*.55);return mix(c,n,f*.94);}`;
// terreno: aneis de grade em volta da camera, altura lida na placa
const N=128,NIV=8,gs=[];const geo=new T.BufferGeometry(),pos=[],idx=[];for(let j=0;j<=N;j++)for(let i=0;i<=N;i++)pos.push(i-N/2,0,j-N/2);for(let j=0;j<N;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i;idx.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2)}geo.setAttribute('position',new T.Float32BufferAttribute(pos,3));geo.setIndex(idx);
const VS=`uniform sampler2D tz;uniform vec4 ex;uniform vec2 cen;uniform float s;varying vec3 P;
float al(vec2 p){vec2 u=(p-ex.xy)/ex.zw;return u.x<0.||u.y<0.||u.x>1.||u.y>1.?-26.:texture2D(tz,u).r;}
void main(){vec2 w=cen+position.xz*s;vec2 d=abs(position.xz)/${N/2}.;float m=smoothstep(.72,.95,max(d.x,d.y));vec2 od=mod(w,2.*s);vec2 wm=w-od*m;P=vec3(wm.x,al(wm),wm.y);gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`;
const FS=`uniform sampler2D tz,tr,ta,tm,te,tt;uniform vec4 ex,bur;uniform vec2 er;uniform float cor;varying vec3 P;${COM}
float al(vec2 p){return texture2D(tz,(p-ex.xy)/ex.zw).r;}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
vec3 rampa(float h){vec3 a=vec3(.20,.42,.50),b=vec3(.42,.60,.42),c=vec3(.86,.78,.46),d=vec3(.80,.45,.26),e=vec3(.52,.22,.20);h/=120.;return h<.15?mix(a,b,h/.15):h<.45?mix(b,c,(h-.15)/.3):h<.85?mix(c,d,(h-.45)/.4):mix(d,e,clamp((h-.85)/.6,0.,1.));}
void main(){
 if(max(abs(P.x-bur.x),abs(P.z-bur.y))<bur.z)discard;
 vec2 p=P.xz,u=(p-ex.xy)/ex.zw,ur=(p-ex.xy)/er;float D=length(P-cam);
 vec2 tn=texture2D(tt,u).rg;if(tn.y<.1&&P.y>tn.x+.35&&P.y<tn.x+5.15)discard;
 float e=max(8.,D*.0035);vec3 n=normalize(vec3(al(p-vec2(e,0))-al(p+vec2(e,0)),2.*e,al(p-vec2(0,e))-al(p+vec2(0,e))));
 float fw=max(length(vec2(dFdx(p.x),dFdy(p.x))),length(vec2(dFdx(p.y),dFdy(p.y))));
 float r=(texture2D(tr,ur).r*255.-128.)/8.,a=texture2D(ta,ur).r*255./8.,mt=texture2D(tm,u).r,ar=texture2D(te,u).r;
 float aa=max(.16,fw*.75),as=1.-smoothstep(-aa,aa,r-min(3.,fw*.3)),ca=(1.-smoothstep(-aa,aa,r-2.4))*(1.-as),per=1.-smoothstep(1.5,5.,fw);
 float g=no(p*.021)*.5+no(p*.11)*.3+no(p*1.3)*.2*per+.1*(1.-per);
 vec3 c=vec3(.415,.41,.40)*(.86+.24*g);
 c=mix(c,vec3(.215,.26,.20)*(.74+.26*no(p*.012)+.30*no(p*.09)+.24*no(p*.5)*per),mt);c=mix(c,vec3(.80,.74,.60)*(.92+.1*g),ar);
 if(cor>.0)c=mix(c,rampa(P.y)*(.9+.15*g),cor*step(0.,P.y));
 vec3 asf=vec3(.185,.188,.195)*(.90+.14*no(p*.16)+.10*no(p*.9)+.16*(no(p*7.)-.5)*per);
 float lg=clamp(1.-fw/9.,0.,1.);asf=mix(vec3(.15,.155,.165),asf,lg);
 c=mix(c,vec3(.66,.655,.64)*(.94+.08*g),ca*(1.-mt*.6));
 c=mix(c,asf,as);
 // faixa amarela dupla nas avenidas, e guia clara
 float l2=smoothstep(.13,.05,abs(a-3.4))*as*(1.-smoothstep(.10,.6,fw));c=mix(c,vec3(.74,.73,.70),l2*(.62+.2*no(p*3.)));
 c=mix(c,vec3(.78),smoothstep(.13,.05,abs(r+.5))*as*(1.-smoothstep(.12,.5,fw))*step(a,14.)*.45);
 if(cor>0.){float k=P.y/10.,f=fwidth(k);float li=1.-smoothstep(0.,1.4,abs(fract(k-.5)-.5)/max(f,1e-4));c=mix(c,vec3(.12),li*.35*cor*step(1.,P.y)*(1.-smoothstep(.25,.6,f)));}
 // sombra larga do relevo: caminha para o sol
 float so=1.;for(int i=1;i<9;i++){float t=float(i*i)*9.+D*.004;so=min(so,.5+(P.y+sol.y/length(sol.xz)*t+1.5-al(p+normalize(sol.xz)*t))/(t*.05+2.5));}so=smoothstep(0.,1.,clamp(so,0.,1.));
 float oc=0.;for(int i=0;i<4;i++){float an=float(i)*1.571+.6;oc+=max(0.,al(p+vec2(cos(an),sin(an))*55.)-P.y);}oc=1./(1.+oc*.022);
 float li=max(0.,dot(n,sol));vec3 L=cs*li*so*3.35+ceu*(.62+.38*n.y)*oc*.74+vec3(.5,.47,.42)*max(0.,.5-.5*n.y)*.4;
 if(P.y<.4)c*=mix(.62,1.,smoothstep(-.6,.5,P.y));
 c=pow(c,vec3(1.75))*L*.92;
 float hr=al(p);if(hr<-.6&&P.y>-.6&&D>900.){vec3 w=mix(vec3(.05,.13,.14),nev,.12+.5*pow(1.-max(0.,normalize(cam-P).y),4.));c=mix(c,w,smoothstep(-.6,-1.6,hr));}
 gl_FragColor=vec4(bruma(c,P),1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
for(let l=0;l<NIV;l++){const s=4*2**l,m=new T.ShaderMaterial({vertexShader:VS,fragmentShader:FS,uniforms:{...U,cen:{value:new T.Vector2()},s:{value:s},bur:{value:new T.Vector4(0,0,-1,0)}}});const me=new T.Mesh(geo,m);me.frustumCulled=false;cena.add(me);gs.push({s,m,me})}
// viadutos desenhados
{const V=[],Nn=[],A=[],I=[];const vt=(x,y,z,nx,ny,nz,t,u)=>{V.push(x,y,z);Nn.push(nx,ny,nz);A.push(t,u);return V.length/3-1},q4=(a,b,c,d)=>I.push(a,b,c,b,d,c);
for(const[w,p]of DK){const n=p.length;let pv=null,dist=0,ul=-20;for(let i=0;i<n;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)];let tx=b[0]-a[0],tz=-b[1]+a[1];const L=Math.hypot(tx,tz)||1;tx/=L;tz/=L;const sx=-tz,sz=tx,[x,y,h]=p[i],z=-y,e=(s,o)=>[x+sx*s*(w+o),z+sz*s*(w+o)];const cu=[];
 for(const[s,o,yy,nx,ny,nz,t]of[[-1,.35,h-1.1,-sx,0,-sz,1],[-1,.35,h+.85,-sx,0,-sz,1],[-1,.35,h+.85,0,1,0,1],[-1,.05,h+.85,0,1,0,1],[-1,.05,h+.85,sx,0,sz,1],[-1,.05,h,sx,0,sz,1],[-1,.05,h,0,1,0,0],[1,.05,h,0,1,0,0],[1,.05,h,-sx,0,-sz,1],[1,.05,h+.85,-sx,0,-sz,1],[1,.05,h+.85,0,1,0,1],[1,.35,h+.85,0,1,0,1],[1,.35,h+.85,sx,0,sz,1],[1,.35,h-1.1,sx,0,sz,1],[1,.35,h-1.1,0,-1,0,1],[-1,.35,h-1.1,0,-1,0,1]]){const[X,Z_]=e(s,o);cu.push(vt(X,yy,Z_,nx,ny,nz,t,s*w))}
 if(pv)for(let k=0;k<16;k+=2)q4(pv[k],pv[k+1],cu[k],cu[k+1]);
 if(i){dist+=Math.hypot(x-p[i-1][0],y-p[i-1][1])}const g=alt(x,z);if(i&&i<n-1&&h-g>3.6&&dist-ul>27){ul=dist;const lar=Math.min(w*.62,5.2);for(const s of w>6.5?[-1,1]:[0]){const cx=x+sx*s*lar,cz=z+sz*s*lar,R=.62,ks=[];for(let k=0;k<=8;k++){const an=k/8*Math.PI*2,c=Math.cos(an),d=Math.sin(an);ks.push([vt(cx+c*R,g-3,cz+d*R,c,0,d,1,0),vt(cx+c*R,h-1,cz+d*R,c,0,d,1,0)])}for(let k=0;k<8;k++)q4(ks[k][0],ks[k][1],ks[k+1][0],ks[k+1][1])}}
 pv=cu}}
const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('normal',new T.Float32BufferAttribute(Nn,3));g.setAttribute('tu',new T.Float32BufferAttribute(A,2));g.setIndex(I);
const m=new T.Mesh(g,new T.ShaderMaterial({side:T.DoubleSide,uniforms:U,vertexShader:'attribute vec2 tu;varying vec2 a;varying vec3 P,n;void main(){P=position;n=normal;a=tu;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}',fragmentShader:`uniform float cor;varying vec2 a;varying vec3 P,n;${COM}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 N=normalize(n);float D=length(P-cam);float s=.5+.5*smoothstep(0.,.3,a.x);vec3 as=mix(vec3(.15,.155,.165),vec3(.185,.188,.195)*(.88+.14*no(P.xz*.16)+.1*no(P.xz*.9)),clamp(1.-D/900.,0.,1.));float f=fwidth(a.y);as=mix(as,vec3(.74,.73,.70),smoothstep(.13+f,.05,abs(abs(a.y)-.0))*(1.-smoothstep(.1,.6,f))*.0);vec3 c=mix(as,vec3(.60,.59,.57)*(.86+.2*no(P.xz*.3+P.y*.4)),step(.5,a.x));
float li=max(0.,dot(N,sol));vec3 L=cs*li*3.35+ceu*(.62+.38*N.y)*.74+vec3(.5,.47,.42)*max(0.,.5-.5*N.y)*.4;c=pow(c,vec3(1.75))*L*.92;gl_FragColor=vec4(bruma(c,P),1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}));m.frustumCulled=false;cena.add(m)}
// tuneis: tubo por dentro do morro, com boca de concreto
{const B=[],V=[],Nn=[],A=[],I=[];const vt=(x,y,z,nx,ny,nz,t,u,s)=>{V.push(x,y,z);Nn.push(nx,ny,nz);A.push(t,u,s);return V.length/3-1};
for(const[w,p]of TU){let pv=null,pf=null,ds=0;const n=p.length,fr=i=>{const a=p[Math.max(0,i-1)],b=p[Math.min(n-1,i+1)];let tx=b[0]-a[0],tz=-b[1]+a[1];const L=Math.hypot(tx,tz)||1;return[tx/L,tz/L]};
for(let i=0;i<n;i++){const[tx,tz]=fr(i),sx=-tz,sz=tx,[x,y,h,c]=p[i],z=-y;if(i)ds+=Math.hypot(x-p[i-1][0],y-p[i-1][1]);const C=(o,yy,nx,ny,nz,t)=>{B.push(c);return vt(x+sx*o,yy,z+sz*o,nx,ny,nz,t,o,ds)},W=w+.25;
 const fl=c>.12?[C(-W-.4,h+.03,0,1,0,0),C(W+.4,h+.03,0,1,0,0)]:null;if(fl&&pf)I.push(pf[0],pf[1],fl[0],pf[1],fl[1],fl[0]);pf=fl;
 const co=c>5.45,cu=co?[C(-W,h+.03,0,1,0,0),C(W,h+.03,0,1,0,0),C(W,h-.4,-sx,0,-sz,1),C(W,h+5.3,-sx,0,-sz,1),C(W,h+5.3,0,-1,0,2),C(-W,h+5.3,0,-1,0,2),C(-W,h+5.3,sx,0,sz,1),C(-W,h-.4,sx,0,sz,1)]:null;
 if(cu&&pv)for(let k=0;k<8;k+=2)I.push(pv[k],pv[k+1],cu[k],pv[k+1],cu[k+1],cu[k]);
 const pc=i?p[i-1][3]>5.45:false;
 if(co!==pc&&i&&(co||pc)){const q=co?i:i-1,[ax,az]=fr(q),e=co?-1:1,bx=p[q][0]+ax*e*.3,bz=-p[q][1]+az*e*.3,hh=p[q][2],ox=-az,oz=ax,F=(o,yy)=>{B.push(9);return vt(bx+ox*o,yy,bz+oz*o,ax*e,0,az*e,3,o,0)},R=(a,b,c0,d)=>{const k=[F(a,c0),F(b,c0),F(a,d),F(b,d)];I.push(k[0],k[1],k[2],k[1],k[3],k[2])};let ge=9;for(const[w2,p2]of TU)if(p2!==p)for(const o of p2)ge=Math.min(ge,Math.max(.5,Math.hypot(o[0]-p[q][0],o[1]-p[q][1])-w2-W-.3));const as=Math.min(5,ge);R(-W-as,-W,hh-1,hh+7.4);R(W,W+as,hh-1,hh+7.4);R(-W,W,hh+5.2,hh+7.4)}
 pv=cu}}
if(V.length){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(V,3));g.setAttribute('normal',new T.Float32BufferAttribute(Nn,3));g.setAttribute('tu',new T.Float32BufferAttribute(A,3));g.setAttribute('cb',new T.Float32BufferAttribute(B,1));g.setIndex(I);
const m=new T.Mesh(g,new T.ShaderMaterial({side:T.DoubleSide,uniforms:U,vertexShader:'attribute vec3 tu;attribute float cb;varying float cob;varying vec3 a;varying vec3 P,n;void main(){P=position;n=normal;a=tu;cob=cb;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}',fragmentShader:`varying float cob;varying vec3 a;varying vec3 P,n;${COM}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
void main(){if(a.x>2.5){vec3 c=pow(vec3(.58,.57,.55)*(.84+.24*no(vec2(a.y,P.y)*.5)),vec3(1.75));gl_FragColor=vec4(bruma(c*(cs*max(0.,dot(normalize(n),sol))*3.1+ceu*.75),P),1.);}else{
if(a.x<.5&&cob<5.4){vec3 c=pow(vec3(.185,.188,.195)*(.9+.14*no(P.xz*.16)+.1*no(P.xz*.9)),vec3(1.75));gl_FragColor=vec4(bruma(c*(cs*max(0.,sol.y)*3.35+ceu*.74)*.92,P),1.);}else{float lu=abs(fract(a.z/9.)-.5)*9.,bx=abs(abs(a.y)-2.2);float lamp=a.x>1.5?smoothstep(.35,.2,bx)*smoothstep(2.0,2.3,lu):0.;vec3 c=a.x<.5?vec3(.18,.18,.185)*(.9+.2*no(P.xz*.5)):a.x<1.5?mix(vec3(.60,.585,.55),vec3(.36,.36,.36),step(P.y*0.+a.y*0.,-1.))*(.8+.3*no(vec2(a.z*.25,P.y*.6))):vec3(.30,.295,.28);
float poc=.55+.45*cos(a.z/9.*6.2832+3.1416);c=pow(c,vec3(1.6))*vec3(1.,.80,.52)*(.42+.55*poc)*1.7+vec3(3.2,2.5,1.5)*lamp;gl_FragColor=vec4(c,1.);}}
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}));m.frustumCulled=false;cena.add(m)}}
// agua do mar e da represa
const agF=`uniform float t,rasa,piso;uniform sampler2D tz;uniform vec4 ex;varying vec3 P;${COM}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
float on(vec2 p){return no(p*.03+t*.12)*1.6+no(p*.11-t*.3)*.7+no(p*.42+t*.7)*.25;}
void main(){vec2 p=P.xz;vec2 u=(p-ex.xy)/ex.zw;float h=u.x<0.||u.y<0.||u.x>1.||u.y>1.?-26.:texture2D(tz,u).r;float fu=P.y-h;if(fu<-.4||h<piso)discard;float D=length(P-cam);float e=.8+D*.004;float k=exp(-D*.0006)*.24/e;vec3 n=normalize(vec3((on(p-vec2(e,0))-on(p+vec2(e,0)))*k,1.,(on(p-vec2(0,e))-on(p+vec2(0,e)))*k));
vec3 v=normalize(cam-P);float f=.03+.97*pow(1.-max(0.,dot(n,v)),5.);vec3 r=reflect(-v,n);vec3 c=mix(vec3(.055,.17,.18),vec3(.012,.055,.085),smoothstep(0.,14.,fu))*1.5;c=mix(c,mix(nev,ceu*.9,smoothstep(0.,.5,r.y)),f*.85);c+=cs*pow(max(0.,dot(r,sol)),260.)*5.*exp(-D*.00007);c+=vec3(.5)*smoothstep(1.1,.1,fu)*smoothstep(.45,.75,no(p*.16+t*.25))*rasa;
gl_FragColor=vec4(bruma(c,P),mix(.72,1.,smoothstep(0.,2.5,fu)));
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`,agV='varying vec3 P;void main(){vec4 w=modelMatrix*vec4(position,1.);P=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const Ut={value:0};const agua=(w,h,x,y,z,ra)=>{const g=new T.PlaneGeometry(w,h,1,1).rotateX(-Math.PI/2),m=new T.Mesh(g,new T.ShaderMaterial({vertexShader:agV,fragmentShader:agF,uniforms:{...U,t:Ut,rasa:{value:ra},piso:{value:y>5?y-12:-99}},transparent:true}));m.position.set(x,y,z);m.frustumCulled=false;cena.add(m);return m};
agua(110000,110000,0,0,0,1);const G=M.bairros.grajau;agua(2560,2800,G[0]+2280,M.nr,-(G[1]-150),.3).renderOrder=1;agua(1150,1850,G[0]-1650,M.nr,-(G[1]+100),.3).renderOrder=1;
// ceu
const cu=new T.Mesh(new T.SphereGeometry(50000,32,20),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{...U,t:Ut},vertexShader:'varying vec3 d;void main(){d=position;vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.);gl_Position=p.xyww;}',fragmentShader:`uniform float t;varying vec3 d;${COM}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
void main(){vec3 v=normalize(d);float h=max(v.y,0.);vec3 c=mix(nev,vec3(.16,.33,.62),pow(smoothstep(0.,.7,h),.6));float s=max(0.,dot(v,sol));c=mix(c,cs*1.15,pow(s,6.)*.5*exp(-h*3.));c+=cs*(pow(s,900.)*14.+pow(s,40.)*.25);if(v.y>.02){vec2 p=v.xz/(v.y+.09)*1.7+t*.002;float n=no(p)*.5+no(p*2.1)*.28+no(p*4.7)*.15+no(p*10.)*.07;c=mix(c,mix(vec3(.98,.96,.94),cs*1.25,pow(s,3.)*.6),smoothstep(.50,.82,n)*.62*smoothstep(.02,.2,v.y));}gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`}));cu.renderOrder=-1;cu.frustumCulled=false;cena.add(cu);
// carro: so para dar escala
const car=new T.Group(),mk=(c,r=.45,m=.1)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:m});{const pf=a=>{const h=new T.Shape();a.forEach((p,i)=>i?h.lineTo(...p):h.moveTo(...p));return h},ex=(h,w,b)=>new T.ExtrudeGeometry(h,{depth:w,bevelEnabled:true,bevelSize:b,bevelThickness:b*1.5,bevelSegments:5}).translate(0,0,-w/2);
car.add(new T.Mesh(ex(pf([[-2.0,.40],[-2.04,.72],[-1.95,.88],[-1.2,.93],[1.05,.93],[1.95,.80],[2.06,.60],[2.02,.38]]),1.44,.08),mk('#b8432c',.34,.2)));
car.add(new T.Mesh(ex(pf([[-1.62,.98],[-1.02,1.36],[.35,1.38],[1.05,.98]]),1.22,.03),mk('#1a2127',.1,.5)));car.add(new T.Mesh(ex(pf([[-1.0,1.40],[-.9,1.44],[.22,1.45],[.32,1.41]]),1.16,.03),mk('#b8432c',.34,.2)));
for(const z of[-.62,.62])for(const[a,b]of[[[-1.62,.98],[-1.0,1.42]],[[.33,1.42],[1.05,.98]]]){const m=new T.Mesh(new T.BoxGeometry(Math.hypot(b[0]-a[0],b[1]-a[1]),.05,.07),mk('#b8432c',.34,.2));m.position.set((a[0]+b[0])/2,(a[1]+b[1])/2+.01,z);m.rotation.z=Math.atan2(b[1]-a[1],b[0]-a[0]);car.add(m)}
{const m=new T.Mesh(new T.BoxGeometry(.1,.2,1.62),mk('#24282b',.7));m.position.set(-2.09,.48,0);car.add(m);const n=m.clone();n.position.set(2.09,.47,0);car.add(n);const p=new T.Mesh(new T.BoxGeometry(.02,.13,.4),mk('#d9dbd8',.6));p.position.set(-2.13,.7,0);car.add(p)}
for(const x of[-1.28,1.3])for(const z of[-.78,.78]){const w=new T.Mesh(new T.CylinderGeometry(.33,.33,.22,24).rotateX(Math.PI/2),mk('#15171a',.8));w.position.set(x,.33,z*1.02);const a=new T.Mesh(new T.CylinderGeometry(.2,.2,.235,12).rotateX(Math.PI/2),mk('#9aa1a6',.35,.7));w.add(a);w.userData.r=1;car.add(w)}
const f=(x,z,c)=>{const l=new T.Mesh(new T.BoxGeometry(.07,.15,.3),new T.MeshBasicMaterial({color:c}));l.position.set(x,.73,z);car.add(l)};f(2.13,.58,'#fff4d8');f(2.13,-.58,'#fff4d8');f(-2.15,.58,'#c51d16');f(-2.15,-.58,'#c51d16')}
const sm=new T.Mesh(new T.PlaneGeometry(5.6,2.9).rotateX(-Math.PI/2),new T.ShaderMaterial({transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;void main(){vec2 d=max(abs(u)-vec2(.62,.5),0.)/vec2(.38,.5);gl_FragColor=vec4(0.,0.,0.,.62*(1.-smoothstep(0.,1.,length(d))));}'}));sm.position.y=.05;car.add(sm);cena.add(car);cena.add(new T.HemisphereLight('#bcd0e6','#8a857c',2.1));const ls=new T.DirectionalLight('#ffdcae',3.2);ls.position.copy(U.sol.value).multiplyScalar(100);cena.add(ls,ls.target);
// lugares (posicao real, ja no jogo) e bairros
const LUG=window.LUGARES,BN={paulista_augusta:'Paulista e Augusta',jardins:'Jardins',centro:'Centro',liberdade:'Liberdade',perdizes:'Perdizes',pinheiros:'Pinheiros',ibirapuera:'Ibirapuera',morumbi:'Morumbi',paraisopolis:'Paraisópolis',capao:'Capão e Campo Limpo',heliopolis:'Heliópolis',ipiranga:'Ipiranga',mooca_tatuape:'Mooca e Tatuapé',santo_amaro:'Santo Amaro',interlagos:'Interlagos',grajau:'Grajaú',santana:'Santana',diadema:'Diadema'};
const RO=[];for(const[k,p]of Object.entries(M.bairros)){const e=document.createElement('div');e.className='rot';e.textContent=BN[k];$('#rots').append(e);RO.push({e,x:p[0],z:-p[1],n:BN[k]})}for(const[n,x,y]of[['Serra da Cantareira',M.bairros.santana[0]-300,M.bairros.santana[1]+2100],['Serra do Mar',M.cxs-300,M.ysul-700],['Baixada',M.cxs+300,M.ysul-2800],['Represa',M.bairros.grajau[0]+2350,M.bairros.grajau[1]+500]]){const e=document.createElement('div');e.className='rot nat';e.textContent=n;$('#rots').append(e);RO.push({e,x,z:-y})}
// estados
let modo='voar',yaw=.35,pit=-.42,P=new T.Vector3(-2600,1500,4200),vel=0,dir=0,est=0,cy=0,cp=.0,rol=0,carP=new T.Vector3(),alvoCor=0,tour=0,vai=null;const K={},F=new T.Vector3(),v3=new T.Vector3(),N0=new T.Vector3();
const troca=m=>{modo=m;for(const b of document.querySelectorAll('[data-m]'))b.setAttribute('aria-pressed',b.dataset.m===m);$('#dica').textContent={voar:'Arraste para olhar. W A S D anda, Q e E desce e sobe, roda do mouse muda a velocidade.',dirigir:'W acelera, S freia e dá ré, A e D viram, espaço é o freio de mão. Shift: turbo.',passeio:'Passeio sozinho. Clique em Voar ou Dirigir para assumir.'}[m];if(m==='passeio')tour=0};
const poe=(x,z,d,h)=>{carP.set(x,h||alt(x,z),z);dir=d;vel=0;est=0;cy=0;cp=0};
const ir=i=>{const[n,x,y,d,hh]=LUG[i];if(modo==='dirigir')poe(x,-y,d,hh);else{const h=alt(x,-y);vai={t:0,a:P.clone(),b:new T.Vector3(x-Math.cos(d)*420,h+230,-y+Math.sin(d)*420),ya:yaw,yb:d,pa:pit,pb:-.42};if(modo==='passeio')troca('voar')}poe(x,-y,d,hh)};
LUG.forEach((l,i)=>{const o=document.createElement('option');o.value=i;o.textContent=l[0];$('#lug').append(o)});$('#lug').onchange=e=>{ir(+e.target.value);e.target.blur()};
poe(LUG[0][1],-LUG[0][2],LUG[0][3]);
for(const b of document.querySelectorAll('[data-m]'))b.onclick=()=>{if(b.dataset.m==='voar'&&modo==='dirigir'){P.copy(cam.position).add(new T.Vector3(0,40,0));yaw=dir;pit=-.3}troca(b.dataset.m);b.blur()};
$('#alt').onclick=e=>{alvoCor=alvoCor?0:1;e.currentTarget.setAttribute('aria-pressed',!!alvoCor);$('#leg').hidden=!alvoCor;e.currentTarget.blur()};
addEventListener('keydown',e=>{if(e.target.tagName==='SELECT')return;K[e.code]=1;if(/Arrow|Space/.test(e.code))e.preventDefault()});addEventListener('keyup',e=>K[e.code]=0);addEventListener('blur',()=>{for(const k in K)K[k]=0});
let vv=260,ar=null;const c=R.domElement;c.addEventListener('pointerdown',e=>{ar=[e.clientX,e.clientY];c.setPointerCapture(e.pointerId);vai=null;if(modo==='passeio'){P.copy(cam.position);troca('voar')}});c.addEventListener('pointermove',e=>{if(!ar)return;const x=(e.clientX-ar[0])*.0032,y=(e.clientY-ar[1])*.0032;ar=[e.clientX,e.clientY];if(modo==='dirigir'){cy+=x;cp=cl(cp+y,-.25,1.1)}else{yaw+=x;pit=cl(pit+y,-1.5,.9)}});c.addEventListener('pointerup',()=>ar=null);c.addEventListener('pointercancel',()=>ar=null);c.addEventListener('wheel',e=>{e.preventDefault();vv=cl(vv*Math.exp(-e.deltaY*.0012),8,2500)},{passive:false});
for(const b of document.querySelectorAll('[data-k]')){const k=b.dataset.k;b.addEventListener('pointerdown',e=>{K[k]=1;b.setPointerCapture(e.pointerId)});for(const n of['pointerup','pointercancel'])b.addEventListener(n,()=>K[k]=0)}
const frente=(y,p)=>F.set(Math.cos(y)*Math.cos(p),Math.sin(p),-Math.sin(y)*Math.cos(p)*-1);
// yaw: 0 = leste, positivo gira para o sul (z)
const TOUR=window.TOUR.map(a=>a.map(b=>new T.Vector3(b[0],b[2],-b[1])));const cur=TOUR.map(a=>new T.CatmullRomCurve3(a,false,'centripetal'));
function passo(dt){
 const fr=(K.KeyW||K.ArrowUp?1:0)-(K.KeyS||K.ArrowDown?1:0),la=(K.KeyD||K.ArrowRight?1:0)-(K.KeyA||K.ArrowLeft?1:0);
 if(modo==='voar'){if(vai){vai.t=Math.min(1,vai.t+dt/2.6);const e=ss(0,1,vai.t);P.lerpVectors(vai.a,vai.b,e);P.y+=Math.sin(e*Math.PI)*Math.min(1600,vai.a.distanceTo(vai.b)*.12);let d=vai.yb-vai.ya;d=Math.atan2(Math.sin(d),Math.cos(d));yaw=vai.ya+d*e;pit=mix(vai.pa,vai.pb,e);if(vai.t>=1||fr||la)vai=null}
  const s=vv*(K.ShiftLeft?4:1)*dt;F.set(Math.cos(yaw)*Math.cos(pit),Math.sin(pit),Math.sin(yaw)*Math.cos(pit));P.addScaledVector(F,fr*s);P.x+=-Math.sin(yaw)*la*s;P.z+=Math.cos(yaw)*la*s;P.y+=((K.KeyE?1:0)-(K.KeyQ?1:0))*s;P.x=cl(P.x,-16000,16000);P.z=cl(P.z,-14000,21000);P.y=cl(Math.max(P.y,Math.max(0,alt(P.x,P.z))+1.7),0,14000);cam.position.copy(P);cam.lookAt(v3.copy(P).add(F.set(Math.cos(yaw)*Math.cos(pit),Math.sin(pit),Math.sin(yaw)*Math.cos(pit))))}
 else if(modo==='dirigir'){
  const sf=(x,z)=>piso(x,z,carP.y+1.5);const t=K.ShiftLeft?2.4:1,h=sf(carP.x,carP.z),fx=Math.cos(dir),fz=Math.sin(dir),ram=(sf(carP.x+fx*2,carP.z+fz*2)-sf(carP.x-fx*2,carP.z-fz*2))/4;
  let a=fr>0?6.2*t*(1-Math.max(0,vel)/(47*t)):fr<0?(vel>.5?-11:-3.5*(1+Math.min(0,vel)/9)):-Math.sign(vel)*Math.min(Math.abs(vel)*3,.9);a-=ram*7.5*(Math.abs(vel)>.3||fr?1:0);if(K.Space)a=-Math.sign(vel)*Math.min(Math.abs(vel)/dt,13);if(h<.2)a-=vel*2.5;vel+=a*dt;if(!fr&&Math.abs(vel)<.15)vel=0;
  est+=(la-est)*Math.min(1,dt*5);const mx=.6/(1+Math.pow(Math.abs(vel)/11,1.7));dir+=vel/2.6*Math.tan(est*mx)*dt;carP.x=cl(carP.x+Math.cos(dir)*vel*dt,-9000,9000);carP.z=cl(carP.z+Math.sin(dir)*vel*dt,-9000,16000);
  {const m=muro(carP.x,carP.z,carP.y,alt(carP.x,carP.z));if(m){carP.x-=m.nx*m.s*m.e;carP.z-=m.nz*m.s*m.e;const f=Math.cos(dir)*m.ux+Math.sin(dir)*m.uz>=0?1:-1,al=Math.atan2(m.uz*f,m.ux*f);let q=al-dir;q=Math.atan2(Math.sin(q),Math.cos(q));dir+=q*Math.min(1,dt*7);vel*=1-Math.min(.5,Math.abs(q)*dt*2.2)}}
  const e=1.4,ax=sf(carP.x+Math.cos(dir)*e,carP.z+Math.sin(dir)*e),bx=sf(carP.x-Math.cos(dir)*e,carP.z-Math.sin(dir)*e),cx=sf(carP.x-Math.sin(dir)*.8,carP.z+Math.cos(dir)*.8),dx=sf(carP.x+Math.sin(dir)*.8,carP.z-Math.cos(dir)*.8);carP.y=Math.max((ax+bx)/2,-.3);car.position.copy(carP);car.rotation.set(0,0,0);car.rotation.order='YZX';car.rotation.y=-dir;car.rotation.z=Math.atan2(ax-bx,2*e)+cl(fr*.012,-.02,.02);car.rotation.x=-Math.atan2(cx-dx,1.6)*1+est*Math.min(1,Math.abs(vel)/15)*.03;
  rol+=vel*dt/.33;car.children.forEach(w=>{if(w.userData.r)w.rotation.z=-rol});if(!ar&&Math.abs(vel)>3){cy*=Math.exp(-dt*1.6);cp*=Math.exp(-dt*1.2)}
  const ya=dir+cy,ds=6.1+Math.abs(vel)*.03,al2=.27+cp;v3.set(carP.x-Math.cos(ya)*Math.cos(al2)*ds,carP.y+1.1+Math.sin(al2)*ds,carP.z-Math.sin(ya)*Math.cos(al2)*ds);{const tn=noTunel(carP.x,carP.z,carP.y+.5),fc=piso(v3.x,v3.z,carP.y+3.4);v3.y=Math.max(v3.y,fc+.7,.7);if(tn!==null)v3.y=Math.min(v3.y,tn+4.1)}if(cam.userData.d!==1)cam.position.copy(v3);cam.position.lerp(v3,1-Math.exp(-dt*12));cam.lookAt(carP.x+Math.cos(ya)*2.5,carP.y+1.25,carP.z+Math.sin(ya)*2.5)}
 else{tour+=dt/window.TOUR_T;if(tour>=1)tour=0;const e=tour;cur[0].getPointAt(e,cam.position);cur[1].getPointAt(e,v3);const m=Math.max(0,alt(cam.position.x,cam.position.z));cam.position.y=Math.max(cam.position.y,m+12);cam.lookAt(v3);P.copy(cam.position);cam.getWorldDirection(F);yaw=Math.atan2(F.z,F.x);pit=Math.asin(F.y)}
 cam.userData.d=modo==='dirigir'?1:0;car.visible=modo==='dirigir'||cam.position.distanceTo(carP)<900;if(modo!=='dirigir'){car.position.copy(carP)}
 const hc=cam.position.y-Math.max(0,alt(cam.position.x,cam.position.z));cam.near=cl(hc*.08,.35,25);const fv=modo==='dirigir'?mix(58,72,Math.min(1,Math.abs(vel)/50)):55;cam.fov+=(fv-cam.fov)*Math.min(1,dt*4);cam.updateProjectionMatrix();
 U.cam.value.copy(cam.position);Ut.value+=dt;U.cor.value+=(alvoCor-U.cor.value)*Math.min(1,dt*5);if(U.cor.value<.004)U.cor.value=0;
 const ini=cl(Math.floor(Math.log2(Math.max(1,hc/110))),0,3);gs.forEach((g,l)=>{const s=g.s,o=2*s;g.me.visible=l>=ini;const x=Math.round(cam.position.x/o)*o,z=Math.round(cam.position.z/o)*o;g.m.uniforms.cen.value.set(x,z);const b=g.m.uniforms.bur.value;if(l>ini){const p=gs[l-1];b.set(p.m.uniforms.cen.value.x,p.m.uniforms.cen.value.y,(N/2-.6)*p.s,0)}else b.z=-1})}
let tq=0,q0=performance.now(),nq=0,ld=0;function painel(dt){
 const d=modo==='dirigir',x=d?carP.x:cam.position.x,z=d?carP.z:cam.position.z,h=Math.max(0,alt(x,z));let bn='',bd=1e9;for(const r of RO){const k=Math.hypot(r.x-x,r.z-z);if(r.n&&k<bd){bd=k;bn=r.n}}
 $('#onde').textContent=-z<M.ysul-1300?'Baixada':-z<M.ysul+50?'Serra do Mar':-z>M.bairros.santana[1]+1500?'Serra da Cantareira':bn;
 const f=[Math.cos(dir),Math.sin(dir)],sf=(a,b)=>d?piso(a,b,carP.y+1.5):alt(a,b),ra=(sf(x+f[0]*6,z+f[1]*6)-sf(x-f[0]*6,z-f[1]*6))/12*100;
 $('#num').textContent=d?`${Math.round(Math.abs(vel)*3.6)} km/h  ·  ${Math.round(d?carP.y:h)} m acima do mar  ·  ${Math.abs(ra)<1?'plano':(ra>0?'subindo ':'descendo ')+Math.abs(ra).toFixed(0)+'%'}`:`Terreno a ${Math.round(h)} m do mar  ·  você a ${Math.round(cam.position.y-h)} m do chão`;
 const w=innerWidth,hh=innerHeight,cx=cam.position,oc=[];RO.sort((a,b)=>Math.hypot(a.x-cx.x,a.z-cx.z)-Math.hypot(b.x-cx.x,b.z-cx.z));for(const r of RO){const y=Math.max(0,alt(r.x,r.z)),D=Math.hypot(r.x-cx.x,y-cx.y,r.z-cx.z);v3.set(r.x,y+30+D*.012,r.z).project(cam);let ok=v3.z<1&&Math.abs(v3.x)<1.05&&Math.abs(v3.y)<1.05&&D<15000&&!d&&D>250;if(ok){const X=(v3.x*.5+.5)*w,Y=(-v3.y*.5+.5)*hh,l=(r.e.lw||(r.e.lw=r.e.offsetWidth))/2;if(oc.some(o=>Math.abs(o[0]-X)<o[2]+l+12&&Math.abs(o[1]-Y)<22))ok=false;else oc.push([X,Y,l])}r.e.style.opacity=ok?cl(1.5-D/12000,.0,1)*cl((D-250)/500,0,1):0;if(ok)r.e.style.transform=`translate(-50%,-50%) translate(${(v3.x*.5+.5)*w}px,${(-v3.y*.5+.5)*hh}px)`}
 const g=$('#mini').getContext('2d'),mw=$('#mini').width,mh=$('#mini').height;if(!MI)return;g.clearRect(0,0,mw,mh);g.drawImage(MI,0,0,mw,mh);const px=(x-M.x0)/(M.W*M.p)*mw,py=(M.y1+z)/(M.H*M.p)*mh,an=d?dir:yaw;g.save();g.translate(px,py);g.rotate(an);g.beginPath();g.moveTo(11,0);g.lineTo(-7,7);g.lineTo(-3,0);g.lineTo(-7,-7);g.closePath();g.fillStyle='#ff5a36';g.strokeStyle='#fff';g.lineWidth=2;g.stroke();g.fill();g.restore()}
let MI=null;{const w=M.mw>>1,h=M.mh>>1,c2=document.createElement('canvas');c2.width=w;c2.height=h;const x=c2.getContext('2d'),im=x.createImageData(w,h),a=new Uint8Array(D.av),r=new Uint8Array(D.rua),mt=new Uint8Array(D.mata);for(let j=0;j<h;j++)for(let i=0;i<w;i++){const X=M.x0+(i+.5)/w*M.W*M.p,Zz=-M.y1+(j+.5)/h*M.H*M.p,al=alt(X,Zz),k=((j*4)*M.W+i*4),av=a[k],l=al-alt(X-40,Zz-40);let c=al<0?[20,48,66]:mt[(j*2)*M.mw+i*2]>120?[92+l*2,112+l*2,92+l*2]:[168+l*3,166+l*3,162+l*3];if(al>=0&&av<120)c=[60,62,66];const o=(j*w+i)*4;im.data[o]=c[0];im.data[o+1]=c[1];im.data[o+2]=c[2];im.data[o+3]=al<0?130:255}x.putImageData(im,0,0);MI=c2}
$('#mini').onclick=e=>{const b=e.currentTarget.getBoundingClientRect(),x=M.x0+(e.clientX-b.left)/b.width*M.W*M.p,z=-M.y1+(e.clientY-b.top)/b.height*M.H*M.p;if(modo==='dirigir')poe(x,z,dir);else{if(modo==='passeio')troca('voar');vai={t:0,a:P.clone(),b:new T.Vector3(x-Math.cos(yaw)*600,Math.max(0,alt(x,z))+380,z-Math.sin(yaw)*600),ya:yaw,yb:yaw,pa:pit,pb:-.5}}};
const tam=()=>{const w=innerWidth,h=innerHeight;R.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix()};addEventListener('resize',tam);tam();
let ult=performance.now(),pr=R.getPixelRatio();function laco(t){const dt=Math.min(.05,(t-ult)/1000);ult=t;passo(dt);painel(dt);R.render(cena,cam);nq++;if(t-q0>1500){const f=nq/(t-q0)*1000;nq=0;q0=t;if(f<33&&pr>.62){pr*=.85;R.setPixelRatio(pr);tam()}else if(f>57&&pr<Math.min(devicePixelRatio,1.5)&&ld<2){ld++;pr=Math.min(pr*1.1,1.5);R.setPixelRatio(pr);tam()}}requestAnimationFrame(laco)}
troca('voar');$('#carrega').remove();document.body.classList.add('ok');window.G={piso,muro,R,cam,carP,passo,painel,desenha(){R.render(cena,cam)},ir,troca,poe,alt,K,set(x,y,z,a,b){P.set(x,y,z);yaw=a;pit=b;vai=null},cor(v){alvoCor=v;U.cor.value=v},tour(v){tour=v},car:()=>({x:carP.x,z:carP.z,dir,vel})};window.pronto=1;
if(!FOTO){troca('passeio');requestAnimationFrame(t=>{ult=t;laco(t)})}}
