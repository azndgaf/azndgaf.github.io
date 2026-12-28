const D=window.__dbg,T=D.THREE;window.T3=T;window.__tt=window.__tt||20;
window.CLIQUE=(o)=>{const c=D.cam,p=new T.Vector3(...o.p),a=new T.Vector3(...o.a),d=a.clone().sub(p),yaw=Math.atan2(-d.x,-d.z),pit=Math.atan2(d.y,Math.hypot(d.x,d.z));const t0=performance.now();window.__tt+=o.dt||.1;
 for(let i=0;i<(o.n||1);i++)window.__frame(window.__tt+=.05,[p.x,p.y,p.z,yaw,pit]);
 const f=c.fov;c.fov=o.fov||40;c.rotation.set(pit,yaw,o.roll||0,'YXZ');c.position.copy(p);c.updateProjectionMatrix();c.updateMatrixWorld();if(o.antes)o.antes();D.composer.render();c.fov=f;return{foto:o.nome||'s1',ms:Math.round(performance.now()-t0)}};
return 'ok'
