# Instrumentos reais, dominio publico (CC0): Virtuosity Drums (Versilian Studios) e VSCO 2 Community Edition. Afinacao detectada na amostra.
from motor import *
import pickle
A=os.path.dirname(os.path.abspath(__file__))+'/amostras/'
def le(p,mono=True):
    x,s=sf.read(p); x=x.mean(1) if mono and x.ndim>1 else x
    if s!=SR: x=resample_poly(x,SR,s)
    i=np.argmax(np.abs(x)>.03*np.abs(x).max()); return x[max(0,i-40):]
def f0(x,lo=30,hi=2200):
    n=min(len(x)-2000,32768); y=x[2000:2000+n]*np.hanning(n); F=np.abs(np.fft.rfft(y,1<<17)); f=np.fft.rfftfreq(1<<17,1/SR); best=(0,0)
    for m in np.arange(24,97,.1):
        g=hz(m)
        if g<lo or g>hi: continue
        s=0
        for k in range(1,9):
            if g*k>8000: break
            i=int(g*k/(SR/(1<<17))); s+=F[max(0,i-4):i+5].max()/k**.35
            if k<8: j=int(g*(k+.5)/(SR/(1<<17))); s-=.5*F[max(0,j-4):j+5].max()/k**.35
        if s>best[0]: best=(s,m)
    return best[1]
def banco(pasta,filtro,cache):
    c=A+cache+'.pkl'
    if os.path.exists(c): return pickle.load(open(c,'rb'))
    b={}
    for p in sorted(glob.glob(A+'vsco/'+pasta+'/*.wav')):
        n=os.path.basename(p)
        if not re.search(filtro,n): continue
        pi=re.search(r'Player_dyn\d_rr1_(\d+)',n); x=le(p)[:SR*6]; m=21+2*int(pi[1]) if pi else f0(x)
        nm=re.search(r'_([A-G]#?)(-?\d)_',n)
        if nm:
            q=NOTA[nm[1]]+12*(int(nm[2])+1); q=min((q+12*k for k in(-1,0,1,2)),key=lambda v:abs(v-m)); 
            if abs(q-m)>.8: continue
        b[round(m,1)]=(x/np.abs(x).max()).astype(np.float32)
    pickle.dump(b,open(c,'wb')); return b
class Inst:
    def __init__(s,*a): s.b=banco(*a)
    def __call__(s,m,d,v=1.,solta=.12,corte=None):
        k=min(s.b,key=lambda q:abs(q-m)); r=2**((m-k)/12); x=s.b[k]; n=min(int(len(x)/r)-2,int((d+solta)*SR)); y=np.interp(np.arange(n)*r,np.arange(len(x)),x); e=np.ones(n); j=min(n,int(solta*SR)); e[-j:]=np.linspace(1,0,j)**1.4; y=y*e*v
        return filt(y,'low',corte) if corte else y
PIANO=Inst('Keys/Upright Piano','dyn3_rr1','piano3'); BAIXO=Inst('Strings/Solo Contrabass/Pizz','rr1','baixo'); CELOS=Inst('Strings/Cello Section/spic','v2_RR1','celos'); CELOL=Inst('Strings/Cello Section/susvib','_1','celol')
VTREM=Inst('Strings/Violin Section/Trem','v2','vtrem'); VSUS=Inst('Strings/Violin Section/susVib','v2','vsus'); VSOLO=Inst('Strings/Solo Violin/Arco Vib','_f','vsolo'); HARPA=Inst('Strings/Harp','.','harpa'); TBN=Inst('Brass/Tenor Trombone/stac','v[34]_rr1','tbn'); TPTM=Inst('Brass/Trumpet/harmonM-sus','v3','tptm'); TPT=Inst('Brass/Trumpet/stac','v3_rr1','tpt'); ORG=Inst('Keys/Organ/Quiet','Man3','org')
def bat(peca,filtro,mic='lofi'): return [le(p) for p in sorted(glob.glob(A+f'vd/Samples/{mic}/{peca}/*.flac')) if re.search(filtro,p)]
def afina(x,st): r=2**(st/12); return np.interp(np.arange(int(len(x)/r)-1)*r,np.arange(len(x)),x)
def sp12(x,sr=26040,bits=12,g=1.): # conversor velho: segura a amostra (dobra o agudo de verdade) e 12 bits
    k=np.floor(np.arange(len(x))*sr/SR)*SR/sr; y=np.interp(k,np.arange(len(x)),x)*g; q=2**(bits-1); return np.round(np.clip(y,-1,1)*q)/q
def nrm(x): return x/np.abs(x).max()
class Kit:
    def __init__(s,st_b=-2,st_c=-2.5,dur=.24,sujo=2.2,aro=True):
        a=nrm(bat('kick','snoff_vl4')[0]); b=nrm(bat('kick','snoff_vl4','kickmic')[0]); n=min(len(a),len(b),int(.34*SR)); t=np.arange(n)/SR
        k=.55*a[:n]+.75*b[:n]+.55*np.sin(2*np.pi*np.cumsum(52+70*np.exp(-t*45))/SR)*np.exp(-t*13); s.b=fim(sp12(sat(afina(nrm(k),st_b),sujo),26040,12),30)
        c1=bat('snare','rimshot_vl' if aro else 'center_vl'); c2=bat('snare','center_vl','snaremic'); r=[]
        for i in(-1,-2,-3):
            u=nrm(c1[i]); w=nrm(c2[i]); n=min(len(u),len(w),int((dur+.1)*SR)); t=np.arange(n)/SR; z=.8*u[:n]+.6*w[:n]+.16*filt(R.normal(0,1,n),'high',1800)*np.exp(-t*24); z=z*np.minimum(1,np.exp(-(t-dur*.45)*14)); r.append(fim(sp12(sat(afina(nrm(z),st_c),sujo*1.2),26040,12),25))
        s.c=r; s.f=[fim(sp12(afina(nrm(x)[:int(.12*SR)],st_c),26040,12),20) for x in bat('snare','center_vl[3-6]\\.')[:3]]
        s.h=[fim(filt(sp12(nrm(x)[:int(.11*SR)],26040,12),'high',2600),18) for x in bat('hh','closed_vl[34]')]; s.a=[fim(filt(sp12(nrm(x)[:int(.42*SR)],26040,12),'high',2200),60) for x in bat('hh','half_vl3')]
def toca(M,kit,a,b,pad_,seed=1,g=1.,sem=()):
    r=np.random.default_rng(seed); 
    for c in range(a,b):
        if c in sem: continue
        p=pad_[(c-a)%len(pad_)]
        for q in p['b']: v=1. if q<100 else .8; M.poe('kick',kit.b,c*4+q,.80*g*r.uniform(.93,1.03),0,.0015); M.bomba.append(c*4+q)
        for q in p.get('c',(1,3)): M.poe('caixa',kit.c[r.integers(3)],c*4+q,.74*g*r.uniform(.95,1.03),0,.002)
        for q in p.get('f',()): M.poe('caixa',kit.f[r.integers(len(kit.f))],c*4+q,.17*g,0,.004)
        for k in range(8):
            q=k*.5
            if q in p.get('a',()): M.poe('hat',kit.a[r.integers(len(kit.a))],c*4+q,.20*g,.12,.003); continue
            M.poe('hat',kit.h[r.integers(len(kit.h))],c*4+q,(.26 if k%2==0 else .17)*g*r.uniform(.8,1.1),.1,.004)
        for q in p.get('h',()): M.poe('hat',kit.h[r.integers(len(kit.h))],c*4+q,.12*g,.1,.004)
class Vinil90:
    """Grava uma frase curta num disco inventado, toca em outra rotacao e devolve o loop para picar."""
    def __init__(s,bpm,tempos,st=0): s.st=st; s.b=60/bpm*2**(st/12); s.n=int(tempos*s.b*SR); s.x=np.zeros(s.n+SR*4); s.tempos=tempos
    def poe(s,x,beat,g=1.,hum=.006): i=max(0,int((beat*s.b+R.normal(0,hum))*SR)); k=min(len(x),len(s.x)-i); s.x[i:i+k]+=x[:k]*g
    def prensa(s,corte=5200,sala_=.16,d=1.1,sujo=1.7,desafina=.0):
        x=s.x/np.abs(s.x).max()*.8; y=reverb(np.stack([x,x],1),d,sala_,.35,seed=4).mean(1)
        rab=y[s.n:s.n+len(y)-s.n]; y=y[:s.n].copy(); k=min(len(rab),s.n); y[:k]+=rab[:k]  # emenda sem buraco
        t=np.arange(len(y))/SR; per=s.n/SR; y=np.interp((np.arange(len(y))+SR*(.0016+desafina)*np.sin(2*np.pi*t/per*2))%len(y),np.arange(len(y)),y)
        r=2**(s.st/12); y=np.interp(np.arange(int(len(y)/r))*r,np.arange(len(y)),y); y=sat(y/np.abs(y).max(),sujo); y=filt(filt(y,'low',corte,3),'high',95); s.l=sp12(y/np.abs(y).max()*.9,26040,12); s.bb=s.b/r; return s
    def pedaco(s,a,d): i=int(a*s.bb*SR); y=s.l[i:i+int(d*s.bb*SR)].copy(); return fim(np.concatenate([y[:40]*np.linspace(0,1,40),y[40:]]),6)
def linha(M,ev,a,b,comp,g=.62,corte=750):
    # ev: (tempo, nota, dur) dentro de comp compassos
    for c in range(a,b,comp):
        for q,m,d in ev:
            if c*4+q<b*4: x=BAIXO(N(m),d*M.b,1.,.05); t=np.arange(len(x))/SR; y=sat(filt(x,'low',corte)*1.8,1.8)*.7+.42*np.sin(2*np.pi*hz(N(m))*t)*np.minimum(1,t/.004)*np.exp(-t*1.6)*np.minimum(1,(t[-1]-t)/.04); M.poe('baixo',sp12(y,26040,12),c*4+q,g,0,.004)
if __name__=='__main__':
    for n,i in(('PIANO',PIANO),('BAIXO',BAIXO),('CELOS',CELOS),('CELOL',CELOL),('VTREM',VTREM),('VSUS',VSUS),('VSOLO',VSOLO),('HARPA',HARPA),('TBN',TBN),('TPTM',TPTM),('TPT',TPT),('ORG',ORG)): print(n,sorted(float(k) for k in i.b))
    k=Kit(); print(len(k.b)/SR,[len(x)/SR for x in k.c],len(k.f),len(k.h),len(k.a))
