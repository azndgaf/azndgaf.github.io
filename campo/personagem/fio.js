// Cabelo, sobrancelha, cílio e barba, baratos: sol, sombra, postes e céu são calculados por VÉRTICE; o ponto da tela só lê a folha e faz o brilho do fio.
// Medido antes, na RTX 2060 em 2752 x 943, ela a 0,6 m: cabelo 11,6 ms com a conta inteira por ponto.
import * as THREE from 'three';
export function materialFio({ LAMP, LEDG, U, ENVU, folha, cor, chuva, vida, som, V_PARS, PERTO, nome }){ const pelo = nome === 'pelo';
  const m = new THREE.ShaderMaterial({ side: THREE.DoubleSide, alphaToCoverage: true, fog: true, blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor,
    uniforms: { ...THREE.UniformsUtils.clone(THREE.UniformsLib.fog), ...ENVU(), uLed: U.led, ...vida, ...som.u, tF: { value: folha }, uCor: { value: new THREE.Color(...cor) }, uMol: chuva },
    vertexShader: `#include <common>
#include <fog_pars_vertex>
#define gl_FragCoord vec4(.5)
attribute vec3 color,_tg; ${V_PARS(nome)}
varying vec2 vU; varying vec3 vN,vT,vV,vC,vSol,vPos,vCeu;
${LAMP}${LEDG}${PERTO}
void main(){ vU=uv; vC=color; vec3 q=pPos(position); vec3 n=normalize(mat3(modelMatrix)*pNor(normal,position)); vec4 w=modelMatrix*vec4(q,1.); vec3 V=normalize(cameraPosition-w.xyz); vN=n; vT=normalize(mat3(modelMatrix)*(uCab*_tg)); vV=cameraPosition-w.xyz; vec3 nl=dot(n,V)<0.?-n:n;
  vSol=uSunCol*uDay*sunShadow(w.xyz,nl)*sombraPerto(w.xyz,nl); vec3 l0=luzes(w.xyz,nl,0.),lp=lampLight(w.xyz,nl); vPos=l0;
  vec3 am=ambiente(w.xyz,normalize(nl+vec3(0.,.25,0.))); am=mix(am,vec3(dot(am,vec3(.333)))*vec3(1.08,1.,.90),.75); vCeu=am; vPos=max(vPos,lp*.8)+vitrineLight(w.xyz,nl)+ledLight(w.xyz,nl);
  vec4 mvPosition=viewMatrix*w; gl_Position=projectionMatrix*mvPosition;
#include <fog_vertex>
}`,
    fragmentShader: `#include <common>
#include <fog_pars_fragment>
uniform sampler2D tF; uniform vec3 uCor,uSunDir; uniform float uMol,uDay; varying vec2 vU; varying vec3 vN,vT,vV,vC,vSol,vPos,vCeu;
void main(){ vec4 t=texture2D(tF,vU); vec2 gx=dFdx(vU)*2048.,gy=dFdy(vU)*2048.; float mip=max(0.,.5*log2(max(max(dot(gx,gx),dot(gy,gy)),1e-6))),al=t.a*(1.+mip*.22);
  float a=mix(clamp((al-.42)/max(fwidth(al),.06)+.5,0.,1.),clamp(t.a*${pelo ? '1.7' : '1.5'},0.,1.),smoothstep(.2,1.8,mip)); if(a<.04) discard;
  vec3 N=normalize(vN),T=normalize(vT),V=normalize(vV); float cil=step(.99,vU.x),u=vU.x*2048.,fu=1.-smoothstep(.5,1.6,abs(gx.x)+abs(gy.x)-2.),h1=fract(sin(floor(u/2.6)*12.9898)*43758.5453),h2=fract(sin(floor(u/17.)*78.233)*24634.6345),s=(h1-.5)*fu+(h2-.5)*.8,ft=mix(1.,.35+1.3*h1,fu)*(.6+.8*h2),rz=smoothstep(0.,.30,vU.y),o=mix(.45,1.,rz);
  vec3 c=uCor*vC*(.35+t.r)*(.80+.40*mix(.5,h1,fu))*(.82+.36*h2)*mix(${pelo ? '.85' : '.58'},1.,rz)*mix(1.,.62,uMol); c*=mix(1.,.30,cil);
  vec3 L=uSunDir,H=normalize(L+V); float nl=dot(N,L),tl=dot(T,L),sL=sqrt(max(1.-tl*tl,0.)),at=smoothstep(-.18,.40,nl)*o*(1.-cil);
  float qa=dot(normalize(T+N*(.11+s*.30)),H),qb=dot(normalize(T-N*(.17-s*.42)),H),F=.045+.5*pow(1.-clamp(dot(V,H),0.,1.),5.); vec3 rc=sqrt(max(c,vec3(0.)));
  vec3 e=vSol*.7*(c*smoothstep(-.55,.95,nl)*sL*.62+at*ft*(pow(max(0.,1.-qa*qa),mix(70.,130.,uMol))*F*mix(.62,3.2,uMol)+pow(max(0.,1.-qb*qb),mix(12.,30.,uMol))*rc*.12)+(1.-cil)*rc*c*pow(clamp(dot(-L,V),0.,1.),6.)*1.1*sL);
  vec3 Hc=normalize(V+vec3(0.,1.,0.)); float qc=dot(normalize(T+N*.12),Hc),br=pow(max(0.,1.-qc*qc),22.); e+=c*(vPos*.36+vCeu*mix(.7,1.,uDay)*.85*o)+(vCeu*(.010+.15*rc)*.30*o+vPos*(.02+.25*rc)*mix(.30,.9,uMol)*o)*br*(1.-cil);
  gl_FragColor=vec4(max(e,vec3(0.)),a);
#include <fog_fragment>
}` }); return m; }
