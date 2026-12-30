async def roteiro(g,P,foto):
    q=lambda e:g.evaluate(e)
    await q("G.ops({cam:3,queda:false,arma:0})")
    await q("""window.M={
     novo(){document.querySelector('#novo').click();for(let i=0;i<50;i++)G.passa(.016);return G.pecas()[G.pecas().length>1?1:0]},
     cm(p){let m=0,x=0,y=0,z=0;p.B.forEach(b=>{const c=b.worldCom(),k=b.mass();m+=k;x+=c.x*k;y+=c.y*k;z+=c.z*k});return [x/m,y/m,z/m,m]},
     cab(p){const a=G.cena.position.clone().set(0,1.645,0).applyMatrix4(p.mat[3]);return a}}""")
    print('peso',await q("(()=>{const p=M.novo();const c=M.cm(p);return [c[3].toFixed(1),c[1].toFixed(3)]})()"))
    # queda mole: tempo ate a cabeca bater e velocidade dela
    for k in range(4):
        print('queda',await q("(()=>{const p=M.novo();const d=%s;p.B[2].applyImpulse({x:0,y:0,z:d*p.massa*.35},true);p.vida=0;let t=0,a=M.cab(p),mx=0,tb=0;for(;t<2.5;t+=.008){G.passa(.008);const b=M.cab(p),v=b.distanceTo(a)/.008;a=b;if(b.y<.13){tb=t;break}mx=v}return 'bateu '+tb.toFixed(2)+'s a '+mx.toFixed(2)+' m/s'})()"%('-1' if k%2 else '1')))
    # escorregao deitado
    print('escorrega',await q("(()=>{const p=M.novo();p.vida=0;for(let i=0;i<220;i++)G.passa(.012);const a=M.cm(p);const s=a[0]>0?-1:1;p.B.forEach(b=>b&&b.setLinvel({x:6*s,y:0,z:0},true));let t=0;for(;t<3;t+=.01)G.passa(.01);const b=M.cm(p),d=Math.hypot(b[0]-a[0],b[2]-a[2]);return 'andou '+d.toFixed(2)+' m, atrito '+(36/(2*9.81*d)).toFixed(2)})()"))
    # soco
    for px in ('0','0'):
        print('soco',await q("(()=>{G.ops({arma:4});const p=M.novo();for(let i=0;i<70;i++)G.passa(.016);const a=G.eu.alvo,v=G.cena.position.clone().set(.0,1.60,.08).applyMatrix4(a.mat[3]).project(G.cam);G.socoEm((v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight,%s);let mx=0,w=0,vl=0,o=G.socos().m.map(m=>m.o.position.clone());for(let i=0;i<90;i++){G.passa(.004);const l=a.B[3].linvel(),q=a.B[3].angvel(),h=a.B[3].worldCom(),u=a.B[3].translation();const r=[h.x-u.x,h.y-u.y,h.z-u.z];const cx=l.x+q.y*r[2]-q.z*r[1],cy=l.y+q.z*r[0]-q.x*r[2],cz=l.z+q.x*r[1]-q.y*r[0];mx=Math.max(mx,Math.hypot(cx,cy,cz));w=Math.max(w,Math.hypot(q.x,q.y,q.z));G.socos().m.forEach((m,k)=>{vl=Math.max(vl,m.o.position.distanceTo(o[k])/.004);o[k].copy(m.o.position)})}const r='cabeca '+mx.toFixed(2)+' m/s, gira '+w.toFixed(1)+' rad/s, luva '+vl.toFixed(1)+' m/s';G.ops({arma:0});return r})()"%('1' if px else '1')))
    for vel,kmh in ((0,30),(1,45)):
        print('atropela',kmh,await q("(()=>{G.ops({arma:10});document.querySelector('#veloz').children[%d].click();const p=M.novo();const a0=M.cm(p);const v=G.cena.position.clone().copy(p.cen).project(G.cam);G.atropela((v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight);let t0=0,tc=0,vc=0,a=M.cab(p),vm=0,h=0,sai=0,c0=null,chao=0;for(let t=0;t<4;t+=.005){G.passa(.005);const b=M.cab(p),vv=b.distanceTo(a)/.005,s=G.sled();if(!t0&&p.pego){t0=t;}if(t0&&!tc&&s&&b.x-s.x<.38&&b.y<1.45&&vv<%f*.2+9e9){const cx=b.x-s.x,cap=.745+(-(cx-.20))*.2+.02;if(b.y-.10<cap+.03||cx<-.05){tc=t-t0;const vx=(b.x-a.x)/.005;vc=Math.hypot(vx-s.v,(b.y-a.y)/.005)}}a=b;const c=M.cm(p);h=Math.max(h,c[1]);if(c0&&t0){vm=Math.max(vm,(c[0]-c0[0])/.005)}c0=c;if(t0&&!chao&&c[1]<.35)chao=c[0]-a0[0]}const c=M.cm(p);return 'corpo '+vm.toFixed(1)+' m/s; cabeca bate '+(tc*1000|0)+' ms a '+vc.toFixed(1)+' m/s; altura '+h.toFixed(2)+'; chao em '+(+chao).toFixed(1)+'; parou em '+(c[0]-a0[0]).toFixed(1)+' m'})()"%(vel,kmh/3.6)))
