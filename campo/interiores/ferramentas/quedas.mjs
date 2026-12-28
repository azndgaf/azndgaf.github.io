// node ferramentas/quedas.mjs [loja]: seis quedas de cada produto em cada loja; nada pode atravessar nem ficar tremendo
import fs from 'fs';const J=new URL('../',import.meta.url).pathname;const {monta}=await import(J+'js/operario.js'),{CENAS}=await import(J+'ferramentas/cenas.mjs'),{criaChao,ficha}=await import(J+'js/cai.js'),{criaCorpo}=await import(J+'js/encosta.js'),{bola}=await import(J+'js/volume.js');
for(const n of process.argv[2]?[process.argv[2]]:['padaria','trapo','quitanda','farmacia','bar']){const [t,s,op]=CENAS[n],c=monta(t,s,JSON.parse(fs.readFileSync(J+'tex/desenhos.json')),op);if(process.argv[3])console.log(c.produtos.map(p=>{const q=c.pegas.find(o=>o.gr===p.grupo),f=ficha(p.id);return p.id+' '+f.massa+' '+f.mat+' '+(c.modelos[q.id].forma.giro?'giro':'cx')}).join('\n'));
 const t0=performance.now(),H=criaChao(c),t1=performance.now();let sr=7;const r=()=>(sr=(sr*16807)%2147483647)/2147483647;const P=c.planta,W=P.nx*.15,D=P.nz*.15;
 let fora=0,acord=0,flut=0,fundo=0,N=0,tot=0,top=0,lim=0,noAr=[];const U=new Set(c.produtos.map(p=>p.grupo));
 for(const g of U){const p=c.produtos.find(o=>o.grupo===g),q=c.pegas.find(o=>o.gr===g);for(let k=0;k<6;k++){let x,z,y;for(let i=0;i<400;i++){x=r()*W;z=r()*D;y=1+r()*.5;if(!bola(c.vol,x,y,z,.22)&&P.nome&&x>.3&&z>.5&&x<W-.3&&z<D-.3)break;}
  const a=r()*6.28,v=k<2?0:k<4?2:5,o=H.larga(p.id,q.id,[x,y,z],[0,Math.sin(a/2),0,Math.cos(a/2)],[Math.cos(a)*v,k%2,Math.sin(a)*v],[r()*4-2,r()*4-2,r()*4-2]);N++;const T=performance.now();let i=0;for(;i<120*8&&!o.dorme&&!o.fora;i+=2)H.passo(1/60);const d=performance.now()-T;tot+=d;top=Math.max(top,d/(i/2));
  if(o.fora){H.vivos.delete(o);continue;} if(!o.dorme)acord++; if(o.x<0||o.z<-.06||o.x>W||o.z>D||o.y<0||o.y>2.7){fora++;console.log('  fora',p.id,o.x.toFixed(2),o.y.toFixed(2),o.z.toFixed(2),'de',x.toFixed(2),y.toFixed(2),z.toFixed(2));}
  // folga embaixo: ponto mais baixo do objeto contra o que há sob ele
  H.tira(o);}}
 console.log(n,'criar',(t1-t0).toFixed(0)+'ms','quedas',N,'fora',fora,'não dormiram',acord,'ms/quadro médio',(tot/N/480*2).toFixed(3),'pior média',top.toFixed(2));}
