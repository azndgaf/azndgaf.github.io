import numpy as np,sys,cv2
def le(f,W,H): return np.fromfile(f,np.float32).reshape(H,W,13)
def cinza(b):
    l=np.clip(b[...,5],0,1)*b[...,6]*.75+.25*b[...,7]*(.5+.5*b[...,2]);l=np.where(b[...,0]>9e3,.9,l);return (np.clip(l,0,1)**(1/2.2)*255).astype(np.uint8)
if __name__=='__main__':
    W,H=int(sys.argv[1]),int(sys.argv[2]);cv2.imwrite(sys.argv[-1],np.hstack([cinza(le(f,W,H)) for f in sys.argv[3:-1]]))
