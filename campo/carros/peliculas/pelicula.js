// Película projetada na pintura, em espaço do carro. Referência para o Materiais; o jogo pode juntar as vistas num atlas.
// uso: const p = await carrega(T, 'pm', 'M-20417'); aplica(T, materialDaPintura, p, matrizMundoParaCarro)
const VISTAS=['lado-direito','lado-esquerdo','cima','frente','tras'];
const img=u=>new Promise((ok,no)=>{const i=new Image();i.crossOrigin='anonymous';i.onload=()=>ok(i);i.onerror=()=>no(new Error(u));i.src=u});
// número da frota conforme o padrão da película (# é algarismo), sorteado por uma semente
export function sorteia(padrao,semente){let s=(semente*48271+11)%2147483647;return padrao.replace(/#/g,()=>{s=s*48271%2147483647;return s%10})}
export function carimba(cx,J,atlas,vista,numero){const N=J.numero,[cw,ch]=N.casa_px,W=cx.canvas.width,H=cx.canvas.height;for(const o of N.onde[vista]||[]){const k=o.altura_px/N.altura_da_letra_px,a=o.altura_px;let p=-([...numero].reduce((t,q)=>t+N.avanco[q]+N.espaco,0)-N.espaco)*a/2;cx.save();cx.translate(o.x*W,o.base*H);cx.rotate(o.gira);for(const q of numero){const w=N.avanco[q]*a,i=N.casas.indexOf(q);cx.drawImage(atlas,i*cw,0,cw,ch,p+w/2-cw/2*k,-N.linha_de_base_px*k,cw*k,ch*k);p+=w+N.espaco*a}cx.restore()}}
export async function carrega(T,id,numero,raiz='.'){const J=await(await fetch(`${raiz}/${id}/pelicula.json`)).json(),at=await img(`${raiz}/${id}/numeros.webp`);numero??=J.numero.exemplo;const t={},d={};
  await Promise.all(VISTAS.map(async v=>{const[a,b]=await Promise.all([img(`${raiz}/${id}/${v}.webp`),img(`${raiz}/${id}/${v}-dados.webp`)]),c=document.createElement('canvas');c.width=a.width;c.height=a.height;const x=c.getContext('2d');
    x.drawImage(a,0,0);carimba(x,J,at,v,numero);const q=new T.CanvasTexture(c);q.colorSpace=T.SRGBColorSpace;q.anisotropy=8;q.premultiplyAlpha=true;t[v]=q;const e=new T.Texture(b);e.anisotropy=4;e.needsUpdate=true;d[v]=e}));return{J,t,d,numero}}
export function aplica(T,m,p,paraCarro=new T.Matrix4()){const u={uCarro:{value:paraCarro}};for(const[k,v]of[['uLd','lado-direito'],['uLe','lado-esquerdo'],['uCi','cima'],['uFr','frente'],['uTr','tras']]){u[k]={value:p.t[v]};u[k+'D']={value:p.d[v]}}
  m.color.set(p.J.cor_base);m.onBeforeCompile=s=>{Object.assign(s.uniforms,u);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform mat4 uCarro;varying vec3 vPc,vNc;').replace('#include <begin_vertex>','#include <begin_vertex>\nmat4 Mc=uCarro*modelMatrix;vPc=(Mc*vec4(position,1.)).xyz;vNc=mat3(Mc)*objectNormal;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
      varying vec3 vPc,vNc;uniform sampler2D uLd,uLe,uCi,uFr,uTr,uLdD,uLeD,uCiD,uFrD,uTrD;vec3 gDados;
      // carro: x para a esquerda, y para cima, z para a frente (GLB); medidas do gabarito do sedã
      vec4 pele(out vec3 d){vec3 n=normalize(vNc),a=abs(n);float v=vPc.y/1.431,z=(vPc.z+2.396)/4.742;vec2 q;
        if(n.y>.62){q=vec2(z,(vPc.x+1.05)/2.1);d=texture2D(uCiD,q).rgb;return texture2D(uCi,q);}
        if(a.x>a.z*.95){if(n.x<0.){q=vec2(z,v);d=texture2D(uLdD,q).rgb;return texture2D(uLd,q);}q=vec2(1.-z,v);d=texture2D(uLeD,q).rgb;return texture2D(uLe,q);}
        if(n.z>0.){q=vec2((vPc.x+1.05)/2.1,v);d=texture2D(uFrD,q).rgb;return texture2D(uFr,q);}
        q=vec2((1.05-vPc.x)/2.1,v);d=texture2D(uTrD,q).rgb;return texture2D(uTr,q);}`)
    .replace('#include <map_fragment>',`#include <map_fragment>
      vec4 pel=pele(gDados);diffuseColor.rgb=diffuseColor.rgb*(1.-pel.a)+pel.rgb;float gPel=pel.a;`)
    .replace('#include <roughnessmap_fragment>',`#include <roughnessmap_fragment>
      roughnessFactor=mix(roughnessFactor,mix(.42,.30,gDados.g),gPel);`)
    .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
      {vec3 X=dFdx(-vViewPosition),Y=dFdy(-vViewPosition);float hx=dFdx(gDados.r),hy=dFdy(gDados.r);vec3 r1=cross(Y,normal),r2=cross(normal,X);float dt=dot(X,r1);vec3 g=sign(dt)*(hx*r1+hy*r2)*.0016;normal=normalize(abs(dt)*normal-g);}`)
    // refletivo devolve a luz para quem ilumina: some no uso normal, acende no farol
    .replace('#include <opaque_fragment>',`outgoingLight+=pel.rgb*gDados.g*uVolta;\n#include <opaque_fragment>`).replace('varying vec3 vPc,vNc;uniform sampler2D','uniform float uVolta;varying vec3 vPc,vNc;uniform sampler2D');s.uniforms.uVolta=m.userData.volta??={value:0}};m.customProgramCacheKey=()=>'pelicula';m.needsUpdate=true;return m}
