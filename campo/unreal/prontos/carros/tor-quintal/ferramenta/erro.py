import tudo3,pecas,numpy as np,sys
tudo3.faz(); L=[]
for q in pecas.P:
    if 'sdf' in q and q['sdf'] is not None:
        c=q['V'][q['F']].mean(1).astype('f4'); a,b,d=[q['V'][q['F'][:,i]] for i in range(3)]; ar=np.linalg.norm(np.cross(b-a,d-a),axis=1); e=np.abs(q['sdf'](c)); L.append((float(np.average(e,weights=ar))*1000,float(e.max())*1000,len(c),q['nome']))
for x in sorted(L,reverse=True)[:22]: print('%.2f %.1f %d %s'%x)
