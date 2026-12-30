import json,asyncio,base64,os
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
S='''Fofoca|botao|ambar|AM de botão, o original. O dono nunca trocou.
Taguatinga|tunel|ambar|Lata de 77, rádio de 2003: o filho instalou, o pai não sabe desligar.
171|ponteiro|branco|Só pega bem parado no farol.
Pampeiro|ponteiro|vermelho|Luz vermelha combinando com o conta-giros.
Carbonado|ponteiro|ambar|Restaurado até a lâmpada do rádio.
Alísio|ponteiro|verde|Fita do filme do casamento, sem caixinha.
Diamantina|cristal|ambar|Rádio de carro de diretor. Ainda diz as horas erradas.
Tarumã|ponteiro|gelo|O ponteiro empenou perto do 100.
Chaveco|cristal|vermelho|Fita presa desde 1998.
Vice-Rei|cristal|branco|Todos os segmentos funcionam. Ele conta para todo mundo.
Viração|cristal|gelo|Foi de outro carro da família.
Tor Pátio|pontos|vermelho|O rádio vale um terço do carro.
Sílex|tunel|azul|Frente destacável, vai no bolso.
Trambolho|cristal|azul|Um lado da caixa fala, o outro chia.
Seixo|pontos|verde|Instalado na rua, com um fio aparecendo.
Tor Várzea|pontos|gelo|Letra passando devagar; ninguém achou onde muda.
Matinê|bala|rosa|Escolheu o rádio antes do carro.
Espigão|tunel|violeta|A corrida da tela anda junto com a de fora.
Tor Terrão|pontos|ambar|Pó de terra na fresta do botão.
48X|tunel|vermelho|Tudo no carro é vermelho.
Um|buraco|sem luz|Levaram o rádio. Ficou o vão, com a fita isolante.
Páreo|pontos|branco|Relógio atrasado seis minutos, de propósito.
Balada|bala|violeta|Adesivo de festa de 2006 na lateral.
Pirita|bala|gelo|Um dos botões é de outro rádio.
Raposão|central|azul|Central de loja, com papel de parede de praia.
Mocassim|central|violeta|A película da tela nunca foi tirada.
Tor Quintal|cristal|verde|Da Dirce. Era do marido; a fita dele continua lá dentro. O verde é o da linha do carretel.
Bijuteria|fabrica|rosa|Tela limpa com o vestido.
421|fabrica|branco|Marca de dedo só no botão do volume.
Cidadão|fabrica|gelo|Do Everaldo. Volume no 7: o passageiro escolhe.
Lampião|fabrica|ambar|Tela trincada num canto.
Maratona|central|verde|Entrega o dia todo; o mapa cobre o rádio.
Jaleco|central|rosa|Van escolar. Quem manda no rádio tem oito anos.
Chalana|pontos|violeta|Cimento no botão do volume.
Carreto|central|vermelho|Presa com cinta, porque caía na lombada.
Acauã|fabrica|verde|Terra na borda, tela sem um risco.
Galocha|celular|branco|Veio sem rádio. O celular vai no suporte.
Bússola|fabrica|azul|Conectado no telefone de alguém que não está no carro.
Mormaço|fabrica|vermelho|Ainda com o plástico de concessionária.
Largo|central|ambar|Alugado: seis telefones salvos, nenhum é do motorista.
Vicinal|fabrica|violeta|Rádio de pista em carro de obra.
Chuvisco|cartaz|da estação|A estação toma a tela.
Balaio|central|gelo|Caixa de som extra atrás, amarrada.
Jaçanã|larga|gelo|Tela deitada, do volante ao porta-luvas.
Madrugada|larga|violeta|Só acende direito depois da meia-noite.
Garoa|larga|ambar|Gotas na tela quando chove.
Neblina|larga|branco|Tudo no mínimo, até o volume.
Boto|empe|branco|Tela em pé. O carro não faz barulho; o rádio sobra.
Curió|empe|verde|Tela em pé, letra grande.
Garrote|empe|ambar|Tela em pé, com luva suja de graxa.'''
L=[dict(zip(('carro','modelo','cor','historia'),l.split('|'))) for l in S.splitlines()]
cat=json.load(open('../../../carros/catalogo/carros.json'));cat=cat if isinstance(cat,list) else cat.get('carros',cat);cat=list(cat.values()) if isinstance(cat,dict) else cat
N={c['nome']:c for c in cat};assert set(N)=={l['carro'] for l in L},set(N)^{l['carro'] for l in L}
assert len({(l['modelo'],l['cor']) for l in L})==50
TEM=['ponteiro','cristal','pontos','tunel','bala','central','fabrica','cartaz'];EST=['ultima','zero','grave','passaporte','sudor','sempressa','teto','tres15','matadouro','luto','franja','boato']
for l in L: l.update(id=N[l['carro']]['id'],ano=N[l['carro']]['ano'],desenhado=l['modelo'] in TEM)
json.dump(dict(aviso='proposta da Marca; estacao de cada carro fica com Sistemas e Musica',carros=L),open('../carros.json','w'),ensure_ascii=False,indent=1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=await b.new_page();await g.goto('file://'+os.path.abspath('../visores.html'));await g.wait_for_function('window.pronto');await g.wait_for_timeout(600);await g.evaluate('window.parado=1')
        async def f(m,c,e,t,pre=''): 
            d=await g.evaluate("([l,c,e,t])=>{const k=document.createElement('canvas');k.width=1024;k.height=MEDIDA[l];desenha(k.getContext('2d'),l,c,e,t);return k.toDataURL()}",[m,c,e,t]);return Image.open(BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB')
        T=[l for l in L if l['desenhado']];T.sort(key=lambda l:(l['modelo'] in('central','fabrica','cartaz'),l['ano']));fo=ImageFont.truetype('../../letras/outfit-700-normal.ttf',22);fi=ImageFont.truetype('../../letras/outfit-500-normal.ttf',17)
        W=500;I=[]
        for i,l in enumerate(T):
            m=await f(l['modelo'],'branco' if l['modelo']=='cartaz' else l['cor'],EST[(i*5)%12],1.37+i*.61);I.append((l,m.resize((W,round(W*m.height/1024)),Image.LANCZOS)))
        x=y=0;o=Image.new('RGB',(4*W+5*16,4000),'#1b1c1e');d=ImageDraw.Draw(o);y=16;k=0
        for grupo in(0,1):
            G=[q for q in I if (q[1].height>150)==bool(grupo)]
            for i in range(0,len(G),4):
                for j,(l,m) in enumerate(G[i:i+4]): X=16+j*(W+16);o.paste(m,(X,y));d.text((X,y+m.height+8),l['carro'],font=fo,fill='#eceae4');d.text((X+W,y+m.height+12),str(l['ano']),font=fi,fill='#b9b7b1',anchor='ra')
                y+=G[i][1].height+50
        o.crop((0,0,o.width,y)).save('../carros.jpg',quality=88)
        # Cidadão: mesma folha do Catálogo (1024 x 1024), só a parte de cima muda
        await g.evaluate("window.HORA='21:47';window.TEMP='22 °C';window.BOT=[['Grave 011','91,4'],['Passaporte Falso','93,8'],['Sem Pressa','97,0'],['Boato FM','99,4'],['3h15','103,6'],['Última Antena','107,8']]")
        a=Image.open('../../../unreal/prontos/carros/cidadao/T_cid_tela_luz.jpg').convert('RGB');a.paste((await f('fabrica','gelo','ultima',2.2)).resize((1024,576),Image.LANCZOS),(0,0));os.makedirs('../cidadao',exist_ok=True);a.save('../cidadao/T_cid_tela_luz.jpg',quality=93,subsampling=0)
        for n,js in(('sem-memoria',"semMemoria(c,'fabrica','gelo',.2)"),('ligando',"liga(c,'fabrica','gelo','ultima',.8)")):
            d=await g.evaluate("(s)=>{const k=document.createElement('canvas');k.width=1024;k.height=546;new Function('c',s)(k.getContext('2d'));return k.toDataURL()}",js);Image.open(BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB').save(f'../cidadao/tela-{n}.jpg',quality=92)
        await b.close()
asyncio.run(main());print(len([l for l in L if l['desenhado']]))
