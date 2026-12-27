#!/usr/bin/env python3
"""Voz do NOSSO personagem (recado CV): procura na biblioteca do ElevenLabs as vozes profissionais do Brasil MENOS usadas.
CONFIRMAR=nao: so lista (nao gasta nada) e grava a lista em amostras/jogador_lista.json.
CONFIRMAR=sim: grava a mesma fala de teste nas candidatas escolhidas em data/voz_jogador.json, em Opus de 96 kbit/s.
NUNCA adiciona voz a conta (o escritorio sorteia narrador entre as vozes da conta): a voz da biblioteca e usada direto pelo codigo dela."""
import json, os, subprocess, sys, time, urllib.error, urllib.parse, urllib.request

API = 'https://api.elevenlabs.io'
CHAVE = os.environ.get('ELEVENLABS_API_KEY', '')
AQUI = os.path.dirname(os.path.abspath(__file__))
SAIDA = os.environ.get('SAIDA') or os.path.join(AQUI, '..', 'assets', 'voz')
CONFIRMAR = os.environ.get('CONFIRMAR', '').lower() == 'sim'
ESCOLHA = os.path.join(AQUI, '..', 'data', 'voz_jogador.json')
if not CHAVE:
    print('Falta o segredo ELEVENLABS_API_KEY.'); sys.exit(1)


def req(caminho, corpo=None, binario=False):
    r = urllib.request.Request(API + caminho, data=json.dumps(corpo).encode() if corpo is not None else None, headers={'xi-api-key': CHAVE, 'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(r, timeout=240) as f:
            d = f.read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{e.code} {e.read().decode('utf-8', 'replace')[:260]}") from None
    return d if binario else json.loads(d.decode('utf-8'))


def credito():
    s = req('/v1/user').get('subscription', {})
    return int(s.get('character_limit', 0)) - int(s.get('character_count', 0)), s


livres, s = credito()
print(f"CHAVE OK. Plano: {s.get('tier')}. Status: {s.get('status')}. Creditos livres: {livres} de {s.get('character_limit')}. Fim do ciclo (UTC, segundos): {s.get('next_character_count_reset_unix')}.")
modelos = [m['model_id'] for m in req('/v1/models') if m.get('can_do_text_to_speech', True)]
MODELO = next((m for p in ('eleven_v4', 'eleven_v3') for m in modelos if m == p), None) or next((m for m in modelos if 'v4' in m or 'v3' in m), 'eleven_multilingual_v2')
print('Modelos:', ', '.join(modelos)); print('Modelo escolhido (o mais novo que a conta enxerga):', MODELO)

# ---------- MODO=jogador_busca: procura uma voz da biblioteca pelo nome (recado DL: "Lax Whisper") e, se achar UMA so, grava a fala de teste nela.
# NAO adiciona a voz a conta: a voz da biblioteca funciona direto pelo codigo dela, e a conta e de onde o escritorio sorteia narrador.
if os.environ.get('MODO') == 'jogador_busca':
    NOME = os.environ.get('BUSCA') or 'Lax Whisper'; achadas = {}
    for termo in (NOME, NOME.split()[0], 'lax whisper', 'Lax'):
        for extra in ({}, {'language': 'pt'}, {'language': 'en'}):
            for pag in range(3):
                try:
                    d = req('/v1/shared-voices?' + urllib.parse.urlencode({'page_size': 100, 'search': termo, 'page': pag, **extra}))
                except Exception as e:  # noqa: BLE001
                    print('busca falhou:', termo, extra, str(e)[:120]); time.sleep(12); break
                for v in d.get('voices', []):
                    achadas[v['voice_id']] = v
                time.sleep(1)
                if not d.get('has_more'):
                    break
    limpa = lambda t: ''.join(c for c in (t or '').lower() if c.isalnum())
    exatas = [v for v in achadas.values() if 'lax' in limpa(v.get('name')) and 'whisper' in limpa(v.get('name'))]
    quase = [v for v in achadas.values() if v not in exatas and ('lax' in (v.get('name') or '').lower().split() or limpa(v.get('name')).startswith('lax'))]
    print(f"Busca por '{NOME}': {len(achadas)} vozes vistas; com Lax e Whisper no nome: {len(exatas)}; so com Lax no nome: {len(quase)}.")
    ficha = lambda v: {'id': v['voice_id'], 'nome': v.get('name'), 'dono': v.get('public_owner_id'), 'sexo': v.get('gender'), 'idade': v.get('age'), 'idioma': v.get('language'), 'sotaque': v.get('accent'), 'cat': v.get('category'), 'uso': v.get('use_case'), 'jeito': v.get('descriptive'), 'letras_ano': int(v.get('usage_character_count_1y') or 0), 'adicionaram': int(v.get('cloned_by_count') or 0), 'taxa': v.get('rate'), 'aviso_dias': v.get('notice_period'), 'gratis_pode': v.get('free_users_allowed'), 'previa': v.get('preview_url'), 'descr': (v.get('description') or '')[:240]}
    for rot, L in (('EXATA', exatas), ('parecida', quase[:12])):
        for v in L:
            f = ficha(v); print(f"  {rot} | {f['nome']} | id {f['id']} | {f['sexo']} {f['idade']} | {f['idioma']} {f['sotaque']} | {f['cat']} | {f['letras_ano']} letras/ano, {f['adicionaram']} adicionaram | taxa {f['taxa']} | {f['descr'][:120]}")
    os.makedirs(os.path.join(SAIDA, 'amostras'), exist_ok=True); fora = {'busca': NOME, 'frase': FRASE if 'FRASE' in dir() else None, 'modelo': MODELO, 'exatas': [ficha(v) for v in exatas], 'parecidas': [ficha(v) for v in quase[:12]], 'arquivo': None}
    FR = 'E aí, beleza? Esse ônibus demora sempre assim? Ô, olha por onde anda, meu! Calma, calma. Não foi por mal. Foi mal, me desculpa aí. Valeu, hein. Bom trabalho pra você.'; fora['frase'] = FR
    if len(exatas) == 1 and CONFIRMAR:
        v = exatas[0]; print(f"Uma so: gravo a fala de teste ({len(FR)} letras; creditos livres {livres}; taxa da voz {v.get('rate')}).")
        try:
            dados = req(f"/v1/text-to-speech/{v['voice_id']}?output_format=opus_48000_96", {'text': FR, 'model_id': MODELO, 'language_code': 'pt'}, binario=True); open(os.path.join(SAIDA, 'amostras', 'jogador_lax.opus'), 'wb').write(dados); fora['arquivo'] = 'amostras/jogador_lax.opus'; print('   ok amostras/jogador_lax.opus', len(dados), 'bytes')
        except Exception as e:  # noqa: BLE001
            fora['erro'] = str(e)[:240]; print('   FALHOU a fala de teste:', str(e)[:240])
        time.sleep(6); fim, _ = credito(); fora['creditos_gastos'] = livres - fim; fora['creditos_livres'] = fim; print(f'Creditos: antes {livres}, depois {fim}.')
    else:
        print('Nao gravei nada: ' + ('nenhuma voz com esse nome.' if not exatas else ('mais de uma voz com esse nome.' if len(exatas) > 1 else 'so conferencia.')))
    json.dump(fora, open(os.path.join(SAIDA, 'amostras', 'busca_lax.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); sys.exit(0)

# ---------- MODO=jogador_falas: grava as falas do nosso personagem (data/falas_jogador.json) na voz escolhida pelo Victor (recado DK)
if os.environ.get('MODO') in ('jogador_falas', 'jogadora_falas'):
    QUEM = os.environ['MODO'].split('_')[0]
    F = json.load(open(os.path.join(AQUI, '..', 'data', f'falas_{QUEM}.json'), encoding='utf-8')); voz = F['voz']; pasta = os.path.join(SAIDA, QUEM); os.makedirs(pasta, exist_ok=True)
    mp = os.path.join(pasta, 'manifesto.json'); man = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {'voz': voz, 'modelo': MODELO, 'falas': {}}
    if man['voz']['id'] != voz['id']:   # manifesto de outra voz (a do MarcusAlemao, recado DU): recomeca
        man = {'voz': voz, 'modelo': MODELO, 'falas': {}}
    # pula o que ja esta gravado com o mesmo texto
    falta = [f for f in F['falas'] if not (os.path.exists(os.path.join(pasta, f['id'] + '.opus')) and man['falas'].get(f['id'], {}).get('texto') == f['texto'])]
    total = sum(len(f['texto']) for f in falta)
    print(f"Falas do jogador: {len(F['falas'])} no arquivo, {len(falta)} por gravar, {total} letras. Voz: {voz['nome']}. Creditos livres: {livres}. Estimativa: {int(total * .45)} creditos.")
    if not CONFIRMAR:
        print('NADA FOI GERADO (so conferencia).'); sys.exit(0)
    if total * .6 > livres * .95:
        print('NAO CABE no credito com a reserva de 5%. Parei sem gastar.'); sys.exit(1)
    feitas, erros = 0, []
    for f in falta:
        alvo = os.path.join(pasta, f['id'] + '.opus')
        try:
            dados = req(f"/v1/text-to-speech/{voz['id']}?output_format=opus_48000_96", {'text': f['texto'], 'model_id': MODELO, 'language_code': 'pt'}, binario=True)
            open(alvo, 'wb').write(dados); man['falas'][f['id']] = {'arquivo': QUEM + '/' + f['id'] + '.opus', 'ato': f['ato'], 'situacao': f.get('situacao', ''), 'texto': f['texto'], 'bytes': len(dados)}; feitas += 1
            if feitas % 20 == 0:
                print(f'   {feitas} gravadas', flush=True); json.dump(man, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        except Exception as e:  # noqa: BLE001
            erros.append((f['id'], str(e)[:160])); print('   FALHOU', f['id'], f['texto'], '|', str(e)[:160], flush=True)
            if '429' in str(e):
                time.sleep(20)
        time.sleep(.25)
    json.dump(man, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    time.sleep(8); fim, _ = credito()
    print(f"Gravadas agora: {feitas}. Falharam: {len(erros)}. Creditos antes: {livres}; depois: {fim}; gasto: {livres - fim}. Letras: {total}.")
    sys.exit(0)

# ---------- MODO=jogador_respostas: respostas das pessoas da rua no dialogo em ate tres etapas (data/respostas.json, recado CV 2), so nas 21 vozes do elenco
if os.environ.get('MODO') == 'jogador_respostas':
    from concurrent.futures import ThreadPoolExecutor
    R = json.load(open(os.path.join(AQUI, '..', 'data', 'respostas.json'), encoding='utf-8')); pasta = os.path.join(SAIDA, 'respostas'); os.makedirs(pasta, exist_ok=True)
    mp = os.path.join(pasta, 'manifesto.json'); man = json.load(open(mp, encoding='utf-8')) if os.path.exists(mp) else {'modelo': MODELO, 'falas': {}}
    lista = []
    for g in R['grupos']:
        for v in g['vozes']:
            for k, t in g['falas'].items():
                t = g['fem'].get(k, t) if v['sexo'] == 'f' else t; lista.append((f"{g['id']}_{v['sexo']}_{k}", v, t))
    falta = [x for x in lista if not (os.path.exists(os.path.join(pasta, x[0] + '.opus')) and man['falas'].get(x[0], {}).get('texto') == x[2] and man['falas'][x[0]].get('voz') == x[1]['id'])]
    total = sum(len(x[2]) for x in falta)
    print(f"Respostas da rua: {len(lista)} no arquivo, {len(falta)} por gravar, {total} letras. Creditos livres: {livres}. Estimativa: {int(total * .45)} creditos.")
    if not CONFIRMAR:
        print('NADA FOI GERADO (so conferencia).'); sys.exit(0)
    if total * .6 > livres * .95:
        print('NAO CABE no credito com a reserva de 5%. Parei sem gastar.'); sys.exit(1)

    def grava(x):
        ident, v, t = x
        for tent in range(5):
            try:
                d = req(f"/v1/text-to-speech/{v['id']}?output_format=opus_48000_64", {'text': t, 'model_id': MODELO, 'language_code': 'pt'}, binario=True)
                open(os.path.join(pasta, ident + '.opus'), 'wb').write(d); return ident, {'texto': t, 'voz': v['id'], 'bytes': len(d)}, None
            except Exception as e:  # noqa: BLE001
                erro = str(e)[:160]
                if '429' not in erro:
                    break
                time.sleep(4 + tent * 6)
        return ident, None, erro

    feitas, erros = 0, []
    with ThreadPoolExecutor(2) as ex:   # duas de cada vez, para nao estourar o limite de pedidos juntos do plano
        for ident, ok, erro in ex.map(grava, falta):
            if ok:
                man['falas'][ident] = ok; feitas += 1
            else:
                erros.append(ident); print('   FALHOU', ident, erro, flush=True)
            if feitas % 50 == 0:
                print(f'   {feitas} gravadas', flush=True); json.dump(man, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    json.dump(man, open(mp, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); time.sleep(8); fim, _ = credito()
    print(f"Gravadas agora: {feitas}. Falharam: {len(erros)}. Creditos antes: {livres}; depois: {fim}; gasto: {livres - fim}. Letras: {total}.")
    sys.exit(0)

br = lambda t: ('brazil' in t.lower() or 'brasil' in t.lower() or 'pt-br' in t.lower()) and 'portugal' not in t.lower() and 'european' not in t.lower()
cfg = json.load(open(ESCOLHA, encoding='utf-8')) if os.path.exists(ESCOLHA) else {}
FRASE = cfg.get('frase') or 'E aí, beleza? Esse ônibus demora sempre assim? Ô, olha por onde anda, meu! Calma, calma. Não foi por mal. Foi mal, me desculpa aí. Valeu, hein. Bom trabalho pra você.'

if not CONFIRMAR:
    elenco = {v['id'] for v in json.load(open(os.path.join(AQUI, '..', 'data', 'vozes.json'), encoding='utf-8'))['vozes']}
    lista, visto, chaves, completo = [], set(), None, True
    for sexo in ('male', 'female'):
        for pag in range(60):
            d = None
            for tent in range(8):   # a biblioteca limita pedidos seguidos: espera e tenta de novo
                try:
                    d = req('/v1/shared-voices?' + urllib.parse.urlencode({'page_size': 100, 'language': 'pt', 'category': 'professional', 'gender': sexo, 'page': pag})); break
                except Exception as e:  # noqa: BLE001
                    if '429' not in str(e):
                        print('biblioteca falhou:', e); break
                    time.sleep(15 + tent * 10)
            if d is None:
                print(f'PAREI NA PAGINA {pag} de {sexo}: lista INCOMPLETA.'); completo = False; break
            time.sleep(1.2)
            for v in d.get('voices', []):
                if chaves is None:
                    chaves = sorted(v.keys()); print('Campos que a biblioteca devolve por voz:', ', '.join(chaves))
                if v['voice_id'] in visto or not br(f"{v.get('accent')} {v.get('locale')}"):
                    continue
                visto.add(v['voice_id'])
                lista.append({'id': v['voice_id'], 'dono': v.get('public_owner_id'), 'nome': v.get('name'), 'sexo': 'm' if sexo == 'male' else 'f', 'idade': v.get('age') or '', 'cat': v.get('category'), 'uso': v.get('use_case') or '', 'jeito': v.get('descriptive') or '',
                              'sotaque': v.get('accent') or '', 'local': v.get('locale') or '', 'letras_ano': int(v.get('usage_character_count_1y') or 0), 'letras_7d': int(v.get('usage_character_count_7d') or 0), 'adicionaram': int(v.get('cloned_by_count') or 0),
                              'taxa': v.get('rate'), 'aviso_dias': v.get('notice_period'), 'gratis_pode': v.get('free_users_allowed'), 'moderada': v.get('live_moderation_enabled'), 'criada': v.get('date_unix'), 'no_elenco': v['voice_id'] in elenco,
                              'previa': v.get('preview_url'), 'descr': (v.get('description') or '')[:300]})
            if not d.get('has_more'):
                break
    lista.sort(key=lambda v: (v['sexo'], v['letras_ano'], v['adicionaram']))
    for sx in ('m', 'f'):
        L = [v for v in lista if v['sexo'] == sx]
        usos = sorted(v['letras_ano'] for v in L)
        print(f"\n{'HOMENS' if sx == 'm' else 'MULHERES'}: {len(L)} vozes profissionais do Brasil. Letras geradas no ano: menor {usos[0] if usos else 0}, mediana {usos[len(usos) // 2] if usos else 0}, maior {usos[-1] if usos else 0}.")
        for v in L[:45]:
            print(f"  {v['letras_ano']:>11} letras/ano | {v['adicionaram']:>6} adicionaram | {v['idade']:<11} | taxa {v['taxa']} | aviso {v['aviso_dias']} | {'ELENCO ' if v['no_elenco'] else ''}{v['nome']} | {v['uso']} | {v['jeito']} | {v['descr'][:150]}")
    os.makedirs(os.path.join(SAIDA, 'amostras'), exist_ok=True)
    json.dump({'modelo': MODELO, 'creditos_livres': livres, 'completo': completo, 'vozes': lista}, open(os.path.join(SAIDA, 'amostras', 'jogador_lista.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f"\nLista gravada com {len(lista)} vozes. NADA FOI GERADO (so conferencia)."); sys.exit(0)

# ---------- gravacao das candidatas escolhidas
cands = cfg.get('candidatas') or []
total = len(FRASE) * len(cands)
print(f"Fala de teste ({len(FRASE)} letras) x {len(cands)} candidatas = {total} letras. Creditos livres: {livres}.")
if not cands or total > livres * .5:
    print('Sem candidatas em data/voz_jogador.json ou conta acima do combinado. Parei sem gastar.'); sys.exit(1)
os.makedirs(os.path.join(SAIDA, 'amostras'), exist_ok=True)
fora = {'frase': FRASE, 'modelo': MODELO, 'formato': None, 'vozes': []}
for c in cands:
    item = dict(c); arq = f"amostras/jogador_{c['sexo']}{c['n']}.opus"; alvo = os.path.join(SAIDA, arq); antes, _ = credito()
    corpo = {'text': FRASE, 'model_id': MODELO, 'language_code': 'pt'}
    try:
        try:
            dados = req(f"/v1/text-to-speech/{c['id']}?output_format=opus_48000_96", corpo, binario=True); open(alvo, 'wb').write(dados); fmt = 'opus_48000_96 (direto do ElevenLabs)'
        except RuntimeError as e:
            if not any(p in str(e) for p in ('output_format', 'format', '403', '422')):
                raise
            print('   opus direto recusado, tento mp3 de 192 kbit/s e converto:', str(e)[:160])
            dados = req(f"/v1/text-to-speech/{c['id']}?output_format=mp3_44100_192", corpo, binario=True); tmp = alvo + '.mp3'; open(tmp, 'wb').write(dados)
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:a', 'libopus', '-b:a', '96k', alvo], check=True); os.remove(tmp); fmt = 'mp3_44100_192 convertido para Opus 96 kbit/s'
        depois, _ = credito(); item.update(arquivo=arq, creditos=antes - depois, bytes=os.path.getsize(alvo)); fora['formato'] = fmt
        print(f"   ok {arq} | {c['nome']} | {antes - depois} creditos por {len(FRASE)} letras | {fmt}", flush=True)
    except Exception as e:  # noqa: BLE001
        item['erro'] = str(e)[:200]; print('   FALHOU', c['nome'], e, flush=True)
    fora['vozes'].append(item)
fim, _ = credito(); fora['creditos_gastos'] = livres - fim; fora['creditos_livres'] = fim
json.dump(fora, open(os.path.join(SAIDA, 'amostras', 'jogador.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f"Gerado de verdade. Gasto: {livres - fim} creditos. Livres agora: {fim}.")
