// Emoções e bocas da fala em cima das formas ARKit (nomes do ICT). Serve para o criador, para a ANIMAÇÃO e para o jogo.
const LR=(k,v)=>({[k+'_L']:v,[k+'_R']:v});
export const EMOCOES={
 neutro:{nome:'Neutro',m:{}},
 sorriso:{nome:'Sorriso',m:{...LR('mouthSmile',.72),...LR('cheekSquint',.55),...LR('eyeSquint',.30),...LR('mouthDimple',.2),...LR('mouthUpperUp',.18)}},
 riso:{nome:'Riso',m:{...LR('mouthSmile',.95),jawOpen:.30,...LR('cheekSquint',.85),...LR('eyeSquint',.6),...LR('mouthUpperUp',.45),...LR('browOuterUp',.2)}},
 bravo:{nome:'Bravo',m:{...LR('browDown',.95),...LR('eyeSquint',.45),...LR('noseSneer',.45),...LR('mouthPress',.55),...LR('mouthFrown',.35),jawForward:.2}},
 desconfiado:{nome:'Desconfiado',m:{browDown_L:.6,browOuterUp_R:.6,...LR('eyeSquint',.6),mouthLeft:.25,...LR('mouthPress',.35)},g:[.18,0]},
 assustado:{nome:'Assustado',m:{...LR('eyeWide',.95),...LR('browInnerUp',.9),...LR('browOuterUp',.6),jawOpen:.22,...LR('mouthStretch',.5)}},
 triste:{nome:'Triste',m:{...LR('browInnerUp',.95),...LR('browDown',.2),...LR('mouthFrown',.65),mouthShrugLower:.45,...LR('eyeBlink',.18)},g:[0,-.10]},
 nojo:{nome:'Nojo',m:{...LR('noseSneer',.85),...LR('mouthUpperUp',.5),...LR('browDown',.55),...LR('eyeSquint',.5),mouthShrugLower:.3}},
 cansado:{nome:'Cansado',m:{...LR('eyeBlink',.38),...LR('mouthFrown',.22),...LR('browInnerUp',.25)},g:[0,-.06]},
 deboche:{nome:'Deboche',m:{mouthSmile_R:.7,browOuterUp_R:.6,browDown_L:.35,...LR('eyeSquint',.35),cheekSquint_R:.4},g:[.10,0]}};
/** bocas do português: vogais, nasais e consoantes que mudam o lábio */
export const BOCAS={sil:{},a:{jawOpen:.52,...LR('mouthLowerDown',.25),...LR('mouthUpperUp',.12)},e:{jawOpen:.30,...LR('mouthStretch',.28),...LR('mouthSmile',.20)},i:{jawOpen:.13,...LR('mouthSmile',.38),...LR('mouthStretch',.30)},o:{jawOpen:.30,mouthFunnel:.55,mouthPucker:.25},u:{jawOpen:.12,mouthPucker:.78,mouthFunnel:.22},pbm:{mouthClose:.10,...LR('mouthPress',.45),mouthRollLower:.32,mouthRollUpper:.22},fv:{jawOpen:.07,mouthRollLower:.55,...LR('mouthUpperUp',.24)},tdn:{jawOpen:.15,...LR('mouthLowerDown',.20)},l:{jawOpen:.22,...LR('mouthLowerDown',.15)},sz:{jawOpen:.05,...LR('mouthStretch',.35),...LR('mouthLowerDown',.22)},xj:{jawOpen:.10,mouthFunnel:.48,mouthPucker:.18},kg:{jawOpen:.22},r:{jawOpen:.20,mouthFunnel:.12}};
const DE={a:'a','á':'a','â':'a','ã':'a','à':'a',e:'e','é':'e','ê':'e',i:'i','í':'i',y:'i',o:'o','ó':'o','ô':'o','õ':'o',u:'u','ú':'u',w:'u',p:'pbm',b:'pbm',m:'pbm',f:'fv',v:'fv',t:'tdn',d:'tdn',n:'tdn',l:'l',s:'sz',z:'sz','ç':'sz',c:'kg',x:'xj',j:'xj',k:'kg',g:'kg',q:'kg',r:'r'};
/** texto -> [[tempo, boca]...]; dur em segundos (a do áudio). Sem alinhamento de verdade: distribui pelas letras, com vogal mais longa */
export function bocasDoTexto(txt,dur){ const l=[];const t=txt.toLowerCase().replace(/ch|sh/g,'x').replace(/lh/g,'l').replace(/nh/g,'n').replace(/rr/g,'r').replace(/ss/g,'s').replace(/h/g,'');for(const c of t){const b=DE[c];if(b)l.push([b,/^[aeiou]$/.test(b)?1.5:.8]);else if(/[,.;:!?]/.test(c))l.push(['sil',2.4]);else if(c===' ')l.push(['sil',.25]);}const s=l.reduce((a,x)=>a+x[1],0)||1;let q=0;return l.map(([b,w])=>{const r=[+(q/s*dur).toFixed(3),b];q+=w;return r;}); }
export const mistura=(a,b,t)=>{const o={};for(const k of new Set([...Object.keys(a),...Object.keys(b)]))o[k]=(a[k]||0)*(1-t)+(b[k]||0)*t;return o;};
