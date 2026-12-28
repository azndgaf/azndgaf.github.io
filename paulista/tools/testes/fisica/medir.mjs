import init from 'jolt-physics'; import * as V from './veiculo.mjs';
const J=await init(); const arq=process.argv[2]; const M=arq?await import(arq):V; const {MundoV,Carro,FICHAS}=M;
// dimensões reais: comprimento, largura, altura, entre-eixos, bitola, raio do pneu
const D={'fiat-uno':[3.69,1.55,1.445,2.36,1.33,.281],'vw-voyage':[4.215,1.656,1.462,2.465,1.42,.301],'hyundai-hb20':[4.015,1.72,1.47,2.53,1.50,.302],'renault-logan':[4.29,1.74,1.534,2.63,1.47,.311],'honda-civic':[4.49,1.755,1.45,2.70,1.50,.316],'toyota-corolla-cross':[4.46,1.825,1.62,2.64,1.56,.344],'hyundai-creta':[4.30,1.79,1.62,2.61,1.56,.338]};
const dt=1/120, linhas=[];
for(const id in D){ const [len,larg,alt,ee,bi,r]=D[id], novo=()=>{if(globalThis.ant){globalThis.ant[1].tira();globalThis.ant[0].destroi();} const m=new MundoV(J); m.estatico(-60,6000,-1,0,-300,300); const c=new Carro(m,{id,len,larg,alt},[[ee/2,0,-bi/2,r],[ee/2,0,bi/2,r],[-ee/2,0,-bi/2,r],[-ee/2,0,bi/2,r]],0,.05,0,0); for(let i=0;i<120;i++){c.comando(0,0,0,0,dt);m.passo(dt);} globalThis.ant=[m,c];return [m,c];};
  let [m,c]=novo(),t=0,t60=0,t100=0,vm=0,pit=0; while(t<75){c.comando(1,0,0,0,dt);m.passo(dt);t+=dt;const v=c.v*3.6;if(!t60&&v>60)t60=t;if(!t100&&v>100)t100=t;vm=Math.max(vm,v);}
  // frear de 100 e de 60
  const freia=(alvo)=>{let [m,c]=novo(),t=0;while(c.v*3.6<alvo+1&&t<60){c.comando(1,0,0,0,dt);m.passo(dt);t+=dt;} while(c.v*3.6>alvo){c.comando(0,0,0,0,dt);m.passo(dt);} const x0=c.estado().x;let tt=0,trav=0,n=0,mer=0;while(c.v>.3&&tt<20){c.comando(0,1,0,0,dt);m.passo(dt);tt+=dt;n++;const e=c.estado();if(e.rodas[0].trav)trav++;mer=Math.min(mer,Math.asin(c.corpo.GetRotation().RotateAxisX().GetY())*57.3);} return [c.estado().x-x0,tt,trav/n,mer];};
  const b100=freia(100),b60=freia(60);
  // aceleração lateral: 60 km/h com o volante abrindo devagar
  const lat=(()=>{let [m,c]=novo(),t=0;while(c.v*3.6<62&&t<40){c.comando(1,0,0,0,dt);m.passo(dt);t+=dt;} let g=0,rol=0,der=0;let vx=0,vz=0,hist=[];for(let i=0;i<120*6;i++){const k=Math.min(1,i/480);const f=c.v*3.6<60?1:0;c.entrada(f*.6,k,0,0,dt);m.passo(dt);const l=c.corpo.GetLinearVelocity(),a=c.corpo.GetAngularVelocity();hist.push(Math.abs(a.GetY())*Math.hypot(l.GetX(),l.GetZ())/9.81);const e=c.estado();rol=Math.max(rol,Math.abs(Math.asin(c.corpo.GetRotation().RotateAxisZ().GetY())*57.3));der=Math.max(der,Math.abs(c.deriva)*57.3);} for(let i=60;i<hist.length;i++){let s=0;for(let q=0;q<60;q++)s+=hist[i-q];g=Math.max(g,s/60);} return [g,rol,der];})();
  // raio de giro parado
  const giro=(()=>{let [m,c]=novo();let xs=[],zs=[];for(let i=0;i<120*30;i++){c.entrada(c.v<2?.25:0,1,0,0,dt);m.passo(dt);const e=c.estado();if(i>600){xs.push(e.x);zs.push(e.z);}}return Math.max(Math.max(...xs)-Math.min(...xs),Math.max(...zs)-Math.min(...zs));})();
  linhas.push({carro:id,massa:FICHAS[id].massa,'0-60':+t60.toFixed(1),'0-100':+t100.toFixed(1),vmax:Math.round(vm),'100-0 m':+b100[0].toFixed(1),'60-0 m':+b60[0].toFixed(1),'trava %':Math.round(b100[2]*100),'mergulho°':+b100[3].toFixed(1),'lateral g':+lat[0].toFixed(2),'rolagem°/g':+(lat[1]/lat[0]).toFixed(1),'giro m':+giro.toFixed(1)}); }
console.table(linhas); process.exit(0);
