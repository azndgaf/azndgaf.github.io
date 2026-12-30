from som_rua import *
def sala(x,k,seco=.6,lo=60,hi=16000,d=.6):
    y=filt(x,lo,hi);z=conv(y,ir(k,.0,d));z*=np.sqrt((y**2).mean()/(z**2).mean());z[:len(y)]+=seco*y;return z
