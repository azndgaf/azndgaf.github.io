# mede o corpo como o antropometrista: cintas convexas em fatias, distâncias entre pontos
import sys;sys.path[:0]=['/home/claude/jogo/campo/personagem/fabrica','/home/claude/jogo/campo/personagem/fabrica/teste'];sys.argv=['x','marina']
import os;os.chdir('/home/claude/jogo/campo/personagem/fabrica')
import tecido as Tt
from tecido import *
from scipy.spatial import ConvexHull
ARE=np.unique(np.sort(np.concatenate([T0[:,[0,1]],T0[:,[1,2]],T0[:,[2,0]]]),1),axis=0)
def cinta(Q): h=ConvexHull(Q);return h.area   # em 2D, area é o perímetro
def mede(c):
    P=c.P;J=c.J;pele=np.arange(len(P))>=nI;DP=[];o={};alt=P[:,1].max()-P[:,1].min();o['estatura']=alt;yb=P[:,1].min()
    def fat(y,m,d=.006): return cinta(P[m&(np.abs(P[:,1]-y)<d)][:,[0,2]])
    tr=pele&(c.wb<.62);ys=np.linspace(J['L Thigh'][1]-.06,J['Neck'][1]-.05,90);h=c.h
    per=np.array([fat(y,tr) if (tr&(np.abs(P[:,1]-y)<.006)).sum()>8 else np.nan for y in ys]);hh=(ys-c.y0)/(c.y1-c.y0)
    o['peito']=np.nanmax(per[(hh>.6)&(hh<.80)]);o['cintura (umbigo)']=per[np.nanargmin(np.abs(hh-.36))];o['cintura fina']=np.nanmin(per[(hh>.3)&(hh<.6)]);o['quadril']=np.nanmax(per[(hh>-.12)&(hh<.25)])
    def membro(par,a,b,mw,s0,s1,f=np.nanmax):
        d=(b-a)/np.linalg.norm(b-a);u,v=eixos(d);m=mw&(P[:,0]>0);r=[];ed=ARE[m[ARE].all(1)];s0_=(P[ed[:,0]]-a)@d;s1_=(P[ed[:,1]]-a)@d;Lb=np.linalg.norm(b-a)
        for s in np.linspace(s0,s1,30):
            p=a+(b-a)*s;k=(s0_-s*Lb)*(s1_-s*Lb)<0;f_=((s*Lb-s0_)/(s1_-s0_+1e-12))[k][:,None];q=P[ed[k,0]]*(1-f_)+P[ed[k,1]]*f_-p
            if k.sum()>9:r.append(cinta(np.stack([q@u,q@v],1)))
        return f(r)
    o['coxa']=membro(0,J['L Thigh'],J['L Calf'],pele&(c.wp>.3),.17,.30);o['panturrilha']=membro(0,J['L Calf'],J['L Foot'],pele&(c.wp>.5),.15,.55);o['tornozelo']=membro(0,J['L Calf'],J['L Foot'],pele&(c.wp>.5),.7,.95,np.nanmin)
    wa=pele&(c.wb>.6);o['bíceps']=membro(0,J['L UpperArm'],J['L Forearm'],wa,.4,.75);o['antebraço']=membro(0,J['L Forearm'],J['L Hand'],wa,.05,.4);o['punho']=membro(0,J['L Forearm'],J['L Hand'],wa,.85,.98,np.nanmin)
    wn=wo('Neck','Head')>.5;yn=np.linspace(J['Neck'][1],J['Head'][1]+.01,16);n=[]
    en=ARE[((c.wb<.1)&(np.abs(P[:,0])<.10))[ARE].all(1)]
    for y in yn:
        k=(P[en[:,0],1]-y)*(P[en[:,1],1]-y)<0
        if k.sum()>16:
            f_=((y-P[en[k,0],1])/(P[en[k,1],1]-P[en[k,0],1]))[:,None];n.append(cinta((P[en[k,0]]*(1-f_)+P[en[k,1]]*f_)[:,[0,2]]))
        continue
        q=P[(c.wb<.1)&(np.abs(P[:,1]-y)<.006)&(np.abs(P[:,0])<.10)]
        if len(q)>8:n.append(cinta(q[:,[0,2]]))
    o['pescoço']=min(n)
    m=pele&(P[:,0]>-.02)&(c.wp>.2)&(P[:,0]<.02);cent=P[(np.abs(P[:,0])<.012)&pele&(c.h<.2)&(c.h>-.4)];o['altura da virilha']=cent[:,1].min()-yb
    o['ombro a ombro (acrômio)']=2*(abs(J['L UpperArm'][0])+.012);mb=pele&(P[:,1]>J['L UpperArm'][1]-.09);o['ombro (deltoides, braço caído)']=np.nan
    B=pele_(P,W,matrizes(c,1));q=pele&(np.abs(P[:,1]-J['L UpperArm'][1]+.05)<.12)&(c.braco<.6);o['ombro (deltoides, braço caído)']=np.ptp(B[q][:,0])
    mm=wo('L Hand')+sum(wo(k) for k in OS if k.startswith('L Finger'));mq=P[mm>.5];d=J['L Finger2'] if 'L Finger2' in J else mq.mean(0);ax=(d-J['L Hand']);ax/=np.linalg.norm(ax);o['mão, comprimento']=((mq-J['L Hand'])@ax).max()
    pf=P[(wo('L Foot','L Toe0')>.5)];o['pé, comprimento']=np.ptp(pf[pf[:,1]<.05][:,2])/np.cos(0)
    return o

ALVO={'f':dict(zip(['peito','cintura (umbigo)','quadril','coxa','panturrilha','tornozelo','bíceps','antebraço','punho','pescoço','ombro (deltoides, braço caído)','mão, comprimento','pé, comprimento'],[94.69,86.09,102.12,61.61,37.33,21.57,30.56*.93,26.41*.97,15.48,32.98,45.03,18.11,24.63])),
 'm':dict(zip(['peito','cintura (umbigo)','quadril','coxa','panturrilha','tornozelo','bíceps','antebraço','punho','pescoço','ombro (deltoides, braço caído)','mão, comprimento','pé, comprimento'],[105.87,94.06,101.95,62.51,39.23,22.93,35.81*.93,31.01*.97,17.59,39.76,51.04,19.33,27.12]))}
if __name__=='__main__':

    import re
    N='/home/claude/jogo/campo/personagem/nucleo.js'
    F={'f':{},'m':{}};par={'Spine2':'peito','Spine':'cintura (umbigo)','Pelvis':'quadril','Thigh':'coxa','Calf':'panturrilha','UpperArm':'bíceps','Forearm':'antebraço','punho':'punho','Neck':'pescoço','clavicula':'ombro (deltoides, braço caído)','mao':'mão, comprimento','pe':'pé, comprimento'}
    lb={'f':'fem media','m':'masc media'}
    def poe():
        s=open(N).read();s=re.sub(r'export const MEDIDA=.*;','export const MEDIDA='+json.dumps(F,separators=(',',':')).replace('"','')+';',s);open(N,'w').write(s)
    for volta_ in range(int(os.environ.get('V','5'))+1):
        poe();R_={}
        for k,S in (('f',base(sexo=1,altura=1.6285,idade=30)),('m',base(sexo=0,altura=1.7562,idade=30))):
            R_[k]=mede(Sob(S))
        if volta_<int(os.environ.get('V','5')):
            for k in 'fm':
                for b,m in par.items():
                    q=ALVO[k][m]/(R_[k][m]*100); F[k][b]=round(float(np.clip(F[k].get(b,1)*(1+(q-1)*(.8 if b!='clavicula' else 1.1)),.7,1.55)),4)
                F[k]['Spine1']=round((F[k]['Spine2']+F[k]['Spine'])/2,4)
    print(json.dumps(F));o=['| medida (cm) | mulher nossa | ANSUR II | dif. | homem nosso | ANSUR II | dif. |','|---|---|---|---|---|---|---|']
    for m in ALVO['f']:
        a,b=R_['f'][m]*100,R_['m'][m]*100;o.append('| %s | %.1f | %.1f | %+.1f%% | %.1f | %.1f | %+.1f%% |'%(m,a,ALVO['f'][m],(a/ALVO['f'][m]-1)*100,b,ALVO['m'][m],(b/ALVO['m'][m]-1)*100))
    o.append('| estatura | %.1f | 162.9 | | %.1f | 175.6 | |'%(R_['f']['estatura']*100,R_['m']['estatura']*100))
    print('\n'.join(o));open('/home/claude/tmp/medidas.md','w').write('\n'.join(o))
