// Predios: uma caixa por lote, com a fachada desenhada na conta (janela, laje, tijolo, vidro). De perto quem manda e a peca do kit, na Unreal
import * as T from 'three';import{abreGz}from'./arvores.js';
export async function erguer({cena,U,COM}){const a=new Int16Array(await abreGz(window.PREDB)),n=a.length/10,CEL=512,G=new Map(),raiz=new T.Group();window.PREDB=null;
for(let i=0;i<n;i++){const x=a[i*10]/4,z=3800-a[i*10+1]/3,k=Math.floor(x/CEL)+','+Math.floor(z/CEL);let l=G.get(k);if(!l)G.set(k,l=[]);l.push(i)}
const cx=new T.BoxGeometry(1,1,1);cx.translate(0,.5,0);
const mat=new T.ShaderMaterial({uniforms:U,vertexShader:`attribute vec4 A,B;attribute vec2 C;varying vec3 P,L,N;varying vec4 S;varying vec2 F;void main(){float c=cos(A.w),s=sin(A.w);vec3 t=vec3(position.x*B.x,position.y*(B.z+B.w)-B.w,position.z*B.y);L=t;S=B;F=C;vec3 e=vec3(c,0.,-s),d=vec3(s,0.,c);N=e*normal.x+d*normal.z+vec3(0,1,0)*normal.y;P=A.xyz+e*t.x+d*t.z+vec3(0,t.y,0);vec3 n_=normal;L=t;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
fragmentShader:`varying vec3 P,L,N;varying vec4 S;varying vec2 F;${COM}
float ha(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x);}float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(ha(i),ha(i+vec2(1,0)),f.x),mix(ha(i+vec2(0,1)),ha(i+vec2(1,1)),f.x),f.y);}
vec3 pal(float f,float s){float r=fract(s*7.31);
 if(f<.5)return r<.55?vec3(.43,.21,.135):r<.75?vec3(.42,.40,.37):r<.88?vec3(.60,.52,.38):vec3(.35,.46,.44);
 if(f<1.5)return r<.25?vec3(.62,.55,.42):r<.45?vec3(.48,.56,.55):r<.6?vec3(.60,.40,.33):r<.8?vec3(.66,.64,.58):vec3(.45,.24,.17);
 if(f<3.5)return r<.5?vec3(.66,.60,.48):vec3(.62,.63,.60);
 if(f<6.5)return r<.3?vec3(.62,.58,.49):r<.5?vec3(.45,.53,.51):r<.7?vec3(.52,.44,.36):r<.85?vec3(.70,.69,.65):vec3(.42,.38,.36);
 if(f<8.5)return r<.5?vec3(.58,.55,.49):vec3(.44,.50,.50);
 return r<.5?vec3(.62,.60,.54):vec3(.56,.50,.42);}
void main(){float f=floor(F.x+.5),s=floor(F.y+.5)/255.,D=length(P-cam);vec3 n=normalize(N),c=pal(f,s);float topo=step(.5,n.y);
 bool lado=abs(L.x)>S.x*.5-.02;float u=(lado?L.z:L.x),larg=lado?S.y:S.x,y=L.y,fw=max(fwidth(u),fwidth(y));float vidro=0.;
 float alt=f>13.5&&f<14.5?3.9:f>6.5&&f<7.5?3.2:f>7.5&&f<8.5?3.:2.8,md=f>13.5&&f<14.5?1.35:f<1.5?2.4:2.7;
 if(topo<.5){float nv=max(1.,floor(larg/md+.04)),q=(u/larg+.5)*nv,iu=floor(q),fu=fract(q),an=y/alt,iy=floor(an),fy=fract(an);float r=ha(vec2(iu+s*91.,iy+s*37.));
  float cego=lado?((f<1.5||f==6.||f==7.||f==9.)?1.:step(.45,fract(s*13.7))):0.;float jw=f>13.5&&f<14.5?.45:f>7.5&&f<8.5?.49:.27,jb=f>13.5&&f<14.5?.10:.32,jt=f>13.5&&f<14.5?.97:.80;
  float ax=fw*nv/larg,ay=fw/alt,ja=smoothstep(jw+ax,jw-ax,abs(fu-.5))*smoothstep(jb-ay,jb+ay,fy)*smoothstep(jt+ay,jt-ay,fy)*step(.0,y)*step(y,S.z-1.)*(1.-cego);
  if(iy<.5&&!lado&&n.y<.5&&(f==9.||f==7.||f==8.)){float po=smoothstep(.46,.44,abs(fu-.5))*step(y,2.7);vec3 pt=mix(vec3(.42,.45,.47),mix(vec3(.16,.32,.42),vec3(.42,.12,.09),step(.5,ha(vec2(iu,s*9.)))),step(.45,ha(vec2(iu+3.,s))));pt*=.82+.18*step(.5,fract(y*9.))*(1.-smoothstep(.02,.08,fw));c=mix(c*.8,pt,po);ja*=1.-po;}
  if(f<1.5){float per=1.-smoothstep(.02,.07,fw);float tij=step(fract(s*7.31),f<.5?.55:-1.);vec2 b=vec2(u*4.2,y*5.2);b.x+=.5*mod(floor(b.y),2.);c*=mix(1.,.80+.24*step(.08,fract(b.x))*step(.12,fract(b.y))+.10*ha(floor(b)),per*tij);c=mix(c,vec3(.44,.42,.39),tij*step(fy,.09));ja*=step(.25,r);if(!lado&&iy<.5&&f>.5){float gp=step(abs(q/nv-.36),.26)*step(y,2.3)*step(0.,y);c=mix(c,vec3(.36,.40,.42)*(.85+.15*step(.5,fract(u*3.))),gp);ja*=1.-gp;}}
  if(f>7.5&&f<8.5)c=mix(c,vec3(.60,.58,.53),step(fy,.16)+step(.45,fract(fy*7.))*.35*(1.-smoothstep(.05,.2,fw)));
  c=mix(c,c*.86,smoothstep(.05,.0,fy)*step(1.5,f));float su=.5;if(D<800.)su=no(vec2(u*1.7+s*50.,y*.18))*.55+no(vec2(u*.35,y*.3)+s*20.)*.45;c*=.80+.30*su;c*=mix(.72,1.,smoothstep(0.,1.2,y));
  vec3 vd=mix(vec3(.055,.075,.09),vec3(.36,.38,.36),step(.72,r)*.6);if(f>13.5&&f<14.5)vd=mix(vec3(.05,.10,.13),vec3(.09,.15,.17),r);c=mix(c,vd,ja);vidro=ja;
 }else{c=f<1.5?vec3(.42,.40,.38):vec3(.46,.45,.43);c*=D<800.?.78+.34*no(P.xz*.6)+.08*no(P.xz*4.):.99;vec2 e=vec2(S.x,S.y)*.5-abs(L.xz);float bo=step(min(e.x,e.y),.35);c=mix(c,vec3(.58,.56,.52),bo);vec2 cq=L.xz-vec2(S.x*.18,-S.y*.2);float t2=fract(s*5.3);if(f<1.5){if(t2<.7&&length(cq)<.8)c=vec3(.06,.18,.40);if(t2>.45)c=mix(c,vec3(.40,.39,.38)*(.8+.3*step(.5,fract(L.x*4.))),step(L.z,-S.y*.05));}else if(abs(cq.x)<2.&&abs(cq.y)<2.4)c=vec3(.52,.50,.46);}
 c=pow(c,vec3(1.75));float nl=max(0.,dot(n,sol)),am=.55+.45*n.y;vec3 k=c*(cs*nl*3.35+ceu*(.42+.36*am)*mix(.62,1.,smoothstep(0.,9.,L.y))+vec3(.09,.08,.07)*smoothstep(0.,14.,L.y+4.));if(vidro>.01){vec3 v=normalize(P-cam),r_=reflect(v,n);float fr=.06+.94*pow(1.-max(0.,-dot(v,n)),4.);k=mix(k,mix(nev*.95,ceu*1.15,clamp(r_.y*1.4,0.,1.))+cs*pow(max(0.,dot(r_,sol)),90.)*2.,vidro*clamp(fr+(f>13.5&&f<14.5?.30:.08),0.,.85));}
 gl_FragColor=vec4(bruma(k,P),1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`});
for(const[k,l]of G){const A=new Float32Array(l.length*4),B=new Float32Array(l.length*4),C=new Float32Array(l.length*2),bb=new T.Box3();l.forEach((i,j)=>{const o=i*10,x=a[o]/4,z=3800-a[o+1]/3,y=a[o+2]/40,h=a[o+7]/50;A.set([x,y,z,a[o+4]/10000+Math.PI/2],j*4);B.set([a[o+5]/50,a[o+6]/50,h,a[o+3]/40],j*4);C.set([a[o+8],a[o+9]],j*2);bb.expandByPoint(new T.Vector3(x-25,y-6,z-25));bb.expandByPoint(new T.Vector3(x+25,y+h,z+25))});
 const g=new T.InstancedBufferGeometry();g.index=cx.index;g.attributes.position=cx.attributes.position;g.attributes.normal=cx.attributes.normal;g.setAttribute('A',new T.InstancedBufferAttribute(A,4));g.setAttribute('B',new T.InstancedBufferAttribute(B,4));g.setAttribute('C',new T.InstancedBufferAttribute(C,2));g.instanceCount=l.length;const es=bb.getBoundingSphere(new T.Sphere()),m=new T.Mesh(g,mat);m.position.copy(es.center);g.boundingSphere=new T.Sphere(new T.Vector3(),es.radius);m.renderOrder=-2;raiz.add(m)}
cena.add(raiz);return{raiz,n}}
