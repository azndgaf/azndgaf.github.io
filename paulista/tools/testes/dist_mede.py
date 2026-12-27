import numpy as np,sys,cv2
for m in sys.argv[1:]:
    a=np.fromfile(f'out/dist_{m}.bin',np.uint8).reshape(-1,48,96,4)[...,:3].astype(np.float32); d=np.abs(a[1:].mean((1,2))-a[:-1].mean((1,2))).mean(1); px=np.abs(a[1:]-a[:-1]).mean((1,2,3))
    md=np.median(d); mp=np.median(px); i=np.argsort(-px)[:6]; print(m,'| cor média: mediana %.2f pior %.2f em %d m (%.1fx)'%(md,d.max(),d.argmax()+6,d.max()/md),'| por ponto: mediana %.2f pior %.2f (%.1fx) em'%(mp,px.max(),px.max()/mp),[int(k+6) for k in i])
    for b in (45,120,350): j=slice(b-12,b+2); print('   troca em',b,'m: por ponto, máx %.2f; vizinhança %.2f'%(px[j].max(),np.median(px[max(0,b-40):b+20])))
    fs=[10,38,42,44,46,48,52,80,112,118,122,130]; cv2.imwrite(f'out/dist_{m}.png',cv2.resize(np.vstack([np.hstack([a[f-5][:,:,::-1] for f in fs[r:r+4]]) for r in (0,4,8)]),None,fx=2.6,fy=2.6,interpolation=cv2.INTER_NEAREST))
