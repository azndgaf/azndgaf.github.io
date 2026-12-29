# luzes.json: posição nos eixos do glTF (Y para cima, pátio em +Z)
import json,os,math; AQ=os.path.dirname(os.path.abspath(__file__)); O=AQ+'/../../unreal/prontos/palmeiral-fora/'
g=lambda x,y,z:[round(x,3),round(z,3),round(-y,3)]; L=[]
def l(n,p,lm,K,cor,w,raio,dia=False,**k): L.append(dict(nome=n,pos=g(*p),lumens=lm,kelvin=K,cor=cor,watts_blender=w,raio=raio,dia=dia,**{a:(g(*b) if a=='alvo' else b) for a,b in k.items()}))
l('lampada_b',(8.5,-.13,2.345),810,3000,[1,.76,.50],26,.03); l('globo_a',(1.98,-.09,2.02),470,2700,[1,.66,.36],34,.07); l('refletor_patio',(14.05,-.83,2.52),4500,5000,[.93,.96,1],900,.07,tipo='SPOT',alvo=(9.6,-5.2,0),angulo=2.3)
l('lampada_do_muro',(-6.70,-3.1,2.86),2400,2200,[1,.58,.26],75,.05); l('sala_a',(2.45,1.9,1.84),470,2700,[1,.66,.36],46,.04,True); l('sala_b',(7.0,1.85,2.26),810,3000,[1,.78,.54],34,.04,True); l('tv_b',(9.35,2.1,1.25),0,9000,[.42,.58,1],16,.25); l('sala_c',(12.2,1.75,2.33),810,6500,[.86,.93,1],34,.04,True)
json.dump(dict(leia='lumens e kelvin sao o que a lampada seria; watts_blender e o valor usado nas fotos. angulo em radianos. sala_b e tv_b sao provisorios e saem com a sala do Interiores 2',luzes=L),open(O+'luzes.json','w'),indent=1)
