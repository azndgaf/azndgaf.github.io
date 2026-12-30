import numpy as np,osso as o,prova_corpo as pc
for n in('ele','ela'):
    X,F,W=o.usa(n);b=lambda s:o.braco(n,s,(.10,-1,-.02),0,(.06,-1,.14));M=o.monta(n,{**b('l'),**b('r')});Y=o.aplica(X,W,M);ch=X[:,1].min();q=X[(abs(X[:,0])<.35)&(X[:,1]<-60)&(X[:,1]>-110)];vi=q[:,1].min()-ch
    J=lambda k:(M[o.IX[k]]@np.r_[o.junta(n,k),1])[1]-ch;m=W[:,o.IX['hand_l']]>.6;cx=(o.junta(n,'thigh_l')[1]+o.junta(n,'calf_l')[1])/2-ch
    print(n,'virilha %.1f | punho %.1f (%.1f acima) | ponta do dedo %.1f, meio da coxa %.1f | cotovelo %.1f, cintura %.1f'%(vi,J('hand_l'),J('hand_l')-vi,Y[m,1].min()-ch,cx,J('lowerarm_l'),o.junta(n,'spine_03')[1]-ch))
