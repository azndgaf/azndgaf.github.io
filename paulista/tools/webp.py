import glob,os,numpy as np,concurrent.futures as c
from PIL import Image,JpegImagePlugin
def psnr(a,b): e=((a.astype(float)-b.astype(float))**2).mean(); return 99 if e==0 else 10*np.log10(65025/e)
def um(f):
    im=Image.open(f); png=f.endswith('.png'); sub=None if png else JpegImagePlugin.get_sampling(im); m=im.mode
    dados='normal' in f or f.endswith('arm.jpg'); o=f.rsplit('.',1)[0]+'.webp'
    im=im.convert('RGBA' if m in('RGBA','LA') or 'transparency' in im.info else 'RGB') 
    im.save(o,'WEBP',**({'lossless':True,'quality':80,'method':6} if png else {'quality':90 if dados else 84,'method':6}))
    a=np.asarray(im.convert('RGB')); b=np.asarray(Image.open(o).convert('RGB')); A,B=os.path.getsize(f),os.path.getsize(o); p=psnr(a,b)
    if B>A*.93 or (not png and p<(33 if dados else 31)): os.remove(o); return f,A,A,p,sub,'fica'
    return f,A,B,p,sub,'webp'
if __name__=='__main__':
    F=[f for d in('tex','acg','pessoas') for f in glob.glob(f'assets/{d}/**/*',recursive=True) if f.endswith(('.jpg','.png')) and '/fichas/' not in f]
    R=list(c.ProcessPoolExecutor(2).map(um,F)); g={}
    for f,A,B,p,s,x in R:
        k=(f.split('/')[1],os.path.basename(f).split('_')[-1] if 'pessoas' in f else os.path.basename(f)); v=g.setdefault(k,[0,0,0,[],set(),0]); v[0]+=1; v[1]+=A/1e6; v[2]+=B/1e6; v[3].append(p); v[4].add(s); v[5]+=x=='fica'
    for k,v in g.items(): print(k,v[0],round(v[1],2),'->',round(v[2],2),'PSNR min/med',round(min(v[3]),1),round(float(np.median(v[3])),1),v[4],'ficaram',v[5])
    print('total',sum(r[1] for r in R)/1e6,'->',sum(r[2] for r in R)/1e6)
