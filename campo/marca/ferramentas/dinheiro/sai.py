import sys,cv2,numpy as np,os; from PIL import Image; import uso as U
O=os.environ.get('SAI','/home/claude/repo/campo/marca/dinheiro')
def rgba(P,A): return Image.fromarray((np.dstack([P[...,::-1],A])*255+.5).astype(np.uint8),'RGBA')
def sai(v,estados=('nova','circulada','surrada','durex','molhada')):
    os.makedirs(O,exist_ok=True); im={l:cv2.imread(f'{v}-{l}.png').astype(np.float32)/255. for l in('frente','verso')}; mp={l:np.load(f'{v}-{l}.npz') for l in im}
    for k,e in enumerate(estados):
        for l in im:
            o='verso' if l=='frente' else 'frente'; P,A,Z,G=U.gasta(im[l],mp[l]['relevo'],e,v*10+k,l=='verso',im[o]); rgba(P,A).save(f'{O}/{v}-{e}-{l}.webp',quality=86,method=6)
            b=np.clip(np.maximum(mp[l]['brilho']*.8,G),0,1); Image.fromarray((np.dstack([Z,b,mp[l]['agua']])*255+.5).astype(np.uint8)).save(f'{O}/{v}-{e}-{l}-dados.webp',quality=80,method=6)
if __name__=='__main__':
    for v in sys.argv[1:]: sai(int(v))
