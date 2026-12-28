// Os materiais da frente do MASP. Três camadas em cada um: base escaneada, desgaste por máscara com causa e detalhe fino que só existe de perto.
// Entrada: posição em metros no espaço da peça (y para cima). Não usa UV. Nada repete: tábua, placa, pedra e vidro sorteiam a própria amostra pelo número.
import * as THREE from 'three';
import { L, tex, agua, pronto } from '../js/mat.js';
export { agua, pronto, L };
import { COMUM, TIPOS, FOTO } from './glsl.js';
const V = (v) => ({ value: v }), ruido = () => tex('tex/ruido.webp', { repete: true });
function monta(tipo, u, prop = {}) { const M = new THREE.MeshPhysicalMaterial({ roughness: 1, metalness: 0, ...prop }); for (const [k, [f, s]] of Object.entries(FOTO[tipo])) u[k] = V(tex(`fonte/${f}_${s}.webp`, { cor: s === 'cor', aniso: 16 })); Object.assign(u, { tRu: V(ruido()), uChuva: agua.uChuva, uTempo: agua.uTempo }); M.userData.u = u; const chao = tipo !== 'concreto';
  M.onBeforeCompile = (s) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP, vNl;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=position; vNl=normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + COMUM + 'float metal=0.;\n' + TIPOS[tipo])
      .replace('#include <map_fragment>', `vec3 nl0=normalize(vNl), eA, eB; vec2 qq; { vec3 w=abs(nl0); if(w.y>w.x&&w.y>w.z){ qq=vP.xz; eA=vec3(1.,0.,0.); eB=vec3(0.,0.,1.); } else if(w.z>=w.x){ qq=vP.xy; eA=vec3(1.,0.,0.); eB=vec3(0.,1.,0.); } else { qq=vP.zy+vec2(31.7,0.); eA=vec3(0.,0.,1.); eB=vec3(0.,1.,0.); } }
        px=max(length(fwidth(vP))*.62,1e-5); molha=poca=0.; ao=1.; corpo(qq,nl0); float por=smoothstep(.35,.85,rug); cor*=mix(1.,mix(.86,.54,por),molha*(1.-metal)); diffuseColor.rgb=max(cor,vec3(.003));`)
      .replace('#include <roughnessmap_fragment>', `float roughnessFactor=clamp(rug,.05,1.); roughnessFactor=mix(roughnessFactor,mix(.36,.24,${chao ? '1.' : '0.'}),molha*.92); roughnessFactor=mix(roughnessFactor,.04,poca);`).replace('#include <metalnessmap_fragment>', 'float metalnessFactor=metal;')
      .replace('#include <normal_fragment_maps>', `{ vec2 g=gd*(1.-.4*molha)*(1.-.97*poca); ${chao ? `if(uChuva>0.&&px<.012){ for(int k=0;k<2;k++){ vec2 e=qq*(6.+float(k)*4.)+float(k)*3.3, id=floor(e), f=fract(e)-.5; float h=h1(id+float(k)*9.), t=fract(uTempo*(.9+.5*h)+h*7.); vec2 c=f-(h2(id+3.)-.5)*.5; float r=length(c), w=sin((r-t*.42)*70.)*exp(-abs(r-t*.42)*26.)*(1.-t)*step(h,.8*uChuva); g+=c/max(r,.01)*w*.15*(.2+.8*poca); } }` : ''}
        normal=normalize(normal+normalMatrix*(eA*g.x+eB*g.y)*faceDirection); // relevo que some com a distância vira aspereza
        roughnessFactor=min(1.,roughnessFactor+.10*smoothstep(.002,.02,px)*(1.-poca)*(1.-molha)); }`)
      .replace('#include <aomap_fragment>', 'reflectedLight.indirectDiffuse*=ao; reflectedLight.indirectSpecular*=mix(1.,ao,.8); reflectedLight.directDiffuse*=mix(1.,ao,.45);'); M.userData.extra?.(s); };
  M.customProgramCacheKey = () => 'masp_' + tipo + (M.userData.chave || ''); M.name = 'masp_' + tipo; return M; }
const cx = (c, pe) => ({ uCx0: V(new THREE.Vector4(...(c ? c.slice(0, 3) : [-1e3, 0, -1e3]), pe ? 1 : 0)), uCx1: V(new THREE.Vector4(...(c ? c.slice(3) : [1e3, 3, 1e3]), 0)) });
/** Concreto pintado de vermelho. caixa = [x0,y0,z0,x1,y1,z1] da peça: dela saem topo desbotado, escorrido e quina lascada. pe: a peça toca o chão (pilar). tabua: largura, compr; emenda: passo da junta de concretagem. */
export function concretoVermelho({ caixa, pe = false, tabua = [.225, 3.0], vertical = false, emenda = 3.6, gasto = 1, cor = L(.455, .022, .017) } = {}) { return monta('concreto', { uTinta: V(cor), uPint: V(1), uGasto: V(gasto), uTab: V(new THREE.Vector4(...tabua, vertical ? 1 : 0, 1)), uEm: V(emenda), ...cx(caixa, pe) }); }
export function concretoAparente({ caixa, pe = false, tabua = [.20, 3.0], vertical = false, emenda = 3.6, gasto = 1 } = {}) { return monta('concreto', { uTinta: V(L(1, 1, 1)), uPint: V(0), uGasto: V(gasto), uTab: V(new THREE.Vector4(...tabua, vertical ? 1 : 0, 1.3)), uEm: V(emenda), ...cx(caixa, pe) }); }
/** Paralelepípedo do vão. pedra = [comprimento, largura, junta] em m */
export function paralelo({ pedra = [.19, .115, .007], gasto = 1 } = {}) { return monta('paralelo', { uPed: V(new THREE.Vector4(...pedra, 0)), uGasto: V(gasto) }); }
/** Calçada da avenida: concreto moldado no lugar, junta de latão. placa = [x, z] em m */
export function calcada({ placa = [1.5, 1.5], gasto = 1 } = {}) { return monta('placa', { uPl: V(new THREE.Vector4(...placa, 0, 0)), uGasto: V(gasto) }); }
/** Asfalto. faixa = { z0, larg, n, emX } */
export function asfalto({ z0 = 0, larg = 3.2, n = 4, emX = true, gasto = 1 } = {}) { return monta('asfalto', { uFx: V(new THREE.Vector4(z0, larg, n, emX ? 1 : 0)), uGasto: V(gasto) }); }
/**
 * Vidro grande de fachada, opaco para a placa de vídeo: reflexo + sala por paralaxe + sujeira, num desenho só.
 * chapa = [largura, altura], origem = [x, y] do canto da primeira; andar = altura do piso ao teto; sala = [módulo, profundidade]; persiana 0..1; ceu = textura equirretangular nítida (senão usa o envMap).
 */
export function vidroFachada({ chapa = [2.35, 3.2], origem = [0, 0], andar = 4.2, sala = [32.9, 12], persiana = .30, ceu = null, noite = 0, sujo = 1, onda = 1, pelicula = L(.53, .55, .53) } = {}) {
  const u = { uCh: V(new THREE.Vector4(...chapa, ...origem)), uSa: V(new THREE.Vector4(sala[0], andar, sala[1], persiana)), uN: V(noite), uSj: V(sujo), uOn: V(onda), uPel: V(pelicula), tCeu: V(ceu), tRu: V(ruido()), uChuva: agua.uChuva, uTempo: agua.uTempo }, M = new THREE.MeshPhysicalMaterial({ color: 0, roughness: .03, metalness: 0, ior: 1.52 }); if (ceu) M.defines.CEU = ''; M.userData.u = u;
  M.onBeforeCompile = (s) => { Object.assign(s.uniforms, u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vP, vNl, vC;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=position; vNl=normal; vC=(inverse(modelViewMatrix)*vec4(0.,0.,0.,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + COMUM + /* glsl */`varying vec3 vC; uniform vec4 uCh, uSa; uniform float uN, uSj, uOn; uniform vec3 uPel; uniform sampler2D tCeu;
      vec3 _irr; float pn(float x){ return texture2D(tRu,vec2(x,.37)).r; }`)
      .replace('#include <envmap_physical_pars_fragment>', `#include <envmap_physical_pars_fragment>
      vec3 ceu(vec3 dv, float r){ vec3 d=inverseTransformDirection(dv,viewMatrix);
        #ifdef CEU
          vec2 e=vec2(atan(d.z,d.x)*.15915494,asin(clamp(d.y,-1.,1.))*.31830989+.5); vec2 X=dFdx(e),Y=dFdy(e); X.x-=floor(X.x+.5); Y.x-=floor(Y.x+.5); return textureGrad(tCeu,e,X,Y).rgb;
        #else
          return textureCubeUV(envMap,d,r).rgb*envMapIntensity;
        #endif
      }`)
      .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n_irr=RECIPROCAL_PI*getIBLIrradiance(geometryNormal);\n#if NUM_DIR_LIGHTS > 0\n_irr+=reflectedLight.directDiffuse; _irr+=directionalLights[0].color*max(dot(geometryNormal,directionalLights[0].direction),0.)*RECIPROCAL_PI;\n#endif')
      .replace('#include <opaque_fragment>', /* glsl */`{ bool zf=abs(vNl.z)>.5; vec2 q=(zf?vP.xy:vP.zy)-uCh.zw; float px=length(fwidth(q)); vec2 id=floor(q/uCh.xy), f=fract(q/uCh.xy); vec2 r=h2(id+3.), r5=h2(id+19.); vec3 eA=zf?vec3(1.,0.,0.):vec3(0.,0.,1.), eB=vec3(0.,1.,0.); vec2 m=f*uCh.xy; vec2 bd=min(m,uCh.xy-m); float bo=min(bd.x,bd.y);
        // cada chapa foi presa um fio torta; o forno deixou onda e a borda puxa
        vec2 t=(r-.5)*vec2(.0070,.0052); vec2 w=vec2(cos(m.y*21.+r.x*6.+1.5*sin(m.x*2.3))*.0006,cos(m.y*17.+r.y*6.)*.0016)+vec2(pn(m.x*.11+r.x)-pn(m.x*.11+r.x+.004),pn(m.y*.09+r.y)-pn(m.y*.09+r.y+.004))*.020; vec2 c=(f-.5)*vec2(.0045,.0035)*(r5.x-.3)*2.; w+=(m.x<uCh.x*.5?-1.:1.)*vec2(exp(-bd.x/.05)*.0030,0.);
        vec3 ii=_irr*uPel*.8; vec3 V=normalize(vViewPosition), N=normalize(normal), N1=normalize(N+normalMatrix*(eA*(t.x+c.x+w.x*uOn)+eB*(t.y+c.y+w.y*uOn))), N2=normalize(N1+normalMatrix*(eA*(r5.x-.5)+eB*(r5.y-.5))*.0045); float ct=clamp(dot(N,V),0.,1.); float F=.085+.915*pow(1.-ct,5.), F2=F*(1.-F)*(1.-F);
        // água na chuva: fio que desce entorta a vista
        float fio=0.; if(uChuva>0.){ vec4 a=texture2D(tRu,vec2(q.x*1.3,q.y*.16+uTempo*.02)); fio=uChuva*smoothstep(.86,.95,a.b)*(1.-smoothstep(.004,.02,px)); N1=normalize(N1+normalMatrix*eA*(texture2D(tRu,vec2(q.x*1.3+.002,q.y*.16+uTempo*.02)).b-a.b)*1.2*uChuva); }
        vec3 R1=reflect(-V,N1), R2=reflect(-V,N2); vec3 spec=ceu(R1,.02)*F+ceu(R2,.03)*F2*uPel*uPel; spec+=min(reflectedLight.directSpecular,vec3(6.));
        // sala por trás
        vec3 rd=normalize(vP-vC); rd+=(eA*(t.x+w.x)+eB*(t.y+w.y))*.4; vec3 p0=vP; vec3 nf=normalize(vNl); float dz=-dot(rd,nf); vec2 dd=vec2(dot(rd,eA),rd.y)/max(dz,.02); vec2 b0=q/uSa.xy; vec2 ci=floor(b0); vec2 lo=ci*uSa.xy, hi=lo+uSa.xy; vec2 t2=(mix(lo,hi,step(0.,dd))-q)/(dd+vec2(dd.x<0.?-1e-4:1e-4,dd.y<0.?-1e-4:1e-4)); float tz=min(min(t2.x,t2.y),uSa.z); vec2 h=q+dd*tz; float sr=h1(ci+5.);
        vec3 co; vec2 hl=(h-lo); float som=mix(1.,.35,tz/uSa.z); float luz=uN>.5?step(.35,sr):1.; vec3 lamp=vec3(1.,.90,.76)*(uN>.5?.55*luz:.16);
        if(t2.y<=tz+1e-4){ if(dd.y>0.){ co=vec3(.62)*som; float g=step(.82,fract(tz/1.6))*step(.12,fract(hl.x/2.35))*step(fract(hl.x/2.35),.88); co=co*(.12*ii+lamp*.30)+vec3(1.,.93,.82)*g*(uN>.5?3.2*luz:1.1); } else { co=vec3(.030,.030,.032); co*=ii*exp(-tz/1.6)*1.3+lamp*.5; co+=lamp*.05*step(.82,fract(tz/1.6))*exp(-tz*.2); } }
        else { co=(tz>=uSa.z-1e-3?vec3(.60,.585,.55):vec3(.52,.50,.47)); vec2 k=hl/vec2(2.2,uSa.y); float qd=tz>=uSa.z-1e-3?step(.22,fract(k.x))*step(fract(k.x),.70)*step(.34,k.y)*step(k.y,.66):0.; vec3 qc=mix(vec3(.30,.10,.06),vec3(.06,.12,.22),h1(floor(k.xx)+ci)); qc=mix(qc,vec3(.42,.36,.16),h1(floor(k.xx)+ci+9.)); co=mix(co,qc,qd); co*=ii*exp(-tz/2.2)*.9+lamp*(.35+.65*smoothstep(0.,uSa.y,hl.y)); }
        float pc=step(1.-uSa.w,h1(id+77.)), ph=mix(1.,.25+.6*r5.y,step(.6,r5.x)); vec2 pq=q+dd*.16; vec2 pf=fract(pq/uCh.xy); float pd=pc*step(1.-ph,pf.y)*step(floor(pq.x/uCh.x),id.x)*step(id.x,floor(pq.x/uCh.x)); vec3 pa=vec3(.66,.64,.59)*(.93+.07*sin(pq.x*180.)*(1.-smoothstep(.002,.012,px)))*(ii*1.5*mix(.75,1.,pf.y)+(uN>.5?lamp*.30:vec3(0.))); pa*=mix(1.,.6,exp(-(pf.y-(1.-ph))*uCh.y/.03)); co=mix(co,pa,pd);
        vec3 out_=co*uPel*(1.-F)*(1.-F2);
        // sujeira: pó que a chuva empurra para baixo e deixa em arco, escorrido da peça de cima, dedo, canto que o rodo não pega
        vec4 g0=texture2D(tRu,q*.09+r), g1=texture2D(tRu,q*.63), g2=texture2D(tRu,vec2(q.x*.45,q.y*.07)); float po=.05+.16*g0.r*g0.r+.42*exp(-m.y/.10)*(.4+.6*g1.r)+.34*exp(-bo/.018)+.26*smoothstep(.72,.97,g2.b)*smoothstep(-.2,1.,f.y); float cantos=exp(-length(bd)/.09)*.4; po=clamp((po+cantos)*uSj*(1.-.65*uChuva),0.,.8); float rs=smoothstep(.93,.99,texture2D(tRu,vec2(q.x*2.1+q.y*.6,q.y*.05)).b)*.10*uSj; po+=rs*(1.-smoothstep(.002,.012,px));
        out_=mix(out_,vec3(.40,.37,.32)*_irr,po*.42); spec*=1.-.55*po; out_+=spec; out_=mix(out_,out_*1.12+.01*_irr,fio);
        outgoingLight=out_; diffuseColor.a=1.; }
        #include <opaque_fragment>`); };
  M.customProgramCacheKey = () => 'masp_vidro' + Object.keys(M.defines).join(); M.name = 'masp_vidro'; return M;
}
/** Para quem assa a luz: refletância difusa média (linear) e rugosidade média de cada um. */
export const ASSAR = { concretoVermelho: { cor: [.37, .040, .031], rug: .58 }, concretoAparente: { cor: [.27, .255, .225], rug: .80 }, vidroFachada: { cor: [.03, .03, .03], rug: .03, ior: 1.52, transmite: [.50, .55, .54] }, paralelo: { cor: [.23, .222, .208], rug: .70 }, calcada: { cor: [.185, .179, .165], rug: .79 }, asfalto: { cor: [.066, .065, .063], rug: .82 } };
