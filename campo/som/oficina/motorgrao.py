# Bancos de motor: o mesmo método do popular para os outros. CIL: rpm por Hz de ignição.  uso: python3 motorgrao.py turbo diesel ...
from motores import *
import banco,pickle,glob
import soundfile as sf
from rua_mede import abre
_le=le
import motores
def le2(p):
    q=p.replace('.flac','.ogg');return abre(q) if (not os.path.exists(p) and os.path.exists(q)) else _le(p)
motores.le=le2
gd=[(2.7,45),(3.,62),(3.3,64),(4.1,100),(4.5,85),(5.1,105),(5.5,87)]
M={
'turbo':dict(nome='1.0 turbo atual',cil=30,nota='Mini Cooper S 2019, turbo, com microfone de contato; de 1.400 a 3.000 giros, Hyundai Elantra',seg=[
 ('fs669618',.3,2.4,[(.3,31),(2.4,30)],[]),
 ('fs669618',10,16.15,[(10,101),(12,104),(13,113),(14,130),(15,150),(16.1,170)],[(11.5,16.15)]),
 ('fs669618',16.7,25,[(16.7,102),(18,113),(20,132),(22,148),(24,163),(24.95,168)],[(16.8,25)]),
 ('fs669618',25.8,38.6,[(25.8,124),(28,135),(30,144),(33,143),(36,147),(38.6,145)],[(26,30.5),(33.5,36.5)]),
 ('fs669618',39.2,52.2,[(39.2,196),(41,190),(43.5,186),(46,175),(50,163),(52.2,172)],[(50.5,52.2)]),
 ('fs669618',52.9,65.6,[(52.9,124),(58,124),(62,125),(65.6,133)],[(62,65.6)]),
 ('fs669618',66.3,68.7,[(66.3,181),(68.7,207)],[(66.3,68.7)]),
 ('fs669618',69.1,84.7,[(69.1,150),(74,167),(78.5,152),(82.5,166),(84.7,160)],[(69.1,74),(79,82.7)]),
 ('fs669618',85.7,87.2,[(85.7,121),(87.2,119)],[]),
 ('fs669618',87.8,90.4,[(87.8,157),(90.4,145)],[]),
 ('fs669618',90.9,99.8,[(90.9,189),(94,178),(96,170),(98.3,121),(99.8,113)],[]),
 ('fs865228',9.4,15.2,[(9.4,47),(10,50),(12,51),(13.5,53),(15.2,50)],[]),
 ('fs865228',18.7,32.2,[(18.7,48),(19.2,70),(19.9,97),(21.5,82),(25,85),(29,93),(31.6,103),(32.2,75)],[(18.7,19.9),(25,31.6)]),
 ('fs669618',100.5,105.6,[(100.5,175),(101.2,168),(103,112),(105.6,50)],[])],
 loops=(('pe',(1500,2400,3300,4200,5200)),('alivio',(1500,2700,3600,5000)))),
'diesel':dict(nome='Diesel',cil=30,nota='Iveco Daily 3.0 e Hilux',seg=[
 ('1147',2.6,17.4,gd+[(6.5,112),(7.2,83),(7.9,95),(8.3,82),(9.,105),(9.3,97),(10.,117),(10.4,95),(10.8,115),(11.9,62),(12.7,96),(13.2,80),(14.2,108),(14.8,86),(15.3,104),(15.7,92),(16.2,102),(17,72),(17.4,60)],'sobe'),
 ('1147',18,20.9,[(18,28.5),(20.9,28.5)],[]),
 ('fs379914',23.5,33.7,[(23.5,25),(25,25),(25.6,42),(26.1,45),(26.7,31),(27.25,62),(28.05,30),(28.7,60),(29.6,26),(30,25),(31.6,25),(32.25,50),(32.95,26),(33.7,24.5)],'sobe'),
 ('967',4,14,[(4,33.3),(14,33.3)],[]),
 ('fs437457',65,89,[(65,55),(70,60),(73,70),(78,75),(89,73)],[(65,78)]),('fs437457',126,152,[(126,51),(134,61),(141,63),(152,54)],[(126,140)]),('fs437457',193.5,205,[(193.5,42),(200,52),(205,55)],[(193.5,205)])],loops=(('pe',(850,1500,2100,2700,3300)),('alivio',(850,1700,2500,3100)))),
'gasto':dict(nome='1.6 com escapamento gasto',cil=30,nota='carros velhos andando, escapamento perto do microfone',seg=[
 ('fs198523',5,17,[(5,40),(17,40)],[]),
 ('fs198523',46.5,64.5,[(46.5,52),(50,60),(54,67),(60,68),(64.5,75)],[(46.8,54),(61,64.5)]),
 ('fs198523',83,104,[(83,75),(96,82),(99,79),(104,69)],[(84,96)]),
 ('fs198522',47.6,60,[(47.6,53),(52,60),(56,67),(60,71)],[(48,60)]),('fs198522',88,94.3,[(88,75),(94.3,84)],[(89,94.3)]),
 ('fs433584',10.7,19.4,[(10.7,85),(10.95,98),(11.5,80),(12.2,69),(13.3,80),(13.7,71),(14.2,92),(15.2,84),(15.95,112),(16.8,88),(17.3,95),(18.2,66),(19.4,50)],'sobe'),
 ('fs438002',19,40,[(19,111),(22,125),(26,143),(32,155),(40,160)],[(19,36)]),('fs438002',122,130,[(122,146),(124,145),(130,139)],[]),
 ('fs558844',1.25,6.9,[(1.25,50),(1.4,58),(1.6,88),(1.8,112),(2.,122),(2.25,157),(2.9,117),(3.4,198),(4.25,132),(4.7,189),(5.25,140),(5.8,196),(6.9,115)],'sobe')],
 loops=(('pe',(1200,1700,2300,3400,4500)),('alivio',(1300,1900,2400,3500,4600)))),
'moto160':dict(nome='Moto 160',cil=120,harm=8,nota='Honda 125 e Yamaha Ténéré 250, um cilindro',seg=[
 ('fs510230',.5,9,[(.5,12.6),(9,12.6)],[]),
 ('fs202809',3.1,6.7,[(3.15,25),(3.4,37),(3.65,37),(3.9,51),(4.9,32),(5.25,52),(6.,38),(6.7,27)],'sobe'),
 ('fs574322',18.1,22.4,[(18.1,26),(18.6,37),(19.5,36),(20.4,33.5),(20.8,33.5),(22.4,42)],[(18.1,18.6),(20.6,22.4)]),
 ('fs574322',22.9,25.75,[(22.9,31),(25.75,36)],[(22.9,25.75)]),('fs574322',26.2,28.2,[(26.2,31),(28.2,34)],[(26.2,28.2)])],
 loops=(('pe',(1450,4200,5000)),('alivio',(1450,4000)))),
'seis':dict(nome='Seis cilindros antigo',cil=20,nota='Chevrolet Caprice (V8) embaixo e Aston Martin em cima: substituto de um seis em linha',seg=[
 ('fs391671',43.7,53,[(43.7,38),(47.8,41),(48.6,43),(53,43)],[]),('fs391671',16,42.8,[(16,60),(20,57),(30,55),(32,52),(42.8,51)],[]),
 ('fs391671',10.95,15.6,[(10.95,58),(11.3,85),(12.7,103),(14,85),(15.3,62),(15.6,61)],[(10.95,12.7)]),
 ('fs391671',53.5,59.9,[(53.5,55),(54.1,60),(55,54),(55.8,65),(59.9,67)],[(55.2,59.9)]),('fs391671',60.2,69.4,[(60.2,72),(61,88),(64,98),(66,90),(66.8,80),(68.5,73),(69.4,78)],[(60.2,64)]),
 ('600',.3,3.2,[(.3,101),(.5,115),(1.2,155),(2.,200),(2.7,238),(3.1,232)],[(.3,2.8)])],
 loops=(('pe',(860,1250,1800,2600,3600)),('alivio',(860,1700)))),
'onibus':dict(nome='Ônibus',cil=20,nota='ônibus urbanos de outras cidades, por fora e por dentro',seg=[
 ('fs540399',.3,11.3,[(.3,32),(11.3,32)],[]),
 ('fs110129',7.6,13.2,[(7.6,28),(10.5,33),(13.2,55)],[(9.5,13.2)]),('fs110129',18.4,24.4,[(18.4,88),(20.3,90),(20.8,83),(22,90),(24.4,88)],[(18.4,24.4)]),
 ('fs238965',5.6,12.2,[(5.6,86),(6.2,92),(9.5,100),(12.2,108)],[(5.6,12.2)])],
 loops=(('pe',(650,1100,1800,2100)),('alivio',(650,1000)))),
'scooter':dict(nome='Scooter',cil=60,nota='Vespa 2 tempos',seg=[
 ('fs448130',2.95,8.1,[(2.95,50),(3.4,77),(4.4,67),(5,82),(5.7,57),(8.1,72)],[(2.95,3.5),(4.4,5.),(5.8,8.1)]),
 ('fs448130',11.2,17.6,[(11.2,49),(12,78),(12.4,56),(13.4,78),(13.9,76),(14.35,45),(16,60),(17.6,74)],[(11.2,12),(12.5,13.4),(14.5,17.6)])],
 loops=(('pe',(3000,3700)),('alivio',(4000,)))),
}
def carga_auto(t,f):
    # sobe de giro no carro parado: acelerador aberto. Desce ou fica: fechado
    from scipy.ndimage import gaussian_filter1d,binary_opening
    g=np.gradient(gaussian_filter1d(np.log(np.where(np.isfinite(f),f,np.nanmedian(f))),4),t);return binary_opening(g>.12,np.ones(7))
def roda(id,ve=False):
    m=M[id];o=[];tot={}
    for k,a,b,g,pe in m['seg']:
        x,t,f,_=fonte(k,a,b,g,m.get('harm',5));t=t+a
        c=carga_auto(t,f) if pe=='sobe' else np.any([(t>=p)&(t<=q) for p,q in pe] or [np.zeros(len(t),bool)],0);o.append((k,a,b,x,t,f,c))
    pickle.dump(o,open(f'/home/claude/som/{id}.pkl','wb'));R=np.concatenate([np.nan_to_num(q[5]) for q in o])*m['cil'];C_=np.concatenate([q[6] for q in o]);B=[700,1000,1400,2000,2800,3800,5000,6500]
    print(id,' '.join(f"{B[i]}:{((R>=B[i])&(R<B[i+1])&C_).sum()*.01:.0f}/{((R>=B[i])&(R<B[i+1])&~C_).sum()*.01:.0f}s" for i in range(len(B)-1)))
    if ve:
        import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as P
        n=-(-len(o)//3);f_,A=P.subplots(n,3,figsize=(26,4.2*n),squeeze=False)
        for q,(k,a,b,x,t,f,c) in zip(A.flat,o):
            y=S.resample_poly(x,1,40);ff,tt,Z=S.spectrogram(y,1200,nperseg=200,noverlap=180,nfft=2048);Z=10*np.log10(Z+1e-14);q.pcolormesh(tt+a,ff,Z,vmin=np.percentile(Z,40),vmax=np.percentile(Z,99.6));q.plot(t,f,'r',lw=1.2);q.plot(t[c],f[c]*0+6,'c.',ms=3);q.set_ylim(0,max(120,np.nanmax(f)*2.4));q.set_title(f'{id} {k} {a}')
        P.tight_layout();P.savefig(f'/tmp/v_{id}.png',dpi=42)
def fecha(id):
    m=M[id];o=pickle.load(open(f'/home/claude/som/{id}.pkl','rb'));banco.CICLO1=m['cil']==120;y,b=banco.faz(o,id,m['cil'],-20);A=RAIZ+'/arquivos/motor/';ft=sorted({('BSB:' if q[0].isdigit() else 'FS:')+q[0].replace('fs','') for q in o})
    y.astype(np.float32).tofile(f'/tmp/b/{id}.f32');json.dump(b,open(f'/tmp/b/{id}.json','w'));sf.write('/tmp/b/p.wav',S.resample_poly(y,1,2),24000,subtype='FLOAT')
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/b/p.wav','-c:a','flac','-compression_level','12','-sample_fmt','s16','-dither_method','triangular_hp',A+f'banco-{id}.flac'],check=True)
    B=json.load(open(RAIZ+'/bancos.json'));B[id]=dict(arquivo=f'arquivos/motor/banco-{id}.flac',sr=SR,passo=b['passo'],amostras=len(y),ganho=.73,fontes=ft,kb=os.path.getsize(A+f'banco-{id}.flac')//1024,trechos=b['trechos']);json.dump(B,open(RAIZ+'/bancos.json','w'),separators=(',',':'))
    for f in glob.glob(REG+f'motor-{id}-*.json'):
        r=json.load(open(f))
        if r['motor']==id:
            if os.path.exists(RAIZ+'/'+r['arquivo']):os.remove(RAIZ+'/'+r['arquivo'])
            os.remove(f)
    J=[(c,r) for c,L in m['loops'] for r in L];json.dump([[f'{id}-{c}-{r}',r,int(c=='pe')] for c,r in J],open('/tmp/b/J.json','w'));subprocess.run(['node','laco.mjs',id],check=True)
    for c,r in J:
        x=np.fromfile(f'/tmp/b/{id}-{c}-{r}.f32',np.float32).astype(float);z,k=laco(x,8.,.09);n=f'motor-{id}-{c}-{r}';f=grava(n,z,'motor',ft,f"{m['nome']}, {r} rpm, "+('pé embaixo' if c=='pe' else 'aliviando'),loop=True,nivel=-20,motor=id,carga=c,giro=r,evento=n,segundos_reais=round(sum(t['n'] for t in b['trechos'])/SR,1),kb=96,nota=m['nota'])
    print(id,B[id]['kb'],'kB',[ (n_['n']//SR) for n_ in b['trechos']])
if __name__=='__main__':
    for i in sys.argv[1:]:
        roda(i,True)
        if not os.environ.get('SOVER'):fecha(i)
