# laços de marcha lenta e meio giro do turbo, de motores 1.0 de verdade (Peugeot 107)
from motores1 import *
from motores import camada as C
C("turbo","1.0 turbo atual",3,"alivio",1200,[s966],0,.05);C("turbo","1.0 turbo atual",3,"pe",1200,[s966],0,.05)
s1286b=fonte('1286',6.6,13.4,[(6.7,120),(7.8,146),(8.2,118),(10.2,150),(10.35,119),(11.4,126),(13.3,146)],3);b=tuple([s1286b[0],s1286b[1],s1286b[2]/2,s1286b[3]]);C('turbo','1.0 turbo atual',3,'pe',2650,[b],0,.14,nota='gravado de dentro do carro')
