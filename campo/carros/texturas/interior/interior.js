// Interior por época e por carro: tecido de cada modelo do catálogo, costura, volante gasto às 10h e 2h, painel que o sol castigou, tapete com areia.
// O desenho é conta, em metros no espaço do carro: nada estica e nenhuma textura liga a mais (o triplanar já usa três). Encaixe: ligar-interior.mjs
import * as THREE from 'three';
import { triplanar } from './materiais.js';
const L = (h) => new THREE.Color(h), D = { liso: 0, listra: 1, quadradinho: 2, xadrez: 3, risco: 4, trama: 5, filete: 6, estrela: 7, botao: 8, mapa: 9 };
const VEL = 'tecido/veludo', PON = 'tecido/pontilhado', MAL = 'tecido/malha_preta', COU = 'tecido/couro_liso', FUR = 'tecido/couro_perfurado', GRA = 'plastico/painel_couro', ARE = 'plastico/painel_areia', MAC = 'plastico/soft_touch';
// ep: época do quadro de instrumentos · ano · lado e meio: base do banco · a: cor do lado, b: cor do meio, c e d: cores do desenho · fio: cor da costura · pn: painel e a cor dele
export const FICHAS = {
  chaveco: { ep: '80_popular', ano: 1990, lado: VEL, meio: VEL, des: 'botao', a: '#301719', b: '#391c1f', c: '#1e0e10', d: '#462428', fio: '#2c1316', pn: GRA, pc: '#2b2523' },
  'tor-caixote': { ep: '80_popular', ano: 1991, lado: PON, meio: PON, des: 'listra', a: '#4b4c4f', b: '#5b5c5f', c: '#6d1f2b', d: '#3a3b3e', fio: '#2c2d30', pn: GRA, pc: '#1d1d1e' },
  racha: { ep: '80_popular', ano: 1996, lado: PON, meio: PON, des: 'risco', a: '#34353a', b: '#3b3c42', c: '#6a3f8f', d: '#2f7d5b', fio: '#26272b', pn: GRA, pc: '#2a2b2e' },
  'tor-terceirao': { ep: '2000', ano: 2001, lado: VEL, meio: VEL, des: 'liso', a: '#46484d', b: '#565960', c: '#2d57a8', d: '#2d57a8', fio: '#3f74d8', dupla: 1, pn: GRA, pc: '#26282b' },
  '48x': { ep: '2000', ano: 2003, lado: COU, meio: FUR, des: 'liso', a: '#1c1b1b', b: '#1f1e1e', c: '#1f1e1e', d: '#1f1e1e', fio: '#4a4642', pn: GRA, pc: '#1c1c1d' },
  'fiasco-um': { ep: '2000', ano: 2005, lado: PON, meio: PON, des: 'xadrez', a: '#3c3e43', b: '#8a8c90', c: '#415069', d: '#3a3c42', fio: '#2a2b2f', pn: GRA, pc: '#3a3b3d' },
  druida: { ep: '2000', ano: 2008, lado: MAL, meio: PON, des: 'trama', a: '#1d1e20', b: '#232427', c: '#6f7277', d: '#4a4c50', fio: '#2c2d30', pn: ARE, pc: '#4d4f52' },
  'tor-quintal': { ep: '2014', ano: 2010, lado: MAL, meio: MAL, des: 'quadradinho', a: '#1c1d1f', b: '#202123', c: '#6b6e73', d: '#44464a', fio: '#303236', pn: ARE, pc: '#242527' },
  bijuteria: { ep: '2014', ano: 2014, lado: MAL, meio: PON, des: 'filete', a: '#18191b', b: '#1d1e20', c: '#a5803a', d: '#a5803a', fio: '#8a6b30', pn: ARE, pc: '#202123' },
  '421': { ep: '2014', ano: 2014, lado: MAL, meio: MAL, des: 'estrela', a: '#17191d', b: '#1a1c21', c: '#3f4756', d: '#3f4756', fio: '#2a2d33', pn: ARE, pc: '#1f2125' },
  cidadao: { ep: '2014', ano: 2018, lado: COU, meio: FUR, des: 'liso', a: '#1a1a1b', b: '#1d1d1e', c: '#1d1d1e', d: '#1d1d1e', fio: '#b9bcc2', dupla: 1, pn: MAC, pc: '#1e1f21' },
  renegociado: { ep: '2014', ano: 2019, lado: MAL, meio: PON, des: 'mapa', a: '#212226', b: '#2a2b30', c: '#5e626b', d: '#8a5a2e', fio: '#8a5a2e', pn: MAC, pc: '#232427' },
  grisalho: { ep: '2026', ano: 2024, lado: COU, meio: PON, des: 'liso', a: '#2d2e31', b: '#3a3b3f', c: '#3a3b3f', d: '#3a3b3f', fio: '#8d9097', pn: MAC, pc: '#28292c' },
  travessa: { ep: '2026', ano: 2025, lado: COU, meio: PON, des: 'liso', a: '#5a5c60', b: '#6b6d71', c: '#6b6d71', d: '#6b6d71', fio: '#c9ccd2', pn: MAC, pc: '#2c2d30' } };
const PADRAO = { 'suv-': FICHAS.renegociado }; export const fichaDe = (id) => FICHAS[id] || PADRAO['suv-'], epocaDe = (id) => fichaDe(id).ep, idade = (f) => Math.min(1, Math.max(0, (2026 - f.ano) / 34));
export const LIGA = { value: 1 }; if (typeof window !== 'undefined') window.__interior = LIGA;      // 0 mostra o interior de antes, para comparar
const GLSL = /* glsl */`
#define PARTE_I %PARTE%
uniform mat4 uPeca; uniform float iLiga, iIdade, iDes, iDupla, iMeioX, iSem; uniform vec3 iA, iB, iC, iD, iF; uniform vec4 iVol; varying vec3 vPo;
float iR(vec2 p){ vec3 q = fract(vec3(p.xyx)*.1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y)*q.z); }
float iN(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3. - 2.*f); return mix(mix(iR(i), iR(i + vec2(1.,0.)), f.x), mix(iR(i + vec2(0.,1.)), iR(i + 1.), f.x), f.y); }
float iF2(vec2 p){ return iN(p)*.55 + iN(p*2.17 + 7.)*.28 + iN(p*4.7 + 3.)*.17; }
float iFx(float d, float w, float px){ float r = max(w, px*.75); return (1. - smoothstep(r - px*.75, r + px*.75, abs(d)))*min(1., w/r); }      // faixa de meia largura w que afina sem piscar
float iLu(vec3 c){ return dot(c, vec3(.2126, .7152, .0722)); }
#if PARTE_I < 2
// banco: b.x através (0 no meio), b.y ao longo do assento ou do encosto; larg é a meia largura do miolo
vec3 iBanco(vec3 p, vec3 n){ float tr = step(p.x, iMeioX), y = abs(p.y) - mix(.345, .33, tr), v = n.z > .62 ? p.x : p.z*1.07 + .31; return vec3(y, v, mix(.153, .192, tr)); }
float iAlt(vec2 b, float larg){ float h = 0., s = abs(b.x) - larg; h -= .0016*exp(-s*s/.0000090);      // fundo da costura
  if(iDupla > .5) h -= .0010*exp(-pow((abs(s) - .0075)/.0016, 2.));
  if(iDes > 7.5 && iDes < 8.5 && abs(b.x) < larg){ vec2 g = vec2(b.x/.074, b.y/.082); g.x += .5*mod(floor(g.y), 2.); vec2 f = (fract(g) - .5)*vec2(.074, .082); h -= .0075*exp(-dot(f, f)/.00016); }      // botão afunda
  return h; }
float iPonto(vec2 b, float larg, float px, out float lado){ float s = abs(b.x) - larg, d = iDupla > .5 ? abs(s) - .0045 : s - .0042; lado = iFx(d, .0006, px); float pt = smoothstep(.10, .22, abs(fract(b.y/.0062) - .5)*2. - .0); return lado*mix(pt, .72, smoothstep(.0008, .003, px)); }
vec3 iDesenho(vec2 b, vec3 base, float px){ vec3 c = base; float lo = smoothstep(.010, .035, px); int k = int(iDes + .5);
  if(k == 1){ float x = abs(b.x) - .062; float a = max(iFx(x - .008, .0042, px), iFx(x + .008, .0042, px)); c = mix(c, iC, a); c = mix(c, iD, .5*iFx(fract(b.x/.012)*.012 - .006, .0012, px)*(1. - lo)); }
  else if(k == 2){ vec2 q = b/.0135, i = floor(q), f = abs(fract(q) - .5)*.0135; float dentro = 1. - smoothstep(.060, .061 + px, abs(b.x)), m = 1. - smoothstep(.0048 - px, .0048 + px, max(f.x, f.y)); m = mix(m, .5, smoothstep(.004, .012, px)); c = mix(c, mix(iD, iC, .25 + .75*iR(i)), dentro*m*(.55 + .45*step(.25, iR(i + 9.)))); }
  else if(k == 3){ vec2 f = abs(fract(b/.050) - .5)*2.; float a = smoothstep(.5 - px/.025, .5 + px/.025, f.x), d = smoothstep(.5 - px/.025, .5 + px/.025, f.y), sj = .5 + .5*sin((b.x + b.y)*3600.)*(1. - smoothstep(.0004, .0014, px)); c = mix(iB, iD, a*sj); c = mix(c, iC, d*(1. - sj*.55)); vec2 g = abs(fract(b/.050 + .25) - .5)*.05; c = mix(c, iB*1.5, .55*max(iFx(g.x, .0007, px), iFx(g.y, .0007, px))); }
  else if(k == 4){ for(int e = 0; e < 3; e++){ float fe = float(e); vec2 g = b/vec2(.070, .058) + fe*vec2(.37, .61), i = floor(g); vec2 f = (fract(g) - .5)*vec2(.070, .058); float r = iR(i + fe*17.), an = .5 + 1.1*(r - .5) + step(.5, iR(i + 3.))*1.57; f = mat2(cos(an), -sin(an), sin(an), cos(an))*f; f.y += .0040*sin(f.x*170. + r*6.); float w = .0030*(1. - pow(abs(f.x)/.030, 2.)); float m = step(.28, iR(i + 31. + fe))*step(abs(f.x), .030)*(1. - smoothstep(w - px, w + px, abs(f.y))); c = mix(c, e == 0 ? iC : e == 1 ? iD : iA*2.2, m*.9); } }
  else if(k == 5){ vec2 q = mat2(.7071, -.7071, .7071, .7071)*b/.0125, i = floor(q), f = fract(q) - .5; float ch = mod(i.x + i.y, 2.); f = ch < .5 ? f : f.yx; float m = 1. - smoothstep(.20, .30 + px/.0125, abs(f.y)); m *= .55 + .45*cos(f.x*3.14); c = mix(c, mix(iD, iC, ch), mix(m, .42, smoothstep(.004, .012, px))*.8); }
  else if(k == 6){ float a = max(iFx(abs(b.x) - .098, .0011, px), iFx(abs(b.x) - .104, .0005, px)); c = mix(c, iC, a); c *= 1. - .22*iFx(fract(b.y/.045)*.045 - .0225, .0016, px); }
  else if(k == 7){ vec2 g = b/.024; g.x += .5*mod(floor(g.y), 2.); vec2 i = floor(g), f = (fract(g) - .5)*.024; float an = atan(f.y, f.x), r = length(f), s = .0021*(.62 + .38*cos(an*5. + 1.57)); c = mix(c, iC, (1. - smoothstep(s - px*.7, s + px*.7, r))*(1. - lo)*.8); }
  else if(k == 8){ vec2 g = vec2(b.x/.074, b.y/.082); g.x += .5*mod(floor(g.y), 2.); vec2 f = (fract(g) - .5)*vec2(.074, .082); float r = length(f); c *= .72 + .28*smoothstep(.004, .024, r); c = mix(c, iC, 1. - smoothstep(.0072, .0072 + px, r)); c = mix(c, iD, .35*smoothstep(.026, .036, r)); }
  else if(k == 9){ vec2 w = b + .012*(vec2(iN(b*14.), iN(b*14. + 40.)) - .5); vec2 g = w/vec2(.046, .038); float ru = max(iFx((fract(g.x + .3*step(.5, iR(vec2(floor(g.y), 2.)))) - .5)*.046, .0013, px), iFx((fract(g.y) - .5)*.038, .0010, px)); float av = iFx(b.x*.8 + b.y*.45 - .05 + .02*sin(b.y*21.), .0026, px); c = mix(c, iC, ru*.7); c = mix(c, iD, av); }
  return c; }
#endif
void iVeste(inout vec3 cor, inout vec3 orm, inout vec3 gI){
  if(iLiga < .5) return; vec3 p = vPt.zxy, n = normalize(vNt).zxy; float px = max(length(fwidth(p)), 1e-5);
  vec3 bt = cor; float me = tW.x*iLu(textureLod(tC, tA, 9.).rgb) + tW.y*iLu(textureLod(tC, tB, 9.).rgb) + tW.z*iLu(textureLod(tC, tD, 9.).rgb), det = clamp(iLu(bt)/max(me, .002), .25, 2.4);
  #if PARTE_I < 2
    vec3 B = iBanco(p, n); vec2 b = B.xy; float larg = B.z, sem = float(PARTE_I == 0), lado = 0.; bool porta = abs(p.y) > .60;
    // o modelo troca de tecido por triângulo e a divisa saía em serra: aqui quem decide é a costura, igual nos dois materiais
    float dv = abs(b.x) - larg, mi = porta ? float(PARTE_I) : 1. - smoothstep(-px, px, dv); if(PARTE_I == 0 && !porta) mi *= step(-.034, dv)*step(.12, p.z > .62 ? n.x : max(n.x, n.z - .3));
    vec3 c = iA; if(mi > .001) c = mix(iA, iDesenho(porta ? vec2(p.x, p.z) : b, iB, px), mi);
    if(!porta){ float e = .0012; vec2 bx = b + vec2(e, 0.), by = b + vec2(0., e); float h0 = iAlt(b, larg); vec2 g = vec2(iAlt(bx, larg) - h0, iAlt(by, larg) - h0)/e*(1. - smoothstep(.002, .008, px)); float sy = sign(p.y); gI -= vec3(0., g.x*sy, 0.) + (n.z > .62 ? vec3(g.y, 0., 0.) : vec3(0., 0., g.y));
      float s = abs(b.x) - larg; c *= 1. - .45*exp(-s*s/.0000200); float pt = iPonto(b, larg, px, lado); c = mix(c, iF*(.8 + .4*det), pt); }
    // uso: o motorista entra e sai roçando a aba; o assento lustra; o encosto desbota no sol; mancha onde cai comida
    float mot = step(iMeioX, p.x)*step(0., p.y), aba = smoothstep(larg + .02, larg + .075, abs(p.y) - .345 + .0)*step(.345, abs(p.y))*mot, ru = iF2(p.yx*31. + iSem), ru2 = iF2(vec2(b.x, b.y)*7. + iSem*3.);
    float gas = aba*smoothstep(.62 - .45*iIdade, .80, ru*.6 + .4*iIdade)*smoothstep(.15, .6, iIdade); c = mix(c, vec3(iLu(c))*1.45 + .012, gas*.65);
    float man = smoothstep(.60 - .10*iIdade, .74, ru2)*step(.62, n.z + .1)*iIdade; c *= 1. - .34*man; c = mix(c, c*vec3(1.02, .93, .78), .35*iIdade); float sol = smoothstep(.93, 1.10, p.z)*smoothstep(-.2, .7, n.z + .3)*iIdade; c = mix(c, vec3(iLu(c))*1.5 + .02, .5*sol);
    // rasgo na aba do motorista, com a espuma aparecendo: só em carro velho
    if(iIdade > .66 && mot > .5){ vec2 q = vec2(p.x - (.13 + .10*iR(vec2(iSem, 4.))), abs(p.y) - .345 - .195); float w = .011*(1. - pow(min(abs(q.x)/.055, 1.), 2.)) + .004*(iN(q*240.) - .5), r = abs(q.y + .010*sin(q.x*40.)) - w; float in_ = (1. - smoothstep(-px, px + .0006, r))*step(abs(q.x), .055)*step(.2, n.z); c = mix(c, vec3(.42, .30, .11)*(.55 + .6*iN(q*900.)), in_); c *= 1. - .6*step(0., r)*smoothstep(.005, .0, r)*step(abs(q.x), .058)*step(.2, n.z); orm.g = mix(orm.g, 1., in_); }
    cor = c*det; orm.g = clamp(orm.g*(1. - .22*aba*iIdade), .05, 1.); orm.b = 0.;
  #elif PARTE_I == 2   // painel, console e forro de porta
    vec3 c = iA; float cima = smoothstep(.55, .92, n.z), r1 = iF2(p.xy*9. + iSem), r2 = iN(p.xy*160.);
    float sol = cima*smoothstep(.20, .62, p.x)*iIdade; c = mix(c, vec3(iLu(c))*1.9 + vec3(.022, .020, .017), .55*sol*(.6 + .6*r1));
    float po = cima*(.12 + .30*iIdade)*(.35 + 1.1*r1)*(.7 + .5*r2); c = mix(c, vec3(.165, .150, .125), clamp(po, 0., .6)*.55); orm.g = mix(orm.g, .92, po);
    if(iIdade > .8 && p.x > .45 && cima > .3){ vec2 q = p.yx*vec2(1.9, 3.4) + iSem; float a = iN(q) + .30*iN(q*3.1) - .62, w = length(vec2(dFdx(a), dFdy(a)))/px, tr = iFx(a/max(w, .3), .0011 + .0010*iN(q*9.), px)*smoothstep(.35, .55, iN(q*.7 + 11.)); c = mix(c, vec3(.006), tr*.9); c = mix(c, c*1.6, .5*smoothstep(.006, .0015, abs(a/max(w, .3)))*(1. - tr)); }      // sol racha o painel velho
    float mao = smoothstep(.10, .02, length(vec2(p.x - .32, p.y)))*smoothstep(.55, .4, p.z); orm.g *= 1. - .30*mao*(.4 + iIdade); c *= 1. - .15*mao;
    float porta = smoothstep(.60, .64, abs(p.y)), pe = porta*smoothstep(.42, .28, p.z)*iIdade; float ris = smoothstep(.62, .70, iN(vec2(p.x*7. + p.z*31., p.z*260.)))*pe; c = mix(c, c*2.1 + .01, ris*.6);
    cor = c*det; orm.b = 0.;
  #elif PARTE_I == 3   // carpete: tapete de borracha, areia do pé, mancha
    vec3 c = iA; vec2 q = vec2(p.x - .30, abs(p.y) - .335); float r = length(max(abs(q) - vec2(.215, .165), 0.)) - .035, tp = (1. - smoothstep(-px, px, r))*step(.7, n.z); float ne = abs(fract(p.x/.0125) - .5)*.0125, ner = 1. - smoothstep(.0022, .0036 + px, ne); float me2 = (1. - smoothstep(-px, px, r + .028));
    float mot = step(0., p.y)*step(.0, p.x), ar = iN(p.xy*620.)*.6 + iN(p.xy*250.)*.4, on = iF2(p.xy*8. + iSem); cor = c*det*(.75 + .5*on); vec3 bo = vec3(.016)*(1. + .9*ner*me2*(1. - smoothstep(.002, .006, px))); cor = mix(cor, bo, tp); orm.g = mix(orm.g, .62, tp);
    float are = smoothstep(.72 - .20*iIdade - .10*mot, .86, ar*.55 + on*.45 + .10*mot)*step(.6, n.z); are = mix(are, .16*(on + .3*mot)*step(.6, n.z), smoothstep(.0012, .005, px)); cor = mix(cor, vec3(.30, .235, .150)*(.6 + .7*iN(p.xy*900.)), are*(.55 + .4*iIdade)); cor *= 1. - .25*smoothstep(.55, .7, on)*iIdade; orm.b = 0.;
  #elif PARTE_I == 4   // forro do teto: amarela com o tempo
    float on = iF2(p.xy*4. + iSem); cor = mix(iA, iA*vec3(1., .88, .66), iIdade*(.35 + .5*on))*det*(1. - .12*smoothstep(.55, .75, on)*iIdade); orm.b = 0.;
  #elif PARTE_I == 5   // volante: o gasto às 10h e 2h, brilho de mão, costura por dentro
    vec3 ex = normalize(iVol.xyz), up = normalize(vec3(0., 1., 0.) - ex*ex.y), la = cross(ex, up); vec2 q = vec2(dot(vPo, la), dot(vPo, up)); float an = atan(q.y, q.x), R = length(q), al = dot(vPo, ex)*iVol.w; float hora = min(abs(an - .55), abs(an - 2.59)), mao = exp(-pow(hora/.30, 2.)), topo = exp(-pow((an - 1.57)/.25, 2.))*.5;
    float ru = iF2(vec2(an*9., R*70.) + iSem), g = clamp(max(mao, topo*iIdade)*(.35 + .9*iIdade), 0., 1.); vec3 c = iA*det; float des = smoothstep(.62, .40, ru + .35*(1. - g))*g*smoothstep(.12, .4, iIdade); c = mix(c, iA*2.3 + vec3(.012, .010, .007), des*.55); c = mix(c, c*.72, g*.5*(1. - des)); orm.g = mix(orm.g, .30, g*.75*(1. - .5*des)); 
    if(iDupla > .5 || iIdade < .5){ float px2 = max(length(fwidth(vPo)), 1e-5), s = al + .0015, dir = step(R, .1845); float f = fract(an*R/.0070), z = iFx(abs(s) - .0022 - .0016*(abs(f - .5)*2. - .5), .0006, px2); float junta = iFx(s, .0007, px2); c = mix(c, vec3(.004), junta*dir*.8); c = mix(c, iF, z*dir*(1. - smoothstep(.0015, .004, px2))); }
    cor = c; orm.b = 0.;
  #endif
}`;
const uniao = (f, x, sem, larg) => ({ iLiga: LIGA, iIdade: { value: idade(f) }, iDes: { value: D[f.des] || 0 }, iDupla: { value: f.dupla || 0 }, iMeioX: { value: x }, iSem: { value: sem }, iA: { value: L(f.a) }, iB: { value: L(f.b) }, iC: { value: L(f.c) }, iD: { value: L(f.d) }, iF: { value: L(f.fio) }, iVol: { value: new THREE.Vector4(0, 0, 1, 1) } });
/** veste um triplanar com uma parte do interior: 0 lado do banco, 1 miolo, 2 painel, 3 carpete, 4 forro, 5 volante */
function veste(m, parte, u){ const ob = m.onBeforeCompile; m.userData.interior = u; m.onBeforeCompile = (s, r) => { ob.call(m, s, r); Object.assign(s.uniforms, u);
    s.vertexShader = s.vertexShader.replace('varying vec3 vPt, vNt;', 'varying vec3 vPt, vNt, vPo;').replace('vPt=(uPeca', 'vPo=position; vPt=(uPeca');
    const F = s.fragmentShader, a = 'vec2 trI(vec2 c)', b = 'vec3 tOrm=trS(tO);', c = '#include <clearcoat_normal_fragment_begin>'; if (![a, b, c].every((q) => F.includes(q))){ console.warn('interior: material diferente do esperado'); return; }
    s.fragmentShader = F.replace(a, GLSL.replace('%PARTE%', parte) + '\n' + a).replace(b, b + ' vec3 gInt=vec3(0.); iVeste(diffuseColor.rgb,tOrm,gInt); diffuseColor.rgb=clamp(diffuseColor.rgb,vec3(0.),vec3(1.));').replace(c, '{ vec3 nI=normal+normalMatrix*(transpose(mat3(uPeca))*gInt.yzx); float lI=dot(nI,nI); if(lI>1e-8) normal=nI*inversesqrt(lI); }\n' + c); };
  m.customProgramCacheKey = () => 'interior1p' + parte; return m; }
/** fecha os furos entre os dois tecidos do banco: a malha enxuta simplificou cada um sozinho e a divisa abriu. Só acrescenta triângulo com vértice que já existe */
export function fechaBanco(geo, partes){
  const P = geo.attributes.position.array, T = partes.filter((p) => p.mat === 'tecido' || p.mat === 'tecido2'); if (T.length < 2) return 0; const S = .0009, cel = new Map(), id = new Map(), C = [];
  const solda = (v) => { let r = id.get(v); if (r !== undefined) return r; const x = P[v * 3], y = P[v * 3 + 1], z = P[v * 3 + 2], a = Math.floor(x / S), b = Math.floor(y / S), c = Math.floor(z / S); for (let i = -1; i < 2; i++) for (let j = -1; j < 2; j++) for (let k = -1; k < 2; k++) for (const q of cel.get((a + i) + ',' + (b + j) + ',' + (c + k)) || []) if (Math.abs(P[C[q] * 3] - x) < S && Math.abs(P[C[q] * 3 + 1] - y) < S && Math.abs(P[C[q] * 3 + 2] - z) < S){ id.set(v, q); return q; } r = C.length; C.push(v); const ch = a + ',' + b + ',' + c; if (cel.has(ch)) cel.get(ch).push(r); else cel.set(ch, [r]); id.set(v, r); return r; };
  const A = new Map(); for (const p of T) for (let i = 0; i < p.I.length; i += 3){ const q = [solda(p.I[i]), solda(p.I[i + 1]), solda(p.I[i + 2])]; if (q[0] === q[1] || q[1] === q[2] || q[0] === q[2]) continue; for (let e = 0; e < 3; e++){ const a = q[e], b = q[(e + 1) % 3], k = b + ':' + a; if (A.has(k)) A.delete(k); else A.set(a + ':' + b, [a, b]); } }
  const vai = new Map(); for (const [a, b] of A.values()) (vai.get(b) || vai.set(b, []).get(b)).push(a);      // anda ao contrário da beira: o remendo sai virado para o mesmo lado
  const novo = []; for (const [ini] of vai) while ((vai.get(ini) || []).length){ const L = [ini]; let v = vai.get(ini).pop(), ok = false; while (v !== undefined && L.length < 240){ if (v === ini){ ok = true; break; } const j = L.indexOf(v); if (j > 0){ const R = L.splice(j); tampa(R); L.push(v); } else L.push(v); v = (vai.get(v) || []).pop(); } if (ok) tampa(L); }
  function tampa(L){ if (L.length < 3 || L.some((q) => Math.abs(P[C[q] * 3 + 2]) > .6)) return;      /* forro de porta é folha aberta: não fecha */ let per = 0; for (let i = 0; i < L.length; i++){ const a = C[L[i]] * 3, b = C[L[(i + 1) % L.length]] * 3; per += Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]); } if (per > 2.6) return; L = L.slice(); while (L.length > 2){ let m = 1e9, k = 0; for (let i = 0; i < L.length; i++){ const a = C[L[(i + L.length - 1) % L.length]] * 3, b = C[L[(i + 1) % L.length]] * 3, d = Math.hypot(P[a] - P[b], P[a + 1] - P[b + 1], P[a + 2] - P[b + 2]); if (d < m){ m = d; k = i; } } const n = L.length; novo.push(C[L[(k + n - 1) % n]], C[L[k]], C[L[(k + 1) % n]]); L.splice(k, 1); } }
  if (novo.length){ const p = T[0], I = new Uint32Array(p.I.length + novo.length); I.set(p.I); I.set(novo, p.I.length); p.I = I; } return novo.length / 3; }
/** materiais do interior de um carro. partes: [{mat, I}] e posições, no espaço do jogo; paraEles: matriz para o espaço do ateliê */
export function interiorDe(TEX, info, geo, partes, paraEles){
  const fechou = fechaBanco(geo, partes); if (typeof window !== 'undefined') (window.__fechou ??= {})[info.id] = fechou;
  const f = fichaDe(info.id); let sem = 0; for (const c of info.id) sem = (sem * 31 + c.charCodeAt(0)) % 97; const P = geo.attributes.position.array, e = paraEles.elements; let lo = 1e9, hi = -1e9;
  for (const p of partes) if (p.mat === 'tecido' || p.mat === 'tecido2') for (let i = 0; i < p.I.length; i += 7){ const k = p.I[i] * 3, y = e[0] * P[k] + e[4] * P[k + 1] + e[8] * P[k + 2] + e[12]; if (Math.abs(y) > .6) continue; const x = e[2] * P[k] + e[6] * P[k + 1] + e[10] * P[k + 2] + e[14]; if (x < lo) lo = x; if (x > hi) hi = x; }
  const meio = (lo + hi) / 2 + .02, u = () => uniao(f, meio, sem), T = (n, p) => triplanar(TEX, n, {}, p), pelo = f.lado === VEL ? { sheen: .18, sheenRoughness: .5, sheenColor: L(f.d).lerp(new THREE.Color(.12, .12, .12), .6) } : f.lado === COU ? {} : { sheen: .2, sheenRoughness: .6, sheenColor: new THREE.Color(.16, .16, .165) }, M = {};
  M.tecido = veste(T(f.lado, pelo), 0, u()); M.tecido2 = veste(T(f.meio, f.meio === FUR ? {} : pelo), 1, u());
  const pn = u(); pn.iA.value = L(f.pc); M.painel = veste(T(f.pn, { side: THREE.DoubleSide }), 2, pn); const cp = u(); cp.iA.value = L(f.ano < 2000 ? '#38332f' : '#232326'); M.carpete = veste(T('tecido/carpete', { side: THREE.DoubleSide }), 3, cp);
  const fo = u(); fo.iA.value = L(f.ano > 2022 ? '#5d5e61' : '#908d85'); M.forro = veste(T('tecido/forro', { side: THREE.DoubleSide }), 4, fo); const vo = u(); vo.iA.value = L('#161617'); if (info.eixoVolante) vo.iVol.value.set(...info.eixoVolante, 1); M.volante = veste(T(f.ano < 2002 ? GRA : COU), 5, vo);
  for (const k in M){ M[k].name = k; M[k].userData._tri.uPeca.value = paraEles; } return M; }
