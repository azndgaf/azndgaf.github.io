// Indicador de saúde do motor (campo/menu/motor, da direção): aparece só dentro do carro. O desenho e a conta são os de lá; aqui só virou módulo.
{ const s = document.createElement('style'); s.textContent = `
/* Indicador de saúde do motor: luz espia de painel, atrás de vidro fumê. Fica logo acima do minimapa, só dentro do carro. */
.motor{--cor:96 214 122;--nivel:1;--luz:1;position:relative;width:64px;height:46px;opacity:0;transform:translateY(6px);transition:opacity .5s,transform .5s cubic-bezier(.2,.8,.3,1)}
.motor.on{opacity:1;transform:none}.motor svg{display:block;width:100%;height:100%;overflow:visible}
.motor .halo{filter:blur(5px);opacity:calc(.55*var(--luz))}.motor .halo use,.motor .cheio use{fill:rgb(var(--cor))}
.motor .cheio{opacity:calc(.35 + .65*var(--luz))}.motor .nucleo use{fill:none;stroke:#fff;stroke-width:.7;opacity:calc(.30*var(--luz))}
.motor .vazio use{fill:rgb(255 255 255/.13)}.motor .fio use{fill:none;stroke:rgb(0 0 0/.55);stroke-width:1.4}
.motor.bate svg{animation:bate .42s cubic-bezier(.3,1.6,.5,1)}@keyframes bate{0%{transform:none}22%{transform:translate(-2.5px,1px) scale(1.09)}48%{transform:translate(2px,-1px) scale(1.05)}100%{transform:none}}
.motor.morto .cheio,.motor.morto .halo,.motor.morto .nucleo{opacity:0}
@media (prefers-reduced-motion:reduce){.motor.bate svg{animation:none}}

#motorSup{position:fixed;left:clamp(16px,2.2vw,34px);bottom:clamp(52px,9vh,84px);z-index:3;pointer-events:none}body.nohud #motorSup{display:none}`; document.head.append(s); }
const MOTOR=(()=>{
 const D='M17 11h13v-4h-5V3.6h15.500V7H35.500v4h7.200l5.300 5.400H52v-3.900h3.700q1.300 0 1.300 1.300v17.400q0 1.300-1.300 1.300H52v-4.300h-3.300V34q0 1.500-1.500 1.500H29.600q-1 0-1.700-.7L22.700 29.500H16.200q-1.500 0-1.500-1.500v-4.200H11v5.900H7.200V14.300H11v5.700h3.700v-7q0-2 2.300-2Z';
 const C=[[0,[214,38,30]],[.22,[226,48,32]],[.45,[240,126,34]],[.70,[238,198,56]],[1,[96,214,122]]],mix=v=>{for(let i=1;i<C.length;i++)if(v<=C[i][0]){const a=C[i-1],b=C[i],k=(v-a[0])/(b[0]-a[0]);return a[1].map((x,j)=>Math.round(x+(b[1][j]-x)*k));}return C.at(-1)[1];};
 let e,alvo=1,v=1,rq=0,tp=0,fr=0;const y0=3.2,y1=36;
 function cria(p){e=document.createElement('div');e.className='motor';e.setAttribute('role','meter');e.setAttribute('aria-label','Saúde do motor');e.setAttribute('aria-valuemin',0);e.setAttribute('aria-valuemax',100);
  e.innerHTML=`<svg viewBox="4 0 56 40" aria-hidden="true"><defs><path id="mt-d" d="${D}"/><clipPath id="mt-c"><rect x="0" y="0" width="64" height="44"/></clipPath><linearGradient id="mt-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset=".42" stop-color="#fff" stop-opacity=".04"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></linearGradient></defs><g class="fio"><use href="#mt-d"/></g><g class="vazio"><use href="#mt-d"/></g><g clip-path="url(#mt-c)"><g class="halo"><use href="#mt-d"/></g><g class="cheio"><use href="#mt-d"/></g><use href="#mt-d" fill="url(#mt-g)" class="brilho"/><g class="nucleo"><use href="#mt-d"/></g></g></svg>`;p.append(e);}
 function passo(t){const dt=Math.min(.05,(t-tp)/1000||0);tp=t;v+=(alvo-v)*(1-Math.exp(-dt*5));if(Math.abs(v-alvo)<.002)v=alvo;const r=e.querySelector('#mt-c rect'),c=mix(v);r.setAttribute('y',(y1-(y1-y0)*Math.max(v,.001)).toFixed(2));e.style.setProperty('--cor',c.join(' '));
  /* no vermelho a luz pulsa; perto do fim falha como lâmpada de painel com mau contato */
  let l=1;if(v<.24)l=.62+.38*Math.sin(t/190);if(v<.10){if(Math.random()<.08)fr=3+Math.random()*5|0;if(fr-->0)l*=.15;}e.style.setProperty('--luz',Math.max(0,l).toFixed(3));e.classList.toggle('morto',v<=0);e.querySelector('.brilho').style.opacity=v<=0?0:1;e.setAttribute('aria-valuenow',Math.round(v*100));rq=(v!==alvo||(v<.24&&v>0))?requestAnimationFrame(passo):0;}
 const roda=()=>{if(!rq){tp=performance.now();rq=requestAnimationFrame(passo);}};
 return{mostra(p){if(!e)cria(p||document.body);requestAnimationFrame(()=>e.classList.add('on'));roda();},esconde(){e&&e.classList.remove('on');},saude(n,ja){n=Math.max(0,Math.min(1,n));if(e&&n<alvo-.02&&!ja){e.classList.remove('bate');void e.offsetWidth;e.classList.add('bate');}alvo=n;if(ja)v=n;if(e)roda();}};
})();
export { MOTOR };
