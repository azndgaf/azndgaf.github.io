#!/usr/bin/env python3
"""Liga as etapas do fluxo: diz o que falta conferir (falta), escreve a lista para o Whisper (lista) e junta o resultado em medidas.json (junta)."""
import glob, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); P = lambda *a: os.path.join(AQUI, *a)
le = lambda c, d=None: json.load(open(c, encoding='utf-8')) if os.path.exists(c) else d


def lista():
    ped = (le('/tmp/PEDIDO.json') or le(P('PEDIDO.json'), {}))
    if ped.get('modo') == 'confere': return le(P(ped['fila']), [])
    med, man = le(P('medidas.json'), {}), le(P('gravado.json'), {})
    return [{'arq': a, 'caminho': P('arquivos', a), 'voz': '+'.join(t['vozes']), 'texto': ' '.join(x for _, x in t['linhas']), 'h': t['h']} for a, t in man.items() if med.get(a, {}).get('h') != t['h'] and os.path.exists(P('arquivos', a))]


if sys.argv[1] == 'falta': print('conferir=' + ('sim' if lista() else 'nao'))
elif sys.argv[1] == 'lista': json.dump(lista(), open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False)
else:
    ped = (le('/tmp/PEDIDO.json') or le(P('PEDIDO.json'), {})); alvo = P(ped['saida'] if ped.get('modo') == 'confere' else 'medidas.json'); med = le(alvo, {}); man = le(P('gravado.json'), {})
    for c in glob.glob(os.path.join(sys.argv[2], 'parte-*.json')):
        for a, m in le(c).items(): med[a] = {**m, **({'h': man[a]['h']} if a in man else {})}
    open(alvo, 'w', encoding='utf-8').write('{\n' + ',\n'.join(json.dumps(k) + ':' + json.dumps(v, ensure_ascii=False) for k, v in sorted(med.items())) + '\n}\n')
    print(len(med), 'medidos;', sum(bool(m.get('reprova')) for m in med.values()), 'reprovados')
