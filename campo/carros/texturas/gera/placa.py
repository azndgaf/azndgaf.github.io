"""Placas: base Mercosul e base cinza antiga (cor, normal, orm) e folha de letras em relevo para montar qualquer sequência. Letras desenhadas a traço aqui mesmo (não é a fonte oficial).
Sequência SEMPRE impossível: Mercosul no formato LLLNLLN (o real é LLLNLNN) e cinza no formato LLN-NNNN (o real é LLL-NNNN). Nenhuma placa do país tem esses formatos, então nenhuma bate com carro real.
python3 placa.py            gera as bases, as letras e as folhas com 8 placas prontas de cada tipo
python3 placa.py --semente 42 [--cinza]   grava /tmp/placa.webp de uma semente"""
from comum import *
from comum import _grava
from painel import fotos,txt
L_,A_=1024,333; M=(.40,.13); PXM=L_/.40
G={ # traços numa caixa 50x100
'A':'M4,100L21,6H29L46,100M11,70H39','B':'M9,7H28C46,7 46,47 26,47H9M26,47C49,47 49,93 28,93H9V7','C':'M43,28C43,-2 8,0 8,30V70C8,100 43,102 43,72','D':'M9,7H24C46,7 43,30 43,50S46,93 24,93H9Z','E':'M43,7H9V93H43M9,48H37','F':'M43,7H9V100M9,49H37','G':'M43,28C43,-2 8,0 8,30V70C8,100 43,102 43,72V54H27','H':'M8,0V100M42,0V100M8,49H42','I':'M25,0V100M12,7H38M12,93H38','J':'M41,0V70C41,100 8,102 8,72','K':'M8,0V100M43,0L10,55M20,42L45,100','L':'M9,0V93H43','M':'M7,100V6L25,54L43,6V100','N':'M8,100V6L42,94V0','O':'M8,30C8,-1 42,-1 42,30V70C42,101 8,101 8,70Z','P':'M9,100V7H27C47,7 47,54 27,54H9','Q':'M8,30C8,-1 42,-1 42,30V70C42,101 8,101 8,70ZM26,72L45,98','R':'M9,100V7H27C47,7 47,51 27,51H9M27,51L44,100','S':'M42,27C42,-1 8,0 8,27C8,54 42,45 42,73C42,101 8,100 8,72','T':'M4,7H46M25,7V100','U':'M8,0V70C8,101 42,101 42,70V0','V':'M5,0L25,94L45,0','W':'M4,0L14,94L25,34L36,94L46,0','X':'M6,0L44,100M44,0L6,100','Y':'M5,0L25,50L45,0M25,50V100','Z':'M7,7H42L8,93H44',
'0':'M8,28C8,0 42,0 42,28V72C42,100 8,100 8,72Z','1':'M10,28L28,6V100','2':'M9,30C8,-2 44,0 41,33C39,52 9,70 9,93H43','3':'M9,7H40L22,42C50,40 48,95 24,93C14,93 9,86 8,76','4':'M27,0L7,70H45M34,46V100','5':'M40,7H12L10,46C20,36 43,40 42,68C41,97 10,99 8,76','6':'M37,2C18,20 8,46 8,69C8,101 42,101 42,69C42,42 14,40 9,62','7':'M7,7H43L18,100','8':'M25,45C6,45 6,7 25,7S44,45 25,45C3,45 3,93 25,93S47,45 25,45Z','9':'M13,98C32,80 42,54 42,31C42,-1 8,-1 8,31C8,58 36,60 41,38'}
ORD='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'; CX,CY=112,224; ESC=1.72                    # célula da folha (12 colunas x 3 linhas)
def letras_svg(): return ''.join(f"<path transform='translate({(k%12)*CX+CX/2-25*ESC},{(k//12)*CY+CY/2-50*ESC}) scale({ESC})' d='{G[c]}' fill='none' stroke='#fff' stroke-width='12.5' stroke-linejoin='round'/>" for k,c in enumerate(ORD))
estrelas="<g fill='#ffffff'>"+''.join(f"<circle cx='{x}' cy='{y}' r='4.2'/>" for x,y in ((60,42),(76,50),(92,46),(70,28)))+"</g>"
def base_svg(t,modo):   # modo cor | alt (branco = alto)
    c=modo=='cor'; furo=''.join(f"<circle cx='{x}' cy='{y}' r='9' fill='{'#1b1c1d' if c else '#000'}'/>" for x,y in (((210,24),(814,24)) if t=='cinza' else ((120,300),(904,300))))
    if t=='mercosul':
        s=f"<rect width='1024' height='333' fill='{'#eceeed' if c else '#555'}'/><rect x='5' y='5' width='1014' height='323' rx='26' fill='none' stroke='{'#101112' if c else '#fff'}' stroke-width='10'/><path d='M10,78V36Q10,10 36,10H988Q1014,10 1014,36V78Z' fill='{'#12358c' if c else '#555'}'/>"
        if c: s+=txt(512,46,'BRASIL',54,'#fff',w=700,ex="letter-spacing='7'")+estrelas+"<g transform='translate(916,24)'><rect width='64' height='42' fill='#0b8a43'/><path d='M32,4L59,21L32,38L5,21Z' fill='#f5cf1d'/><circle cx='32' cy='21' r='9.5' fill='#173a8f'/></g>"+txt(58,308,'BR',34,'#111',w=700)+f"<g fill='#8f9493'>{''.join(f'<rect x={chr(39)}{40+i*5}{chr(39)} y={chr(39)}{96+j*5}{chr(39)} width={chr(39)}5{chr(39)} height={chr(39)}5{chr(39)}/>' for i in range(9) for j in range(9) if rng(7).random((9,9))[i,j]>.45)}</g>"
    else:
        s=f"<rect width='1024' height='333' fill='{'#a9adae' if c else '#555'}'/><rect x='6' y='6' width='1012' height='321' rx='20' fill='none' stroke='{'#a9adae' if c else '#fff'}' stroke-width='12'/><rect x='250' y='20' width='524' height='56' rx='6' fill='{'#b4b8b9' if c else '#999'}'/>"+txt(512,50,'SP  SÃO PAULO',44,'#0d0d0e' if c else '#fff',w=700,ex="letter-spacing='3'")
    return s+furo
def sequencia(semente,cinza=False):
    r=rng(7919*int(semente)+(1 if cinza else 0)); A='ABCDEFGHJKLMNPRSTUVWXYZ'; l=lambda:A[r.integers(len(A))]; n=lambda:str(r.integers(10)); return l()+l()+n()+'-'+n()+n()+n()+n() if cinza else l()+l()+l()+n()+l()+l()+n()
def posicoes(seq,cinza):   # centro x de cada letra e a escala vertical
    x=[]; p=112 if not cinza else 118; tr=52 if cinza else 0; w=sum(tr if c=='-' else p for c in seq); a=512-w/2
    for c in seq: q=tr if c=='-' else p; x.append(a+q/2); a+=q
    return x
YC={'mercosul':198,'cinza':204}
def monta(seq,cinza,B,F):  # B: base (cor, altura); F: folha de letras (0..1)
    t='cinza' if cinza else 'mercosul'; cor,alt=B[t][0].copy(),B[t][1].copy(); m=np.zeros((A_,L_),np.float32)
    for c,x in zip(seq,posicoes(seq,cinza)):
        if c=='-': m[YC[t]-7:YC[t]+7,int(x)-17:int(x)+17]=1; continue
        k=ORD.index(c); g=F[(k//12)*CY:(k//12+1)*CY,(k%12)*CX:(k%12+1)*CX]; y0,x0=YC[t]-CY//2,int(round(x-CX/2)); m[y0:y0+CY,x0:x0+CX]=np.maximum(m[y0:y0+CY,x0:x0+CX],g)
    return mistura(cor,np.array([.012,.012,.013]),m),np.maximum(alt,.333+.667*m),m
def acabamento(cor,alt,velho,s):
    h,w=alt.shape; m=(w/PXM,h/PXM); H=gaussian_filter(alt,2.6)*.0016+ruido(h,w,.012,m,s,3.)*.000012; su=suave(.0,2.3,ruido(h,w,.05,m,s+1,1.8)+.6*suave(.5,0,(np.mgrid[0:h,0:w][0]%A_)/A_)*0+gaussian_filter(np.abs(cv2.Laplacian(alt.astype(np.float32),cv2.CV_32F)),3)*8); r=.34+.03*ruido(h,w,.004,m,s+2,1.5)+su*(.42 if velho else .22); cor=mistura(cor,np.array([.17,.14,.11]),su*(.34 if velho else .16)); return cor,normal(H.astype(np.float32),m),np.clip(r,0,1)
def bases():
    R=fotos([(L_,A_,base_svg(t,k)) for t in ('mercosul','cinza') for k in ('cor','alt')]+[(CX*12,CY*3,letras_svg())]); return {t:(lin(R[2*i][...,:3]),R[2*i+1][...,0]) for i,t in enumerate(('mercosul','cinza'))},R[4][...,3]
def main():
    B,F=bases()
    if '--semente' in sys.argv: s=sys.argv[sys.argv.index('--semente')+1]; cz='--cinza' in sys.argv; q=sequencia(s,cz); c,_,_=monta(q,cz,B,F); _grava('/tmp/placa.webp',srgb(c),92); print(q); return
    lista={}
    for t in ('mercosul','cinza'):
        cz=t=='cinza'; Q=[sequencia(s,cz) for s in range(8)]; P=[monta(q,cz,B,F) for q in Q]; f=lambda i:np.vstack([np.hstack([P[2*j][i],P[2*j+1][i]]) for j in range(4)]); c,N,r=acabamento(f(0),f(1),cz,300 if cz else 320)
        salva('placa/placas_'+t,(.80,.52),cor=np.clip(c,0,1).astype(np.float32),N=N.astype(np.float32),rug=r,ao=np.ones_like(r),qc=86,qn=86,qo=78,longe=512,colunas=2,linhas=4,repete=False,sequencias=Q); lista[t]=Q
        c,N,r=acabamento(*B[t],cz,330); salva('placa/base_'+t,M,cor=np.clip(c,0,1).astype(np.float32),N=N.astype(np.float32),rug=r,ao=np.ones_like(r),repete=False)
    N=normal(gaussian_filter(F,2.6)*.667*.0016,(F.shape[1]/PXM,F.shape[0]/PXM)); a=np.clip(gaussian_filter(F,3.5)*4,0,1)
    from PIL import Image
    Image.fromarray((np.dstack([np.zeros(F.shape+(3,)),F])*255).astype(np.uint8)).save(f'{RAIZ}/placa/letras_cor.webp','WEBP',lossless=True); Image.fromarray((np.dstack([N*.5+.5,a])*255).astype(np.uint8)).save(f'{RAIZ}/placa/letras_normal.webp','WEBP',quality=95)
    json.dump(dict(ordem=ORD,colunas=12,celula=[CX,CY],base=[L_,A_],yc=YC,passo=dict(mercosul=112,cinza=118,traco=52),prontas=lista),open(f'{RAIZ}/placa/placas.json','w'),ensure_ascii=False,indent=1); print(lista)
if __name__=='__main__': main()
