const S=await import('/js/shared.js?v=66');const T=T3;window.SH=S;const tl=new T.TextureLoader(),tx=(u,c=1)=>new Promise(r=>tl.load(u,t=>{if(c)t.colorSpace=T.SRGBColorSpace;t.anisotropy=16;r(t)},0,()=>r(null)));window.TX=tx;
window.CENA?.removeFromParent();const C=window.CENA=new T.Group();__dbg.scene.add(C);C.name='abertura';
const mk=(o)=>S.std(o);window.MK=mk;
const rep=async(p,a,b)=>{const c=await tx('/assets/tex/'+p+'/cor.webp'),n=await tx('/assets/tex/'+p+'/normal.jpg',0);for(const t of[c,n])if(t){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(a,b)}return{map:c,normalMap:n}};window.REP=rep;
// decalque de pixo: plano com alfa, 3 mm à frente
window.PIXO=async(id,w,h,cor)=>{const t=await tx('/campo/marca/abertura/pixo/'+id+'.webp');const m=mk({map:t,transparent:true,roughness:.42,metalness:0,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4,depthWrite:false});if(cor){m.color.set(cor)}const q=new T.Mesh(new T.PlaneGeometry(w,h),m);q.renderOrder=3;return q};
// barreira de concreto de obra, 3 m
const F=[[0,0],[.61,0],[.61,.075],[.43,.33],[.38,.81],[.23,.81],[.18,.33],[0,.075]];
const sh=new T.Shape(F.map(p=>new T.Vector2(p[0]-.305,p[1]))),g=new T.ExtrudeGeometry(sh,{depth:3,bevelEnabled:true,bevelThickness:.012,bevelSize:.012,bevelSegments:2,steps:1});g.translate(0,0,-1.5);const uv=g.attributes.uv,po=g.attributes.position,no=g.attributes.normal;for(let i=0;i<uv.count;i++){Math.abs(no.getZ(i))>.7?uv.setXY(i,po.getX(i),po.getY(i)):uv.setXY(i,po.getZ(i),po.getY(i)+po.getX(i)*.3)}
const conc=mk({...(await rep('concreto',.7,.7)),color:'#b9b7b0',roughness:.86});window.BARREIRA=()=>{const b=new T.Mesh(g,conc);b.castShadow=b.receiveShadow=true;return b};
return 'cena'
