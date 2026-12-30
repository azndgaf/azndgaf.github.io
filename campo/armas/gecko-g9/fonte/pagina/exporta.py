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
    nome = cod.replace(':', '_'); l = L // 2 if cod == 'fita' else L; o = {}
    for k, q in (('cor', 88), ('normal', 90), ('orm', 84)):
        p = f'{TMP}/T_v9_{nome}_{k}.png'; im = Image.open(p if os.path.exists(p) else p[:-3] + 'jpg').convert('RGB'); b = io.BytesIO(); crom = 'cromo' in nome
        if k == 'normal': # tira o chuvisco da compressão: espelho mostra tudo
            a = np.asarray(im.resize((l, l), Image.BOX), np.float32) - 127.5; e = a[..., :2]; m = np.hypot(e[..., 0], e[..., 1])[..., None]; e = e * np.clip((m - (1.2 if crom else 1.)) / np.maximum(m, 1e-3), 0, 1); im = Image.fromarray(np.clip(np.dstack([e, a[..., 2:]]) + 128, 0, 255).astype(np.uint8))
        else: im = im.resize((l, l), Image.LANCZOS)
        if crom and k == 'normal': im.save(b, 'WEBP', lossless=True, method=5)
        elif k == 'cor': im.save(b, 'WEBP', quality=94 if crom else q, method=5)
        else: im.save(b, 'JPEG', quality=(96 if crom else 90) if k == 'normal' else (93 if crom else 86), subsampling=0, optimize=True) # relevo e brilho sem misturar canal
        o[k] = f'data:image/{"webp" if b.getvalue()[8:12] == b"WEBP" else "jpeg"};base64,' + b64(b.getvalue())
    f = f'{SAI}/pele_{nome}.js'; open(f, 'w').write(f'(window.V9_PELE=window.V9_PELE||{{}})["{nome}"]=' + json.dumps(o)); print(nome, os.path.getsize(f) // 1024, 'KB')
def sons():
    A = CAMPO + '/som/arquivos/arma/pistola-'; o = {}
    def f(nome, src, a='0', b='9', ex='anull'): o[nome] = b64(subprocess.run(['ffmpeg', '-v', 'error', '-ss', a, '-t', b, '-i', A + src + '.flac', '-af', ex, '-ac', '1', '-ar', '44100', '-b:a', '128k', '-f', 'mp3', '-'], capture_output=True, check=True).stdout)
    for i in range(1, 6): f(f'tiro{i}', f'tiro-{i}')
    f('eco', 'longe-1'); f('abre', 'ferrolho', '0', '0.13', 'afade=t=out:st=0.1:d=0.03'); f('fecha', 'ferrolho', '0.135', '0.4'); f('entra', 'pente-entra'); f('sai', 'pente-sai'); f('seco', 'seco')
    for k, v in sintese().items(): o[k] = b64(subprocess.run(['ffmpeg', '-v', 'error', '-f', 'f32le', '-ar', '44100', '-ac', '1', '-i', '-', '-b:a', '128k', '-f', 'mp3', '-'], input=np.pad(v, (0, 2000)).tobytes(), capture_output=True, check=True).stdout)
    open(SAI + '/sons.js', 'w').write('window.V9_SONS=' + json.dumps(o)); print('sons', os.path.getsize(SAI + '/sons.js') // 1024, 'KB')
def sintese(): # o que a biblioteca não tem: estojo no chão, ferrolho preso, soltou, pente caindo
    from scipy.signal import butter, sosfilt; sr = 44100; r = np.random.default_rng(9)
    def modos(d, L, atraso=0): t = np.arange(int(sr * d)) / sr; y = sum(a * np.sin(6.2832 * f * t + p) * np.exp(-t / k) for f, a, k, p in L); return np.concatenate([np.zeros(int(atraso * sr)), y])
    def chiado(d, lo, hi, k, atraso=0): t = np.arange(int(sr * d)) / sr; y = sosfilt(butter(2, [lo, hi], 'band', fs=sr, output='sos'), r.standard_normal(len(t))) * np.exp(-t / k); y *= np.minimum(t / .0006, 1); return np.concatenate([np.zeros(int(atraso * sr)), y])
    def junta(*x): n = max(map(len, x)); return sum(np.pad(i, (0, n - len(i))) for i in x)
    o = dict(tilinta=junta(modos(.35, [(4310, .5, .07, 0), (6870, .4, .05, 1), (9930, .25, .035, 2), (12650, .14, .02, 0), (2650, .12, .03, 1)]), .5 * chiado(.05, 3000, 12000, .004)),
        pente=junta(modos(.25, [(210, .7, .03, 0), (470, .4, .022, 1), (1130, .2, .015, 2)]), 1.1 * chiado(.2, 250, 2400, .022), .5 * chiado(.1, 1500, 5000, .012, .034), .3 * chiado(.1, 800, 4000, .01, .07)),
        soltou=junta(modos(.4, [(2140, .30, .09, 0), (3420, .22, .06, 1), (5610, .12, .04, 0), (185, .7, .025, 0)]), 1.2 * chiado(.12, 900, 6000, .012), .8 * chiado(.1, 1500, 9000, .009, .045)))
    for i, (f, g) in enumerate(((160, .031), (210, .022), (135, .044))): o[f'preso{i+1}'] = junta(modos(.18, [(f, .8, .02, 0), (f * 5.3, .3, .016, 1), (f * 12.1, .16, .012, 2)]), .9 * chiado(.1, 700, 3800, .009), .45 * chiado(.1, 1800, 7000, .008, g))
    return {k: (v / np.abs(v).max() * .85).astype(np.float32) for k, v in o.items()}
if __name__ == '__main__':
    os.makedirs(SAI, exist_ok=True)
    if sys.argv[1] == 'malha': malha()
    elif sys.argv[1] == 'sons': sons()
    else: [pele(c) for c in sys.argv[2:]]
