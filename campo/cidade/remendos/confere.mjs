// node confere.mjs dados.json → altura no eixo contra a medida, e asfalto dentro de lote (tem de dar {}). Pede lote com `contorno`
import fs from 'fs'; import {criaChao} from '../../obra/js/rua.js';
const D=JSON.parse(fs.readFileSync(process.argv[2])),ch=criaChao(D);
for(const r of ch.ruas){let m=0,on,sl=0;for(let s=0;s<r.comp;s+=.5){const e=ch.em(r,s),p=ch.proj(r,e.x,e.z),b=ch.ponto(e.x,e.z).base,f=Math.abs(b-p.y);if(f>m){m=f;on=s}}console.log(r.id,'maior desvio no eixo',(m*1000).toFixed(0)+'mm em s',on)}
const inn=(P,x,z)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++)if((P[i][1]>z)!==(P[j][1]>z)&&x<(P[j][0]-P[i][0])*(z-P[i][1])/(P[j][1]-P[i][1])+P[i][0])c=!c;return c};const o={};
for(const l of D.lotes)if(l.contorno){const X=l.contorno.map(p=>p[0]),Z=l.contorno.map(p=>p[1]);for(let x=Math.min(...X);x<Math.max(...X);x+=.5)for(let z=Math.min(...Z);z<Math.max(...Z);z+=.5)if(inn(l.contorno,x,z)){const q=ch.ponto(x,z);if(q.d<0){const k=l.id+'<'+ch.ruas[q.i].id;o[k]=(o[k]||0)+.25}}}console.log('m² de asfalto dentro de lote',o)
