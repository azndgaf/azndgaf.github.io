// Material da fachada: foto escaneada CC0 em metros (sem UV), molhado, sujeira com causa, mapa da parede e luz que o letreiro derrama.
// Tudo no espaço da fachada: x para a direita de quem olha da rua, y para cima, z para a rua, parede em z = 0.
import * as THREE from 'three';
import { agua } from '../../carros/texturas/agua.js';
export { agua };
export const L = (r, g, b) => new THREE.Color().setRGB(r, g, b, THREE.LinearSRGBColorSpace), hex = (h) => new THREE.Color(h);
const RAIZ = new URL('../', import.meta.url).href, _t = {}, esperas = [];
export const pronto = () => Promise.all(esperas);
export function tex(u, { cor = false, repete = true, aniso = 8, vira = true } = {}) { const k = u + cor + repete; if (_t[k]) return _t[k]; let ok; esperas.push(new Promise(r => ok = r)); const x = new THREE.TextureLoader().load(RAIZ + u, ok, undefined, () => { console.error('falta ' + u); ok(); }); x.colorSpace = cor ? THREE.SRGBColorSpace : THREE.NoColorSpace; x.wrapS = x.wrapT = repete ? THREE.RepeatWrapping : THREE.ClampToEdgeWrapping; x.anisotropy = aniso; x.flipY = vira; return _t[k] = x; }
export const FOTOS = { reboco: [2, .55], reboco_velho: [2, .7], madeira: [1, .5], madeira_pintada: [1, .8], tijolo: [1.6, 1], xadrez_piso: [1.6, .5], calcada: [2, 1], cimento: [2, .8], granilite: [1, .3], azulejo: [1, .7], papel: [.6, .3] }; // lado em metros, força do relevo
export const NP = 26;
/** Emissores do letreiro (até 24 pontos) divididos por todos os materiais da mesma fachada. pos.w = 1 quando está atrás do vidro: só sai pelo vão `portal`. */
export function criaDerrame() { return { uP: { value: Array.from({ length: NP }, () => new THREE.Vector4(0, -99, 0, 0)) }, uC: { value: Array.from({ length: NP }, () => new THREE.Vector3()) }, uPN: { value: 0 }, uPortal: { value: Array.from({ length: 3 }, () => new THREE.Vector4(9, 9, 9, 9)) } }; }
const GERAL = /* glsl */`
  varying vec3 vP, vNl; varying vec4 vA; uniform mat3 normalMatrix; uniform float uMolha, uChuva, uTempo; uniform vec4 uP[${NP}]; uniform vec3 uC[${NP}]; uniform int uPN; uniform vec4 uPortal[3];
  float hA(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453); }
  float nA(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hA(i),hA(i+vec2(1,0)),f.x),mix(hA(i+vec2(0,1)),hA(i+vec2(1,1)),f.x),f.y); }
  float fA(vec2 p){ return nA(p)*.5+nA(p*2.07+7.)*.27+nA(p*4.3+13.)*.15+nA(p*8.9+3.)*.08; }
  float passa(vec4 e, vec3 p){ if(e.w<.5 || p.z<e.z) return 1.; float k=(0.-e.z)/max(p.z-e.z,1e-3); if(k>1.) return 1.; vec2 q=mix(e.xy,p.xy,k); float s=0.; for(int i=0;i<3;i++){ vec4 r=uPortal[i]; vec2 a=smoothstep(r.xy-.03,r.xy+.03,q)*smoothstep(r.zw+.03,r.zw-.03,q); s=max(s,a.x*a.y); } return s; }`;
const LUZES = /* glsl */`
  #ifdef DERRAME
  { IncidentLight dl; vec3 pz=vP; for(int i=0;i<uPN;i++){ vec3 d=uP[i].xyz-pz; float r2=dot(d,d); float g=passa(uP[i],pz); if(g<=0.) continue; dl.direction=normalize(normalMatrix*d); dl.color=uC[i]*g/(r2+.006); dl.visible=true; RE_Direct(dl,geometryPosition,geometryNormal,geometryViewDir,geometryClearcoatNormal,material,reflectedLight); } }
  #endif`;
/**
 * foto(nome, { tinta, mistura, escala, rug, relevo, sujo, chao, parede, dentro, exposto, metal, verniz, derrame })
 * tinta: cor linear da demão; mistura 0..1 = quanto a tinta cobre a cor da foto (1 = só o claro e escuro da foto fica).
 * exposto: quanto a chuva pega (0 embaixo da marquise, 1 na calçada). dentro: ambiente cai com a distância do vidro.
 */
export function foto(nome, o = {}) {
  const [m, rl] = FOTOS[nome] || [1, 1], base = 'fonte/' + nome, M = new THREE.MeshPhysicalMaterial({ roughness: 1, metalness: o.metal || 0, clearcoat: o.verniz || 0, clearcoatRoughness: .22, side: o.lado ?? THREE.FrontSide, envMapIntensity: o.env ?? 1 });
  const T = (s, c) => tex(base + '_' + s + '.webp', { cor: c }), u = { tC: { value: T('cor', true) }, tN: { value: T('normal') }, tD: { value: T('dados') }, uM: { value: 1 / (m * (o.escala || 1)) }, uRl: { value: (o.relevo ?? 1) * rl }, uTin: { value: o.tinta || L(1, 1, 1) }, uMis: { value: o.mistura ?? 0 }, uClaro: { value: o.claro || .5 }, uRug: { value: o.rug ?? 1 }, uSujo: { value: o.sujo ?? .5 }, uExp: { value: o.exposto ?? .3 }, uChao: { value: o.chao ?? 0 }, uMolha: agua.uChuva, uChuva: agua.uChuva, uTempo: agua.uTempo, ...(o.derrame || {}) };
  if (o.parede) { u.tPar = { value: o.parede }; M.defines.PAREDE = ''; } if (o.derrame) M.defines.DERRAME = ''; if (o.dentro) M.defines.DENTRO = ''; if (o.descasca) { M.defines.DESCASCA = ''; u.uFundo = { value: o.descasca }; u.tRu = { value: tex('tex/ruido.webp') }; u.uVaza = { value: Array.from({ length: 8 }, (_, i) => new THREE.Vector4(...((o.vaza || [])[i] || [0, 0, 0, 0]))) }; }
  if (o.reflexo) { M.defines.REFLEXO = ''; Object.assign(u, o.reflexo); } if (o.piso) M.defines.PISO = '';
  M.userData.u = u; M.onBeforeCompile = (s) => { Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aux; varying vec3 vP, vNl; varying vec4 vA;\n#ifdef REFLEXO\nuniform mat4 uRefM; varying vec4 vRef;\n#endif').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=position; vNl=normal; vA=aux;\n#ifdef REFLEXO\nvRef=uRefM*modelMatrix*vec4(position,1.);\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + GERAL + /* glsl */`
      uniform sampler2D tC, tN, tD, tPar; uniform float uM, uRl, uMis, uClaro, uRug, uSujo, uExp, uChao; uniform vec3 uTin, uFundo; vec3 fW, fD; vec2 fa, fb, fc; float fMol, fAO, fPoca, fPele=0.; vec2 gPele=vec2(0.); uniform sampler2D tRu; uniform vec4 uVaza[8];
      #ifdef REFLEXO
      uniform sampler2D tRef; varying vec4 vRef;
      #endif
      vec2 gira(vec2 q){ return vA.x>.5?q.yx:q; }
      vec3 S3(sampler2D t){ vec3 o=vec3(0.); if(fW.x>.01) o+=texture2D(t,fa).rgb*fW.x; if(fW.y>.01) o+=texture2D(t,fb).rgb*fW.y; if(fW.z>.01) o+=texture2D(t,fc).rgb*fW.z; return o; }
      vec2 G2(vec2 c){ vec3 n=texture2D(tN,c).rgb*2.-1.; return gira(n.xy/max(n.z,.3)); }`)
      .replace('#include <map_fragment>', /* glsl */`
        fW=pow(abs(normalize(vNl)),vec3(10.)); fW/=fW.x+fW.y+fW.z; vec2 so=vec2(vA.y*7.31,vA.y*3.77); fa=gira(vP.zy)*uM+so; fb=gira(vP.xz)*uM+so+.37; fc=gira(vP.xy)*uM+so;
        #ifdef PISO
          { vec2 cel=floor(fb*5.); fb.y+=0.; }
        #endif
        vec3 f0=S3(tC); fD=S3(tD); float lum=dot(f0,vec3(.3,.6,.1)); vec3 tin=uTin*clamp(lum/uClaro,0.,2.2); vec3 cor=mix(f0*uTin,tin,uMis); cor*=.92+.16*fract(vA.y*13.7); fAO=mix(1.,fD.b,.9)*vA.z;
        #ifdef DESCASCA
          { // causa: água que sobe do chão e água que vaza de peitoril e cornija. Sem causa, a tinta fica.
            vec2 q=vP.xy; float r0=textureLod(tRu,q*.13+.2,3.).r, cau=smoothstep(1.05+.9*(r0-.5),.10,q.y)*.95; for(int i=0;i<8;i++){ vec4 v=uVaza[i]; if(v.w<=0.) continue; float dy=(v.y-q.y)/(v.w*(.45+1.1*textureLod(tRu,vec2(q.x*.35,.2+float(i)*.17),2.).r)); float dx=max(max(v.x-q.x,q.x-v.z),0.); cau=max(cau,step(0.,dy)*exp(-dy*1.5)*exp(-dx*dx/.006)); }
            #define PEL(p) (textureLod(tRu,(p)*.47+.31,1.6).r*.62+textureLod(tRu,(p)*1.9+.7,1.).r*.26+texture2D(tRu,(p)*2.7).g*.05)
            float h=PEL(q), k=h+cau*.46, px=length(fwidth(q)), z=max(.004,px*1.4); fPele=smoothstep(.985,.985+z,k); float cru=smoothstep(1.070,1.070+z,k+.05*(texture2D(tRu,q*1.3).r-.5));
            float um=clamp(cau*1.25-.15,0.,1.)*smoothstep(.25,.75,r0*.5+h*.6); cor*=1.-.30*um; cor=mix(cor,cor*vec3(1.05,.98,.86),um); // mancha de umidade em volta, amarelada na beira
            float sal=smoothstep(.55,.9,cau)*smoothstep(.70,.95,texture2D(tRu,q*.9+.4).r)*(1.-fPele); cor=mix(cor,vec3(.55,.52,.46),sal*.35);
            vec3 velha=uFundo*vec3(.62,.86,.80)*(.80+.4*texture2D(tRu,q*2.2).g)*mix(1.,lum/uClaro,.5), massa=uFundo*vec3(.80,.76,.70)*(.62+.6*texture2D(tRu,q*3.1).g)*mix(1.,lum/uClaro,.9);
            vec3 por=mix(velha,massa,cru); por*=1.-.35*um; // demão antiga primeiro, massa no meio
            float bei=smoothstep(.940,.985,k)*(1.-fPele)*(1.-smoothstep(.002,.010,px)); cor=mix(cor,cor*1.28+.02,bei*.8); // película seca que levantou pega luz
            float som=fPele*(1.-smoothstep(.985,1.012,k))*(1.-smoothstep(.003,.014,px)); por*=1.-.62*som; cor=mix(cor,por,fPele);
            // trinca de contração em volta do que vai cair
            float tri=smoothstep(.90,.95,k)*(1.-fPele)*smoothstep(.055,.0,abs(texture2D(tRu,q*1.1+.13).r-.5))*(1.-smoothstep(.0015,.006,px)); cor*=1.-.45*tri;
            float e=max(.0022,px); vec2 g=vec2(PEL(q+vec2(e,0.)),PEL(q+vec2(0.,e)))-h; float de=smoothstep(.945,.985,k)*(1.-smoothstep(.985,1.004,k)); gPele=g/e*(.030*de+.020*exp(-pow((k-1.070)/.012,2.)))*(1.-smoothstep(.003,.012,px)); }
        #endif
        vec3 nl=normalize(vNl); float cima=smoothstep(.5,.9,nl.y);
        #ifdef PAREDE
          vec3 pr=texture2D(tPar,vec2((vP.x+2.8)/5.6,vP.y/4.4)).rgb; if(abs(vP.x)>2.795||vP.y>4.39) pr=vec3(0.,0.,1.); pr*=vec3(step(.5,nl.z)); 
          // onde ficava o letreiro velho a tinta pegou menos sol: mais viva e mais lisa
          cor=mix(cor,cor*vec3(1.18,.96,.94),pr.g*.55); cor=mix(cor,cor*mix(.38,.62,nA(vP.xy*vec2(90.,7.))),pr.r*.62*uSujo*1.6); fAO*=mix(1.,pr.b,step(.5,nl.z));
        #endif
        // sujeira: poeira no que olha para cima, respingo da calçada até meio metro, encardido na mão
        float man=fA(vP.xy*1.7+vP.z*2.3), gr=fA(vP.xy*23.+vP.zx*17.); cor=mix(cor,vec3(.115,.098,.08),uSujo*cima*.42*(.4+gr));
        if(uChao>0.){ float h=vP.y; float ba=smoothstep(.62,.0,h+.30*(man-.5)); cor=mix(cor,vec3(.055,.047,.038),uChao*ba*ba*(.35+.9*gr)*(1.-cima)); } cor*=1.-uSujo*.16*smoothstep(.45,.75,man);
        // molhado: escurece o que é poroso; na parede só o respingo de baixo e o que escorre
        float ver=1.-cima; float fio=smoothstep(.50,.74,nA(vec2(vP.x*31.,vP.y*.9))*.6+fA(vP.xy*vec2(6.,.8)+3.)*.55); fMol=uMolha*mix(max(smoothstep(.42,.08,vP.y+.2*(man-.5)),uExp*fio),1.,cima*step(.05,uExp)); fPoca=0.;
        #ifdef PISO
          fMol=uMolha; float baixo=fA(vP.xz*.9+5.)*.75+fA(vP.xz*3.1)*.25; fPoca=uMolha*smoothstep(.50,.60,baixo-.35*(fD.g-.5)); 
        #endif
        #ifdef DENTRO
          fMol=0.;
        #endif
        cor*=mix(1.,mix(.86,.52,smoothstep(.2,.8,fD.r)),fMol); diffuseColor.rgb=cor;`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=clamp(fD.r*uRug+uSujo*.10*cima,.04,1.); roughnessFactor=mix(roughnessFactor,mix(.30,.22,cima),fMol*.85); roughnessFactor=mix(roughnessFactor,.95,fPele*(1.-fMol)); roughnessFactor=mix(roughnessFactor,.045,fPoca);`)
      .replace('#include <normal_fragment_maps>', `{ vec3 q=vec3(0.); if(fW.x>.01){ vec2 g=G2(fa); q+=vec3(0.,g.y,g.x)*fW.x; } if(fW.y>.01){ vec2 g=G2(fb); q+=vec3(g.x,0.,g.y)*fW.y; } if(fW.z>.01){ vec2 g=G2(fc); q+=vec3(g.x,g.y,0.)*fW.z; } q*=uRl*(1.-.45*fMol)*(1.-.97*fPoca); q+=vec3(gPele,0.)*step(.5,abs(vNl.z));
        #ifdef PISO
          if(uChuva>0.){ for(int k=0;k<2;k++){ vec2 g=vP.xz*(7.+float(k)*4.)+float(k)*3.3, id=floor(g), f=fract(g)-.5; float h=hA(id+float(k)*9.), t=fract(uTempo*(.9+.5*h)+h*7.); vec2 c=f-(vec2(hA(id+3.),hA(id+7.))-.5)*.5; float r=length(c), w=sin((r-t*.42)*70.)*exp(-abs(r-t*.42)*26.)*(1.-t)*step(h,.8*uChuva); q+=vec3(c.x/max(r,.01),0.,c.y/max(r,.01))*w*.16*(.25+.75*fPoca); } }
        #endif
        normal=normalize(normal+normalMatrix*q*faceDirection); }`)
      .replace('#include <clearcoat_normal_fragment_begin>', '#include <clearcoat_normal_fragment_begin>\n#ifdef USE_CLEARCOAT\nclearcoatNormal=normalize(mix(clearcoatNormal,normal,.25));\n#endif')
      .replace('#include <lights_fragment_end>', LUZES + '\n#include <lights_fragment_end>')
      .replace('#include <aomap_fragment>', `{ float a=fAO;
        #ifdef DENTRO
          a*=.05+.42*exp(vP.z/1.3);
        #endif
        reflectedLight.indirectDiffuse*=a; float s=mix(1.,a,.8); reflectedLight.indirectSpecular*=s; 
        #ifdef USE_CLEARCOAT
          clearcoatSpecularIndirect*=s;
        #endif
        #ifdef REFLEXO
          if(uMolha>0.){ vec2 r=vRef.xy/vRef.w; vec3 nv=inverseTransformDirection(normal,viewMatrix); float rg=mix(.42,.05,fPoca); r+=nv.xz*mix(.05,.02,fPoca)*vec2(1.,1.6); vec3 c=vec3(0.); float w=0.; for(int k=-3;k<=3;k++){ float e=exp(-float(k*k)*.16); c+=texture2D(tRef,r+vec2(0.,float(k)*.030*rg*2.),rg*7.).rgb*e; w+=e; } c/=w; float fr=.02+.98*pow(1.-clamp(dot(normal,normalize(vViewPosition)),0.,1.),5.); float bo=step(0.,r.x)*step(r.x,1.)*step(0.,r.y)*step(r.y,1.); float g=fMol*bo*mix(.55,1.,fPoca); reflectedLight.indirectSpecular=mix(reflectedLight.indirectSpecular,c*fr,g); }
        #endif
      }`);
  }; M.customProgramCacheKey = () => 'fach' + Object.keys(M.defines).sort().join(); M.name = o.nome || nome; return M;
}
/** Metal, plástico, tinta lisa: número em vez de foto, com poeira, ferrugem de escorrido e a mesma luz derramada. */
export function liso(o = {}) {
  const M = new THREE.MeshPhysicalMaterial({ color: o.cor || L(.5, .5, .5), metalness: o.metal || 0, roughness: o.rug ?? .4, clearcoat: o.verniz || 0, clearcoatRoughness: .12, side: o.lado ?? THREE.FrontSide, emissive: o.emite || L(0, 0, 0), emissiveIntensity: o.forca ?? 1, envMapIntensity: o.env ?? 1, map: o.mapa || null, transparent: !!o.transp, alphaTest: o.corte || 0, polygonOffset: !!o.solta, polygonOffsetFactor: -2, polygonOffsetUnits: -2 });
  const u = { uSujo: { value: o.sujo ?? .4 }, uFer: { value: o.ferrugem || 0 }, uExp: { value: o.exposto ?? .3 }, uMolha: agua.uChuva, uChuva: agua.uChuva, uTempo: agua.uTempo, ...(o.derrame || {}) }; if (o.derrame) M.defines.DERRAME = ''; if (o.dentro) M.defines.DENTRO = ''; M.userData.u = u;
  M.onBeforeCompile = (s) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aux; varying vec3 vP, vNl; varying vec4 vA;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=position; vNl=normal; vA=aux;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + GERAL + '\nuniform float uSujo, uFer, uExp; float fMol, fPo, fFe;')
      .replace('#include <map_fragment>', /* glsl */`#include <map_fragment>
        { vec3 nl=normalize(vNl); float cima=smoothstep(.35,.9,nl.y), g=fA(vP.xy*31.+vP.zx*27.), m=fA(vP.xy*3.1+vP.zx*2.7); fPo=uSujo*(cima*(.35+.6*g)+.20*smoothstep(.42,.7,m)*(.4+.8*g)); diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.14,.12,.10),fPo*.8);
          fFe=uFer*smoothstep(.55,.72,fA(vP.xy*9.+vP.z*11.)+.25*smoothstep(-.2,-.9,nl.y)+vA.w*.3); diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(.12,.035,.012),vec3(.26,.095,.03),g),fFe); fMol=uMolha*uExp;
          #ifdef DENTRO
            fMol=0.;
          #endif
        }`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,.85,clamp(fPo*.8+fFe,0.,1.)); roughnessFactor=mix(roughnessFactor,.12,fMol*.6);').replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\nmetalnessFactor*=1.-clamp(fPo+fFe,0.,1.);')
      .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n{ vec2 q=vP.xy*26.+vP.z*19.; float e=.35, a=nA(q), bx=nA(q+vec2(e,0.))-a, by=nA(q+vec2(0.,e))-a; normal=normalize(normal+normalMatrix*vec3(bx,by,0.)*.018); }')
      .replace('#include <lights_fragment_end>', LUZES + '\n#include <lights_fragment_end>')
      .replace('#include <aomap_fragment>', `{ float a=vA.z;
        #ifdef DENTRO
          a*=.05+.42*exp(vP.z/1.3);
        #endif
        reflectedLight.indirectDiffuse*=a; reflectedLight.indirectSpecular*=mix(1.,a,.8); }`);
  }; M.customProgramCacheKey = () => 'liso' + Object.keys(M.defines).sort().join(); M.name = o.nome || 'liso'; return M;
}
