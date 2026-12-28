# mesma curva do cor.js, para pôr alvo e jogo lado a lado sem que o pós atrapalhe
import os,bpy,sys,json,numpy as np,cv2
E1=np.array([.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104]).reshape(3,3).T
E2=np.array([1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116]).reshape(3,3).T
Y=np.array([.2126,.7152,.0722])
def tom(c,exp,T):
    c=np.maximum(c*exp,1e-6)@E1.T;x=np.clip((np.log2(np.maximum(c,1e-9))+12.47393)/16.5,0,1);a=x*x;b=a*a;c=15.5*b*a-40.14*b*x+31.96*b-6.868*a*x+.4298*a+.1191*x-.00232
    c=np.maximum(c,0)**(T['contraste']*1.17);l=(c@Y)[...,None];c=l+(c-l)*T['sat']*1.22;u=np.clip((l-.05)/.7,0,1);u=u*u*(3-2*u);c=c*(np.array(T['sombra'])*(1-u)+np.array(T['luz'])*u);return np.clip(c@E2.T,0,1)
def exr(f):
    i=bpy.data.images.load(f);i.colorspace_settings.name='Non-Color';w,h=i.size;a=np.empty(w*h*4,np.float32);i.pixels.foreach_get(a);return a.reshape(h,w,4)[::-1,:,:3]
if __name__=='__main__':
    O=os.environ.get('O','/home/claude/trab/cy/');out=[];suf=sys.argv[2] if len(sys.argv)>2 else ''
    for k in sys.argv[1].split(','):
        e=json.load(open(O+k+'-est.json'));al=exr(O+k+'-alvo.exr');jo=np.fromfile(O+k+'-linear'+suf+'.f32',np.float32).reshape(540,960,4)[::-1,:,:3];co=np.fromfile(O+k+'-cor.f32',np.float32).reshape(540,960,4)[::-1,:,:3]
        ex=float(np.clip(.21/np.exp(np.log(np.clip(al@Y,.004,5)).mean()),.22,3));A,B=tom(al,ex,e['tom']),tom(jo,ex,e['tom']);d=np.abs(A-B).mean()*100;print(k,'exposicao',round(ex,2),'diferença média %.1f%%'%d,'luz média (linear) alvo',al.mean((0,1)).round(3),'jogo',jo.mean((0,1)).round(3))
        ims=[(B*255).astype(np.uint8)[:,:,::-1].copy(),(A*255).astype(np.uint8)[:,:,::-1].copy()]
        for i,t in zip(ims,('jogo','alvo (Cycles)')): cv2.putText(i,k+' '+t,(14,526),0,.65,(0,0,0),4,16);cv2.putText(i,k+' '+t,(14,526),0,.65,(255,255,255),1,16)
        out.append(np.hstack(ims))
    cv2.imwrite('/home/claude/trab/f-x.jpg',np.vstack(out),[1,88])
