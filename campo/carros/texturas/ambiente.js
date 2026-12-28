// Rua inventada, desenhada em shader, só para as páginas de teste: céu com nuvem, sol, prédios com janela, árvores, asfalto. Serve de reflexo.
import * as THREE from 'three';
export function criaAmbiente(renderer, { noite = false, w = 2048 } = {}) {
  const m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { uNoite: { value: noite ? 1 : 0 } }, vertexShader: 'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',
    fragmentShader: /* glsl */`varying vec2 v; uniform float uNoite; 
    float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
    float n(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
    float fb(vec2 p){ float a=.5,s=0.; for(int i=0;i<6;i++){ s+=a*n(p); p=p*2.03+17.; a*=.5; } return s; }
    void main(){ float az=v.x*6.2831853, el=(v.y-.5)*3.14159265; vec3 d=vec3(cos(az)*cos(el),sin(el),sin(az)*cos(el)); vec3 c; float dia=1.-uNoite;
      vec3 sol=normalize(vec3(.55,.62,.42)); 
      if(d.y>0.){ vec3 ceu=mix(vec3(.85,.98,1.15),vec3(.13,.27,.62),pow(d.y,.55)); vec2 q=d.xz/(d.y+.14); float f=smoothstep(.46,.78,fb(q*1.35+3.)); ceu=mix(ceu,vec3(1.55,1.52,1.48)*(.62+.5*fb(q*2.6)),f*.9);
        float s=max(dot(d,sol),0.); ceu+=vec3(1.,.90,.72)*(pow(s,900.)*90.*(1.-f*.4)+pow(s,24.)*.8); c=mix(vec3(.028,.022,.026)+.03*f*vec3(1.,.6,.35),ceu,dia); }
      else { float t=min(1.6/max(-d.y,.004),220.); vec2 p=d.xz*t; float rua=smoothstep(5.2,5.0,abs(p.y)); vec3 as=vec3(.105,.105,.11)*(.8+.4*fb(p*3.)); as=mix(as,vec3(.62),step(abs(p.y),.07)*step(fract(p.x*.16),.5)); vec3 ca=vec3(.36,.35,.33)*(.82+.3*step(.5,fract(p.x*.7))*step(.5,fract(p.y*.7))); c=mix(ca,as,rua)*mix(.05,1.,dia); }
      // prédios dos dois lados da rua (planos z = +-14 m) e no fim dela
      float lado=sign(d.z); float t=14./max(abs(d.z),.0001); vec3 p=d*t; float bl=floor(p.x/13.+lado*7.); float al=9.+34.*h(vec2(bl,lado+3.)); 
      if(abs(p.x)<170. && p.y+1.6<al && p.y>-1.6){ float y=p.y+1.6; vec3 b=mix(vec3(.50,.47,.42),vec3(.24,.25,.27),h(vec2(bl,9.)))*(.72+.4*h(vec2(bl,1.))); float ilum=mix(.35,1.,step(0.,-lado)); b*=ilum; vec2 g=vec2(fract(p.x/13.*5.),fract(y/3.1)); float jan=step(.16,g.x)*step(g.x,.84)*step(.30,g.y)*step(g.y,.86); vec2 id=floor(vec2(p.x/13.*5.,y/3.1)); 
        vec3 vj=mix(vec3(.05,.06,.075),vec3(.42,.52,.66),pow(h(id+bl),2.)); vj=mix(step(.72,h(id+bl*3.))*vec3(1.6,1.05,.55),vj,dia); b=mix(b*mix(.045,1.,dia),vj,jan); if(y<3.4) b=mix(vec3(.9,.72,.42)*step(.4,h(vec2(floor(p.x/4.),1.)))*1.6,vec3(.16,.15,.15),dia)*(.6+.6*h(vec2(floor(p.x/4.),4.))); c=mix(b,vec3(.80,.86,.95)*mix(.04,1.,dia),1.-exp(-t/1100.)); }
      // copas
      float ta=7.5/max(abs(d.z),.0001); vec3 a=d*ta; float k=fb(vec2(a.x*.55,a.y*.55)+lado*9.); if(abs(a.x)<70. && a.y>2.0 && a.y<6.6 && k*smoothstep(2.0,3.2,a.y)*smoothstep(6.6,5.,a.y)>.40+.10*sin(a.x*.55)) c=vec3(.055,.085,.030)*(.5+1.7*n(a.xy*7.))*mix(.12,1.,dia);
      // postes de luz à noite e faixas de vitrine
      if(uNoite>.5){ for(int i=-4;i<5;i++){ vec3 l=normalize(vec3(float(i)*11.+3.,7.,5.5)); vec3 l2=normalize(vec3(float(i)*11.-2.,7.,-5.5)); c+=vec3(1.,.72,.38)*(smoothstep(.99985,.99995,dot(d,l))+smoothstep(.99985,.99995,dot(d,l2)))*60.; } }
      gl_FragColor=vec4(c,1.); }` });
  const rt = new THREE.WebGLRenderTarget(w, w / 2, { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.RepeatWrapping }), c = new THREE.Camera(), s = new THREE.Scene(); const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; s.add(q);
  const tm = renderer.toneMapping; renderer.toneMapping = THREE.NoToneMapping; renderer.setRenderTarget(rt); renderer.render(s, c); renderer.setRenderTarget(null); renderer.toneMapping = tm;
  rt.texture.mapping = THREE.EquirectangularReflectionMapping; rt.texture.image = { width: w, height: w / 2 }; const g = new THREE.PMREMGenerator(renderer), env = g.fromEquirectangular(rt.texture).texture; return { env, fundo: rt.texture, sol: new THREE.Vector3(.55, .62, .42).normalize() };
}
