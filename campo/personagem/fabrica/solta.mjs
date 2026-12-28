// solta uma ou mais fichas para o Python olhar: node solta.mjs fichas.json saida.bin
import {readFileSync,writeFileSync} from 'fs'; import {gunzipSync} from 'zlib'; import {abre,Pessoa} from '../nucleo.js';
const g=gunzipSync(readFileSync(new URL('../gente.bin.gz',import.meta.url))),D=abre(g.buffer.slice(g.byteOffset,g.byteOffset+g.length)); const L=JSON.parse(readFileSync(process.argv[2])),o=[];
for(const {S,expr} of L){const p=new Pessoa(D),t=performance.now();p.faz(S,expr);const ms=performance.now()-t;o.push(Buffer.from(p.P.buffer),Buffer.from(Float32Array.from([...p.olho[0].c,p.olho[0].r,...p.olho[1].c,p.olho[1].r]).buffer));console.log(JSON.stringify({ms:+ms.toFixed(1),esc:+p.escala.toFixed(3),ossos:p.ossos.map(b=>[b.n,b.m.map(x=>+x.toFixed(4)),b.p])}).slice(0,process.argv[4]?1e9:120));}
writeFileSync(process.argv[3],Buffer.concat(o));
