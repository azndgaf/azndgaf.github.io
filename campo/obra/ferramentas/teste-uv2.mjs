// Confere o segundo UV: retângulos sem sobreposição e nenhum vértice fora do mapa.
import fs from 'fs'; 
import {abre,constroi} from '../js/operario.js';
for(const q of ['masp','quadra1']){const D=JSON.parse(fs.readFileSync(new URL(`../dados/${q}.json`,import.meta.url)));D.uv2={perto:4,longe:1};const p=abre(D);let sob=0,tri=0,cru=0,fora=0,tx=0;
for(const k of p.cel.keys())for(const f of [0,1]){const r=constroi(k,f);if(!r.m.n)continue;const W=r.luz2.larg,H=r.luz2.alt;tx+=W*H;
 // dono de cada texel tocado por vertices: componentes conexos pelo indice
 const pai=new Int32Array(r.m.n).map((_,i)=>i),ac=i=>{while(pai[i]!==i)i=pai[i]=pai[pai[i]];return i;};for(let i=0;i<r.m.I.length;i+=3){for(const j of [1,2]){const a=ac(r.m.I[i]),b=ac(r.m.I[i+j]);if(a!==b)pai[a]=b;}}
 const cx=new Map();for(let i=0;i<r.m.n;i++){const c=ac(i),u=r.m.U2[i*2]/65535*W,v=r.m.U2[i*2+1]/65535*H;if(u<.4||v<.4||u>W-.4||v>H-.4)fora++;let b=cx.get(c);if(!b)cx.set(c,b=[1e9,1e9,-1,-1]);b[0]=Math.min(b[0],u);b[1]=Math.min(b[1],v);b[2]=Math.max(b[2],u);b[3]=Math.max(b[3],v);}
 const oc=new Uint8Array(W*H);for(const b of cx.values()){for(let y=Math.floor(b[1]+.01);y<=Math.floor(b[3]-.01||b[1]);y++)for(let x=Math.floor(b[0]+.01);x<=Math.floor(b[2]-.01||b[0]);x++){if(oc[y*W+x]++)sob++;}}}
console.log(q,'texels',tx/1e6|0,'M sobrepostos',sob,(sob/tx*100).toFixed(3)+'%','fora',fora);}
