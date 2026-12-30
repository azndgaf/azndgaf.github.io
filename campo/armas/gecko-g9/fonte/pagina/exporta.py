"""Leva malha, peles e sons para a página: tudo vira .js com base64, para abrir com dois cliques. uso: exporta.py malha|sons|pele skin:estado ..."""
import sys, os, base64, json, subprocess, io, numpy as np; from PIL import Image
sys.path.insert(0, os.path.dirname(__file__) + '/..'); TMP = os.environ.get('G9_TMP', '/tmp/g9'); AQUI = os.path.abspath(os.path.dirname(__file__)); SAI = os.path.abspath(AQUI + '/../../ver'); CAMPO = os.path.abspath(AQUI + '/../../../..')
PARTES = 'ferrolho cano haste corpo gatilho carregador retem botao desmonte pinos mira_tras mira_frente estojo latao ponta fita'.split(); b64 = lambda b: base64.b64encode(b).decode()
def malha():
    s = {}; tot = 0
    for n in PARTES:
        d = np.load(f'{TMP}/{n}.npz'); p = d['pos'].astype(np.float64); lo, hi = p.min(0), p.max(0); c = (lo + hi) / 2; e = float((hi - lo).max() / 2)
        P = np.round((p - c) / e * 32767).astype(np.int16); N = np.round(d['nor'] * 32767).astype(np.int16); T = np.round(d['tan'] * 32767).astype(np.int16); S = (d['sig'].reshape(-1, 1) * 32767).astype(np.int16); U = np.round(np.clip(d['uv'], 0, 1) * 65535).astype(np.uint16)
        z = np.zeros((len(P), 1), np.int16); R = np.hstack([P, z, N, z, T, S, U.view(np.int16)]); _, i, inv = np.unique(R, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); t = inv[d['tri']].astype(np.uint16); R = R[i]
        assert len(R) < 65536; tot += len(t); s[n] = dict(c=c.round(5).tolist(), e=round(e, 6), nv=len(R), v=b64(R.astype('<i2').tobytes()), i=b64(t.astype('<u2').tobytes()))
    open(SAI + '/malha.js', 'w').write('window.V9_MALHA=' + json.dumps(s, separators=(',', ':'))); print(tot, 'triângulos', os.path.getsize(SAI + '/malha.js') // 1024, 'KB')
def pele(cod, L=2048):
    nome = cod.replace(':', '_'); o = {}
    for k, q in (('cor', 88), ('normal', 90), ('orm', 84)):
        l = L // 2 if cod == 'fita' else L * 2 if cod.startswith('de_fabrica') and k != 'orm' else L      # a 20 cm fresta, letra e ralado têm 0,1 mm: cor e relevo precisam de 4K
        p = f'{TMP}/T_v9_{nome}_{k}.png'; im = Image.open(p if os.path.exists(p) else p[:-3] + 'jpg').convert('RGB'); b = io.BytesIO(); crom = 'cromo' in nome
        if k == 'normal': # tira o chuvisco da compressão: espelho mostra tudo
            a = np.asarray(im.resize((l, l), Image.BOX), np.float32) - 127.5; e = a[..., :2]; m = np.hypot(e[..., 0], e[..., 1])[..., None]; e = e * np.clip((m - (1.2 if crom else 1.)) / np.maximum(m, 1e-3), 0, 1); im = Image.fromarray(np.clip(np.dstack([e, a[..., 2:]]) + 128, 0, 255).astype(np.uint8))
        else: im = im.resize((l, l), Image.LANCZOS)
        if crom and k == 'normal': im.save(b, 'WEBP', lossless=True, method=5)
        elif k == 'cor': im.save(b, 'WEBP', quality=94 if crom else q, method=5)
        else: im.save(b, 'JPEG', quality=(96 if crom else 84 if l > 2048 else 90) if k == 'normal' else (93 if crom else 86), subsampling=0, optimize=True) # relevo e brilho sem misturar canal
        o[k] = f'data:image/{"webp" if b.getvalue()[8:12] == b"WEBP" else "jpeg"};base64,' + b64(b.getvalue())
    f = f'{SAI}/pele_{nome}.js'; open(f, 'w').write(f'(window.V9_PELE=window.V9_PELE||{{}})["{nome}"]=' + json.dumps(o)); print(nome, os.path.getsize(f) // 1024, 'KB')
def laser(): # as quatro gravações num quadro só, 40 pontos por mm
    sys.path.insert(0, AQUI + '/..'); import arte; from PIL import ImageFilter; q = Image.new('L', (2688, 672), 0)
    for im, x, y, l, a in ((arte.letreiro(), 0, 0, 2640, 320), (arte.letreiro_dir(), 0, 336, 1680, 200), (arte.placa(), 1728, 336, 680, 184), (arte.provas(), 1728, 536, 520, 120)): q.paste(im.resize((l, a), Image.LANCZOS), (x, y))
    b = io.BytesIO(); q.filter(ImageFilter.GaussianBlur(1.6)).convert('RGB').save(b, 'WEBP', quality=86, method=6); open(SAI + '/laser.js', 'w').write('window.V9_LASER="data:image/webp;base64,' + b64(b.getvalue()) + '"'); print('laser', len(b.getvalue()) // 1024, 'KB')
def sons(): # tudo gravado, do campo/som (créditos em campo/som/CREDITOS.md); aqui só corto e misturo
    from scipy.signal import butter, sosfiltfilt; SR = 44100; A = CAMPO + '/som/arquivos/'; o = {}
    def le(n): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', A + n + '.flac', '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout, np.float32).astype(np.float64)
    def corta(x, a, b, sai=.02): y = x[int(a * SR):int(b * SR)].copy(); k = int(sai * SR); y[-k:] *= np.linspace(1, 0, k); m = int(.001 * SR); y[:m] *= np.linspace(0, 1, m); return y
    def soma(*p): n = max(int(t * SR) + len(x) for t, x, _ in p); y = np.zeros(n); [y.__setitem__(slice(int(t * SR), int(t * SR) + len(x)), y[int(t * SR):int(t * SR) + len(x)] + x * g) for t, x, g in p]; return y
    def pico(x, db=-1.): return x / np.abs(x).max() * 10 ** (db / 20)
    def faixa(x, lo, hi): return sosfiltfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
    fer, raspa, sai, cai = le('arma/pistola-ferrolho'), le('arma/pistola-raspa-1'), le('arma/pistola-pente-sai'), [le(f'arma/pistola-pente-cai-{i}') for i in (1, 2)]
    def env(n, k): return np.exp(-np.arange(n) / SR / k)
    for i in range(1, 6): # estalo da pistola + soco grave da calibre 12 + ferrolho + sala e eco de rua, cada ouvido com o seu
        t, d = pico(le(f'arma/pistola-tiro-{i}')), le(f'arma/calibre12-tiro-{1 + i % 4}'); d = np.pad(d, (0, 12000)); la, lb = (pico(le(f'arma/pistola-longe-{1 + (i + k) % 3}')) for k in (0, 1))
        soco, peito = pico(faixa(d, 38, 125)) * env(len(d), .15), pico(faixa(d, 125, 480)) * env(len(d), .09); agudo = pico(t - faixa(t, 20, 1800)) * env(len(t), .05); lados = []
        for l, atr in ((la, .118), (lb, .171)):
            eco = pico(faixa(l, 120, 2200)); y = soma((0, t, .85), (0, agudo, .30), (.002, soco, 1.0), (0, peito, .55), (.034, pico(corta(fer, 0, .4)), .13), (.006, l, .30), (atr, eco, .11), (atr * 2.1, eco, .05)); lados.append(np.tanh(y * 1.9))
        n = max(map(len, lados)); y = pico(np.stack([np.pad(x, (0, n - len(x))) for x in lados], 1), -1.5); k = max(0, np.argmax(np.abs(y).max(1) > .12) - 66); y = y[k:]; y[:44] *= np.linspace(0, 1, 44)[:, None]; o[f'tiro{i}'] = y
    f76, sub, bomba = le('arma/fuzil762-ferrolho'), le('arma/submetralhadora-ferrolho'), le('arma/calibre12-bombeia')
    def bate(*p, forca=2.4): # várias batidas com o pico no mesmo instante: um CLAC só, cheio
        q = [(pico(x, 0), g) for x, g in p]; m = max(int(np.argmax(np.abs(x))) for x, _ in q); y = soma(*(((m - int(np.argmax(np.abs(x)))) / SR, x, g) for x, g in q)); y = np.tanh(y / np.abs(y).max() * forca); return pico(y, -1)
    y = bate((corta(raspa, .03, .30), 1.), (corta(f76, 0, .115), .7), (corta(bomba, .02, .12), .35), forca=3.); o['corre'] = pico(y, -4)
    o['fundo'] = bate((corta(f76, .10, .20), 1.), (corta(sub, .185, .30), .9), (corta(fer, 0, .11), .6), (corta(bomba, .10, .24), .55))
    o['tranca'] = bate((corta(fer, .135, .5), 1.), (corta(f76, .245, .45), .9), (corta(sub, .41, .60), .7), (corta(bomba, .33, .47), .6), forca=2.8); o['raspa'] = pico(corta(raspa, .03, .30), -6); o['fecha'] = pico(corta(fer, .135, .5), -2); o['entra'] = pico(le('arma/pistola-pente-entra'), -2); o['sai'] = pico(sai, -4); o['seco'] = pico(le('arma/pistola-seco'), -4)
    o['preso1'] = pico(corta(fer, 0, .11), -4); o['preso2'] = pico(corta(raspa, .04, .17), -4); o['preso3'] = pico(corta(sai, 0, .10), -5); o['preso4'] = pico(soma((0, corta(raspa, .05, .13), 1), (.045, corta(fer, 0, .09), .8)), -4)
    o['soltou'] = pico(soma((0, corta(raspa, .03, .14), .7), (.03, corta(fer, 0, .12), 1)), -2)
    for i in (1, 2): o[f'pente_cai{i}'] = pico(cai[i - 1], -3)
    for i in range(1, 7): x = pico(le(f'capsula/capsula-concreto-{i}'), -3); k = np.argmax(np.abs(x) > .05); o[f'capsula{i}'] = x[max(0, k - 60):]
    o = {k: b64(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', str(v.shape[1] if v.ndim > 1 else 1), '-i', '-', '-b:a', '160k' if v.ndim > 1 else '112k', '-f', 'mp3', '-'], input=v.astype(np.float32).tobytes(), capture_output=True, check=True).stdout) for k, v in o.items()}
    open(SAI + '/sons.js', 'w').write('window.V9_SONS=' + json.dumps(o)); print(len(o), 'sons', os.path.getsize(SAI + '/sons.js') // 1024, 'KB')
if __name__ == '__main__':
    os.makedirs(SAI, exist_ok=True)
    if sys.argv[1] == 'malha': malha()
    elif sys.argv[1] == 'sons': sons()
    elif sys.argv[1] == 'laser': laser()
    else: [pele(c) for c in sys.argv[2:]]
