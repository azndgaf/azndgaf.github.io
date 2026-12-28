for(const i of['start','ui','menu'])document.getElementById(i)&&(document.getElementById(i).style.display='none');const st=document.createElement('style');st.textContent='body>*:not(canvas){display:none!important}';document.head.append(st);
const C=await __abreCinema();await C.montou;window.__qq=0;const t0=performance.now();
window.FOTO=async(id,t,v,n=5)=>{window.__tt=(window.__tt||20)+1;C.foto(id,t,v);const S=C.planos.find(p=>p.id===id);for(let i=0;i<n;i++){window.__tt+=.05;__orig(window.__tt)}await new Promise(r=>setTimeout(r,20));for(let i=0;i<2;i++)__orig(window.__tt+=.05);return{foto:id+'-'+Math.round(t*10)+(v||''),t}};
const f0=C.filma;window.__cinema.filma=(dt)=>C.quadroFoto(dt);window.__orig=(t)=>window.__frame(t);
return {falhou:C.planos.filter(p=>p.falhou).map(p=>p.id),v:C.versao}
