import fs from 'fs';import{MotorGrao,preparaBanco}from'/home/claude/azndgaf.github.io/campo/som/motor-grao.js';
const id=process.argv[2]||'popular',b=fs.readFileSync('/tmp/b/'+id+'.f32'),x=new Float32Array(b.buffer,b.byteOffset,b.length/4),B=preparaBanco(x,JSON.parse(fs.readFileSync('/tmp/b/'+id+'.json')));
const grava=(n,y)=>{const h=Buffer.alloc(44);h.write('RIFF',0);h.writeUInt32LE(36+y.length*4,4);h.write('WAVEfmt ',8);h.writeUInt32LE(16,16);h.writeUInt16LE(3,20);h.writeUInt16LE(1,22);h.writeUInt32LE(48000,24);h.writeUInt32LE(192000,28);h.writeUInt16LE(4,32);h.writeUInt16LE(32,34);h.write('data',36);h.writeUInt32LE(y.length*4,40);fs.writeFileSync('/tmp/g/'+n+'.wav',Buffer.concat([h,Buffer.from(y.buffer)]));};
const roda=(n,seg,f,s=3)=>{const M=new MotorGrao(B,48000,s),y=new Float32Array(48000*seg),o=new Float32Array(128),t0=performance.now();for(let i=0;i+128<=y.length;i+=128){const[r,c]=f(i/48000);M.toca(o,128,r,c);y.set(o,i);}console.log(n,'trocas/s',(M.trocas/seg).toFixed(1),'cpu %',((performance.now()-t0)/seg/10).toFixed(2));grava(n,y);};
const G=JSON.parse(process.argv[3]||'[850,1300,1900,2500,3200,4200,5200,6000]');
for(const r of G)for(const c of[1,0]){if(c===0&&r>4500)continue;roda(`${id}-${c?'pe':'alivio'}-${r}`,10,(t)=>[r*(1+.012*Math.sin(t*1.1)+.008*Math.sin(t*2.7)),c]);}
// dirigindo: marcha por marcha até 6.000, troca, retomada, tira o pé e para
const curva=(P)=>(t)=>{let i=0;while(i<P.length-2&&t>P[i+1][0])i++;const[a,ra,ca]=P[i],[b,rb]=P[i+1],u=Math.min(1,Math.max(0,(t-a)/(b-a)));return[ra+(rb-ra)*u,ca];};
if(process.argv[4]!=='so'){roda(id+'-dirige',20,curva([[0,850,0],[1.5,850,.8],[2.2,1900,.9],[5,5900,0],[5.35,3500,1],[8.6,5600,0],[9,3700,1],[13,4900,0],[13.4,3500,.5],[16,3700,0],[18.6,1600,0],[19.2,880,0],[20,860,0]]));
roda(id+'-bairro',20,curva([[0,840,0],[2,840,.5],[2.6,1500,.6],[4.6,2700,0],[5,1700,.6],[7.6,2650,0],[8,1800,.5],[11,2500,.3],[14,2550,0],[16.5,1500,0],[17.2,860,0],[20,840,0]]));}
