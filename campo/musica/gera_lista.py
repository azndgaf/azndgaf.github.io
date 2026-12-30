#!/usr/bin/env python3
"""Paginas de ouvir com link (velha guarda) e com o som dentro (nossas). Uso: python3 gera_lista.py velha-guarda | nossas"""
import base64,json,pathlib,re,sys
A=pathlib.Path(__file__).resolve().parent; qual=sys.argv[1]; P=A/qual
if qual=='velha-guarda':
    D=json.loads((P/'faixas.json').read_text('utf8')); (P/'fichas').mkdir(exist_ok=True)
    for f in D['faixas']:
        f['ficha']=[['Autor',f"{f['autor']}, morto em {f['morte_do_autor']}"],['Parceiro',f['parceiro']],['Intérprete',f['interprete']],['Acompanhamento',f['acompanhamento']],['Disco',f['disco']],['Gravação',f['gravacao']],['Lançamento',str(f['ano'])],['Domínio público no Brasil',f"desde {f['dp']}, pelo selo do IMS"],['Estados Unidos, a gravação',f['eua']],['Outros países','a confirmar']]
        f['linha']=f"{f['autor']}. {f['interprete']}, {f['ano']}"
        (P/'fichas'/(f['id']+'.md')).write_text(f"# {f['titulo']}\n"+''.join(f'- {a}: {b}\n' for a,b in f['ficha'])+f"- Página: {f['pagina']}\n- Conferido em: {D['conferido']}\n"+(f"- Atenção: {f['atencao']}\n" if f['atencao'] else '')+'- Áudio copiado para o projeto: não\n','utf8')
else:
    R=json.loads((P/'resultado.json').read_text('utf8')); N={'primeiro-trem':('Primeiro Trem','Rap para a Rádio Concreto'),'ultima-balsa':('Última Balsa','Emo, a banda do Marcinho')}; F=[]
    for k,f in R['faixas'].items():
        o=f.get('ouvido',{}); letra='\n\n'.join(c['text'] for c in json.loads((P/f'{k}.plano.json').read_text('utf8'))['chunks'] if not re.fullmatch(r'\[.*?\]\n\{.*\}',c['text']))
        F.append(dict(id=k,titulo=N[k][0],linha=N[k][1],som='data:audio/mpeg;base64,'+base64.b64encode((P/f'{k}.mp3').read_bytes()).decode(),letra=letra,diz=f"O computador reconheceu {o['achadas_em_ordem']} de {o['palavras_da_letra']} palavras da letra. Isso não diz se é bonita." if o else '',atencao='',
            ficha=[['Modelo',f"Eleven Music, {f['modelo']}"],['Data',f['quando']],['Plano ativo',f['plano']],['Créditos',str(f.get('creditos'))],['Saldo','%s antes, %s depois'%(f.get('saldo_antes'),f.get('saldo_depois'))],['Número da música',str(f['song_id'])],['Letra','original do projeto'],['Pedido usado',f'campo/musica/nossas/{k}.plano.json'],['Venda','pode, enquanto o jogo for Indie Game pelos termos de 09/10/2026']]))
        (P/f'{k}.ficha.md').write_text(f'# {N[k][0]}\n'+''.join(f'- {a}: {b}\n' for a,b in F[-1]['ficha']),'utf8')
    D={'chave':'crime-nossas','titulo':'Nossas músicas, primeiro teste','intro':'Letra nossa, som gerado no Eleven Music. O áudio está dentro da página. Ninguém da equipe ouviu ainda.','termos':[],'fora':[],'faixas':F}
css=re.search(r'<style>(.*?)</style>',(A/'ouvir.html').read_text('utf8'),re.S)[1]
(P/'ouvir.html').write_text((A/'modelo-lista.html').read_text('utf8').replace('/*CSS*/',css).replace('/*DADOS*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/')).replace('/*TITULO*/',D['titulo']),'utf8'); print(P/'ouvir.html',len(D['faixas']))
