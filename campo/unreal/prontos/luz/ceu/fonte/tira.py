"""A tira do dia: 24 quadros da mesma rua, cada um guiado por uma linha do dia/*.csv.   DIA=verao-temporal python3 tira.py um MINUTO LARG AM   |   python3 tira.py monta"""
import sys,os,csv,json,subprocess as sp,numpy as np; AQ=os.path.dirname(os.path.abspath(__file__)); PV='/home/claude/previa/luz24/'; DIA=os.environ.get('DIA','verao-temporal')
MIN=[318,337,352,375,430,520,600,672,760,860,892,940,981,990,1020,1050,1068,1095,1110,1125,1138,1152,1170,1320]
EV=lambda e:float(np.interp(e,[5.05,6.0,6.8,7.75,8.5,10.9,11.3,12.9,13.4,13.65],[1.2,-.35,-2.1,-3.9,-5.3,-6.2,-6.8,-7.9,-9.0,-9.45]))      # EV da camera -> exposicao da previa do Blender, pelos acertos do revela.py
A={'amanhecer':-1.9,'manha':.10,'depois':-.8,'azul':-2.35,'noite':.0,'temporal':-2.0,'nublado':-.85}
def cond(r): a=float(r['sol_altura']); return 'temporal' if float(r['chuva_mm_h'])>5 else 'nublado' if float(r['ceu_lux'])>5000 and float(r['sol_lux'])<2600 else 'noite' if a<-8 else 'azul' if a<0 else 'depois' if a<16 else 'manha'
if __name__=='__main__':
    L=list(csv.DictReader(open(AQ+f'/../dia/{DIA}.csv')))
    if sys.argv[1]=='um':
        r=L[int(sys.argv[2])]; c=cond(r); sys.argv=['x',c,sys.argv[3],sys.argv[4],'tudo']; import prova24 as P; P.roda(sufixo='-'+r['minuto'],linha=r)
    elif sys.argv[1]=='todos':
        for m in MIN:
            r=L[m]; c=cond(r); f=PV+f'{c}-tudo-{m}'
            if not os.path.exists(f+'.exr'): sp.run([sys.executable,__file__,'um',str(m),sys.argv[2],sys.argv[3]],stdout=open(PV+f'r-{m}.log','w'),stderr=sp.STDOUT)
            if os.path.exists(f+'.exr'): e=EV(float(r['ev100']))-json.load(open(f+'.json'))['ev']-A[c]; sp.run([sys.executable,AQ+'/../../revela.py',c,f'tudo-{m}',str(e)])
            else: print('FALHOU',m,flush=True)
    else:
        import cv2; Q=[]
        for m in MIN:
            im=cv2.imread(PV+f'{cond(L[m])}-tudo-{m}.jpg'); h=im.shape[0]
            for d,c in((1,(0,0,0)),(0,(255,255,255))): cv2.putText(im,L[m]['hora'].replace(':','h'),(12+d,h-12+d),0,.62,c,1,cv2.LINE_AA)
            Q.append(im)
        g=4; w=Q[0].shape[1]; b=np.zeros((Q[0].shape[0],g,3),np.uint8); R=[]
        for i in range(0,24,4): x=[]; [x.extend((q,b)) for q in Q[i:i+4]]; R+=[np.hstack(x[:-1]),np.zeros((g,w*4+g*3,3),np.uint8)]
        cv2.imwrite(AQ+'/../fotos/tira-do-dia.jpg',np.vstack(R[:-1]),[1,88])
