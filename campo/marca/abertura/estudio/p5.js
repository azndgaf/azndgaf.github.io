CENA.clear();const T=T3,D=__dbg,L=D.life;L.congela=true;
const k=L.cars.modelos.findIndex(m=>m.id==='renegociado');let c=window.LAMP||L.vehicles.find(v=>v.model===k);window.LAMP=c;L.tomar&&L.tomar(c);
LIMPA(560,580,ZC-14,ZC+16);const z=ZC;let Q;const x=567.2,E=[[24,0],[29,-.03],[37,-.41],[45,-.74],[53,-1.06],[61,-1.38],[69,-1.69],[77,-2.03],[85,-2.41],[93,-2.82],[101,-3.26],[109,-3.71],[117,-4.16],[125,-4.67],[133,-5.2]],Y=(z)=>{for(let i=1;i<E.length;i++)if(z<E[i][0]){const a=E[i-1],b=E[i];return a[1]+(b[1]-a[1])*(z-a[0])/(b[0]-a[0])}return -5.2-.06*(z-133)};c.x=x;c.z=z;c.v=8;c.ux=0;c.uz=1;c.col=0xe0561a;c.dirt=.1;c.age=0;c.brake=1;
c.fis=new T.Matrix4().makeRotationY(-Math.PI/2).multiply(new T.Matrix4().makeRotationZ(Math.atan((Y(z+1)-Y(z-1))/2))).setPosition(x,Y(z),z);
return CLIQUE({p:PP.map((v,i)=>i===1?v+Y(PP[2]):v),a:AA.map((v,i)=>i===1?v+Y(AA[2]):v),fov:FF,nome:NN,n:12})
