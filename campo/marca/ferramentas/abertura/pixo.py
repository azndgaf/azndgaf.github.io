"""Pixo da abertura: alfabeto nosso, em traço, e a tinta por cima. Nenhum traço copiado de quem picha.
A regra do alfabeto: letra alta e magra, haste que abre para baixo, barra em V raso na altura do ombro, ponta que vira para fora, nada de curva.
Sai <id>.webp (cor + alfa) e <id>-tempo.webp (cinza: 0 = primeiro ponto tocado pela tinta, 255 = último; serve para escrever ao vivo).
python3 pixo.py"""
import os,math,json,numpy as np,cv2
from PIL import Image
AQUI=os.path.dirname(os.path.abspath(__file__)); OUT=AQUI+'/../../abertura/pixo'
# x em larguras de 0 a w, y de 0 (chão) a 1 (topo). Cada letra: (w, [traços])
L={
'A':(.33,[[(-.09,.09),(-.015,-.01),(.145,1.02),(.185,1.02),(.345,-.01),(.42,.09)],[(.01,.30),(.165,.20),(.335,.35)]]),
'B':(.29,[[(-.08,-.06),(.02,.02),(.025,1.02),(.29,.80),(.03,.545),(.32,.24),(-.02,-.02)]]),
'C':(.28,[[(.36,.84),(.27,1.01),(.03,.76),(-.01,.27),(.24,-.02),(.34,.13)]]),
'D':(.31,[[(-.06,1.08),(.02,1.0),(.015,.0)],[(-.06,.93),(.03,1.02),(.31,.72),(.29,.25),(-.05,-.05)]]),
'E':(.26,[[(.34,.90),(.27,1.02),(.02,.94),(.0,.03),(.26,-.02),(.34,.10)],[(-.05,.57),(.10,.47),(.25,.60)]]),
'F':(.26,[[(.34,.90),(.27,1.02),(.02,.94),(.0,.0),(-.09,-.08)],[(-.05,.57),(.10,.47),(.25,.60)]]),
'G':(.30,[[(.36,.85),(.27,1.01),(.03,.76),(-.01,.27),(.24,-.02),(.32,.42),(.12,.47)]]),
'H':(.31,[[(-.09,1.09),(.0,1.0),(.0,.0),(-.07,-.06)],[(-.04,.52),(.15,.40),(.35,.56)],[(.39,1.09),(.31,1.0),(.31,.0),(.38,-.06)]]),
'I':(.06,[[(.12,1.10),(.03,1.0),(.03,.0),(-.05,-.08)]]),
'J':(.22,[[(.05,.93),(.22,1.02),(.21,.15),(.09,-.02),(-.05,.17)]]),
'K':(.29,[[(-.09,1.09),(.0,1.0),(.0,.0),(-.07,-.06)],[(.36,1.05),(.03,.50),(.31,-.01),(.40,.09)]]),
'L':(.24,[[(-.09,1.09),(.0,1.0),(.0,.02),(.24,-.02),(.33,.11)]]),
'M':(.42,[[(-.08,.07),(.0,-.01),(.035,1.02),(.21,.38),(.385,1.02),(.42,-.01),(.50,.07)]]),
'N':(.32,[[(-.09,.08),(.0,-.01),(.02,1.02),(.29,-.01),(.31,1.0),(.40,1.10)]]),
'O':(.30,[[(.155,1.02),(-.005,.70),(.02,.22),(.145,-.02),(.29,.22),(.305,.70),(.14,1.03)]]),
'P':(.29,[[(-.09,-.08),(.0,.0),(.01,1.02),(.31,.78),(.27,.52),(-.05,.42)]]),
'Q':(.31,[[(.155,1.02),(-.005,.70),(.02,.22),(.145,-.02),(.29,.22),(.305,.70),(.14,1.03)],[(.14,.24),(.40,-.12)]]),
'R':(.30,[[(-.09,-.08),(.0,.0),(.01,1.02),(.31,.79),(.27,.56),(.02,.46),(.31,-.01),(.40,.09)]]),
'S':(.27,[[(.36,.86),(.26,1.01),(.01,.80),(.03,.63),(.25,.40),(.235,.16),(.05,-.02),(-.08,.12)]]),
'T':(.28,[[(-.09,.86),(.0,1.0),(.14,.92),(.29,1.02),(.37,.87)],[(.14,.95),(.15,.0),(.07,-.09)]]),
'U':(.30,[[(-.09,1.09),(.0,1.0),(.01,.20),(.15,-.02),(.29,.20),(.30,1.0),(.39,1.09)]]),
'V':(.31,[[(-.10,1.09),(.0,1.0),(.145,-.02),(.17,-.02),(.31,1.0),(.40,1.10)]]),
'X':(.31,[[(-.07,1.08),(.31,-.01),(.40,.08)],[(.37,1.08),(.0,-.01),(-.09,.08)]]),
'Z':(.29,[[(-.08,.87),(.0,1.01),(.30,.98),(-.01,.02),(.29,-.02),(.37,.12)]]),
' ':(.17,[])}
ACENTO={'Ç':('C',[[(.21,-.03),(.25,-.13),(.16,-.17)]]),'Ã':('A',[[(.05,1.13),(.14,1.20),(.24,1.12),(.34,1.20)]]),'Á':('A',[[(.17,1.10),(.28,1.24)]]),'É':('E',[[(.13,1.09),(.24,1.22)]]),'Õ':('O',[[(.04,1.15),(.14,1.21),(.24,1.13),(.34,1.21)]]),'Ó':('O',[[(.16,1.13),(.27,1.26)]])}
def letra(c):
    if c in ACENTO: b,x=ACENTO[c]; return L[b][0],L[b][1]+x
    return L[c]
def escreve(id,linhas,larg_mm,alt_mm,px=2048,tinta=(17,17,19),sem=3,bico=15,escorre=1.):
    """linhas: [(texto, altura da letra em mm, x em mm, y da base em mm a partir de baixo, inclinação)]"""
    r=np.random.RandomState(sem); k=px/larg_mm; H=int(alt_mm*k); A=np.zeros((H,px),np.float32); T=np.full((H,px),9.,np.float32); toques=[]; tempo=0.
    for txt,h,x0,y0,inc in linhas:
        x=x0; ang=r.uniform(-.004,.004)
        for c in txt:
            w,tr=letra(c); e=1+r.uniform(-.05,.05); sob=r.uniform(-.018,.018); lar=h*(1+r.uniform(-.06,.06))
            for t in tr:
                P=np.array([(x+(px_+inc*py)*lar,y0+(py*e+sob)*h+(x-x0)*ang) for px_,py in t]); P+=r.normal(0,h*.004,P.shape)
                S=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(S[-1]*k/1.3)); s=np.linspace(0,S[-1],n); X,Y=np.interp(s,S,P[:,0]),np.interp(s,S,P[:,1])
                # a mão não faz quina viva nem reta perfeita
                q=max(1,int(h*.007*k/1.3)); g=lambda a:np.convolve(np.pad(a,q,mode='edge'),np.ones(2*q+1)/(2*q+1),'valid'); X,Y=g(X),g(Y); u=s/h; f=r.uniform(0,6.28,4); X=X+h*.0028*np.sin(u*4.1+f[0])+h*.0006*np.sin(u*23+f[1]); Y=Y+h*.002*np.sin(u*3.3+f[2])
                d=np.abs(np.gradient(np.arctan2(np.gradient(Y),np.gradient(X)))); d=np.minimum(d,6.28-d); quina=np.convolve(np.minimum(d*6,1),np.ones(2*q+1)/(q+1),'same'); ponta=np.exp(-s/(h*.05))+np.exp(-(S[-1]-s)/(h*.045)); vel=np.clip(1-.24*np.clip(quina,0,1)-.38*np.clip(ponta,0,1),.25,1)
                for i in range(n): tempo+=1/vel[i]; toques.append((X[i],Y[i],vel[i],tempo,min(1,.42+(S[-1]-s[i])/(h*.09),.6+s[i]/(h*.05))))
                tempo+=28
                for i in range(0,n,max(1,n//4)):   # onde a mão demora, a tinta junta e desce
                    if vel[i]<.80 and r.rand()<.30*escorre: toques.append((X[i],Y[i],-r.gamma(2.0,h*.045)*escorre-8,tempo,1))
                if r.rand()<.30*escorre: i=r.randint(n); toques.append((X[i],Y[i],-r.gamma(1.6,h*.035)-6,tempo,1))
            x+=(w*lar)+h*r.uniform(.17,.205)
        tempo+=90
    yy,xx=np.mgrid[-40:41,-40:41].astype(np.float32)
    def carimba(cx,cy,R,f,t,dur=2.6):
        a=int(R*2.4)+2; cx_,cy_=int(cx),int(cy)
        y0,y1,x0,x1=max(0,cy_-a),min(H,cy_+a+1),max(0,cx_-a),min(px,cx_+a+1)
        if y1<=y0 or x1<=x0: return
        g=np.hypot(np.arange(x0,x1)[None]-cx,np.arange(y0,y1)[:,None]-cy)/R; m=f*np.exp(-np.maximum(g-.62,0)**2*dur*3.4); v=A[y0:y1,x0:x1]; novo=1-(1-v)*(1-m); T[y0:y1,x0:x1]=np.where((novo>.12)&(T[y0:y1,x0:x1]>8),t/tempo,T[y0:y1,x0:x1]); A[y0:y1,x0:x1]=novo
    R0=bico*k/2
    for X,Y,v,t,pt in toques:
        cx,cy=X*k,H-Y*k
        if v>0:
            carimba(cx,cy,R0*(.84+.34*(1-v))*pt,.22+.27*(1-v),t)
            if r.rand()<.55+.4*(1-v):   # névoa e respingo em volta
                for _ in range(r.randint(1,4)): d=R0*(1.1+r.gamma(1.4,.75)); a=r.uniform(0,6.28); carimba(cx+d*math.cos(a),cy+d*math.sin(a),max(.55,k*r.uniform(.25,1.0)),r.uniform(.25,.85),t,5)
        else:
            n=int(-v*k); e=R0*r.uniform(.17,.27); w=0.
            for j in range(n): w+=r.normal(0,.05); w*=.98; carimba(cx+w,cy+j,e*(1-.35*j/n),.75,min(tempo,t+j*1.6),4)
            carimba(cx+w,cy+n,e*1.35,.95,min(tempo,t+n*1.6),4)
    A*=.93+.07*cv2.resize(r.rand(H//3+1,px//3+1).astype(np.float32),(px,H)); os.makedirs(OUT,exist_ok=True); cor=np.zeros((H,px,4),np.uint8); cor[...,:3]=tinta; cor[...,3]=np.clip(A,0,1)*255; Image.fromarray(cor).save(f'{OUT}/{id}.webp',quality=90,method=6); t=np.clip(np.where(T>8,1,T),0,1); t=cv2.erode((t*255).astype(np.uint8),np.ones((5,5),np.uint8)); Image.fromarray(t).save(f'{OUT}/{id}-tempo.webp',quality=88)
    print(id,(px,H),'traço',round(tempo)); return dict(id=id,mm=[larg_mm,alt_mm],px=[px,H],texto=' / '.join(l[0] for l in linhas),segundos=round(tempo/5200,1))
if __name__=='__main__':
    J=[escreve('direcao',[('DIREÇÃO',112,86,345,.03),('VICTOR ASEN',225,80,62,.03)],1560,510,sem=5,bico=14),
       escreve('roteiro',[('ROTEIRO',300,190,800,.03),('VICTOR ASEN',560,150,150,.03)],3300,1260,sem=8,bico=34,escorre=1.2),
       escreve('alfabeto',[('ABCDEFGHIJKLM',300,90,760,.03),('NOPQRSTUVXZÇÃÉÓ',300,90,220,.03)],2900,1180,sem=2,bico=19,escorre=.6)]
    json.dump(dict(sobre='pixo da abertura, escrito por campo/marca/ferramentas/abertura/pixo.py; -tempo.webp diz quando a tinta chega em cada ponto',pecas=J),open(OUT+'/pixo.json','w'),ensure_ascii=False,indent=1)
