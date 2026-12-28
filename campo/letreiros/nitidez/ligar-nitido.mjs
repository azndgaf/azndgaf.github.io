// node campo/letreiros/nitidez/ligar-nitido.mjs PASTA/paulista [--confere]
// Chão e fachada nítidos de perto, para a imagem nativa com MSAA. Nenhuma textura nova: só conta e as fotos que o jogo já tem.
// Chão (ground.js): grão fino no concreto e no asfalto, piso tátil com relevo, folha com forma de folha, chiclete, junta fina.
// Fachada (city.js): grão fino na parede, vidro que reflete o outro lado da rua, reflexo do sol pequeno, prateleira com produto.
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const A = path.dirname(fileURLToPath(import.meta.url)), R = process.argv[2]; if (!R) throw new Error('diga a pasta do jogo: PASTA/paulista'); const J = path.join(R, 'js'), F = {}, le = (n) => F[n] ??= fs.readFileSync(path.join(J, n), 'utf8'), erros = [];
if (le('ground.js').includes('pisoTatil')){ console.log('nitidez do chão e da fachada: já estava ligada'); process.exit(0); }
const troca = (n, a, b) => { const k = le(n).split(a).length - 1; if (k !== 1) erros.push(`${n}: "${a.slice(0, 90)}" achado ${k} vezes`); else F[n] = F[n].replace(a, () => b); };
const G = 'ground.js', C = 'city.js';
// ---------- chão
troca(G, 'vec2 ripples(vec2 p, float t){', `// altura do piso tátil: barras no sentido da caminhada, bolinhas perto da travessia. p em metros dentro da placa de 40 cm
float pisoTatil(vec2 p, float alerta, float px){ float b;
  if(alerta > .5){ vec2 q = abs(fract(p/.0667) - .5)*.0667; b = 1. - smoothstep(.0105 - px, .0165 + px, length(q)); }
  else { float y = abs(fract(p.y/.1) - .5)*.1, x = .5*.4 - abs(p.x - .2); b = (1. - smoothstep(.0125 - px, .0185 + px, y))*smoothstep(.012 - px, .024 + px, x); }
  return b; }
// folha caída: uma por casa, em grades giradas. Devolve cor e quanto cobre
vec4 folhaCaida(vec2 p, float dens, float px, float k){ float c = cos(k*1.9 + .4), s = sin(k*1.9 + .4); p = mat2(c, -s, s, c)*p/(.115 + .02*k); vec2 i = floor(p), f = fract(p) - .5; float h = hash21(i + k*17.), h2 = hash21(i + k*31. + 5.), h3 = hash21(i + 57. + k); if(h > dens) return vec4(0.);
  float a = h2*6.2832, L = .27 + .17*h3; f += (vec2(h2, h3) - .5)*.18; vec2 q = vec2(f.x*cos(a) + f.y*sin(a), f.y*cos(a) - f.x*sin(a)); q.y += q.x*q.x*(h3 - .5)*1.2; float u = q.x/L, w = L*(.30 + .16*h2)*max(1. - u*u, 0.)*(1. + .35*u), e = px/.115;
  float dentro = smoothstep(w + e, w - e - .012, abs(q.y))*step(abs(u), 1.); float talo = smoothstep(.012 + e, .004, abs(q.y))*step(-1.35, u)*step(u, -.9);
  vec3 cor = mix(mix(vec3(.115, .062, .022), vec3(.205, .125, .032), h2), vec3(.060, .075, .020), step(.82, h3)); cor *= .72 + .5*step(0., q.y)*(.6 + .4*h) + .25*smoothstep(.02, .0, abs(q.y)); cor *= .8 + .4*vnoise(p*9.);
  return vec4(cor, max(dentro, talo*.8)); }
vec2 ripples(vec2 p, float t){`);
troca(G, 'vec3 N = vec3(0.,1.,0.);\n', 'vec3 N = vec3(0.,1.,0.); vec2 dNx = vec2(0.); float pxG = max(length(gx), length(gy));\n');
troca(G, 'float seam = smoothstep(.007,0.,min(min(sf.x,1.-sf.x)*3.6,min(sf.y,1.-sf.y)*2.4)/3.);', 'float dJ = min(min(sf.x,1.-sf.x)*3.6,min(sf.y,1.-sf.y)*2.4), wJ = max(.0045, pxG*.6), seam = (1. - smoothstep(wJ*.6, wJ*1.5, dJ))*min(1., .0060/wJ);');
troca(G, 'alb = mix(alb, mix(alb*.45, vec3(.26,.19,.075), uTex), seam);', `alb = mix(alb, mix(alb*.45, vec3(.115,.092,.052), uTex), seam);
    if(!plaza && pxG < .02){ vec2 cg = vW.xz/.46, ig = floor(cg), fg2 = fract(cg) - .5; float hg = hash21(ig + 7.), rg = .010 + .012*hash21(ig + 19.); vec2 dg = (fg2 - (vec2(hash21(ig + 3.), hash21(ig + 11.)) - .5)*.8)*.46; dg.x *= .75 + .5*hg; alb *= 1. - .5*step(hg, .34)*smoothstep(rg + pxG, rg*.7 - pxG*.5, length(dg))*smoothstep(.02, .006, pxG); }     // chiclete velho`);
troca(G, 'alb = mix(alb, vec3(.4,.31,.05), smoothstep(.22,.17,abs(az-19.6))*(.6+.4*step(.3,fract(x*4.)))*.8);', `{ float ft = az - 19.4; if(ft > -.03 && ft < .43){ vec2 pt = vec2(fract(x/.4)*.4, ft); float idt = floor(x/.4), ht = hash21(vec2(idt, sign(z))), al = step(di, 15.6), e = .004 + pxG; float h0 = pisoTatil(pt, al, pxG), some = smoothstep(.035, .012, pxG);
        dNx = vec2(h0 - pisoTatil(pt + vec2(e, 0.), al, pxG), (h0 - pisoTatil(pt + vec2(0., e), al, pxG))*sign(z))*.0045/e*1.6*some; float borda = min(min(pt.x, .4 - pt.x), min(ft, .4 - ft)), junta = 1. - smoothstep(.002, .006 + pxG, borda), gasto = smoothstep(.45, .8, vnoise(vW.xz*3.1)*.6 + vnoise(vW.xz*17.)*.4);
        vec3 am = mix(vec3(.43, .42, .395), vec3(.37, .36, .335), ht)*(.78 + .3*ht); am = mix(am, vec3(.24, .235, .22), gasto*(.25 + .5*h0)); am *= mix(1., mix(.66, 1.06, h0), some); am *= 1. - .5*junta; if(ht > .965) am = alb*.8; alb = mix(alb, am, smoothstep(-.004 - pxG, .004, ft)*(1. - smoothstep(.396, .404 + pxG, ft))); } }`);
troca(G, "float leaf = step(.86-.2*clamp(near,0.,1.), vnoise(vW.xz*11.))*clamp(near,0.,1.);\n      alb = mix(alb, vec3(.085,.055,.02)*(.5+hash21(floor(vW.xz*11.))), leaf);", `near = clamp(near, 0., 1.)*smoothstep(.12, .62, vnoise(vW.xz*.8 + 5.) + .35*near); if(near > .01){ float longe = smoothstep(.010, .030, pxG); alb = mix(alb, vec3(.10, .066, .026), longe*near*.22);
        if(longe < 1.){ vec2 sb = vec2(.006, .004); for(int k = 0; k < 3; k++){ float fk = float(k), dn = near*(.42 - .08*fk); alb *= 1. - .38*folhaCaida(vW.xz + sb, dn, pxG + .004, fk).a*(1. - longe); vec4 fl = folhaCaida(vW.xz, dn, pxG, fk); alb = mix(alb, fl.rgb, fl.a*(1. - longe)); } } }`);
troca(G, 'alb *= tc*mix(.6, 1., ta.r);\n    vec3 nn = tn*2.-1.;', `vec3 nn = tn*2.-1.;
    // de perto, a mesma foto numa escala menor dá o grão que falta; some antes de repetir
    float fino = smoothstep(.0052, .0014, pxG); if(fino > .01 && !park){ mat2 Rf = mat2(.8, .6, -.6, .8); vec2 gxf = Rf*gx, gyf = Rf*gy; vec3 df, nf; float ff;
      if(road || median){ vec2 uf = Rf*vW.xz/.61; df = textureGrad(tAsf, uf, gxf/.61, gyf/.61).rgb*9.6; nf = textureGrad(tAsfN, uf, gxf/.61, gyf/.61).rgb*2. - 1.; ff = .55; }
      else if(plaza){ df = vec3(1.); nf = vec3(0.); ff = 0.; }
      else { vec2 uf = Rf*vW.xz/.53; df = textureGrad(tCon, uf, gxf/.53, gyf/.53).rgb*4.3; nf = textureGrad(tConN, uf, gxf/.53, gyf/.53).rgb*2. - 1.; ff = .75; float gr = vnoise(vW.xz*420.)*.6 + vnoise(vW.xz*173.)*.4; tc *= 1. + (gr - .5)*.42*fino; }
      tc *= mix(vec3(1.), vec3(clamp(dot(df, vec3(.333)), .35, 1.8)), ff*fino); nn.xy += (nf.xy*Rf)*.8*ff*fino; }
    alb *= tc*mix(.6, 1., ta.r);`);
troca(G, 'N = normalize(vec3(nn.x*1.25, nn.z, nn.y*1.25));', 'N = normalize(vec3(nn.x*1.25 + dNx.x, nn.z, nn.y*1.25 + dNx.y));');
// ---------- fachada
troca(C, '          alb *= wt;\n', `          { float pxW = max(length(wx), length(wy)), fino = smoothstep(.007, .0018, pxW); if(fino > .01){ vec3 df = textureGrad(tWcon, vUv.yx/.57 + seed, wx.yx/.57, wy.yx/.57).rgb*4.4; float gr = vnoise(vUv*230.)*.6 + vnoise(vUv*97.)*.4; wt *= mix(1., clamp(dot(df, vec3(.333)), .4, 1.7), .5*fino)*(1. + (gr - .5)*.3*fino); } }     // grão de perto
          alb *= wt;\n`);
troca(C, 'skyRef(Rg)*fr*1.3 + uSunCol*pow(max(dot(Rg,uSunDir),0.),420.)*3.*sunShadow(vW, N);', 'vidroRua(vW, Rg, id, seed)*fr*1.3 + uSunCol*pow(max(dot(Rg,uSunDir),0.),5200.)*14.*sunShadow(vW, N);');
troca(C, 'pr = hash21(vec2(floor(zm*5.), floor(ym/.42)) + rid + 3.);\n', 'pr = 0.; float pxI = length(fwidth(vUv))*(1. + zm*.5);\n');
troca(C, 'sc = mix(vec3(.62,.6,.56), mix(vec3(.2,.17,.14), pal(pr)*.5+.28, step(.25,pr)*smoothstep(.05,.12,fract(ym/.42))), step(ym, 2.2)*step(.25, ym)*(cat < .5 ? 0. : 1.));', 'sc = mix(vec3(.62,.6,.56), produtos(vec2(zm, ym), rid.x*3.1 + rid.y + 3., pxI), step(ym, 2.2)*step(.12, ym)*(cat < .5 ? 0. : 1.));');
troca(C, 'float row = floor(hp.y*9.), pr = hash21(vec2(floor(hp.x*34.),row)+rid); wc = mix(vec3(.2,.17,.14), mix(vec3(.5,.46,.4), pal(pr+r3), .38)*(.45+.5*hash21(vec2(pr,row))), smoothstep(.06,.14,fract(hp.y*9.))*step(.2,pr)*step(hp.y,.8));', 'wc = mix(vec3(.55,.52,.47), produtos(hp.xy*cs, rid.x*1.7 + rid.y + 9., length(fwidth(vUv))*3.), step(hp.y*cs.y, 2.3));');
troca(C, 'float pr = hash21(vec2(floor(X*7.), floor(Y*5.)) + rid); cb = mix(cb, pal(pr)*.55+.25, step(.3,Y)*step(Y,.9)*step(.3,pr)*step(.14,fract(X*7.))*step(.1,fract(Y*5.))*.85);', 'cb = mix(cb, produtos(vec2(X, Y), rid.x + rid.y*2.3, length(fwidth(vUv))*2.), step(.18,Y)*step(Y,.95));');
troca(C, 'vec3 roupa = pal(fract(hk*5.7))*.45+.12,', 'vec3 roupa = mix(vec3(dot(pal(fract(hk*5.7)), vec3(.333))), pal(fract(hk*5.7)), .35)*.22+.035,');
troca(C, 'pele = mix(vec3(.86,.66,.5), vec3(.42,.27,.18), fract(hk*11.3));', 'pele = mix(vec3(.50,.36,.27), vec3(.22,.14,.10), fract(hk*11.3)); roupa *= .75 + .5*smoothstep(.22, -.16, px);');
troca(C, 'float row = floor(hp.y*8.), pr = hash21(vec2(floor(hp.x*46.),row)+rid); wc = mix(vec3(.22,.14,.08), pal(pr)*.5+.3, step(.45,pr)*step(.45,hp.y)*smoothstep(.1,.3,fract(hp.y*8.)));', 'wc = mix(vec3(.50,.45,.38), produtos(hp.xy*cs, rid.x*2.9 + rid.y + 17., length(fwidth(vUv))*3.), step(.5, hp.y*cs.y)*step(hp.y*cs.y, 2.35));');
troca(C, 'wc = mix(wc, pal(hash21(vec2(floor(hp.x*18.),5.)+rid))*.5+.15, step(.3,hp.y)*step(hp.y,.62)*step(.25,hash21(vec2(floor(hp.x*18.),3.)+rid)));', 'wc = arara(wc, hp.xy*cs, rid.x*1.3 + rid.y);');
troca(C, 'room = mix(room, mix(pal(hash21(vec2(mi,9.)+rid))*.4+.12, vec3(.75,.7,.62), step(1.62,py))*lc*b*.75, man*(1.-kd));', 'vec3 rm = pal(hash21(vec2(mi,9.)+rid)); rm = mix(vec3(dot(rm, vec3(.333))), rm, .3)*(.12 + .4*hash21(vec2(mi, 23.) + rid)) + .03; rm *= .6 + .6*smoothstep(-.2, .12, px); room = mix(room, mix(rm*mix(1., .5, step(py, 1.08)), vec3(.62,.58,.52), step(1.62,py))*lc*b*.75, man*(1.-kd));');
troca(C, 'glass += lampSpec(vW,Rg)*(.25+.75*fr)*(1.-kd);', 'glass += vec3(0.);          // a luminária já vem no reflexo da rua; esta desenhava uma bola branca até de dia');
F.junta = `// vidro da rua: cada folha está um fio fora de prumo, e o que ela mostra é o outro lado da avenida
vec3 vidroRua(vec3 P, vec3 R, vec2 id, float sd){ vec2 t = vec2(hash21(id + sd*91.), hash21(id + sd*37. + 5.)) - .5; R = normalize(R + vec3(t.x, t.y*.6, t.x)*.030 + .0035*sin(vec3(P.y*2.3 + t.x*9., P.x*1.7 + P.z*1.7, P.y*3.1))); return ruaVista(P, R, min(skyRef(R), uAmb*1.9 + .06), .012, 1.); }          // o sol é desenhado à parte, pequeno: o do céu borrado virava uma bola
// arara de roupa: cabides a cada 5 cm em duas alturas
vec3 arara(vec3 parede, vec2 p, float sd){ float alt = p.y > 1.35 ? 1. : 0., topo = mix(1.18, 2.15, alt), i = floor(p.x/.052), h = hash21(vec2(i, alt) + sd), g = hash21(vec2(floor(i/7.), alt + 5.) + sd), comp = .42 + .30*g + .05*h, y = topo - p.y; vec3 c = pal(g); c = mix(vec3(dot(c, vec3(.333))), c, .4)*(.16 + .5*hash21(vec2(floor(i/7.), alt + 9.) + sd)); c *= .55 + .6*sin(3.1416*fract(p.x/.052)); float tem = step(.05, y)*step(y, comp)*step(.12, hash21(vec2(floor(p.x/1.3), alt) + sd)); parede = mix(parede, vec3(.30), step(abs(y - .015), .013)); return mix(parede*(1. - .25*step(0., y)*step(y, comp + .1)), c, tem); }
// prateleira: caixas, potes e garrafas de 7 a 13 cm em tábuas a cada 38 cm. p em metros
vec3 produtos(vec2 p, float sd, float px){ float row = floor(p.y/.38), fy = fract(p.y/.38)*.38, larg = mix(.075, .135, hash21(vec2(row, sd))), i = floor(p.x/larg), fx = fract(p.x/larg)*larg, grupo = floor(i/(2. + floor(3.*hash21(vec2(row, sd + 4.))))); float h = hash21(vec2(grupo, row) + sd), h2 = hash21(vec2(grupo, row) + sd + 21.), alt = mix(.13, .31, h2), tabua = step(fy, .022), ar = .006 + px*.3;
  vec3 c = pal(h)*mix(.55, 1., h2); c = mix(vec3(dot(c, vec3(.333))), c, .62)*.62 + .05; c = mix(c, vec3(.74, .72, .67), step(.72, fract(h*7.7))); vec3 rot = mix(vec3(.80, .78, .72), c*.35, step(.6, fract(h*13.1))); float yy = (fy - .022)/alt; c = mix(c, rot, step(.28, yy)*step(yy, .62)*step(larg*.14, fx)*step(fx, larg*.86)); c *= .62 + .55*smoothstep(0., larg*.5, fx)*smoothstep(larg, larg*.4, fx);
  float cheio = step(.022, fy)*smoothstep(alt + ar, alt - ar, fy - .022)*smoothstep(0., ar, fx)*smoothstep(larg, larg - ar, fx)*step(.10, hash21(vec2(i, row) + sd*3.)); vec3 fundo = vec3(.13, .12, .11)*(.5 + 1.2*fy/.38); c = mix(fundo, c, cheio); c = mix(c, vec3(.42, .40, .37), tabua); float d = smoothstep(.03, .10, px); return mix(c, vec3(.27, .25, .22), d); }
`;
{ const s = le(C), V = (s.match(/\?v=\w+/) || [''])[0], a = 'uniform float uTime, uFlash, uSimple; uniform sampler2D uSigns, tLote;'; troca(C, a, a + ' /*NITIDO*/'); const m = 'void main(){', i = F[C].indexOf(m, F[C].indexOf('/*NITIDO*/')); if (i < 0) erros.push('city.js: main da fachada'); else F[C] = F[C].slice(0, i) + '#define REF_LEVE\nvec3 uRefHor(vec3 c){ return mix(uAmb*.8*uDay + vec3(.02, .017, .016), c, .35); }\n${GLSL_RUA}\n' + F.junta + '    ' + F[C].slice(i);
  troca(C, 'tWcon: { value: tex(', '...UREF, tWcon: { value: tex('); const j = F[C].search(/^import /m); F[C] = F[C].slice(0, j) + `import { GLSL_RUA, UREF } from './lataria.js${V}';\n` + F[C].slice(j); } delete F.junta;
// trava de ponto inválido, por último nos dois
const TRAVA = '\n  { uvec4 bL = floatBitsToUint(gl_FragColor) & 0x7fffffffu; if (any(greaterThanEqual(bL, uvec4(0x7f800000u)))) gl_FragColor = vec4(.03, .032, .035, 1.); gl_FragColor.rgb = clamp(gl_FragColor.rgb, 0., 60.); }';
troca(G, 'gl_FragColor = vec4(mix(col, uFogColor, fogAmt(dist)), 1.);', 'gl_FragColor = vec4(mix(col, uFogColor, fogAmt(dist)), 1.);' + TRAVA); troca(C, 'gl_FragColor = vec4(mix(col,uFogColor,fg), 1. - espK*(1. - fg));', 'gl_FragColor = vec4(mix(col,uFogColor,fg), 1. - espK*(1. - fg));' + TRAVA);
if (!fs.existsSync(path.join(J, 'lataria.js'))) erros.push('rode antes campo/carros/texturas/jogo/ligar-lataria.mjs (o vidro usa o mesmo reflexo da rua)');
if (erros.length){ console.error('nitidez: nada foi gravado.\n' + erros.join('\n')); process.exit(1); } if (process.argv.includes('--confere')){ console.log('nitidez: tudo confere'); process.exit(0); }
for (const n in F) fs.writeFileSync(path.join(J, n), F[n]); console.log('chão e fachada nítidos: ground.js e city.js');
