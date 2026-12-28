// Água de chuva em lataria e vidro, em GLSL, dividida entre pintura.js e vidro.js.
// Gotas paradas que crescem, encostam uma na outra e somem quando pesam; filetes que descem aos trancos, deixam rastro molhado e gotinhas para trás.
// Entrada em metros no espaço do carro (y para cima). Saída: xyz = inclinação da água no espaço do carro, w = quanto há de gota.
import { SEGURO } from './limpo.js?v=67';
export const AGUA = SEGURO + /* glsl */`
uniform float uChuva, uTempo, uVento;
float agH(vec2 p){ vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973)); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
vec3 agH3(vec2 p){ vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973)); q+=dot(q,q.yxz+33.33); return fract((q.xxy+q.yzz)*q.zyx); }
// gotas paradas: devolve gradiente (xy) e máscara (z). c = lado da célula em m
vec3 agGota(vec2 p, float c, float dens, float sem){
  vec2 g=p/c, id=floor(g); vec3 o=vec3(0.); float hm=0.;
  for(int j=-1;j<=1;j++) for(int i=-1;i<=1;i++){ vec2 k=id+vec2(i,j); vec3 r=agH3(k+sem); if(r.z>dens) continue;
    float vida=fract(uTempo*(.018+.03*r.x)+r.y*7.), R=(.16+.30*r.x*r.x)*smoothstep(0.,.55,vida)*smoothstep(1.,.985,vida);
    vec2 d=g-k-.5-(r.xy-.5)*.62; float an=atan(d.y,d.x+(d.x==0.?1e-6:0.)); d.y*=.88; float q=length(d)/max(R*(1.+.13*sin(an*2.+r.y*20.)+.07*sin(an*3.+r.x*31.)),.001);
    if(q<1.){ float h=(1.-q*q)*R; if(h>hm){ hm=h; o=vec3(d/max(length(d),1e-4)*pOk(q,1.6)*1.15, smoothstep(1.,.86,q)); } } }
  return o; }
// filetes: x atravessa, y sobe. Devolve gradiente, máscara de gota; rastro em 'ra' (água fina que lava a poeira)
vec3 agFilete(vec2 p, float larg, float dens, float sem, inout float ra){
  float col=floor(p.x/larg); vec3 r=agH3(vec2(col,sem)); vec3 o=vec3(0.); if(r.z>dens) return o;
  float comp=.55+.5*r.x, v=.05+.10*r.y, t=uTempo*v/comp+r.x*9., ci=floor(t); float f=fract(t); float a=f+.055*sin(f*25.+r.y*9.)+.03*sin(f*61.); // desce aos trancos
  float yc=mod(p.y+r.y*3.,comp), y0=comp*(1.-a); float tor=sin(p.y*23.+r.x*40.)*.16+sin(p.y*61.+r.y*17.)*.07; float x=(fract(p.x/larg)-.5-tor-(r.y-.5)*.25)*larg; float dy=yc-y0;
  float R=.0030+.0016*r.x; vec2 d=vec2(x,dy>0.?dy*.45:dy*1.05); float q=length(d)/R; if(q<1.) o=vec3(d/max(length(d),1e-5)*pOk(q,1.5)*1.25, smoothstep(1.,.82,q));
  float atras=smoothstep(0.,.01,dy)*smoothstep(.42,.05,dy); float lr=R*mix(.70,.30,smoothstep(0.,.3,dy)); ra=max(ra,atras*smoothstep(lr*2.6,lr*.8,abs(x)));
  float qx=x/lr; if(abs(qx)<1. && o.z<.05 && dy>0.) { float qb=smoothstep(.0,.16,dy); float cont=smoothstep(.55,.75,sin(yc*330.+r.x*50.)*.5+.5); float m=mix(1.,cont,qb)*smoothstep(.42,.25,dy); o=max(o.z,m*.9)>o.z?vec3(vec2(qx*abs(qx)*.9,0.)*m, m*smoothstep(1.,.75,abs(qx))*.9):o; }
  return o; }
vec4 agua(vec3 p, vec3 n, float px, out float lavado, out float filme){
  lavado=0.; filme=uChuva; if(uChuva<=.001) return vec4(0.); float cima=smoothstep(.55,.88,n.y), lado=1.-cima; vec3 o=vec3(0.); float m=0.;
  float perto=1.-smoothstep(.0016,.0050,px); if(perto<=0.) return vec4(0.); vec3 w=abs(n); 
  if(cima>.01){ vec2 q=p.xz; vec3 a=agGota(q,.0125,.62*uChuva,3.), b=agGota(q+.37,.0058,.80*uChuva,11.); vec3 c=a.z>.02?a:b; o+=vec3(c.x,0.,c.y)*cima; m+=c.z*cima; }
  if(lado>.01){ bool zf=w.z>w.x; vec2 q=zf?p.xy:vec2(p.z+7.3,p.y); q.x+=q.y*0.; float ra=0.; 
    vec3 a=agFilete(q,.046,.70*uChuva,1.,ra), b=agFilete(q+vec2(.021,.33),.031,.55*uChuva,5.,ra); vec3 c=a.z>b.z?a:b; if(c.z<.05){ vec3 g=agGota(q,.0088,.60*uChuva*(1.-ra),21.); vec3 g2=agGota(q+.19,.0044,.70*uChuva*(1.-ra),29.); c=g.z>.02?g:g2; }
    lavado=ra*lado; o+=(zf?vec3(c.xy,0.):vec3(0.,c.y,c.x))*lado; m+=c.z*lado; }
  return vec4(o,m)*perto; }
`;
/** Uniforms divididos: ande com agua.uTempo.value += dt e mude agua.uChuva.value (0 a 1) uma vez para todos os carros. */
export const agua = { uChuva: { value: 0 }, uTempo: { value: 40 }, uVento: { value: 0 } };
