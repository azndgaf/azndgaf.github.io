window.LIMPA=(x0,x1,z0,z1)=>{let n=0;for(const v of __dbg.life.vehicles)if(v.x>x0&&v.x<x1&&v.z>z0&&v.z<z1){v.x0_??=v.x;v.x=900+n*8;n++}return n};
window.GENTE_FORA=(x0,x1,z0,z1)=>{for(const p of __dbg.life.peds)if(p.x>x0&&p.x<x1&&p.z>z0&&p.z<z1)p.x=900};
return __dbg.life.vehicles.filter(v=>Math.abs(v.x+10)<40&&v.z<0).map(v=>[v.model,Math.round(v.x),+v.z.toFixed(1),v.dir,v.lane]).slice(0,30)
