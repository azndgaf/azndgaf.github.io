# Tabela do radio na batida. python3 radio_estados.py <pasta>
import json, sys
T = 'T_tq_radio_'
J = dict(
 aparelho='radio', som='O som nunca para com a batida. So para se o jogador desligar ou se a bateria acabar.',
 eixos='pose no espaco local de cada no; em Blender z sai do painel e y sobe; no glTF y sai do painel e z desce. Metros e graus.',
 tela=dict(no='radio_tela', material='M_tq_radio_tela', uv='0 a 1, 1024 x 200', emissao=dict(dia=.42, noite=.16, apagado=0)), letras=dict(material='M_tq_radio', nota='a textura de brilho acende as letras; zerar no morto e com o radio desligado'), vidro=dict(no='radio_vidro', material='M_tq_radio_vidro'),
 falha=dict(textura=T + 'falha', quadros=8, grade='1 coluna x 8 linhas, a primeira em cima', ordem=[1, 2, 0, 3, 6, 5, 2, 4, 7], ms=[50, 90, 40, 70, 160, 50, 110, 60, 90], nota='tempos desiguais de proposito; estalo do alto-falante nos quadros 2 e 6'),
 regra='o estado so piora; vale a maior forca que o carro ja levou; dv em km/h',
 estados=[
  dict(nome='inteiro', dv=0, tela=T + 'liga_ultima', vidro=T + 'vidro', acende=True, pose={}),
  dict(nome='soluco', dv=15, faz='toca a falha uma vez e volta inteiro; a fita sobe 2 mm e assenta', tela=T + 'liga_ultima', vidro=T + 'vidro', acende=True, pose={}),
  dict(nome='ferido', dv=35, faz='toca a falha, trinca o vidro e fica com mancha e linha morta; repete a falha a cada 6 a 20 s e em todo buraco da rua', tela=T + 'ferido', vidro=T + 'vidro_trincado', acende=True, pose=dict(radio=dict(t=[0, 0, .004], r=[0, 0, -1.2]), radio_fita=dict(t=[.001, 0, .003], r=[0, -1.5, 0]))),
  dict(nome='morto', dv=55, faz='sai do buraco no rebote (120 ms depois do pico, em 90 ms), falha por 3 s e apaga; o som continua, o visor nao volta', tela=T + 'morto', vidro=T + 'vidro_trincado', acende=False, pose=dict(radio=dict(t=[.001, -.0006, .021], r=[3.2, -2.6, -1.0]), radio_fita=dict(t=[.002, 0, .012], r=[0, -3.5, 0]), radio_volume=dict(solta=True, repouso_pilha=[.004, -.1335, -.0205]), radio_3=dict(t=[0, 0, -.0022], r=[0, 7, 0]), radio_ejeta=dict(t=[0, 0, -.0016], r=[-9, 0, 0])))],
 mexe=dict(radio_volume='gira em z, 300 graus, 30 cliques', radio_grave='anel do grave, gira em z, 90 graus', radio_busca='gangorra em y local, 3 graus para cada lado', teclas='radio_1 a radio_6, radio_ejeta, radio_lado, radio_faixa, radio_mudo: afundam 1,2 mm em -z', radio_fita='sai 45 mm em +z quando ejeta', radio_porta_fita='gira em x: 0 fechada sem fita, 86 aberta (como vem)'),
 luz_no_painel=dict(tipo='retangular', tamanho_cm=[9.4, 1.8], no='radio_tela', cor=[.36, 1., .69], candelas_noite=.35, alcance_cm=70, nota='cai junto com a falha; some no morto'))
json.dump(J, open(sys.argv[1] + '/radio.json', 'w'), indent=1, ensure_ascii=False)
