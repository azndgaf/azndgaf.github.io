const T=T3,s=new T.Scene(),cx=(c,i,w,h,d,x,y,z)=>{const m=new T.Mesh(new T.BoxGeometry(w,h,d),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)}));m.position.set(x,y,z);s.add(m)};
s.background=new T.Color(0x07090c);
// ambiente no eixo da câmera do título: postes atrás e em cima, vitrine quente à direita, vermelho do MASP à esquerda, chão molhado escuro
cx('#eaf0ff',26,1.6,.5,1.6,-4,6,-7);cx('#eaf0ff',22,1.6,.5,1.6,5,6.5,-6);cx('#f4f6ff',72,2.6,1.6,.4,-4,5.2,6.5);cx('#ffb36b',5,.5,2.2,2.4,8,1.8,3);cx('#e0201a',3.2,.5,5,2.5,-8,2.6,-1);cx('#b7c6de',1.5,14,3,.3,0,2.5,9);cx('#101317',1,20,.2,20,0,-1,0);cx('#cfd9f2',3,.25,3.5,.25,3,2,7.5);
const pm=new T.PMREMGenerator(__dbg.renderer),e=window.EV8=pm.fromScene(s,.015).texture;const c=await REP('concreto',3.2,3.2);
window.CT=new T.MeshStandardMaterial({...c,color:'#cfd2d6',roughness:.74,envMap:e,envMapIntensity:1.5});CT.normalScale.set(1.7,1.7);window.LT=new T.MeshStandardMaterial({color:'#b8873a',roughness:.2,metalness:1,envMap:e,envMapIntensity:1.3});window.CB=new T.MeshStandardMaterial({color:'#a2502c',roughness:.27,metalness:1,envMap:e,envMapIntensity:1.2});return 1
