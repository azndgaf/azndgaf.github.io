// Rua inventada, desenhada em shader, só para as páginas de teste. Três luzes: 'sol', 'noite' (poste de LED e vitrine) e 'chuva' (dia fechado, chão molhado); 'noite_chuva' junta as duas.
import * as THREE from 'three';
export const POSTES = [[3, 7, 5.5], [-8, 7, 5.5], [-2, 7, -5.5], [9, 7, -5.5]];
export function criaAmbiente(renderer, { luz = 'sol', noite = false, w = 2048 } = {}) {
  if (noite) luz = 'noite'; const N = /noite/.test(luz) ? 1 : 0, C = /chuva/.test(luz) ? 1 : 0;
  const m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { uN: { value: N }, uC: { value: C } }, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: /* glsl */`varying vec2 v; uniform float uN, uC;
    float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
    float fb(vec2 p){ float a=.5,s=0.; for(int i=0;i<6;i++){ s+=a*n(p); p=p*2.03+17.; a*=.5; } return s; }
    vec3 cena(vec3 d){ float dia=1.-uN, y0=max(d.y,0.); vec3 sol=normalize(vec3(.55,.62,.42)); vec2 q=d.xz/(y0+.14); float f=smoothstep(.46,.78,fb(q*1.35+3.));
      vec3 azul=mix(vec3(.85,.98,1.15),vec3(.13,.27,.62),pow(y0,.55)); azul=mix(azul,vec3(1.55,1.52,1.48)*(.62+.5*fb(q*2.6)),f*.9); float s=max(dot(d,sol),0.); azul+=vec3(1.,.90,.72)*(pow(s,900.)*90.*(1.-f*.4)+pow(s,24.)*.8);
      vec3 cinza=mix(vec3(.60,.64,.68),vec3(.95,.98,1.02),pow(y0,.6))*(.70+.55*fb(q*.8+9.)); vec3 c=mix(azul,cinza,uC); vec3 neb=vec3(.030,.024,.026)*(1.+1.3*uC); c=mix(neb*(.6+.8*fb(q*.7))*mix(1.6,.6,y0),c,dia);
      float lado=sign(d.z), t=14./max(abs(d.z),.0001); vec3 p=d*t; float bl=floor(p.x/13.+lado*7.), al=9.+34.*h(vec2(bl,lado+3.)), y=p.y+1.6;
      if(abs(p.x)<170. && y<al && y>0.){ vec3 b=mix(vec3(.50,.47,.42),vec3(.24,.25,.27),h(vec2(bl,9.)))*(.72+.4*h(vec2(bl,1.)))*mix(.85+.2*n(p.xy*.6),1.,.5); b*=mix(mix(.35,1.,step(0.,-lado)),.62,uC); vec2 g=vec2(fract(p.x/13.*5.),fract(y/3.1)); float jan=step(.16,g.x)*step(g.x,.84)*step(.30,g.y)*step(g.y,.86); vec2 id=floor(vec2(p.x/13.*5.,y/3.1)); float r=h(id+bl*3.);
        vec3 vj=mix(vec3(.05,.06,.075),mix(vec3(.42,.52,.66),vec3(.55,.58,.60),uC),pow(h(id+bl),2.)); vec3 vn=step(.70,r)*mix(vec3(.62,.40,.20),vec3(.42,.50,.56),step(.9,r))*(.25+.75*n(p.xy*2.3))*(.5+h(id*1.7)); b=mix(b*mix(.030,1.,dia),mix(vn,vj,dia),jan);
        if(y<3.6){ float lj=floor(p.x/4.), a=h(vec2(lj,4.)); vec2 e=vec2(fract(p.x/4.),y/3.6); float vit=step(.06,e.x)*step(e.x,.94)*step(.10,e.y)*step(e.y,.74); vec3 dentro=mix(vec3(1.05,.78,.48),vec3(.70,.86,.98),step(.55,a))*(.35+.9*n(p.xy*vec2(1.7,2.6)+lj))*step(.38,h(vec2(lj,1.)))*.85; float let=step(.80,e.y)*step(e.y,.93)*step(.2,e.x)*step(e.x,.8); vec3 cl=mix(vec3(.9,.18,.08),vec3(.15,.55,.75),h(vec2(lj,8.)))*step(.45,a)*1.3; vec3 dn=vec3(.012)+dentro*vit+cl*let*step(.4,n(vec2(p.x*5.,1.))); b=mix(dn,mix(vec3(.20,.19,.18),vec3(.055,.06,.07),vit)*(.7+.6*a)*mix(1.,.8,uC),dia); }
        float nev=1.-exp(-t/mix(1100.,260.,uC)); c=mix(b,mix(neb*2.,mix(vec3(.80,.86,.95),vec3(.74,.77,.80),uC),dia),nev); }
      float ta=7.5/max(abs(d.z),.0001); vec3 a=d*ta; float k=fb(vec2(a.x*.55,a.y*.55)+lado*9.); if(abs(a.x)<70. && a.y>2.0 && a.y<6.6 && k*smoothstep(2.0,3.2,a.y)*smoothstep(6.6,5.,a.y)>.40+.10*sin(a.x*.55)) c=vec3(.055,.085,.030)*(.5+1.7*n(a.xy*7.))*mix(.10,mix(1.,.7,uC),dia);
      if(uN>.5){ for(int i=-4;i<5;i++) for(int j=0;j<2;j++){ vec3 lp=vec3(float(i)*11.+(j==0?3.:-2.),7.,j==0?5.5:-5.5); vec3 l=normalize(lp); float D=length(lp); vec3 e=(d*D/max(dot(d,l),.001)-lp); if(dot(d,l)<.9) continue; float ret=smoothstep(.40,.34,abs(e.x))*smoothstep(.17,.13,length(e.yz)*1.); float hz=exp(-length(e)*mix(3.2,1.3,uC)); c+=vec3(1.,.86,.66)*(ret*34.+hz*mix(.35,.9,uC)); } }
      return c; }
    void main(){ float az=v.x*6.2831853, el=(v.y-.5)*3.14159265; vec3 d=vec3(cos(az)*cos(el),sin(el),sin(az)*cos(el)), c; float dia=1.-uN;
      if(d.y>=0.) c=cena(d); else { float t=min(1.2/max(-d.y,.004),220.); vec2 p=d.xz*t; float rua=smoothstep(5.2,5.0,abs(p.y)); vec3 as=vec3(.085,.085,.09)*(.7+.6*fb(p*3.)); as=mix(as,vec3(.55),step(abs(p.y),.07)*step(fract(p.x*.16),.5)); vec3 ca=vec3(.36,.35,.33)*(.82+.3*step(.5,fract(p.x*.7))*step(.5,fract(p.y*.7))); c=mix(ca,as,rua); vec3 ilu=mix(vec3(1.),vec3(.62),uC); if(uN>.5){ ilu=vec3(.012); for(int i=-3;i<4;i++) for(int j=0;j<2;j++){ vec2 q=p-vec2(float(i)*11.+(j==0?3.:-2.),j==0?5.5:-5.5); ilu+=vec3(1.,.86,.66)*.30/pow(1.+dot(q,q)/49.,2.); } } c*=ilu*mix(1.,.5,uC);
        if(uC>.5){ float F=.03+.97*pow(1.-min(-d.y,1.),5.); vec2 o=(vec2(n(p*9.),n(p*9.+31.))-.5)*.05; vec3 r=normalize(vec3(d.x+o.x,-d.y,d.z+o.y)); float poca=smoothstep(.42,.62,fb(p*.7+3.)); vec3 R=vec3(0.); for(int i=0;i<5;i++) R+=cena(normalize(r+vec3(0.,float(i-2)*.035*(1.2-poca),0.)))*.2; c+=min(R,vec3(6.))*F*mix(.45,1.,poca); } }
      gl_FragColor=vec4(c,1.); }` });
  const rt = new THREE.WebGLRenderTarget(w, w / 2, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.RepeatWrapping }), c = new THREE.Camera(), s = new THREE.Scene(), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; s.add(q);
  const tm = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; renderer.setRenderTarget(rt); renderer.render(s, c); renderer.setRenderTarget(null); renderer.toneMapping = tm;
  rt.texture.mapping = THREE.EquirectangularReflectionMapping; rt.texture.image = { width: w, height: w / 2 }; const g = new THREE.PMREMGenerator(renderer), env = g.fromEquirectangular(rt.texture).texture;
  const luzes = new THREE.Group(), dir = new THREE.DirectionalLight(N ? 0xffe2b8 : 0xfff0dc, N ? 0 : C ? .15 : 3.2); dir.position.set(.55, .62, .42).normalize().multiplyScalar(8); luzes.add(dir); luzes.sol = dir;
  if (N) POSTES.forEach((p, i) => { const l = new THREE.SpotLight(0xffe0b8, 135, 40, 1.15, .7, 2); l.position.set(...p); l.target.position.set(p[0], 0, p[2] * .4); l.castShadow = i === 0; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.0004; l.shadow.normalBias = .02; luzes.add(l, l.target); });
  return { env, fundo: rt.texture, sol: new THREE.Vector3(.55, .62, .42).normalize(), luzes, exposicao: N ? 1.15 : C ? .95 : .72 };
}
