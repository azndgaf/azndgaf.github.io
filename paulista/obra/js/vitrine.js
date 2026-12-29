// Vitrine de verdade no prédio antigo do jogo (js/city.js): no lugar dos quadradinhos e dos bonecos chapados, a mesma sala fotografada em 3D que a Obra usa, com profundidade.
// Quem liga é ferramentas/ligar-vitrine.mjs. As fotos saem de ferramentas/vitrines.mjs, com os cômodos dos Interiores.
import { carregaSalas, SALA_FUNDO } from './material.js?v=72';
// sala de cada marca do letreiro, na ordem de BRANDS (city.js): 0 bar 1 padaria 2 roupa 3 mercearia 4 barbearia 5 livraria 6 restaurante 7 farmácia 10 portaria 15 escritório 19 moda 21 banco 22 beleza 23 celular
export const DA_MARCA = [21, 21, 21, 21, 0, 1, 6, 6, 7, 7, 7, 7, 2, 2, 19, 19, 23, 5, 22, 23, 1, 1, 1, 1, 6, 0, 0, 1, 10, 19, 21, 22, 21, 0, 7, 2, 5, 1, 0, 10, 21, 6, 7, 2, 5, 1, 0, 4, 21, 6, 7, 19, 3, 1, 0, 3];
export const uniformes = { obSala: { value: null }, uVit: { value: 0 } };
export async function liga(THREE, base = 'obra/'){ uniformes.obSala.value = await carregaSalas(THREE, base); uniformes.uVit.value = 1; }
export const GLSL = `precision highp sampler2DArray; uniform sampler2DArray obSala; uniform float uVit; const float VFUN[${SALA_FUNDO.length}] = float[${SALA_FUNDO.length}](${SALA_FUNDO.map((x) => x.toFixed(2)).join(',')}); const int VMAR[${DA_MARCA.length}] = int[${DA_MARCA.length}](${DA_MARCA.join(',')});
// p no vidro (m, do canto de baixo), d para dentro (z), R largura, altura e fundo da sala. rgb: cor; a: fundo onde bateu, 0 a 1
vec4 vsala(vec2 p, vec3 d, vec3 R, int s, float dist, float vira){ if(vira > .5){ p.x = R.x - p.x; d.x = -d.x; } vec3 q = vec3(p - R.xy*.5, 0.); d.z = max(d.z, 1e-3); vec2 sg = step(0., d.xy)*2. - 1., txy = (sg*R.xy*.5 - q.xy)/(d.xy + sg*1e-6); float t = max(0., min(min(txy.x, txy.y), R.z/d.z)), k = VFUN[s], z; vec2 uv;
  #define VUV(tt) { vec3 h = q + d*(tt); z = clamp(h.z/R.z, 0., 1.); uv = clamp(h.xy/R.xy/(1. + z*k) + .5, .004, .996); }
  if(dist < 26.){ float a = 0., b = t; const int N = 18; for(int i=1;i<=N;i++){ float tt = t*float(i)/float(N); VUV(tt) float pz = textureLod(obSala, vec3(uv, float(s)), 0.).a; if(z > pz + .012 && z < pz + .24){ b = tt; for(int j=0;j<5;j++){ float m = (a+b)*.5; VUV(m) if(z > textureLod(obSala, vec3(uv, float(s)), 0.).a + .006) b = m; else a = m; } t = b; break; } a = tt; } }
  VUV(t) return vec4(textureLod(obSala, vec3(uv, float(s)), clamp(log2(dist/6.)-.6, 0., 6.)).rgb, z); }
`;
// dentro do vão de vidro: térreo com a sala da marca; andar de escritório com uma sala a cada quatro janelas
export const TROCA = `else if((gf && !garage) || (!gf && !resid && kd < .6 && dist < 90.)){
            room = lc*b*.35;
            if(uVit > .5){ vec3 dv = vec3(dot(-V,T), -V.y, dot(V,N)); vec2 pv; vec3 Rv; int sv; float ga;
              if(gf){ float alt = min(cs.y*wr.w, lobby ? 4.6 : 3.7); pv = vec2(f.x*cs.x, f.y*cs.y); Rv = vec3(cs.x, alt, lobby ? 7. : 7.8); sv = lobby ? 10 : VMAR[int(clamp(sidx, 0., 55.))]; ga = b*(lobby ? 2.6 : 1.55); }
              else { float n4 = 4.; pv = vec2((mod(id.x, n4) + f.x)*cs.x, (f.y - .02)*cs.y); Rv = vec3(n4*cs.x, cs.y*.9, 7.); sv = 15; float on4 = step(hash21(vec2(floor(id.x/n4)*3.7 + seed*51., id.y + seed*17.)), pLit + .12); ga = on4*(.7 + .5*h3) + .03 + .25*uDay; }
              float oco = gf ? smoothstep(-.02, .02, pv.y - Rv.y) : 0.; pv.y = min(pv.y, Rv.y);
              vec4 sr = vsala(pv, dv, Rv, sv, dist, step(.5, hash21(vec2(floor(id.x/(gf ? 1. : 4.)), id.y) + seed*7.))); vec3 cz = sr.rgb;
              room = cz*ga*mix(vec3(1.), lc*1.12, .3)*mix(1., .8, sr.a); room = mix(room, vec3(.05,.048,.045)*(.4 + b), oco);
              if(!gf) room = mix(room, vec3(.5,.49,.45)*(.05 + .5*ga)*(.8 + .2*sin(f.y*cs.y*110.)), step(1. - .75*step(.45, r3)*hash21(rid+31.), w.y)); }
          } `;
