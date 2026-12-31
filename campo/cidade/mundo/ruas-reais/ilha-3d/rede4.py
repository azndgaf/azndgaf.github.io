# Depois do relevo: os tuneis curtos que nao cabem viram rua comum na malha final (rodar relevo4.py sempre com malha_v5.pkl)
import pickle,json; from shapely.geometry import LineString,Point
M=pickle.load(open('malha_v5.pkl','rb')); TU=[LineString([q[:2] for q in l]) for w,l in json.load(open('tuneis.json'))]; n=0; A=[]
for c,t,l in M['ar']:
    if t==2 and min(x.distance(Point(l[len(l)//2])) for x in TU)>3: t=0; n+=1
    if t==1 and LineString(l).length<26: t=0
    A.append((c,t,l))
M['ar']=A; pickle.dump(M,open('malha.pkl','wb')); print('pedaco de tunel curto como rua',n)
