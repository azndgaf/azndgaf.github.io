// A cidade: fachadas com salas simuladas atrás do vidro, marcos da Paulista, árvores, mobiliário urbano e horizonte.
import { THREE, R, pick, cv, tx, L, STREETS, PARK, MASP, inStreet, NOISE, LAMP, LEDG, FOGU, U, std, glow, G, boxes, trees, stops, lamps, add, box, cyl, halo } from './shared.js';
import { OSM } from './osm.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

/* ---------- letreiros inventados e pichações (atlas desenhado por código) ---------- */
function signAtlas(){
  const W = 2048, H = 1280, c = cv(W, H), g = c.getContext('2d');
  g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  const names = ['PADARIA FLOR DA AVENIDA', 'LANCHES TIO ZECA', 'FARMÁCIA VIDA & COR', 'ÓTICA LUNETA', 'CAFÉ GAROA', 'BANCO ATLÂNTICO SUL', 'LIVRARIA SABIÁ', 'SUCOS MARACATU',
    'CHAVEIRO 24H', 'PAPELARIA ESTRELA GUIA', 'PASTELARIA DONA CIDA', 'RELOJOARIA PONTEIRO', 'LOTÉRICA TREVO DA SORTE', 'AÇAÍ DO NORTE', 'BOTECO ESQUINA 13', 'BARBEARIA NAVALHA',
    'SAPATARIA PASSO CERTO', 'FLORICULTURA JARDIM', 'TABACARIA FUMAÇA AZUL', 'CHAPA QUENTE BURGERS', 'PIZZARIA FORNO & BRASA', 'MERCADINHO DA VILA', 'COPIADORA XIS', 'CELULARES CONECTA',
    'ESTACIONAMENTO', 'HOTEL GAROA PALACE', 'GALERIA ARCO-ÍRIS', 'CURSOS APROVA+', 'SORVETERIA POLO SUL', 'BANCO MERIDIANO', 'EMPÓRIO MINEIRINHO', 'DROGARIA BEM-ESTAR'];
  const fonts = ['900 76px "Arial Black", Arial, sans-serif', '700 78px Georgia, serif', '700 80px "Trebuchet MS", Verdana, sans-serif', '700 74px "Courier New", monospace', 'italic 700 78px Georgia, serif', '700 84px Impact, "Arial Narrow", sans-serif'];
  const cols = ['#ff3b4a', '#2fa8ff', '#1fd992', '#ffd83a', '#ff62dc', '#ff8a2a', '#f3f5ff', '#9a74ff'];
  names.forEach((n, i) => {
    const x = (i % 4) * 512, y = Math.floor(i / 4) * 128, col = cols[(i * 3 + 1) % cols.length], lightbox = R() < .5;
    if (lightbox){ g.fillStyle = col; g.globalAlpha = .8; g.fillRect(x + 6, y + 10, 500, 108); g.globalAlpha = 1; g.fillStyle = '#0b0b0d'; }
    else { g.fillStyle = '#050506'; g.fillRect(x + 6, y + 10, 500, 108); g.fillStyle = col; }
    g.font = fonts[i % fonts.length]; g.textAlign = 'center'; g.textBaseline = 'middle';
    const fs = Math.min(1, 470 / g.measureText(n).width);
    g.save(); g.translate(x + 256, y + 66); g.scale(fs, Math.max(fs, .72)); g.fillText(n, 0, 0); g.restore();
  });
  for (let t = 0; t < 8; t++){
    const x = (t % 4) * 512, y = (8 + Math.floor(t / 4)) * 128; g.strokeStyle = '#fff'; g.lineWidth = 5; g.lineCap = 'round';
    let px = x + 30;
    for (let k = 0; k < 9 && px < x + 460; k++){
      const w = 26 + R() * 26; g.beginPath(); g.moveTo(px, y + 104);
      for (let j = 0, n = 3 + Math.floor(R() * 3); j < n; j++) g.lineTo(px + R() * w, y + 16 + R() * 90);
      g.stroke(); px += w + 9;
    }
  }
  return tx(c, false);
}

/* ---------- material de fachada: tudo procedural, sem textura repetida ---------- */
// estilos: 0 grelha de concreto · 1 pele de vidro · 2 janelas em fita · 3 pedra escura · 4 térreo · 5/6 relevo claro/escuro
//          7 residencial de pastilha · 8 faixa luminosa · 9 letreiro · 10 toldo
const FVERT = /* glsl */`attribute vec4 aInfo; varying vec3 vW; varying vec3 vN; varying vec2 vUv; varying vec4 vI;
  void main(){ vUv = uv; vI = aInfo; vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; vN = normalize(mat3(modelMatrix)*normal); gl_Position = projectionMatrix*viewMatrix*w; }`;
const facadeMat = new THREE.ShaderMaterial({
  uniforms: { uTime: U.time, uFlash: U.flash, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, uSigns: { value: null }, uSimple: { value: 0 } },
  vertexShader: FVERT,
  fragmentShader: /* glsl */`varying vec3 vW; varying vec3 vN; varying vec2 vUv; varying vec4 vI;
    uniform float uTime, uFlash, uSimple; uniform sampler2D uSigns;
    ${NOISE} ${LAMP} ${LEDG} ${FOGU}
    vec3 skyRef(vec3 r){ vec3 c = mix(uFogColor*1.25, uFogColor*.8, smoothstep(0.,.7,r.y)); return c + vec3(.10,.07,.04)*smoothstep(.05,-.5,r.y); }
    vec3 pal(float t){ return .55+.45*cos(6.2831*(t+vec3(0.,.33,.67))); }
    float n2(vec2 p){ return vnoise(p)*.65 + vnoise(p*2.3+7.)*.35; }
    vec3 signTex(float idx, vec2 sv){ float cx = mod(idx,4.), cy = floor(idx/4.); return texture2D(uSigns, vec2((cx+sv.x)/4., 1.-(cy+1.-sv.y)/10.)).rgb; }
    vec3 lampSpec(vec3 P, vec3 Rv){ vec3 acc = vec3(0.);
      for(int s=0;s<2;s++){ float side = s==0 ? 1. : -1.;
        for(int k=-1;k<=1;k++){ vec3 Ld = normalize(vec3((floor(P.x/32.+.5)+float(k))*32., 10.3, side*12.) - P); float d = max(dot(Rv,Ld),0.); acc += LAMP_COL*(pow(d,900.)*5. + pow(d,60.)*.09); } }
      return acc; }
    void main(){
      float seed = floor(vI.x*1024.+.5)/1024.; int style = int(vI.y+.5); float FW = vI.z, FH = vI.w;
      vec3 N = normalize(vN); vec3 Vv = cameraPosition - vW; float dist = length(Vv); vec3 V = Vv/dist;
      float h1 = hash21(vec2(seed*91.7,3.1)), h2 = hash21(vec2(seed*37.3,9.2)), h3 = hash21(vec2(seed*11.3,5.5));
      // luz: brilho do céu nublado, postes, LED da FIESP e o rebatido quente da rua
      vec3 light = uFogColor*mix(.5,1.35,N.y*.5+.5) + lampLight(vW,N)*.32 + ledLight(vW,N)
        + vec3(.10,.07,.042)*exp(-max(vW.y,0.)/9.)*(1.-abs(N.y)) + uFlash*vec3(.5,.56,.72)*(.8+.5*N.y);
      vec3 col;
      if(style == 8){
        col = (h1 < .5 ? vec3(.9,.95,1.) : (h1 < .8 ? vec3(1.,.8,.5) : vec3(.5,.7,1.)))*1.4;
      } else if(style == 9){
        col = abs(N.y) > .5 ? vec3(.02) : signTex(floor(h1*32.), clamp(vUv/vec2(FW,FH),0.,1.))*1.7 + vec3(.01);
      } else if(style == 11){
        // letreiro de cobertura: só nomes de banco, hotel e operadora
        float k = mod(floor(seed*1024.+.5),4.); float idx = k < 1. ? 5. : (k < 2. ? 25. : (k < 3. ? 29. : 23.));
        col = abs(N.y) > .5 ? vec3(.02) : signTex(idx, clamp(vUv/vec2(FW,FH),0.,1.))*1.6 + vec3(.01);
      } else if(style == 10){
        vec3 c1 = pal(h1)*.3+.04; col = mix(c1, vec3(.36,.34,.3), step(.5,fract(vUv.x*1.6))*step(.4,h2))*light*(N.y < -.5 ? .5 : 1.);
      } else if(N.y > .5){
        float g = vnoise(vUv*3.), pd = smoothstep(.5,.62,n2(vUv*.25+seed*20.));
        vec3 alb = mix(vec3(.05,.05,.052), vec3(.09,.085,.08), h1)*(.7+.5*g);
        col = alb*light*mix(1.,.5,pd) + skyRef(reflect(-V,N))*pd*(.04+.96*pow(1.-max(V.y,0.),5.));
      } else if(N.y < -.5){
        col = vec3(.04,.034,.027)*(.4+.6*exp(-max(vW.y,0.)/6.));
      } else {
        vec3 T = normalize(cross(vec3(0.,1.,0.),N));
        bool gf = style==4;
        float bw = style==1 ? 1.7 : (style==3 ? 2.4 : (gf ? mix(3.6,5.4,h2) : (style==7 ? 3.6 : 3.2)));
        float fh = gf ? FH : (style==1 ? 3.8 : (style==7 ? 3.0 : 3.4));
        float nb = max(1.,floor(FW/bw+.5)), nf = max(1.,floor(FH/fh+.5));
        vec2 cs = vec2(FW/nb, FH/nf);
        vec2 c = vUv/cs; vec2 id = floor(c), f = fract(c); vec2 fwc = fwidth(c);
        float kd = clamp(max(fwc.x,fwc.y)*4.,0.,1.);
        vec2 rid = id + floor(seed*1024.+.5)*vec2(.37,.61) + floor(N.x*3.+N.z*7.+.25)*13.;
        float r1 = hash21(rid), r2 = hash21(rid+7.7), r3 = hash21(rid+19.3);
        // tipo do vão no térreo: porta de aço, garagem, portaria, banco, bar, farmácia, loja de roupa, loja comum
        float gt = r2; if(gf && h3 > .72) gt = r1 < .12 ? .2 : .28;
        bool shut = gf && gt < .17, garage = gf && gt >= .17 && gt < .23, lobby = gf && gt >= .23 && gt < .34;
        vec4 wr = style==0 ? vec4(.13,.87,.27,.85) : (style==1 ? vec4(.02,.98,.26,.98) : (style==2 ? vec4(0.,1.,.32,.84) : (style==3 ? vec4(.27,.73,.07,.93) : (style==7 ? vec4(.12,.88,.06,.8) : vec4(.04,.96,0.,.745)))));
        if(garage) wr = vec4(.07,.93,0.,.8); if(lobby) wr = vec4(.03,.97,0.,.9);
        float win = 0.;
        if(style < 5 || style == 7) win = smoothstep(wr.x-fwc.x,wr.x+fwc.x,f.x)*(1.-smoothstep(wr.y-fwc.x,wr.y+fwc.x,f.x))*smoothstep(wr.z-fwc.y,wr.z+fwc.y,f.y)*(1.-smoothstep(wr.w-fwc.y,wr.w+fwc.y,f.y));
        // parede: material por prédio (concreto, pintura, pastilha, pedra, vidro), sujeira e água escorrida
        bool darkStone = style==3 || style==6;
        vec3 wallC;
        if(style==1) wallC = h2 < .3 ? vec3(.015,.04,.04) : (h2 < .6 ? vec3(.015,.028,.055) : (h2 < .8 ? vec3(.05,.033,.018) : vec3(.02)));
        else if(darkStone) wallC = mix(vec3(.035,.035,.04),vec3(.07,.05,.042),h2);
        else if(gf) wallC = mix(vec3(.04,.04,.045), vec3(.12,.11,.1), step(.5,h1));
        else {
          float m = floor(h1*6.);
          wallC = m < 1. ? vec3(.30,.29,.27) : (m < 2. ? vec3(.17,.15,.13) : (m < 3. ? vec3(.36,.31,.24) : (m < 4. ? vec3(.2,.25,.3) : (m < 5. ? vec3(.38,.3,.17) : vec3(.44,.43,.41)))));
          wallC *= .7+.5*h2;
        }
        float grime = .7+.45*n2(vUv*vec2(.35,.2)+seed*9.);
        float streak = smoothstep(.45,.8,vnoise(vec2(vUv.x*2.3+seed*40., vUv.y*.11)));
        float drip = (style==0||style==2||style==7) ? smoothstep(wr.z, wr.z-.25, f.y)*smoothstep(.35,.7,vnoise(vec2(vUv.x*5.+seed*7., id.y))) : 0.;
        vec3 alb = wallC*grime*(1.-.35*streak)*(1.-.45*drip)*mix(.55,1.,smoothstep(0.,7.,vW.y));
        float seam = (style==0||style==2||style==5) ? smoothstep(.03,0.,min(min(f.x,1.-f.x)*cs.x, min(f.y,1.-f.y)*cs.y))*(1.-clamp(fwc.x*6.,0.,1.)) : 0.;
        alb *= 1.-.4*seam;
        if(style==7 || (style==0 && h1 > .5)){ vec2 tg = fract(vUv/.06); alb *= 1.-.25*smoothstep(.12,0.,min(tg.x,tg.y))*(1.-clamp(fwidth(vUv.x)*40.,0.,1.)); }   // pastilha
        float gloss = style==1 ? .8 : (darkStone ? .45 : (style==7 ? .2 : .1));
        // prédios com iluminação de fachada: lavagem de luz subindo da base ou descendo do topo
        if(h2 > .7 && style != 4) light += (h1 < .5 ? vec3(1.,.8,.55) : vec3(.6,.75,1.))*.2*(h3 < .5 ? exp(-vUv.y/16.) : exp(-(FH-vUv.y)/12.));
        vec3 wall = alb*light*.8 + skyRef(reflect(-V,N))*(.04+.96*pow(1.-max(dot(V,N),0.),5.))*gloss;
        col = wall;
        if(win > .001){
          vec2 w = vec2((f.x-wr.x)/(wr.y-wr.x), (f.y-wr.z)/(wr.w-wr.z));
          bool resid = style==7 || (style==0 && h2 > .6);
          float occ = .25+.9*h3*h3;
          float fl = hash21(vec2(id.y+seed*57., seed*13.));
          float pLit = resid ? .14+.2*h3 : (fl < .3*occ ? .85 : (fl < .55*occ ? .3 : .04));
          float on = step(r1, pLit);
          vec3 cool = mix(vec3(.80,.90,1.), vec3(.86,1.,.9), step(.8,r3)), warm = vec3(1.,.74,.45);
          vec3 lc = resid ? mix(warm, vec3(1.,.86,.66), r3) : mix(cool, warm, step(.82, hash21(vec2(id.y*3.1+seed*5.,seed))));
          float b = (.25+1.1*r2*r2)*on, depth = 4.5;
          if(gf){
            on = 1.; b = .55+.5*r3;
            if(garage){ lc = vec3(.7,.8,1.); b = .1; depth = 14.; }
            else if(lobby){ lc = vec3(1.,.8,.55); b = .5; depth = 9.; }
            else if(gt < .44){ lc = vec3(.78,.9,1.); b = .8; depth = 8.; }
            else if(gt < .57){ lc = vec3(1.,.72,.38); b = .75; depth = 6.; }
            else if(gt < .68){ lc = vec3(.9,.97,1.); b = 1.1; depth = 7.; }
            else if(gt < .84){ lc = vec3(1.,.9,.75); b = .8; depth = 4.; }
            else { lc = vec3(1.,.84,.6); b = .7; depth = 7.; }
            if(hash21(rid+61.) < .14) b *= .12;
          }
          vec3 Ng = normalize(N + T*(hash21(id+seed)-.5)*.035 + vec3(0.,1.,0.)*(hash21(id+seed+5.)-.5)*.035);
          float fr = .04+.96*pow(1.-max(dot(V,Ng),0.),5.);
          vec3 Rg = reflect(-V,Ng);
          vec3 room;
          if(uSimple > .5 || kd > .97){
            room = lc*b*.5;          // caminho barato: reflexo no chão e prédios muito distantes
          } else {
            // interior mapping: um raio entra pela janela e bate em parede, teto ou piso de uma sala imaginária
            vec3 d = vec3(dot(-V,T), -V.y, dot(-V,N));
            vec3 dc = d/vec3(cs.x, cs.y, depth);
            vec2 txy = (step(0.,dc.xy)-f)/(dc.xy+1e-5);
            float tz = -1./min(dc.z,-1e-4);
            float t = min(min(txy.x,txy.y),tz);
            vec3 hp = vec3(f,0.) + dc*t;
            vec3 sc;
            if(t == tz){
              vec3 wc = mix(vec3(.75,.72,.66), vec3(.55,.62,.7), r3);
              if(gf){
                if(garage) wc = vec3(.2)*(.4+.6*step(.5,fract(hp.x*3.)));
                else if(lobby){ wc = mix(vec3(.4,.33,.26), vec3(.62,.56,.48), step(.04,abs(fract(hp.x*4.)-.5))); wc *= 1.-.8*step(hp.y,.26)*step(abs(hp.x-.5),.3); }
                else if(gt < .44){ wc = mix(vec3(.6,.62,.66), pal(r3)*.5+.2, step(.62,hp.y)); wc = mix(wc, vec3(.5,1.6,2.2), step(abs(fract(hp.x*4.)-.5),.3)*step(.3,hp.y)*step(hp.y,.5)*.8); }
                else if(gt < .57){ float row = floor(hp.y*8.), pr = hash21(vec2(floor(hp.x*46.),row)+rid); wc = mix(vec3(.22,.14,.08), pal(pr)*.5+.3, step(.45,pr)*step(.45,hp.y)*smoothstep(.1,.3,fract(hp.y*8.))); wc *= 1.-.75*step(hp.y,.34); }
                else if(gt < .68 || gt >= .84){ float row = floor(hp.y*9.), pr = hash21(vec2(floor(hp.x*34.),row)+rid); wc = mix(vec3(.2,.17,.14), mix(vec3(.5,.46,.4), pal(pr+r3), .38)*(.45+.5*hash21(vec2(pr,row))), smoothstep(.06,.14,fract(hp.y*9.))*step(.2,pr)*step(hp.y,.8)); wc *= 1.-.75*step(hp.y,.3)*step(abs(hp.x-.5+.3*(r3-.5)),.28); }
                else { wc = vec3(.7,.68,.64); wc = mix(wc, pal(hash21(vec2(floor(hp.x*18.),5.)+rid))*.5+.15, step(.3,hp.y)*step(hp.y,.62)*step(.25,hash21(vec2(floor(hp.x*18.),3.)+rid))); }
              } else {
                wc *= 1.-.7*step(hp.y,.32)*step(.35,hash21(vec2(floor(hp.x*3.),1.)+rid));
                wc *= 1.-.5*step(.7,hash21(vec2(floor(hp.x*2.),floor(hp.y*2.))+rid+3.))*step(.4,hp.y);
              }
              sc = wc;
            } else if(t == txy.y){
              if(dc.y > 0.){ float lum = (1.-step(.3,abs(fract(hp.x*2.)-.5)))*(1.-step(.2,abs(fract(hp.z*2.5)-.5))); sc = mix(vec3(.7), vec3(3.), lum); }
              else sc = vec3(.16,.14,.12)*(1.6+.6*hp.z);
            } else sc = gf ? vec3(.3,.28,.26) : vec3(.5,.48,.45);
            room = sc*lc*b*mix(1.,.5,-hp.z)*(gf ? .62 : 1.25);
            room = mix(room, lc*b*.5, kd) + sc*vec3(.004,.005,.008)*(1.-on);
            if(on < .5 && r2 > .88 && resid) room += vec3(.2,.3,.55)*(.25+.75*vnoise(vec2(uTime*4.+r1*50.,r2*9.)))*.3;
            if(!gf){
              if(resid){ float cur = step(.5-.3*hash21(rid+31.), abs(w.x-.5)); room = mix(room, (lc*b*.55+vec3(.008))*vec3(.9,.84,.74), cur*step(.3,r3)); }
              else if(r3 < .4){ float lvl = .25+.7*hash21(rid+31.), cov = smoothstep(1.-lvl-.01, 1.-lvl+.01, w.y); float sph = w.y*cs.y*(wr.w-wr.z)*55.; room = mix(room, (lc*b*.5+vec3(.006))*mix(.8+.2*sin(sph), .9, clamp(fwidth(sph)*.6,0.,1.))*vec3(.9,.88,.82), cov); }
            } else if(gt >= .68 && gt < .84){
              // manequins na vitrine
              float Ww = cs.x*(wr.y-wr.x), mi = floor(w.x*3.), px = (fract(w.x*3.)-.5)*Ww/3., py = w.y*cs.y*(wr.w-wr.z);
              float man = step(abs(abs(px)-.09),.065)*step(.3,py)*step(py,1.12) + step(abs(px),.2-.06*smoothstep(1.55,1.1,py))*step(1.08,py)*step(py,1.6) + step(length(vec2(px,py-1.74)),.105);
              man = min(man,1.)*step(.2,hash21(vec2(mi,7.)+rid));
              room = mix(room, mix(pal(hash21(vec2(mi,9.)+rid))*.4+.12, vec3(.75,.7,.62), step(1.62,py))*lc*b*.75, man*(1.-kd));
            }
          }
          vec3 glass = room*(1.-fr) + skyRef(Rg)*fr*1.3;
          if(kd < .6 && vW.y < 45. && uSimple < .5) glass += lampSpec(vW,Rg)*(.25+.75*fr)*(1.-kd);
          if(shut){
            // porta de aço, às vezes pichada
            float rph = vUv.y*52.;
            vec3 s0 = r3 < .4 ? vec3(.11,.115,.125) : (r3 < .6 ? vec3(.05,.09,.07) : (r3 < .8 ? vec3(.07,.09,.14) : vec3(.2,.19,.16)));
            vec3 sa = s0*mix(.7+.3*sin(rph), .85, clamp(fwidth(rph)*.6,0.,1.))*grime;
            float tg = texture2D(uSigns, vec2((floor(r1*4.)+clamp(w.x*1.1-.05,0.,1.))/4., (clamp(w.y*1.6-.3,0.,1.) + 1. - step(.5,r3))/10.)).r;
            sa = mix(sa, pal(r3*3.)*.5+.2, tg*step(.5,hash21(rid+41.))*.85);
            glass = sa*light;
          }
          vec2 e = min(vec2(f.x-wr.x, f.y-wr.z), vec2(wr.y-f.x, wr.w-f.y))*cs;
          float frame = 1.-smoothstep(.05,.09,min(e.x,e.y));
          if(style==2) frame = max(frame, 1.-smoothstep(.025,.05,abs(fract(c.x*2.)-.5)*cs.x*.5));
          if(style==7) frame = max(frame, 1.-smoothstep(.02,.045,abs(f.x-.5)*cs.x));
          if(gf && !shut && !garage) frame = max(frame, 1.-smoothstep(.03,.06,min(abs(f.x-.36),abs(f.x-.68))*cs.x));
          glass = mix(glass, (garage ? vec3(.5,.4,.05)*step(.5,fract((f.x+f.y)*6.)) + vec3(.03) : vec3(.05,.052,.056))*light, frame*(1.-kd));
          glass *= 1.-.3*smoothstep(.8,1.,w.y)*(1.-kd);
          col = mix(wall, glass, win);
        }
        if(gf && !garage && !lobby && f.y > .76){
          vec2 sv = vec2((f.x-.06)/.88, (f.y-.79)/.17);
          if(r3 > .55) sv = vec2((f.x-.2)/.6, (f.y-.81)/.13);
          if(sv.x > 0. && sv.x < 1. && sv.y > 0. && sv.y < 1.){
            float flick = hash21(rid+77.) > .9 ? step(.25, vnoise(vec2(uTime*9., r1*30.))) : 1.;
            col += signTex(floor(r1*32.), sv)*(shut ? .1 : 1.5)*flick;
          }
        }
      }
      float fg = max(fogAmt(dist), smoothstep(115.,205.,vW.y)*.96);
      gl_FragColor = vec4(mix(col,uFogColor,fg),1.);
    }`,
});
// pré-passe de profundidade: cada pixel de fachada é sombreado uma vez só, por mais prédios que haja atrás
const depthMat = new THREE.ShaderMaterial({ vertexShader: FVERT, fragmentShader: `void main(){ gl_FragColor = vec4(0.); }`, colorWrite: false });

const FNEAR = [], FFAR = [];
const sd = () => Math.floor(R() * 1023 + 1) / 1024;
function fbox(x, y, z, w, h, d, seed, style, far = false){
  const g = new THREE.BoxGeometry(w, h, d), uv = g.attributes.uv, p = g.attributes.position, info = new Float32Array(p.count * 4);
  for (let f = 0; f < 6; f++) for (let i = 0; i < 4; i++){
    const k = f * 4 + i;
    if (f === 2 || f === 3){ uv.setXY(k, p.getX(k) + w / 2, p.getZ(k) + d / 2); info.set([seed, style, w, d], k * 4); }
    else { const fw = f < 2 ? d : w; uv.setXY(k, uv.getX(k) * fw, uv.getY(k) * h); info.set([seed, style, fw, h], k * 4); }
  }
  g.setAttribute('aInfo', new THREE.BufferAttribute(info, 4)); g.translate(x, y, z); (far ? FFAR : FNEAR).push(g);
}

const acs = [], pads = [];
function antenna(x, y, z){ const Lh = 8 + R() * 30; add('plain', cyl(.1, .32, Lh, 6), x, y + Lh / 2, z); halo(x, y + Lh + .2, z, 1.6, .06, .04, 4.5, .1 + R() * .9); if (Lh > 24) halo(x, y + Lh * .5, z, 1.2, .05, .03, 3, .1 + R() * .9); }
// um volume de torre com o relevo do seu estilo
function tower(cx, cz, w, d, y0, y1, seed, style, side, top){
  const th = y1 - y0, cy = y0 + th / 2, front = cz - side * d / 2, rel = (style === 1 || style === 3) ? 6 : 5;
  fbox(cx, cy, cz, w, th, d, seed, style);
  if (style === 0){
    const nb = Math.max(1, Math.round(w / 3.2)), cs = w / nb, nd = Math.max(1, Math.round(d / 3.2)), ds = d / nd;
    for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .13, .36, th, .3, seed, 5);
    for (const sx of [-1, 1]) for (let j = 0; j <= nd; j++) fbox(cx + sx * (w / 2 + .13), cy, cz - d / 2 + j * ds, .3, th, .36, seed, 5);
    const nf = Math.max(1, Math.round(th / 3.4)), fhh = th / nf;
    if (R() < .6) for (let k = 0; k < 22; k++) acs.push([cx - w / 2 + (Math.floor(R() * nb) + .5) * cs, y0 + Math.floor(R() * nf) * fhh + .55, front - side * .3]);
  } else if (style === 1){
    if (R() < .5){ const nb = Math.max(1, Math.round(w / 6.8)), cs = w / nb; for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .2, .18, th, .4, seed, 6); }
  } else if (style === 2){
    const nf = Math.max(1, Math.round(th / 3.4)), fhh = th / nf; for (let k = 0; k < nf; k++) fbox(cx, y0 + (k + .3) * fhh, cz, w + .9, .2, d + .9, seed, 5);
  } else if (style === 3){
    const nb = Math.max(1, Math.round(w / 2.4)), cs = w / nb; for (let i = 0; i <= nb; i++) fbox(cx - w / 2 + i * cs, cy, front - side * .22, .14, th, .46, seed, 6);
  } else if (style === 7){
    // sacadas com mureta, em colunas alternadas
    const nb = Math.max(1, Math.round(w / 3.6)), cs = w / nb, nf = Math.max(1, Math.round(th / 3.0)), fhh = th / nf, off = Math.floor(R() * 2);
    for (let i = off; i < nb; i += 2) for (let k = 1; k < nf; k++){
      const bx = cx - w / 2 + (i + .5) * cs, by = y0 + k * fhh;
      fbox(bx, by + .04, front - side * .6, cs - .3, .12, 1.2, seed, 5); fbox(bx, by + .6, front - side * 1.17, cs - .3, 1.0, .08, seed, 5);
    }
  }
  fbox(cx, y1 + .5, cz, w + .4, 1.0, d + .4, seed, rel);
  if (!top) return;
  // cobertura: casa de máquinas, caixa d'água, condensadoras, antenas, heliponto, faixa luminosa, letreiro
  const px = cx + (R() - .5) * w * .25;
  fbox(px, y1 + 2.6, cz, w * (.3 + R() * .2), 3.2, d * (.3 + R() * .2), seed, rel);
  if (R() < .65) add('plain', cyl(1.5, 1.5, 2.4, 12), cx - w * .32, y1 + 2.2, cz + (R() - .5) * d * .4);
  for (let k = 0; k < 3; k++) add('plain', box(2.2, 1.1, 1.3), cx + w * .28 + (R() - .5) * 3, y1 + 1.55, cz + (k - 1) * d * .25);
  if (style === 1 && R() < .45) fbox(cx, y1 + 1.2, cz, w + .5, .3, d + .5, seed, 8);
  if (y1 > 105 && R() < .6) pads.push([cx + w * .1, y1 + 1.04, cz, Math.min(w, d) * .22]);
  else if (R() < .5){ const n = R() < .3 ? 3 : 1; for (let k = 0; k < n; k++) antenna(px + (k - (n - 1) / 2) * 2.2, y1 + 4.2, cz + (R() - .5) * d * .2); }
  if (R() < .14){ const sw = Math.min(w * .7, 16); fbox(cx, y1 + 3.4, front + side * .6, sw, 3.2, .4, sd(), 11); for (const sx of [-1, 1]) add('plain', box(.2, 2.4, .2), cx + sx * sw * .4, y1 + 1.6, front + side * .9); }
}
function building(x, z, w, h, d, side, o = {}){
  const seed = sd(), style = o.style ?? pick([0, 0, 1, 1, 1, 2, 2, 3, 7, 7]), shop = o.shop !== false;
  if (o.far){ fbox(x, h / 2, z, w, h, d, seed, style, true); if (R() < .25) halo(x, h + 6, z, 1.6, .06, .04, 5, .1 + R() * .9); return; }
  const bh = shop ? 4.4 + R() * 1.4 : 0, front = z - side * d / 2;
  // volumetria: lâmina simples, embasamento com torre recuada, topo escalonado ou duas lâminas
  const m = R(), mass = o.mass ?? (m < .3 ? 'podium' : (m < .5 ? 'step' : (m < .64 && w > 34 ? 'twin' : 'slab')));
  if (mass === 'podium'){
    const ph = bh + 3.6 * (1 + Math.floor(R() * 3)), iw = 2.5 + R() * 4, idp = 3 + R() * 5;
    tower(x, z, w, d, bh, ph, seed, style, side, false); tower(x, z + side * idp / 2, w - iw * 2, d - idp, ph + 1, h, seed, style, side, true);
  } else if (mass === 'step'){
    const y1 = h * (.7 + R() * .14);
    tower(x, z, w, d, bh, y1, seed, style, side, false); tower(x + (R() - .5) * w * .15, z + side * d * .1, w * (.55 + R() * .2), d * .7, y1 + 1, h, seed, style, side, true);
  } else if (mass === 'twin'){
    const gp = 3 + R() * 3, w2 = (w - gp) / 2;
    tower(x - (w2 + gp) / 2, z, w2, d, bh, h, seed, style, side, true); tower(x + (w2 + gp) / 2, z, w2, d, bh, h * (.7 + R() * .3), sd(), pick([0, 1, 2, 7]), side, true);
  } else tower(x, z, w, d, bh, h, seed, style, side, true);
  if (shop){
    fbox(x, bh / 2, z, w + .4, bh, d + .4, seed, 4);
    const rel = (style === 1 || style === 3) ? 6 : 5;
    if (R() < .55) fbox(x, bh + .13, front - side * 1.4, w + .4, .26, 2.8, seed, rel);
    else for (let bx = x - w / 2 + 2.6; bx < x + w / 2 - 2; bx += 4.6){ if (R() < .45){ const s2 = sd(); fbox(bx, bh - 1.0, front - side * .85, 3.4, .1, 1.5, s2, 10); fbox(bx, bh - 1.17, front - side * 1.58, 3.4, .32, .05, s2, 10); } }
    for (let k = 0, n = Math.floor(R() * 3); k < n; k++) fbox(x - w / 2 + 2 + R() * (w - 4), bh - 1.5, front - side * .8, .14, .75, 1.35, sd(), 9);
  }
  boxes.push([x - w / 2 - .25, x + w / 2 + .25, z - d / 2 - .25, z + d / 2 + .25, h + 4.4]);
}
function fillRow(side, x0, x1, zf = L.BL, shop = true, hMin = 42, hVar = 115){
  let x = x0;
  while (x < x1 - 12){
    let w = 22 + R() * 24; if (x + w > x1 || x1 - (x + w) < 14) w = x1 - x;
    const d = 28 + R() * 11, h = hMin + R() * R() * hVar, set = shop && R() < 0.28 ? 3 + R() * 5 : 0;
    building(x + w / 2, side * (zf + set + d / 2), w - 1.6, h, d, side, { shop });
    x += w;
  }
}

/* ---------- texturas dos marcos ---------- */
function maspTex(){
  const W = 2048, H = 512, A = cv(W, H), E = cv(W, H), a = A.getContext('2d'), e = E.getContext('2d');
  a.fillStyle = '#0d1114'; a.fillRect(0, 0, W, H); e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
  const g = e.createLinearGradient(0, 0, 0, H / 2); g.addColorStop(0, '#fff3da'); g.addColorStop(1, '#e8c794');
  e.fillStyle = g; e.globalAlpha = .9; e.fillRect(0, 0, W, H / 2);
  for (let i = 0; i < 16; i++){ e.globalAlpha = .12 + R() * .6; e.fillStyle = R() < .7 ? '#ffe9c8' : '#dcebff'; e.fillRect(i * W / 16, H / 2, W / 16, H / 2); }
  e.globalAlpha = .6; e.fillStyle = '#000';
  for (let i = 0; i < 46; i++){ const x = R() * W, h = 40 + R() * 60; e.fillRect(x, H * .46 - h, 16 + R() * 22, h); }
  e.globalAlpha = .35; for (let i = 0; i < 30; i++) e.fillRect(R() * W, H * .98 - 60 - R() * 80, 20 + R() * 60, 140);
  e.globalAlpha = 1; a.fillStyle = '#2a2f33';
  for (let i = 0; i <= 56; i++){ const x = i * W / 56; e.fillStyle = 'rgba(0,0,0,.85)'; e.fillRect(x - 1.5, 0, 3, H); a.fillRect(x - 1.5, 0, 3, H); }
  e.fillStyle = '#000'; e.fillRect(0, H / 2 - 9, W, 18);
  return [tx(A, false), tx(E, false)];
}
function pietroTex(){
  // térreo de vidro com 8 m de pé-direito; acima, chapa metálica perfurada (masp.org.br)
  const W = 256, H = 1024, A = cv(W, H), E = cv(W, H), a = A.getContext('2d'), e = E.getContext('2d');
  a.fillStyle = '#2a2c30'; a.fillRect(0, 0, W, H); e.fillStyle = '#000'; e.fillRect(0, 0, W, H);
  a.fillStyle = '#34373c'; for (let x = 0; x < W; x += 4) a.fillRect(x, 0, 1, H);
  const base = H * 8 / 70, fh = (H - base) / 13;
  for (let f = 0; f < 13; f++){
    a.fillStyle = '#1b1d20'; a.fillRect(0, f * fh, W, 3);
    e.globalAlpha = .08 + R() * .22; e.fillStyle = R() < .7 ? '#ffe6bd' : '#e6f0ff'; e.fillRect(0, f * fh + fh * .25, W, fh * .5);
    if (R() < .5){ e.globalAlpha = .4; e.fillRect(R() * W * .6, f * fh + fh * .2, W * .3, fh * .6); }
  }
  e.globalAlpha = .5; e.fillStyle = '#000'; for (let x = 0; x < W; x += 3) e.fillRect(x, 0, 1, H - base);
  const g = e.createLinearGradient(0, H - base, 0, H); g.addColorStop(0, '#ffe9c6'); g.addColorStop(1, '#5a4326');
  e.globalAlpha = .45; e.fillStyle = g; e.fillRect(0, H - base, W, base); a.fillStyle = '#0c1114'; a.fillRect(0, H - base, W, base);
  e.globalAlpha = .9; e.fillStyle = '#000'; for (let x = 0; x < W; x += 32){ e.fillRect(x, H - base, 4, base); a.fillStyle = '#2b2f33'; a.fillRect(x, H - base, 4, base); }
  e.globalAlpha = 1;
  return [tx(A, false), tx(E, false)];
}
function adTex(i){
  const W = 128, H = 256, c = cv(W, H), g = c.getContext('2d');
  const pal = [['#ff3d6e', '#ffb347'], ['#1fb6ff', '#7a5cff'], ['#11d6a0', '#f7ff5c'], ['#ff7a1a', '#ff2fd1']][i % 4];
  const gr = g.createLinearGradient(0, 0, W, H); gr.addColorStop(0, pal[0]); gr.addColorStop(1, pal[1]);
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  g.fillStyle = 'rgba(255,255,255,.85)'; g.beginPath(); g.arc(W * .5, H * .38, 34, 0, 7); g.fill();
  g.fillStyle = 'rgba(0,0,0,.6)'; g.fillRect(16, H * .68, W - 32, 12); g.fillRect(16, H * .76, W - 60, 8);
  return tx(c, false);
}
function textTex(text, bg, fg){
  const c = cv(256, 128), g = c.getContext('2d'); g.fillStyle = bg; g.fillRect(0, 0, 256, 128);
  g.fillStyle = fg; g.font = '700 60px "Arial Narrow", Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(text, 128, 68);
  return tx(c, false);
}
function padTex(){
  const c = cv(256, 256), g = c.getContext('2d'); g.fillStyle = '#14301f'; g.fillRect(0, 0, 256, 256);
  g.strokeStyle = '#d8c23a'; g.lineWidth = 12; g.beginPath(); g.arc(128, 128, 104, 0, 7); g.stroke();
  g.fillStyle = '#e8e8e8'; g.font = '900 150px Arial, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('H', 128, 136);
  return tx(c, false);
}
// folhagem: um cartão com dezenas de folhas pintadas, recortado por transparência
function leafTex(){
  const S = 256, c = cv(S, S), g = c.getContext('2d');
  for (let i = 0; i < 230; i++){
    const a = R() * 6.283, r = Math.sqrt(R()) * 112, x = S / 2 + Math.cos(a) * r, y = S / 2 + Math.sin(a) * r * .9;
    g.save(); g.translate(x, y); g.rotate(R() * 6.283);
    g.fillStyle = `hsl(${92 + R() * 46}, ${30 + R() * 30}%, ${9 + R() * 26}%)`;
    g.beginPath(); g.ellipse(0, 0, 7 + R() * 9, 3 + R() * 4, 0, 0, 6.283); g.fill();
    g.restore();
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}

export const FI = { x: -268.5, z: -65.5, bw: 28, bd: 45, tw: 14, td: 38, h: 92 };
export const vents = [[-14, .1, 9], [70, .1, -6.4], [-150, .1, 5], [150, .3, -16.2], [22, .3, 15.6], [-96, .1, -9.4]];

// obra: esqueleto de concreto, tapume e grua
function construction(cx, front, w, d, side){
  const cz = front + side * d / 2, seed = sd(), H = 34;
  for (let y = 3.4; y <= H; y += 3.4) fbox(cx, y, cz, w, .28, d, seed, 5);
  for (const sx of [-1, -.33, .33, 1]) for (const sz of [-1, 0, 1]) fbox(cx + sx * (w / 2 - .4), H / 2, cz + sz * (d / 2 - .4), .5, H, .5, seed, 5);
  fbox(cx, 1.3, front - side * .2, w + .6, 2.6, .12, seed, 6);
  add('plain', box(.9, 52, .9), cx + w * .3, 26, cz); add('plain', box(34, .8, .8), cx + w * .3 - 8, 51, cz);
  halo(cx + w * .3, 52.5, cz, 1.6, .06, .04, 4, .5); halo(cx + w * .3 - 24, 51.4, cz, 1.6, .06, .04, 3, .8);
  halo(cx, 30, front, 1, .95, .85, 3.5); halo(cx - w * .3, 16, front, 1, .95, .85, 3);
  boxes.push([cx - w / 2, cx + w / 2, cz - d / 2, cz + d / 2, H]);
}
// prédios reais: cada planta do OpenStreetMap vira um volume com a frente, a largura e a altura do lote
function fromOSM(){
  for (const rec of OSM.split(';')){
    const [name, fl, hg, pts] = rec.trim().split('|');
    const P = pts.trim().split(/\s+/).map((t) => t.split(',').map(Number)).map(([a, b]) => [-a, b]);
    let x0 = 1e9, x1 = -1e9, z0 = 1e9, z1 = -1e9, A = 0;
    P.forEach(([x, z], i) => { x0 = Math.min(x0, x); x1 = Math.max(x1, x); z0 = Math.min(z0, z); z1 = Math.max(z1, z); const [x2, z2] = P[(i + 1) % P.length]; A += x * z2 - x2 * z; });
    A = Math.abs(A) / 2; const side = (z0 + z1) > 0 ? 1 : -1;
    if (name.startsWith('Museu de Arte') || name.startsWith('Edifício Luís')) continue;   // MASP e FIESP são modelados à parte
    let h = parseFloat(hg) || (parseFloat(fl) * 3.5) || NaN;
    if (side < 0 && x0 >= -283 && x1 <= -254 && h > 70) continue;
    if (side > 0 && x0 >= -100 && x1 <= -77) continue;                                    // lote do Pietro Maria Bardi
    if (h > 16 && A < 90) continue;
    const ratio = A / ((x1 - x0) * (z1 - z0));
    x0 = Math.max(x0, -346); x1 = Math.min(x1, 346); if (side > 0) z1 = Math.min(z1, 68); else z0 = Math.max(z0, -88);
    if (x1 - x0 < 5 || z1 - z0 < 5) continue;
    let front = side > 0 ? z0 : z1; if (Math.abs(front) < 21.5) front = side * 21.5;
    const w = x1 - x0, cx = (x0 + x1) / 2, dfull = Math.abs((side > 0 ? z1 : z0) - front), fa = Math.abs(front) < 32;
    if (dfull < 5) continue;
    if (name === 'Em construção'){ construction(cx, front, w, Math.min(dfull, 40), side); continue; }
    if (isNaN(h)) h = A > 500 ? 38 + R() * 40 : 4.5;
    if (h < 7){
      const f2 = front + side * .6, hh = Math.max(h, fa ? 4.6 : 3.2), d = Math.min(dfull - .6, 46), cz = f2 + side * d / 2, seed = sd();
      fbox(cx, hh / 2, cz, w + .5, hh, d + .5, seed, fa ? 4 : 5); fbox(cx, hh + .3, cz, w + .8, .6, d + .8, seed, 5);
      boxes.push([cx - w / 2 - .4, cx + w / 2 + .4, cz - d / 2 - .4, cz + d / 2 + .4, hh + 1]);
      continue;
    }
    const d = Math.max(12, Math.min(dfull, dfull * Math.max(ratio, .5))), cz = front + side * d / 2;
    const style = /Banco Central|Justiça/.test(name) ? 3 : (/Baronesa|Saint/.test(name) ? 7 : (/Corporate|Ourinvest|Funcef/.test(name) ? 1 : undefined));
    building(cx, cz, w - 1, h, d, side, { style, shop: fa, mass: 'slab' });
  }
}

export function buildCity(scene, camera){
  facadeMat.uniforms.uSigns.value = signAtlas();

  fromOSM();
  // fileiras de trás (fora dos dados): fecham os quarteirões
  fillRow(-1, -340, -60, 96, false, 40, 80); fillRow(-1, 133, 340, 96, false, 40, 80);
  fillRow(-1, -340, 340, 150, false, 70, 110); fillRow(1, -340, 340, 74, false, 40, 90);
  // horizonte: prédios simples em todas as direções, para o drone nunca ver o fim do mundo
  for (let gx = -820; gx <= 820; gx += 68) for (let gz = -700; gz <= 700; gz += 68){
    const x = gx + (R() - .5) * 26, z = gz + (R() - .5) * 26;
    if (Math.abs(x) < 380 && z > -215 && z < 140) continue;
    building(x, z, 24 + R() * 20, 28 + R() * R() * 120, 24 + R() * 20, 1, { far: true, shop: false });
  }
  for (let i = 0; i < 1400; i++){
    const x = (R() - .5) * 1900, z = (R() - .5) * 1600; if (Math.abs(x) < 360 && z > -150 && z < 76) continue;
    const w = R() < .7; halo(x, 7 + R() * 4, z, w ? 1 : .75, w ? .78 : .88, w ? .5 : 1, 2.2 + R() * 2.4);
  }

  /* postes (luminária de LED voltada para baixo) e lixeiras */
  for (const s of [-1, 1]){
    for (let x0 = -320; x0 <= 320; x0 += 32){
      let x = x0; const st = STREETS.find(([sx, hw, sd2]) => Math.abs(x0 - sx) < hw && (sd2 === 0 || sd2 === s));
      if (st) x = st[0] + (x0 >= st[0] ? 1 : -1) * (st[1] + 1.5);        // poste que cairia na boca de uma rua vai para a esquina
      add('plain', cyl(.1, .15, 10.5, 8), x, 5.25, s * 14.6);
      add('plain', box(.13, .13, 2.8), x, 10.42, s * 13.3);
      add('plain', box(1.1, .1, .44), x, 10.36, s * 12.0);
      add('lampHead', box(.9, .03, .3), x, 10.29, s * 12.0);
      halo(x, 10.22, s * 12.0, .5, .45, .39, 3.4); lamps.push([x, s * 12.0]);
      boxes.push([x - .16, x + .16, s * 14.6 - .16, s * 14.6 + .16, 10.6]);
      const bx = x0 + 9; if (!inStreet(bx, s)){ add('plain', cyl(.24, .2, .8, 10), bx, .85, s * 14.5); add('plain', cyl(.04, .04, .5, 6), bx, .35, s * 14.5); }
    }
  }
  /* bancas de jornal (fechadas à noite) */
  for (const [x, s] of [[150, 1], [-100, -1], [-200, 1]]){
    add('plain', box(4.2, 2.5, 2.3), x, 1.4, s * 16.6); add('plain', box(4.8, .14, 3), x, 2.72, s * 16.6);
    add('warmStrip', box(3.6, .12, .06), x, 2.5, s * 16.6 - s * 1.17); halo(x, 2.4, s * 15.3, .9, .6, .3, 2.2);
    boxes.push([x - 2.2, x + 2.2, s * 16.6 - 1.2, s * 16.6 + 1.2, 2.8]);
  }

  /* MASP: 74 m entre eixos dos pilares, caixa de 70 x 30 m suspensa a 8 m, pilares de 4 x 2,5 m, vigas de 3,5 x 2,5 m */
  {
    const zc = (MASP.z0 + MASP.z1) / 2;
    for (const sx of [-1, 1]) for (const z of [MASP.f1, MASP.f2]){
      add('red', box(4, 25.8, 2.5), sx * 37, 12.9, z); boxes.push([sx * 37 - 2, sx * 37 + 2, z - 1.25, z + 1.25, 26]);
      add('warmStrip', box(.5, .1, .5), sx * 34.4, .22, z); halo(sx * 34.4, .5, z, .9, .5, .35, 2.4);
    }
    for (const z of [MASP.f1, MASP.f2]) add('red', box(78, 3.5, 2.5), 0, 24.05, z);
    add('concrete', box(70, 1.2, 30), 0, 8.6, zc); add('concrete', box(70, 1.2, 30), 0, 21.4, zc); add('concrete', box(70.2, .45, 30.2), 0, 15, zc);
    add('maspGlass', box(69.6, 11.6, 29.6), 0, 15, zc);
    for (let i = 0; i < 9; i++) for (const z of [zc - 9, zc, zc + 9]) add('downLight', box(.5, .05, .5), -32 + i * 8, 7.97, z);
    add('concrete', box(5, 8, 7), -24, 4, zc + 5); boxes.push([-26.5, -21.5, zc + 1.5, zc + 8.5, 8]);
    add('concrete', box(100, 1.1, .4), 0, .7, 52); boxes.push([-50, 50, 51.7, 52.3, 1.3]);
    boxes.push([MASP.x0, MASP.x1, MASP.z0, MASP.z1, 26, 8]);     // a caixa suspensa: só bloqueia o drone entre 8 e 26 m
  }
  add('pietro', box(14, 70, 30), -88, 35, 41); boxes.push([-95, -81, 26, 56, 70]);

  /* FIESP: tronco de pirâmide de 92 m, recuado sobre um embasamento de 11,6 m, com o painel de LED voltado para a avenida */
  {
    const { bw, bd, tw, td, h } = FI, y0 = 11.6;
    const b = [[-bw / 2, y0, bd / 2], [bw / 2, y0, bd / 2], [bw / 2, y0, -bd / 2], [-bw / 2, y0, -bd / 2]], t = [[-tw / 2, h, td / 2], [tw / 2, h, td / 2], [tw / 2, h, -td / 2], [-tw / 2, h, -td / 2]];
    const P = [];
    for (let i = 0; i < 4; i++){ const j = (i + 1) % 4; P.push(...b[i], ...b[j], ...t[j], ...b[i], ...t[j], ...t[i]); }
    P.push(...t[0], ...t[1], ...t[2], ...t[0], ...t[2], ...t[3]);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.computeVertexNormals();
    const m = new THREE.Mesh(g, std({ color: 0x0c0c0f, roughness: .35, metalness: .5 })); m.position.set(FI.x, 0, FI.z); scene.add(m);
    fbox(-261.5, y0 / 2, -66, 33, y0, 85, sd(), 6);                          // embasamento (centro cultural)
    add('lobbyGlow', box(24, 3.4, .3), -261.5, 2.3, -23.3); for (let i = 0; i <= 8; i++) add('plain', box(.14, 3.5, .1), -273.5 + i * 3, 2.3, -23.1);
    boxes.push([-278.2, -244.8, -108.5, -23.2, y0], [FI.x - bw / 2, FI.x + bw / 2, FI.z - bd / 2, FI.z + bd / 2, h]);
    halo(FI.x, h + 6, FI.z, 1.6, .06, .04, 5, .37); add('plain', cyl(.15, .3, 12, 6), FI.x, h + 6, FI.z);
    const ya = 14, yb = 90, k = (y) => (y - y0) / (h - y0), hw = (y) => THREE.MathUtils.lerp(bw / 2, tw / 2, k(y)) - .8, zz = (y) => THREE.MathUtils.lerp(bd / 2, td / 2, k(y)) + .3;
    const lg = new THREE.BufferGeometry();
    lg.setAttribute('position', new THREE.Float32BufferAttribute([-hw(ya), ya, zz(ya), hw(ya), ya, zz(ya), hw(yb), yb, zz(yb), -hw(yb), yb, zz(yb)], 3));
    lg.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 1, 0, 1, 1, 0, 1], 2)); lg.setIndex([0, 1, 2, 0, 2, 3]);
    const led = new THREE.Mesh(lg, new THREE.ShaderMaterial({
      uniforms: { uTime: U.time, uFogColor: U.fogColor, uFogDensity: U.fogDensity },
      vertexShader: `varying vec2 vUv; varying float vD; void main(){ vUv=uv; vec4 mv=modelViewMatrix*vec4(position,1.); vD=-mv.z; gl_Position=projectionMatrix*mv; }`,
      fragmentShader: NOISE + FOGU + `varying vec2 vUv; varying float vD; uniform float uTime;
      void main(){
        vec2 grid = vec2(64.,190.); vec2 cell = floor(vUv*grid), f = fract(vUv*grid)-.5, p = cell/grid; float t = uTime*.22;
        float n1 = fbm(p*vec2(2.,6.)+vec2(t,-t*.7)), n2 = fbm(p*vec2(4.,3.)-vec2(t*.6,t));
        float band = sin((p.y*5.+n1*3.-t*2.)*3.14159);
        vec3 col = mix(vec3(.04,.3,1.), vec3(1.,.08,.5), smoothstep(.3,.7,n1));
        col = mix(col, vec3(1.,.5,.06), smoothstep(.45,.8,n2)); col = mix(col, vec3(.1,.95,.6), smoothstep(.6,1.,band)*.6);
        float bright = .25+.75*smoothstep(-.3,.9,band*n2*2.2);
        float px = fwidth(vUv.x*grid.x); float dotm = mix(smoothstep(.5,.22,length(f)), .55, clamp(px*1.6,0.,1.));
        gl_FragColor = vec4(mix(col*bright*dotm*2.6, uFogColor, fogAmt(vD)*.85), 1.);
      }`,
    })); led.position.set(FI.x, 0, FI.z); scene.add(led);
  }

  /* Parque Trianon: grade, portal em frente ao MASP e luzes dos caminhos */
  const FZ = L.FENCE, [PX0, PX1] = PARK;
  {
    for (const [a, b] of [[PX0, -3.2], [3.2, PX1]]){
      add('iron', box(b - a, .09, .09), (a + b) / 2, 2.2, FZ); add('iron', box(b - a, .09, .09), (a + b) / 2, .5, FZ);
      add('concrete', box(b - a, .45, .4), (a + b) / 2, .22, FZ);
      boxes.push([a, b, FZ - .3, FZ + .3, 2.5]);
      for (let x = a; x <= b + .01; x += 10.45) add('stone', box(.6, 2.85, .6), x, 1.42, FZ);
    }
    for (const sx of [-1, 1]){ add('stone', box(1.3, 4.5, 1.3), sx * 3.6, 2.25, FZ); add('stone', box(1.7, .3, 1.7), sx * 3.6, 4.6, FZ); halo(sx * 3.6, 5, FZ, .8, .6, .36, 2.2); add('warmStrip', box(.4, .4, .4), sx * 3.6, 4.95, FZ); }
    for (let i = 0; i < 14; i++){ const x = PX0 + 6 + R() * (PX1 - PX0 - 12), z = -34 - R() * 70; add('plain', cyl(.05, .07, 3.6, 6), x, 1.95, z); add('warmStrip', box(.3, .22, .3), x, 3.85, z); halo(x, 3.85, z, .8, .58, .32, 3); }
    boxes.push([PX0 - .3, PX1 + .3, -111, -110, 3], [PX0 - .3, PX0 + .3, -110, FZ, 2.5], [PX1 - .3, PX1 + .3, -110, FZ, 2.5]);
    for (const x of [PX0, PX1]){ add('iron', box(.09, .09, 85), x, 2.2, FZ - 42.7); add('concrete', box(.4, .45, 85), x, .22, FZ - 42.7); }
  }

  /* pontos de ônibus e entrada do metrô */
  stops.push([-130, -1], [20, -1], [100, 1], [-120, 1]);
  stops.forEach(([x, s], i) => {
    const z = s * 15.7;
    add('plain', box(9, .14, 2.3), x, 2.92, z);
    for (const dx of [-4.2, 4.2]) add('plain', cyl(.06, .06, 2.75, 6), x + dx, 1.52, z + s * .95);
    add('glass', box(8.4, 1.9, .05), x, 1.6, z + s * 1.0);
    add('plain', box(7, .08, .5), x, .65, z + s * .65);
    add('ad' + (i % 4), box(.16, 2.1, 1.35), x + 4.35, 1.65, z);
    halo(x + 4.35, 1.75, z, .6, .56, .6, 2.6);
  });
  {
    const mx = 62;
    add('glass', box(8, 1.1, .06), mx, .9, 14.75); add('glass', box(8, 1.1, .06), mx, .9, 17.25); add('glass', box(.06, 1.1, 2.5), mx - 4, .9, 16);
    add('concrete', box(8.2, .2, .2), mx, .25, 14.75); add('concrete', box(8.2, .2, .2), mx, .25, 17.25); add('concrete', box(.2, .2, 2.7), mx - 4, .25, 16);
    add('plain', box(.45, 3.7, .45), mx + 5.2, 2, 16); add('metro', box(1.5, .75, .5), mx + 5.2, 4.05, 16);
    halo(mx + 5.2, 4.05, 16, .3, .45, 1, 2.6); halo(mx, .8, 16, .8, .68, .48, 4);
    const g = new THREE.PlaneGeometry(7.6, 2.3); g.rotateX(-Math.PI / 2); add('polyGlow', g, mx, .17, 16);
    boxes.push([mx - 4.1, mx + 4.1, 14.6, 17.4, 1.5]);
  }

  /* materiais e malhas */
  const MAT = {
    plain: std({ color: 0x2c2d31, roughness: .6, metalness: .15 }),
    concrete: std({ color: 0x77746e, roughness: .78 }),
    stone: std({ color: 0x4a4640, roughness: .85 }),
    iron: std({ color: 0x0b0c0d, roughness: .45, metalness: .6 }),
    red: std({ color: 0xc2141d, roughness: .3, emissive: 0x6e0c10 }),
    lampHead: glow(9, 8.2, 7), downLight: glow(7, 6, 4.4), warmStrip: glow(1.0, .78, .48), lobbyGlow: glow(.5, .4, .26),
    glass: new THREE.MeshStandardMaterial({ color: 0x9fb4c0, roughness: .05, metalness: .2, transparent: true, opacity: .16, depthWrite: false }),
    metro: new THREE.MeshBasicMaterial({ map: textTex('METRÔ', '#0b2a6b', '#fff'), color: new THREE.Color(2.2, 2.2, 2.2) }),
    polyGlow: glow(1.1, .9, .6, { polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 }),
  };
  { const [m, e] = maspTex(); MAT.maspGlass = std({ map: m, emissiveMap: e, emissive: 0xffffff, emissiveIntensity: 1.5, roughness: .1, metalness: .3 }); }
  { const [m, e] = pietroTex(); MAT.pietro = std({ map: m, emissiveMap: e, emissive: 0xffffff, emissiveIntensity: 1.3, roughness: .45, metalness: .65 }); }
  for (let i = 0; i < 4; i++) MAT['ad' + i] = new THREE.MeshBasicMaterial({ map: adTex(i), color: new THREE.Color(1.3, 1.3, 1.3) });
  for (const k in G){ const m = new THREE.Mesh(mergeGeometries(G[k]), MAT[k]); m.matrixAutoUpdate = false; if (k === 'glass') m.renderOrder = 2; scene.add(m); }

  // fachadas: perto (entra no reflexo do chão) e longe (camada 3, fora do reflexo); cada uma com seu pré-passe de profundidade
  for (const [list, layer] of [[FNEAR, 0], [FFAR, 3]]){
    const geo = mergeGeometries(list);
    const dm = new THREE.Mesh(geo, depthMat); dm.matrixAutoUpdate = false; dm.renderOrder = -6; dm.layers.set(layer); scene.add(dm);
    const fm = new THREE.Mesh(geo, facadeMat); fm.matrixAutoUpdate = false; fm.renderOrder = -5; fm.layers.set(layer); scene.add(fm);
    // no reflexo do chão as janelas usam o caminho barato
    fm.onBeforeRender = (r, sc, cam) => { const v = cam === camera ? 0 : 1; if (facadeMat.uniforms.uSimple.value !== v){ facadeMat.uniforms.uSimple.value = v; facadeMat.uniformsNeedUpdate = true; } };
  }

  /* ar-condicionado nas fachadas e helipontos */
  const M = new THREE.Matrix4();
  { const ac = new THREE.InstancedMesh(box(.8, .5, .5), std({ color: 0x8a8d90, roughness: .5, metalness: .3 }), acs.length); acs.forEach((p, i) => { M.makeTranslation(...p); ac.setMatrixAt(i, M); }); scene.add(ac); }
  if (pads.length){
    const pm = std({ map: padTex(), roughness: .6 });
    for (const [x, y, z, r] of pads){ const g = new THREE.CircleGeometry(r, 28); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, pm); m.position.set(x, y, z); scene.add(m); halo(x + r, y + .3, z, .1, 1, .3, 1.6); halo(x - r, y + .3, z, .1, 1, .3, 1.6); }
  }

  /* árvores: tronco com galhos, miolo escuro e dezenas de cartões de folhagem recortada que balançam com o vento */
  {
    const P = [], UV = [], NR = [];
    for (let i = 0; i < 58; i++){
      const u = R() * 2 - 1, a = R() * 6.283, rr = .55 + .45 * Math.sqrt(R()), sn = Math.sqrt(1 - u * u);
      const dir = new THREE.Vector3(sn * Math.cos(a), u, sn * Math.sin(a));
      const c = new THREE.Vector3(dir.x * 3.4 * rr, 9.6 + dir.y * 2.5 * rr, dir.z * 3.4 * rr), sz = 1.5 + R() * 1.1;
      const n = dir.clone().add(new THREE.Vector3(R() - .5, R() - .5, R() - .5).multiplyScalar(1.4)).normalize();
      const t1 = new THREE.Vector3().crossVectors(n, Math.abs(n.y) < .9 ? new THREE.Vector3(0, 1, 0) : new THREE.Vector3(1, 0, 0)).normalize(), t2 = new THREE.Vector3().crossVectors(n, t1);
      for (const [qa, qb] of [[-1, -1], [1, -1], [1, 1], [-1, -1], [1, 1], [-1, 1]]){ const v = c.clone().addScaledVector(t1, qa * sz).addScaledVector(t2, qb * sz); P.push(v.x, v.y, v.z); UV.push(qa * .5 + .5, qb * .5 + .5); NR.push(dir.x, dir.y * .6 + .5, dir.z); }
    }
    const leafG = new THREE.BufferGeometry();
    leafG.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); leafG.setAttribute('uv', new THREE.Float32BufferAttribute(UV, 2)); leafG.setAttribute('normal', new THREE.Float32BufferAttribute(NR, 3));
    const coreG = new THREE.SphereGeometry(1, 10, 7); coreG.scale(2.5, 1.9, 2.5); coreG.translate(0, 9.6, 0);
    const br = (len, rz, ry, y) => { const g = cyl(.06, .13, len, 5); g.translate(0, len / 2, 0); g.rotateZ(rz); g.rotateY(ry); g.translate(0, y, 0); return g; };
    const trunkG = mergeGeometries([cyl(.17, .32, 7.6, 7).translate(0, 3.8, 0), br(4.2, .75, 0, 5.6), br(3.8, .8, 2.2, 6.2), br(3.6, .7, 4.3, 6.6), br(3, .35, 1.1, 7.2)]);

    const T = [];
    for (let i = 0; i < 300; i++){ const x = PX0 + 2.5 + R() * (PX1 - PX0 - 5), z = -28.5 - R() * 80; if (Math.abs(x) < 3.2) continue; T.push([x, z, 1.25 + R() * .9]); }
    for (let i = 0; i < 26; i++){ const x = 271 + R() * 66, z = -27 - R() * 36; if (x < 290 && z > -45 && z < -29) continue; T.push([x, z, .8 + R() * .5]); }      // Parque Mário Covas
    for (const s of [-1, 1]) for (let x = -304; x <= 304; x += 32){ if (inStreet(x, s) || (s > 0 && x > -42 && x < 40)) continue; T.push([x, s * 21, .62 + R() * .25]); }
    const leafMat = new THREE.ShaderMaterial({
      side: THREE.DoubleSide, alphaToCoverage: true,
      uniforms: { uTime: U.time, uFlash: U.flash, uFogColor: U.fogColor, uFogDensity: U.fogDensity, uLed: U.led, uLeaf: { value: leafTex() } },
      vertexShader: `uniform float uTime; varying vec2 vUv; varying vec3 vW; varying vec3 vN; varying float vS;
        void main(){ vUv = uv; vec3 p = position;
          vec3 o = instanceMatrix[3].xyz; vS = fract(o.x*.37+o.z*.71);
          float sw = sin(uTime*1.1 + o.x*.21 + o.z*.17) + .5*sin(uTime*2.7 + p.x*.8 + o.x);
          p.xz += vec2(.9,.5)*sw*.0009*p.y*p.y; p += normal*sin(uTime*3.1 + p.x*2. + p.z*2.3 + o.x)*.04;
          vec4 w = modelMatrix*instanceMatrix*vec4(p,1.); vW = w.xyz; vN = normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal);
          gl_Position = projectionMatrix*viewMatrix*w; }`,
      fragmentShader: LAMP + LEDG + FOGU + `uniform sampler2D uLeaf; uniform float uFlash; varying vec2 vUv; varying vec3 vW; varying vec3 vN; varying float vS;
        void main(){ vec4 t = texture2D(uLeaf, vUv); if(t.a < .12) discard;
          vec3 N = normalize(vN);
          vec3 light = uFogColor*(.55+.75*max(N.y,0.)) + lampLight(vW, N)*.22 + lampGlow(vW)*.05 + ledLight(vW,N) + uFlash*vec3(.5,.56,.72);
          vec3 col = t.rgb*(.75+.6*vS)*light*2.2;
          float d = length(cameraPosition - vW);
          gl_FragColor = vec4(mix(col, uFogColor, fogAmt(d)), smoothstep(.12,.6,t.a)); }`,
    });
    const leaf = new THREE.InstancedMesh(leafG, leafMat, T.length);
    const core = new THREE.InstancedMesh(coreG, std({ color: 0x0a140c, roughness: .9 }), T.length);
    const trunk = new THREE.InstancedMesh(trunkG, std({ color: 0x1b1612, roughness: .8 }), T.length);
    const q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0);
    T.forEach(([x, z, s], i) => {
      const sy = s * (.9 + R() * .3);
      q.setFromAxisAngle(up, R() * 6.28); M.compose(new THREE.Vector3(x, 0, z), q, new THREE.Vector3(s, sy, s));
      leaf.setMatrixAt(i, M); core.setMatrixAt(i, M); trunk.setMatrixAt(i, M);
      trees.push([x, z, 3.5 * s, 6.4 * sy, 12.4 * sy]);      // para a colisão: raio da copa, base e topo
    });
    for (const m of [leaf, core, trunk]){ m.frustumCulled = false; scene.add(m); }
    const bars = []; for (const [a, b] of [[PX0, -3.2], [3.2, PX1]]) for (let x = a; x <= b; x += .33) bars.push(x);
    const bar = new THREE.InstancedMesh(cyl(.022, .022, 2.1, 5), MAT.iron, bars.length);
    bars.forEach((x, i) => { M.makeTranslation(x, 1.35, FZ); bar.setMatrixAt(i, M); }); scene.add(bar);
  }

  /* chão distante: quatro planos em volta do trecho detalhado */
  {
    const fm2 = new THREE.MeshBasicMaterial({ color: new THREE.Color(.014, .013, .014) });
    const Pl = (x0, x1, z0, z1) => { const g = new THREE.PlaneGeometry(x1 - x0, z1 - z0); g.rotateX(-Math.PI / 2); const m = new THREE.Mesh(g, fm2); m.position.set((x0 + x1) / 2, 0, (z0 + z1) / 2); scene.add(m); };
    Pl(-1500, 1500, 70, 1300); Pl(-1500, 1500, -1300, -146); Pl(-1500, -360, -146, 70); Pl(360, 1500, -146, 70);
  }
}
