from kokoro_onnx import Kokoro; import soundfile as sf, os
k=Kokoro('k.onnx','voices.bin'); os.makedirs('zac',exist_ok=True)
L=dict(
id=('pm_alex',.95,'Zero a Cem. Seu pneu odeia a gente.'),
grito=('pm_alex',1.05,'Zero a cem!'),
abre=('pm_santa',1.08,'Boa noite, piloto. Aqui é o Nildo, do Guincho Nildo. Enquanto você acelera, eu já tô ligando o caminhão. Pra começar, Retrovisor Quebrado. Eu tenho um pra vender.'),
sai1=('pm_santa',1.08,'Retrovisor Quebrado. O da esquerda é oitenta, o da direita é cem. Ninguém nunca quebra o barato.'),
pausa=('pm_alex',.95,'A gente já volta. Você, eu não garanto.'),
ad1=('pm_alex',1.18,'Pneu Careca Nunca Mais! Meia-vida, meia-sola, e meia dúzia sem nota! Parou na primeira freada? Ótimo! Não parou? Liga pro Nildo! Pneu Careca Nunca Mais!'),
ad2=('pf_dora',.92,'Autoescola Dona Aurora. Trinta e oito anos dirigindo na faixa da esquerda. A quarenta por hora. Buzina à vontade, meu bem. Eu desligo o aparelho.'),
volta=('pm_alex',.95,'Voltamos. Cadê o seu para-choque?'),
giro=('pm_santa',1.08,'Essa é a Giro Falso, dedicada a quem esquenta o motor três da manhã na porta da minha casa. Juninho, eu sei a sua placa.'),
news=('pf_dora',1.12,'Boletim Zero a Cem. A Marginal está livre nos dois sentidos, e é aí que mora o problema. Na Radial, o radar novo já multou o caminhão que veio instalar o radar.'),
radar=('pm_santa',1.08,'Esse caminhão era o meu. Radar Apagado, com todo o meu carinho.'),
noventa=('pm_alex',.95,'Zero a Cem. Noventa e nove não serve.'),
alo=('pm_santa',1.08,'Guincho Nildo, rádio Zero a Cem, fala.'),
l1=('pf_dora',1.1,'Moço, o meu carro parou.'),
l2=('pm_santa',1.08,'Parou onde, minha filha?'),
l3=('pf_dora',1.05,'No muro.'),
l4=('pm_santa',1.05,'Então ele não parou. Pararam ele. Liga o pisca-alerta que eu tô chegando.'),
fecha=('pm_santa',1.05,'Posto Vinte e Quatro Horas, pra fechar. Encosta, calibra, toma um café. E vai devagar pra casa, que hoje o meu caminhão já tá cheio.'))
for n,(v,s,t) in L.items(): a,r=k.create(t,voice=v,speed=s,lang='pt-br'); sf.write(f'zac/{n}.wav',a,r); print(n,round(len(a)/r,1))
