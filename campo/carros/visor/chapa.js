// chapa.js: o que se vê a 50 cm. Tinta em camadas (verniz, cor, fundo, metal), vinco de chapa dobrada e vidro quebrado. Só GLSL, sem textura: cada coisa é desenhada em metros, na posição de fábrica (vRep), então anda junto com a chapa.
// Entradas por vértice: ver o topo de materiais.js (aRep, aDan, aRis).
export const COMUM = /* glsl */`
  // normalize de vetor nulo dá ponto inválido, e um ponto inválido apaga a tela inteira quando passa pelo brilho (bloom). Aqui nunca
  vec3 nrm(vec3 v){ float l = dot(v, v); return l > 1e-20 ? v*inversesqrt(l) : vec3(0., 1., 0.); }
  vec2 hV(vec2 p){ vec3 q = hC3(vec3(p, 3.7)); return q.xy; }
  // Voronoi 2D: devolve a distância até a divisa e o número da célula
  float celula(vec2 p, out vec2 id){ vec2 i = floor(p), f = fract(p); float a = 9., b = 9.; id = i; for (int y = -1; y <= 1; y++) for (int x = -1; x <= 1; x++){ vec2 g = vec2(x, y), o = hV(i + g)*.86 + .07; float d = length(g + o - f); if (d < a){ b = a; a = d; id = i + g; } else if (d < b) b = d; } return b - a; }
  // o plano do carro que esta superfície mais encara, para desenhar em metros sem esticar
  vec2 plano(vec3 p, vec3 a){ return a.x > max(a.y, a.z) ? p.zy : a.y > a.z ? p.xz : p.xy; }
  // relevo em metros -> normal
  vec3 relevoN(vec3 N, float h){ vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), R1 = cross(sy, N), R2 = cross(N, sx); float det = dot(sx, R1); if (!(abs(det) > 1e-16)) return N; return nrm(abs(det)*N - sign(det)*(dFdx(h)*R1 + dFdy(h)*R2)); }
  // riscos paralelos: 'f' por metro, cada um com começo, fim, largura e força próprios. q = quantos aparecem (0 a 1). De longe vira a média, sem chuvisco
  float riscos(float at, float al, float f, float comp, float q, float px){ float i = floor(at*f), u = abs(fract(at*f) - .5)*2., s = hC(vec3(i, f, 1.)), k = al/comp + s*7., j = floor(k), h = hC(vec3(i, j, f)), e = fract(k), larg = .35 + .6*hC(vec3(i, j, 3.)); float r = step(h, q)*(1. - smoothstep(larg*.55, larg, u))*smoothstep(0., .12, e)*smoothstep(1., .7, e)*(.45 + .55*hC(vec3(j, i, 5.))); return mix(r, q*.30, smoothstep(.35, 1.3, px*f)); }`;

// chapa embolada: vincos desenhados aqui, não na malha, por isso a malha pode ser mais leve
export const NORMAL = /* glsl */`
  #ifdef DANO
  if (vDan.y > .01){
    vec3 fN = nrm(cross(dFdx(vViewPosition), dFdy(vViewPosition))); if (dot(fN, normal) < 0.) fN = -fN;
    float am = clamp(vDan.y, 0., 1.), fa = smoothstep(.10, .75, am)*DUREZA, pxN = length(fwidth(vRep));
    normal = nrm(mix(normal, fN, .16*DUREZA*smoothstep(.08, .6, am)));
    // vinco = onde um ruído liso cruza o zero: linha longa e curva, com um lado subindo e o outro descendo, como chapa que dobrou e não quebrou
    vec3 q1 = vRep*vec3(6.5, 8.5, 6.5) + (nC(vRep*3.) - .5)*1.2, q2 = vRep*21. + 5.; float e = .06, a0 = nC(q1), b0 = nC(q2), m2 = smoothstep(.35, .95, am), r1 = .010 + pxN*3., r2 = .022 + pxN*9.;
    vec3 g1 = (vec3(nC(q1 + vec3(e,0,0)), nC(q1 + vec3(0,e,0)), nC(q1 + vec3(0,0,e))) - a0)/e, g2 = (vec3(nC(q2 + vec3(e,0,0)), nC(q2 + vec3(0,e,0)), nC(q2 + vec3(0,0,e))) - b0)/e;
    normal = nrm(normal - normalMatrix*(g1*clamp((a0 - .5)/r1, -1., 1.)*.34 + g2*clamp((b0 - .5)/r2, -1., 1.)*.20*m2)*fa*(1. - .6*smoothstep(.004, .02, pxN)));
    float onde = smoothstep(.50, .72, nC(vRep*8. + 11.)); dVinco = max(smoothstep(r1*1.5, 0., abs(a0 - .5)), smoothstep(r2*1.3, 0., abs(b0 - .5))*m2*.7)*fa*onde;
  }
  #endif`;

export const TINTA = /* glsl */`
  #ifdef DANO
  #ifndef BORRACHA
  { float rasp = clamp(vDan.x, 0., 1.), am = clamp(vDan.y, 0., 1.), est = clamp(vEst, 0., 1.);
    if (rasp + am + est > .01){
      vec3 aT = abs(nrm(vNl)); vec2 pf = plano(vRep, aT), dr = plano(vRis, aT); float px = length(fwidth(vRep)), D = 0.;      // D = profundidade: .1 verniz, .4 cor, .7 fundo, acima metal
      float desl = smoothstep(.15, .5, length(vRis)), aperto = rasp*(1. - desl); rasp *= desl;
      if (aperto > .01){ float a1 = nC(vRep*vec3(260.)), a2 = nC(vRep*55.); D = max(D, smoothstep(.62 - aperto*.35, .95, a1*.45 + a2*.7)*(.10 + aperto*.30)); }      // apertado contra o obstáculo: verniz moído, em manchas
      if (rasp > .01){ // risco: corre no sentido do deslize, em 48 direções, para não fazer redemoinho entre dois raspões
        float an = length(dr) > .02 ? floor(atan(dr.y, dr.x)*7.6394 + .5)/7.6394 : 0.; vec2 e1 = vec2(cos(an), sin(an)); float al = dot(pf, e1), at = dot(pf, vec2(-e1.y, e1.x)) + (nC(vec3(pf*2.5, 1.)) - .5)*.006;
        float fino = riscos(at, al, 1100., .07, rasp*1.1, px), medio = riscos(at + .0007, al, 330., .22, rasp*.85, px), fundo = riscos(at + .003, al, 85., .45, rasp*rasp*.9, px), larga = smoothstep(.55, 1., nC(vec3(at*34., al*2.2, 2.)) + rasp*.42)*smoothstep(.25, .8, rasp);
        D = max(max(fino*(.22 + .55*rasp), medio*(.45 + .55*rasp)), max(fundo*(.7 + .45*rasp), larga*(.34 + .50*rasp + .35*medio))); D = max(D, smoothstep(.04, .5, rasp)*.10*nC(vec3(at*900., al*30., 4.))); }
      // lasca: a tinta é dura e a chapa não. Na quina da dobra ela solta em placas: a maior mostra o fundo, as do meio chegam no metal
      float quer = max(est*1.25*smoothstep(.38, .70, nC(vRep*11. + 2.)), dVinco*smoothstep(.25, .75, am)*.95) + rasp*.08 + aperto*.34*smoothstep(.35, .7, nC(vRep*13. + 6.)); if (quer > .02){ vec2 w = pf + (vec2(nC(vRep*170.), nC(vRep*170. + 9.)) - .5)*.004, c1, c2; celula(w*105., c1); celula(w*260. + 4., c2); float h1 = hC(vec3(c1, 6.)), h2 = hC(vec3(c2, 7.));
        quer *= .30 + 1.1*nC(vRep*24.); float p1 = smoothstep(.0, .05, quer*.95 - h1), p2 = smoothstep(.0, .05, quer*.55 - h2), mt = smoothstep(.0, .06, quer*.85 - h2 - .02)*max(p1, step(.55, quer)), L = smoothstep(.0009, .006, px); D = max(D, max(max(p1, p2)*.56, mt*.92)*(1. - L) + L*clamp(quer*1.1 - .25, 0., .9)); }
      dSemV = smoothstep(.05, .16, D); dFundo = smoothstep(.36, .43, D); dNu = smoothstep(.66, .74, D);
      normal = relevoN(normal, -(dSemV*.10 + dFundo*.55 + dNu*.35)*.00042*(1. - smoothstep(.0008, .003, px)));
    }
    // fogo por baixo: a tinta escurece em volta de cima do motor, empola em bolha e descasca no meio. uQueima = ponto e quanto (0 a 1)
    if (uQueima.w > .01){ vec3 e = (vRep - uQueima.xyz)*vec3(1., .75, 1.); float r = length(e) + (nC(vRep*7.) - .5)*.16 + (nC(vRep*31.) - .5)*.05, R = .12 + .78*uQueima.w; dQueima = smoothstep(R, R*.45, r);
      float bo = nC(vRep*95.), bg = nC(vRep*42. + 3.), px = length(fwidth(vRep)); normal = relevoN(normal, smoothstep(.52, .80, bo*.55 + bg*.5)*dQueima*.0016*(1. - smoothstep(.002, .008, px))); float des = smoothstep(.62, .95, dQueima)*smoothstep(.54, .60, nC(vRep*17. + 8.)*.72 + nC(vRep*70.)*.25 + nC(vRep*210.)*.10)*smoothstep(.35, .8, uQueima.w); dFundo = max(dFundo, des*.8); dNu = max(dNu, des*smoothstep(.55, .75, nC(vRep*55. + 1.))); }
    // carro inteiro queimando (só no jogo, +X frente). uCarv = cabine, porta-malas, cinza, cofre já tomado;  uCarvB = centro e meio comprimento da cabine, altura da cintura, começo do porta-malas;  uCarvR = pneus;  uCarvP = eixos da frente e de trás, altura do cubo, meia bitola
    if (uCarv.x + uCarv.y + uCarvR.x + uCarvR.y + uCarvR.z + uCarvR.w > .01){ vec3 r = vRep; float nz = (nC(r*2.6) - .5)*.62 + (nC(r*9.) - .5)*.30 + (nC(r*41.) - .5)*.14, k = uCarv.x*1.5 - max(0., abs(r.x - uCarvB.x) - uCarvB.y)*1.15 - max(0., uCarvB.z - r.y)*(1.7 - 1.35*uCarv.x);
      k = max(k, uCarv.y*1.45 - max(0., r.x - uCarvB.w)*1.35 - max(0., .45 - r.y)*.6); k = max(k, uCarv.w*1.5 - max(0., uCarvB.x + uCarvB.y - r.x)*1.2 - max(0., .40 - r.y)*.5); bool dr = r.z > 0.; vec2 e = r.xy - vec2(0., uCarvP.z); float rF = (r.z < 0. ? uCarvR.x : uCarvR.y), rT = (r.z < 0. ? uCarvR.z : uCarvR.w); k = max(k, max(rF*1.35 - length(e - vec2(uCarvP.x, .12))*1.5, rT*1.35 - length(e - vec2(uCarvP.y, .12))*1.5));
      float q2 = smoothstep(.12, .62, k + nz*(1. - .55*uCarv.x)); dQueima = max(dQueima, q2); float px = length(fwidth(vRep)), bo = nC(vRep*95.), bg = nC(vRep*42. + 3.); normal = relevoN(normal, smoothstep(.52, .80, bo*.55 + bg*.5)*q2*.0014*(1. - .7*uCarv.z)*(1. - smoothstep(.002, .008, px)));
      dCinza = uCarv.z*smoothstep(.75, 1., q2)*smoothstep(.95 - .95*uCarv.z, 1.05 - .55*uCarv.z, nC(r*3.3 + 5.)*.55 + nC(r*14.)*.30 + nC(r*60.)*.22 + (r.y - uCarvB.z)*.25); }
    // furo de tiro: buraco, borda virada para dentro com o metal à mostra, tinta lascada em volta e uma mossa rasa. uFuro[i] = ponto de fábrica e raio
    if (uNF > 0){ float pxF = length(fwidth(vRep))*.7 + 1e-6; for (int i = 0; i < 12; i++){ if (i >= uNF) break; vec3 e = vRep - uFuro[i].xyz; float R = uFuro[i].w, r = length(e); if (r > R*9.) continue; float nq = nC(vRep*620. + float(i)*7.), an = r*(.82 + .36*nq), la = r*(.70 + .60*nC(vRep*300. + float(i)*3.));
        float bur = smoothstep(R + pxF, R - pxF, r)*min(1., R*2.2/pxF), nu = smoothstep(R*2.1 + pxF, R*1.6 - pxF, an), fu = smoothstep(R*4.4 + pxF, R*3.3 - pxF, la); dFuro = max(dFuro, bur); dNu = max(dNu, nu); dFundo = max(dFundo, fu); dSemV = max(dSemV, fu);
        vec3 dr = e/max(r, 1e-5); float f = 1.1*smoothstep(R*2.5, R*1.1, r) + .20*smoothstep(R*9., R*4., r)*smoothstep(R*.5, R*4., r); normal = nrm(normal - normalMatrix*dr*f*DUREZA*(1. - smoothstep(R*1.5, R*5., pxF))); } } }
  #else
    dFundo = .30*clamp(vDan.x, 0., 1.)*nC(vRep*40.);      // borracha ralada: só fica mais clara e fosca
  #endif
  #endif`;

export const APLICA = /* glsl */`
  #ifdef DANO
    material.diffuseColor = mix(material.diffuseColor, material.diffuseColor*.8 + vec3(.10), dSemV*.55); material.diffuseColor = mix(material.diffuseColor, vec3(.19, .195, .20)*(.85 + .3*nC(vRep*420.)), dFundo*.95);      // verniz arranhado esbranquiça; depois vem o fundo cinza da fábrica
    #ifdef CHAPA
      material.diffuseColor = mix(material.diffuseColor, vec3(.10, .101, .105), dNu); material.specularColor = mix(material.specularColor, vec3(.50, .505, .51), dNu); material.roughness = mix(material.roughness, .36 + .16*nC(vRep*300.), dNu);
    #else
      material.diffuseColor = mix(material.diffuseColor, vec3(.035, .034, .033), dNu); material.roughness = mix(material.roughness, .8, dNu);
    #endif
    material.roughness = max(material.roughness, mix(material.roughness, .62, dSemV*(1. - dNu)));
    material.diffuseColor *= 1. - .97*dFuro; material.specularColor *= 1. - dFuro; material.roughness = mix(material.roughness, 1., dFuro);
    float fuli = clamp(vDan.z, 0., 1.)*(.6 + .4*nC(vRep*9.)); material.diffuseColor *= 1. - .93*fuli; material.specularColor *= 1. - .8*fuli; material.roughness = mix(material.roughness, .95, fuli);
    if (dQueima > .001){ vec3 tq = mix(material.diffuseColor*vec3(.62, .45, .30), vec3(.018, .016, .014), smoothstep(.18, .75, dQueima)); material.diffuseColor = mix(material.diffuseColor, mix(tq, vec3(.13, .125, .12), dNu*.5), smoothstep(0., .35, dQueima)); material.specularColor = mix(material.specularColor, vec3(.03), dQueima*.97); material.roughness = mix(material.roughness, .92, dQueima); fuli = max(fuli, dQueima*.97); float cl0 = max(dot(diffuseColor.rgb, vec3(.33)), .06); vec3 lz = totalEmissiveRadiance/cl0; totalEmissiveRadiance *= 1. - .95*dQueima*(1. - .45*dNu);
      // cinza: no mesmo dia não há ferrugem. Aço cinza azulado, fuligem preta que ficou, e branco de cal onde queimou mais quente (em cima e em manchas de borda seca)
      if (dCinza > .001){ vec3 vt = vRep + (vec3(nC(vRep*17.), nC(vRep*17. + 5.), nC(vRep*17. + 11.)) - .5)*.16; float g1 = nC(vt*1.9 + 2.)*.55 + nC(vRep*29.)*.25 + nC(vRep*88.)*.20, g2 = nC(vt*1.4 + 9.)*.42 + nC(vRep*36. + 4.)*.33 + nC(vRep*120.)*.25, gr = nC(vRep*170.), alto = smoothstep(.55, 1.40, vRep.y), esc = nC(vec3(vRep.x*26., vRep.y*2.2, vRep.z*26.));
        vec3 cz = mix(vec3(.011, .0106, .0102), vec3(.060, .060, .062), smoothstep(.36, .72, g1 + .15*alto - .12*esc)); float cal = smoothstep(.44, .80, g2 + .24*alto - .16)*(.30 + .70*gr); cz = mix(cz, vec3(.225, .221, .213), cal*.66); cz = mix(cz, cz*vec3(1.12, .95, .84), smoothstep(.55, .8, nC(vt*3.1 + 7.))*.6); cz *= .80 + .30*gr; material.diffuseColor = mix(material.diffuseColor, cz, dCinza*.85); totalEmissiveRadiance = mix(totalEmissiveRadiance, dot(lz, vec3(.33))*cz*.8, dCinza*.85); } }      // no jogo, a luz da rua já entrou em totalEmissiveRadiance
    #ifdef USE_CLEARCOAT
      material.clearcoat *= (1. - dSemV)*(1. - fuli)*(1. - dFuro); material.clearcoatRoughness = mix(material.clearcoatRoughness, .22, smoothstep(.05, .5, vDan.x + vDan.y*.4));
    #endif
  #endif`;

// uTrin[i] = xyz do ponto da pancada, w = raio da teia (m). uEst: x = 0 inteiro, 1 trincado, 2 estilhaçado; y = 1 laminado (para-brisa) ou 0 temperado
export const VIDRO_COMUM = /* glsl */`
  uniform vec4 uTrin[4]; uniform vec4 uBala[8]; uniform int uNB; uniform vec4 uEst; uniform float uMinA; float gTr = 0., gPo = 0.;
  // teia do laminado: raios quase retos, com cotovelo a cada anel, e cordas entre eles. Devolve x = trinca, y = vidro moído, zw = inclinação do caco
  vec4 teia(vec3 p, vec3 u, vec3 v, vec4 g){ vec3 e = p - g.xyz; vec2 q = vec2(dot(e, u), dot(e, v)); float r = length(q), R = g.w; if (R <= 0. || r > R*1.3) return vec4(0.);
    float px = length(vec2(dFdx(r), dFdy(r)))*.8 + 1e-5, NR = 26., s0 = hC(vec3(g.xy*13., g.z*5.))*40., an = (atan(q.y, q.x + 1e-7)/6.2831853 + .5)*NR, rr = pow(r/R, .62)*9., ri = floor(rr), rf = rr - ri, tr = 0., setor = 0., base = floor(an);
    for (int i = -1; i <= 2; i++){ float k = base + float(i), kk = mod(k, NR), j0 = (hC(vec3(kk, ri, s0)) - .5)*.62, j1 = (hC(vec3(kk, ri + 1., s0)) - .5)*.62, x = k + mix(j0, j1, rf); if (x <= an) setor = kk;
      float d = abs(an - x)*6.2831853/NR*r, hk = hC(vec3(kk, 3., s0)), fim = R*(.35 + .95*hk*hk + .15*hC(vec3(kk, 9., s0))), ini = mod(kk, 2.) > .5 ? R*.12*hC(vec3(kk, 5., s0)) : 0., w = .00115*(1. - .75*min(1., r/fim)) + .00015; if (r > ini && r < fim) tr = max(tr, clamp((w*.5 + px*.5 - d)/px, 0., 1.)*min(1., w/px*1.6 + .12)); }
    float jr = (hC(vec3(setor, ri, s0 + 2.)) - .5)*.7 + .5 + (fract(an) - .5)*(hC(vec3(setor, ri, s0 + 4.)) - .5)*.5, dr = R*pow(max(rr, .05)/9., 1./.62)*1.61/max(rr, .05), da = abs(rf - jr)*dr; if (hC(vec3(setor, ri, s0 + 1.)) < 1.02 - .85*r/R) tr = max(tr, clamp((.0005 + px*.5 - da)/px, 0., 1.)*min(1., .0008/px + .10));
    float lado = step(jr, rf); vec2 ic; celula(q*210., ic); float moe = smoothstep(.034, .008, r*(.72 + .65*nC(vec3(q*70., s0)))); moe *= .55 + .45*hC(vec3(ic, 2.)); moe = max(moe, smoothstep(.10, .02, r)*smoothstep(.62, .9, hC(vec3(ic, 4.)))*.8);
    vec2 t = (hC3(vec3(setor, ri + lado*.5, s0 + 6.)).xy - .5)*.10*smoothstep(R*1.1, R*.1, r) + (hC3(vec3(ic, 8.)).xy - .5)*1.4*moe; return vec4(tr, moe, t); }`;
// antes da luz: trinca e inclinação de cada caco, para o reflexo quebrar junto com o vidro
export const VIDRO_N = /* glsl */`
  #ifdef DANO
  if (uEst.x > .5){
    vec3 nV = nrm(vNl), uV = nrm(abs(nV.y) < .8 ? cross(vec3(0,1,0), nV) : cross(vec3(1,0,0), nV)), wV = cross(nV, uV); vec2 inc = vec2(0.);
    if (uEst.y > .5){ float mx = 0.; for (int i = 0; i < 4; i++){ vec4 q = teia(vRep, uV, wV, uTrin[i]); gTr = max(gTr, q.x); gPo = max(gPo, q.y); float f = uTrin[i].w - length(vRep - uTrin[i].xyz); if (uTrin[i].w > 0. && f > mx){ mx = f; inc = q.zw; } }
      // bala no laminado: furo redondo, vidro moído em volta e teia curta
      for (int i = 0; i < 8; i++){ if (i >= uNB) break; float r = length(vRep - uBala[i].xyz), R = uBala[i].w; if (r > .20) continue; if (r < R*(.85 + .3*nC(vRep*700.))) discard; vec4 q = teia(vRep, uV, wV, vec4(uBala[i].xyz, .125)); gTr = max(gTr, q.x); gPo = max(gPo, max(q.y*.8, smoothstep(R*4.6, R*2., r*(.75 + .5*nC(vRep*330.))))); inc += q.zw*.8; } }
    vec2 pV = vec2(dot(vRep, uV), dot(vRep, wV)), id, id2; float px2 = fwidth(pV.x) + fwidth(pV.y);
    // folha que cedeu: o vidro inteiro moído, só o plástico do meio segura. uEst.z = quanto cedeu
    if (uEst.y > .5 && uEst.z > .02){ float dc = celula(pV*44. + (nC(vec3(pV*14., 4.)) - .5)*3.4, id2), lc = smoothstep(.002, .012, px2), perto = smoothstep(1.1, .1, length(vRep - uTrin[0].xyz)/max(.3, uTrin[0].w)), qz = clamp(uEst.z*1.6, 0., 1.)*(.35 + .65*perto); gTr = max(gTr, mix(smoothstep(.030 + px2*22., .004, dc), .22, lc)*qz); gPo = max(gPo, qz*step(.70, hC(vec3(id2, 3.)))*.38); inc += (hC3(vec3(id2, 7.)).xy - .5)*.42*qz*(1. - lc*.7); }
    if (uEst.y < .5){ // temperado: a folha inteira vira cubinho de uns 9 mm
      float d1 = celula(pV*vec2(105., 92.) + (nC(vec3(pV*22., 1.)) - .5)*1.6, id), lg = smoothstep(.0012, .008, px2); vec2 h = hC3(vec3(id, 1.)).xy; gTr = max(gTr, mix(smoothstep(.16 + px2*60., .03, d1), .34, lg)); gPo = max(gPo, mix(step(.80, h.x)*.45*h.y, .10, lg)); inc = (h - .5)*.34*(1. - lg);
      if (uEst.x > 1.5){ celula(pV*17. + 5., id2); float dente = .010 + .055*pow(hC(vec3(id2, 6.)), 3.) + .012*hC(vec3(id, 9.)); if (vDan.w > dente) discard; } }
    else if (uEst.x > 1.5){ // laminado muito batido: o plástico rasga só no centro da pancada; o resto fica inteiro no lugar
      celula(pV*26., id2); for (int i = 0; i < 4; i++) if (uTrin[i].w > .55 && length(vRep - uTrin[i].xyz) < uTrin[i].w*.085*(.5 + hC(vec3(id2, 4.)))) discard; }
    normal = nrm(normal + normalMatrix*(uV*inc.x + wV*inc.y));
  }
  #endif`;
// opaco no rasante, claro de frente, reflexo por cima sem segunda passada (nada de transmission, que redesenha a cena inteira)
export const VIDRO = /* glsl */`
  float frV = pow(1. - abs(dot(nrm(vViewPosition), normal)), 3.2); float aV = mix(uMinA, .96, frV);
  #ifdef DANO
  if (uEst.x > .5){ float q = max(gTr*.85, gPo); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(.70, .76, .76)*(.10 + dot(gl_FragColor.rgb, vec3(.55)) + luzV*.8), q); aV = max(aV, max(gTr*.80, gPo*.93)); }
  #endif
  gl_FragColor.a = aV;`;
