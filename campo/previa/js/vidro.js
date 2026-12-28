// Vidro, lente de farol e lanterna. Resolve três coisas que o material pronto não faz:
// 1) o reflexo não some junto com a transparência (mistura pré-multiplicada); 2) a luz atravessa mais vidro no ângulo raso (absorção pela espessura);
// 3) a face de dentro também reflete, um pouco deslocada (reflexo duplo), e a beira cortada aparece verde.
import * as THREE from 'three';
import { AGUA, agua } from './agua.js?v=66';
import { SEGURO } from './limpo.js?v=66';
const L = (r, g, b) => new THREE.Color().setRGB(r, g, b, THREE.LinearSRGBColorSpace);
/**
 * criaVidro({ esp, absorve, fume, borda, duplo, prisma, prismaM, amarelo, textAmarelo, metrosAmarelo, cor, brilho })
 * esp: espessura em m. absorve: [r,g,b] por metro (vidro sodo-cálcico: vermelho some primeiro, sobra verde). fume: 0 a 1.
 * prisma: textura de normal do relevo de dentro da lente (triplanar, prismaM metros por repetição).
 * lampadas: até 6 vec4 (x,y,z no carro, força) que acendem a lente por trás (lanterna).
 */
export function criaVidro(o = {}) {
  const T = { esp: .004, absorve: [68, 28, 40], fume: 0, borda: 1, duplo: .55, forcaPrisma: .8, prismaM: .08, amarelo: 0, metrosAmarelo: .25, tinta: 0, sujo: .0, ...o };
  const m = new THREE.MeshPhysicalMaterial({ color: 0x000000, roughness: .02, metalness: 0, ior: 1.52, transparent: true, depthWrite: false, side: o.side ?? THREE.DoubleSide, envMapIntensity: 1 });
  m.blending = THREE.CustomBlending; m.blendSrc = THREE.OneFactor; m.blendDst = THREE.OneMinusSrcAlphaFactor; m.blendSrcAlpha = THREE.OneFactor; m.blendDstAlpha = THREE.OneMinusSrcAlphaFactor;
  const F = (v) => ({ value: v }), u = { uPeca: F(new THREE.Matrix4()), uEsp: F(T.esp), uAbs: F(new THREE.Vector3(...T.absorve)), uFume: F(T.fume), uBordaV: F(T.borda), uDuplo: F(T.duplo), uTinta: F(T.cor || L(1, 1, 1)), uTintaQ: F(T.tinta), tPrisma: F(T.prisma || null), uPrisma: F(T.forcaPrisma), uPrismaM: F(1 / T.prismaM), tAm: F(T.textAmarelo || null), uAm: F(T.amarelo), uAmM: F(1 / T.metrosAmarelo), uLamp: F(Array.from({ length: 6 }, () => new THREE.Vector4(0, -9, 0, 0))), uLuz: F(L(0, 0, 0)), uSujo: F(T.sujo), tMa: F(T.poeira || null), ...agua };
  if (T.prisma) m.defines.VI_PRISMA = ''; if (T.textAmarelo) m.defines.VI_AM = ''; if (T.poeira) m.defines.VI_POEIRA = ''; m.userData._vidro = u; ligaVidro(m, u); return m;
}
function ligaVidro(m, u) {
  m.onBeforeCompile = (s) => { s.vertexShader = SEGURO + s.vertexShader; s.fragmentShader = SEGURO + s.fragmentShader; Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vVi, vViN; uniform mat4 uPeca; \n#ifdef VI_BORDA\nattribute float borda;\n#endif\nvarying float vViB;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvVi=(uPeca*vec4(position,1.)).xyz; vViN=nOk(mat3(uPeca)*normal); vViB=1.;\n#ifdef VI_BORDA\nvViB=borda;\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + AGUA + /* glsl */`
      varying vec3 vVi, vViN; varying float vViB; uniform mat3 normalMatrix; uniform float uEsp, uFume, uBordaV, uDuplo, uTintaQ, uPrisma, uPrismaM, uAm, uAmM, uSujo; uniform vec3 uAbs, uTinta, uLuz; uniform vec4 uLamp[6]; uniform sampler2D tPrisma, tAm, tMa;
      vec3 viPeso(vec3 n){ n=pOk(abs(n),vec3(6.)); return n/max(n.x+n.y+n.z,1e-6); }
      vec3 viN(sampler2D t, vec3 p, vec3 w){ vec2 a=texture2D(t,p.zy).rg*2.-1., b=texture2D(t,p.xz).rg*2.-1., c=texture2D(t,p.xy).rg*2.-1.; vec3 o=vec3(0.,a.y,a.x)*w.x+vec3(b.x,0.,b.y)*w.y+vec3(c.xy,0.)*w.z; return nOk(normalMatrix*o+1e-6)*length(o); }
      vec3 viT(sampler2D t, vec3 p, vec3 w){ return texture2D(t,p.zy).rgb*w.x+texture2D(t,p.xz).rgb*w.y+texture2D(t,p.xy).rgb*w.z; }
      float viF(float c, float f0){ return f0+(1.-f0)*pOk(1.-clamp(c,0.,1.),5.); }`)
      .replace('#include <envmap_physical_pars_fragment>', `#include <envmap_physical_pars_fragment>
      vec3 viAmb(vec3 d, float r){
        #if defined( USE_ENVMAP ) && defined( ENVMAP_TYPE_CUBE_UV )
          return textureCubeUV( envMap, inverseTransformDirection( d, viewMatrix ), r ).rgb * envMapIntensity;
        #else
          return vec3(0.);
        #endif
      }
`)
      .replace('#include <opaque_fragment>', /* glsl */`{
        vec3 V=nOk(vViewPosition), N0=nOk(normal), w=viPeso(nOk(vViN)); float px=length(fwidth(vVi)); float lav, fil; vec4 ag=agua(vVi, nOk(vViN)*faceDirection, px, lav, fil);
        vec3 Nf=N0; if(ag.w>.001) Nf=nOk(N0+nOk(normalMatrix*ag.xyz+1e-6)*length(ag.xyz)*faceDirection);
        float c0=clamp(dot(N0,V),0.,1.), c1=clamp(dot(Nf,V),.0,1.), Fr=viF(c1,.043);
        // face de fora; sol e postes já vêm nas luzes diretas do material
        vec3 spec=reflectedLight.directSpecular*(1.-ag.w*.5); float rug=.02+.10*uChuva*smoothstep(.0016,.0050,px);
        float cost=rOk(1.-(1.-c0*c0)/2.31), cam=uEsp/cost; vec3 Tr=exp(-uAbs*cam)*(1.-uFume*(1.-.0)); 
        // face de dentro: normal um fio diferente (o vidro nunca é perfeitamente paralelo), volta tingida
        vec3 Ni=N0+vec3(.0065,-.0090,0.)*(1.-c0*.5); vec3 pr=vec3(0.); float fac=1.;
        #ifdef VI_PRISMA
          { vec3 q=vVi*uPrismaM; pr=viN(tPrisma,q,w); fac=1.-smoothstep(.0012,.0055,px); Ni=nOk(N0+pr*uPrisma*mix(.45,1.,fac)); }
        #endif
        Ni=nOk(Ni); float Fi=viF(clamp(dot(Ni,V),0.,1.),.043);
        spec+=viAmb(reflect(-V,Nf),rug)*Fr; spec+=viAmb(reflect(-V,Ni),.03+.16*(1.-fac))*Fi*(1.-Fr)*(1.-Fr)*Tr*Tr*uDuplo;
        vec3 corpo=vec3(0.); float al=1.-dot(Tr,vec3(.25,.5,.25))*(1.-Fr)*(1.-Fi*.8);
        vec3 difusa=(irradianceDifusa());
        // tinta própria da lente (lanterna): a massa vermelha espalha luz e o relevo de trás devolve o ambiente em pedacinhos
        if(uTintaQ>0.){ vec3 q=uTinta; float gomo=1.;
          #ifdef VI_PRISMA
            gomo=.62+.75*pOk(clamp(dot(Ni,V),0.,1.),3.);
          #endif
          corpo+=q*difusa*.30; corpo+=viAmb(refract(-V,Ni,1./1.58)*vec3(1.,1.,-1.),.18)*q*.55*gomo*(1.-Fr); al=mix(al,1.,uTintaQ); }
        // lâmpada por trás: ponto quente perto do bulbo, resto do bloco aceso pelo relevo; nunca passa do branco
        if(uLuz.r+uLuz.g+uLuz.b>0.){ float e=0., b=0.; for(int i=0;i<6;i++){ float d=length((vVi-uLamp[i].xyz)*vec3(1.,1.,.55)); e+=uLamp[i].w*exp(-d*d/.0011); b+=uLamp[i].w*exp(-d/.058); }
          float g=1.;
          #ifdef VI_PRISMA
            g=mix(1.,.30+1.45*pOk(clamp(dot(nOk(N0+pr*1.5),V),0.,1.),4.),mix(.35,1.,fac));
          #endif
          vec3 z=uLuz*(b*.85*g+e*1.1*g+.05*uTintaQ)*mix(.6,1.,uTintaQ); corpo+=z+vec3(.55,.20,.09)*uLuz.r*e*.45*g*uTintaQ; al=max(al,clamp((b+e)*.8,0.,1.)*uTintaQ); }
        #ifdef VI_AM
          if(uAm>0.){ vec3 a=viT(tAm,vVi*uAmM,w); float topo=mix(.45,1.,smoothstep(-.3,.9,nOk(vViN).y)); float k=uAm*topo*(.55+.75*(1.-a.b)); vec3 cz=pOk(a,vec3(1.6)); corpo+=cz*difusa*k*.85; al=mix(al,1.,k*.62); spec*=1.-.55*k; }
        #endif
        #ifdef VI_POEIRA
          if(uSujo>0.){ vec3 ma=viT(tMa,vVi,w), mb=viT(tMa,vVi/.31+.2,w); float k=uSujo*(1.-lav*.9)*(1.-.6*uChuva)*smoothstep(.1,.9,ma.g*.6+mb.g*.4)*mix(.35,1.,1.-smoothstep(.0,.05,vViB)); corpo+=vec3(.32,.28,.23)*difusa*k*.8; al=mix(al,1.,k*.55); spec*=1.-.7*k; }
        #endif
        // beira cortada: a luz corre por dentro do vidro e sai verde
        float bd=uBordaV*(1.-smoothstep(uEsp*.12,uEsp*.45,vViB)); float bs=uBordaV*(1.-smoothstep(uEsp*.4,uEsp*1.6,vViB))*.18; 
        { float gr=length(vec2(dFdx(vViB),dFdy(vViB)))/max(px,1e-6); float k=smoothstep(.12,.40,gr); bd*=k; bs*=k; } // triângulo inteiro na beira não vira vidro verde
        if(bd+bs>0.){ vec3 vd=vec3(.045,.135,.105); corpo+=vd*(difusa*.9+viAmb(-V,.6)*.5)*max(bd,bs*.5); al=mix(al,.93,bd); spec*=1.-.4*bd; }
        // gota: lente que mostra a rua de cabeça para baixo
        if(ag.w>.01){ vec3 rf=refract(-V,Nf,1./1.33); rf=nOk(rf+(-Nf)*.55*(1.-c1)); vec3 g=viAmb(vec3(rf.x,-rf.y,rf.z),.10)*.64; corpo=mix(corpo,g*(.55+.45*c1),ag.w*.78); al=mix(al,.86,ag.w*.85); }
        outgoingLight=corpo+spec; diffuseColor.a=clamp(al,0.,1.); }
        #include <opaque_fragment>`)
      .replace('void main() {', `vec3 _irr; vec3 irradianceDifusa(){ return _irr; }\nvoid main() {`)
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n_irr=RECIPROCAL_PI*getIBLIrradiance(geometryNormal);\n#if NUM_DIR_LIGHTS > 0\n_irr+=directionalLights[0].color*max(dot(geometryNormal,directionalLights[0].direction),0.)*RECIPROCAL_PI;\n#endif');
  }; m.customProgramCacheKey = () => 'vidro2' + Object.keys(m.defines).join('');
}
/** Uma cópia por peça, com a posição de repouso dela no carro; os controles seguem juntos. */
export function vidroDaPeca(m, matriz, extra = {}, temBorda = false) { const ud = m.userData; m.userData = {}; const c = m.clone(); m.userData = ud; c.name = m.name; c.defines = { ...m.defines }; if (temBorda) c.defines.VI_BORDA = ''; const u = { ...ud._vidro, uPeca: { value: matriz }, ...extra }; c.userData = { _vidro: u }; ligaVidro(c, u); return c; }
/** Refletor de farol aceso: facetas que brilham mais no fundo da concha, com queda até a boca. fase = 0 apagado, 1 aceso. Usa o UV do revolve (v = da boca ao fundo). */
export function criaRefletor(o = {}) {
  const m = new THREE.MeshPhysicalMaterial({ color: L(.90, .91, .93), metalness: 1, roughness: .10, side: THREE.DoubleSide }), u = { uPeca: { value: new THREE.Matrix4() }, uFoco: { value: Array.from({ length: 6 }, () => new THREE.Vector4(0, -9, 0, 0)) }, uCorL: { value: o.cor || L(1, .86, .66) } }; m.userData._ref = u; ligaRef(m, u); return m;
}
function ligaRef(m, u) { m.onBeforeCompile = (s) => { s.vertexShader = SEGURO + s.vertexShader; s.fragmentShader = SEGURO + s.fragmentShader; Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vRf; varying vec3 vRp; uniform mat4 uPeca;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRf=uv; vRp=(uPeca*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vRf; varying vec3 vRp; uniform vec4 uFoco[6]; uniform vec3 uCorL;')
      .replace('#include <normal_fragment_maps>', '{ vec2 q=vec2(vRf.x*28.,vRf.y*5.); vec2 f=fract(q)-.5; vec3 t=nOk(dFdx(vViewPosition)*dFdy(vRf.y)-dFdy(vViewPosition)*dFdx(vRf.y)+1e-9); float px=max(fwidth(q.x),fwidth(q.y)); float k=1.-smoothstep(.25,.8,px); normal=nOk(normal+t*f.x*.22*k+cross(normal,t)*f.y*.16*k); }')
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nfloat aceso=0.; for(int i=0;i<6;i++) aceso=max(aceso, uFoco[i].w*(1.-smoothstep(.085,.105,length(vRp-uFoco[i].xyz)))); if(aceso>0.){ vec3 V=nOk(vViewPosition); float fr=pOk(clamp(dot(normal,V),0.,1.),2.); float a=fract(vRf.x*28.); float fac=.55+.6*smoothstep(.0,.5,a)*smoothstep(1.,.5,a); float fundo=smoothstep(.0,1.,vRf.y); totalEmissiveRadiance+=uCorL*aceso*(.16+1.15*fundo*fundo)*fac*mix(.30,1.,fr); }'); }; m.defines = { ...m.defines, USE_UV: '' }; m.customProgramCacheKey = () => 'refletor2'; }
export function refletorDaPeca(m, u2) { const ud = m.userData; m.userData = {}; const c = m.clone(); m.userData = ud; c.name = m.name; const u = { ...ud._ref, ...u2 }; c.userData = { _ref: u }; ligaRef(c, u); return c; }
/** Halo: brilho no ar em volta da lâmpada, pequeno e macio, some de lado. Sprite único por lâmpada. */
let _h; export function criaHalo(cor, tam) { if (!_h) { const n = 128, c = document.createElement('canvas'); c.width = c.height = n; const x = c.getContext('2d'), d = x.createImageData(n, n); for (let i = 0; i < n * n; i++) { const a = (i % n + .5) / n * 2 - 1, b = (Math.floor(i / n) + .5) / n * 2 - 1, r = Math.hypot(a, b), g = Math.atan2(b, a); let v = Math.max(0, 1 - r); v = v * v * v * .55 + .45 * Math.exp(-r * r * 60) + .05 * v * v * (Math.cos(g * 6 + .6) ** 8); const z = Math.min(255, v * 255); d.data.set([z, z, z, 255], i * 4); } x.putImageData(d, 0, 0); _h = new THREE.CanvasTexture(c); _h.colorSpace = THREE.LinearSRGBColorSpace; }
  const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: _h, color: cor, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, fog: false })); s.scale.setScalar(tam); s.renderOrder = 5; return s; }
