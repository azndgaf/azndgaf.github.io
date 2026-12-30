# Visores do radio da Dirce, pelo gera/visor.js da Marca: ligado, falhando, ferido e morto. Uso: python3 telas_radio.py <visores.html> <pasta>
import asyncio, sys, base64, io, os, json, numpy as np
from playwright.async_api import async_playwright; from PIL import Image, ImageDraw, ImageFilter; from scipy import ndimage as nd
async def quadros(html, L):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); g = await b.new_page(); await g.goto('file://' + os.path.abspath(html)); await g.wait_for_function('window.pronto'); await g.wait_for_timeout(700); R = []
        for l, c, e, t in L: d = await g.evaluate("([l,c,e,t])=>{const k=document.createElement('canvas');k.width=1024;k.height=200;desenha(k.getContext('2d'),l,c,e,t);return k.toDataURL('image/png')}", [l, c, e, t]); R.append(np.asarray(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGB'), 'f4') / 255)
        await b.close(); return R
S = sys.argv[2]; os.makedirs(S, exist_ok=True); Q = asyncio.run(quadros(sys.argv[1], [('cristal', 'verde', 'ultima', 1.37 + .5 * k) for k in range(8)] + [('cristal', 'verde', 'zero', 1.37)])); sv = lambda a, n: Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype('u1')).save(f'{S}/{n}.png')
sv(Q[0], 'T_tq_radio_liga_ultima'); sv(Q[8], 'T_tq_radio_liga_zero'); r = np.random.default_rng(8); yy, xx = np.mgrid[:200, :1024].astype('f4')
fundo = np.stack([nd.maximum_filter(Q[0][..., i], 31) for i in range(3)], -1); fundo = np.stack([nd.gaussian_filter(fundo[..., i], 25) for i in range(3)], -1); tinta = np.clip(1 - Q[0].mean(-1) / fundo.mean(-1), 0, 1)   # tinta = quanto o cristal escurece
def lcd(t, luz=1.): return fundo * (1 - .96 * t[..., None]) * (luz if np.isscalar(luz) else luz[..., None])
des = lambda t: fundo.mean(-1, keepdims=True) * np.array([.50, .57, .47]) * (1 - .55 * t[..., None])
sv(des(tinta * .10), 'T_tq_radio_desligado')
n1 = nd.gaussian_filter(r.standard_normal((200, 1024)), (9, 30)); n1 /= n1.std(); P0 = np.array([742., 58.])   # onde o joelho, ou o celular, acertou
R = np.hypot((xx - P0[0]) , (yy - P0[1])); vaza = np.clip((62 + 16 * n1 - R) / 5, 0, 1); vaza2 = np.clip((150 + 40 * n1 - np.hypot((xx - 990) * .9, (yy - 210) * 1.3)) / 6, 0, 1)
col = np.zeros(1024, 'f4'); [col.__setitem__(slice(a, a + w), 1.) for a, w in ((566, 3), (611, 9), (640, 2), (878, 4), (300, 2))]; lin = np.zeros(200, 'f4'); lin[131:133] = 1; lin[88] = 1
base2 = np.asarray(Q[3]).copy(); t3 = np.clip(1 - base2.mean(-1) / fundo.mean(-1), 0, 1)
def ferido(t, luz=1., forca=1.): m = np.maximum.reduce([t * np.clip(.35 + .65 * (np.sin(xx / 90 + 1) > -.5), 0, 1), .93 * vaza * forca, .95 * vaza2 * forca, .85 * col[None] * np.ones_like(t) * forca, .7 * lin[:, None] * np.ones_like(t) * forca]); return lcd(m, luz)
esc = 1 - .55 * np.clip((xx - 520) / 400, 0, 1); sv(ferido(t3, esc), 'T_tq_radio_ferido'); F = []
for k in range(8):   # flipbook da falha: um quadro por linha, de cima para baixo
    t = np.clip(1 - Q[k].mean(-1) / fundo.mean(-1), 0, 1); d = int(r.integers(-14, 14))
    if k in (0, 5): a = lcd(np.roll(t, d, 1), .55)
    elif k == 1: a = lcd(np.where((yy // 14).astype(int) % 3 == 0, np.roll(t, 60, 1), t), 1.25)
    elif k == 2: a = lcd(np.clip(t * .2 + .06, 0, 1), .10)
    elif k == 3: a = lcd(np.clip(.82 - t, 0, 1), .9)   # cristal invertido
    elif k == 4: a = ferido(t, .8 * esc, .5)
    elif k == 6: a = lcd(t * 0 + .05, .05)
    else: a = ferido(t, esc)
    F.append(a)
sv(np.concatenate(F), 'T_tq_radio_falha'); mo = np.maximum(.55 * vaza + .45 * vaza2, .10 * t3); sv(des(np.clip(mo * 1.7 + .10 * col[None], 0, 1)) * .55, 'T_tq_radio_morto')
# vidro: limpo (dedo e pano) e trincado, cor mais opacidade
def teia(q, n, sem):
    r = np.random.default_rng(sem); K = 4; I = Image.new('L', (1024 * K, 200 * K)); d = ImageDraw.Draw(I); an = np.sort(r.uniform(0, 6.283, n)); raios = []
    for a in an:
        L = r.uniform(120, 760) * (1.2 if abs(np.cos(a)) > .7 else .5); x, y = q; pts = [(x, y)]; b = a; s = 0
        while s < L: st = r.uniform(14, 46); b += r.normal(0, .10); x += np.cos(b) * st; y += np.sin(b) * st; s += st; pts.append((x, y))
        raios.append(pts); [d.line([(u * K, v * K) for u, v in (pts[i], pts[i + 1])], 255, max(2, int(K * 1.9 * (1 - i / len(pts)) ** .8 + 1))) for i in range(len(pts) - 1)]
    for m in (1, 2, 3):
        for a, b in zip(raios, raios[1:] + raios[:1]):
            if len(a) > m and len(b) > m and r.random() < .72 / m ** .5: u, v = a[m], b[m]; c = ((u[0] + v[0]) / 2 + r.normal(0, 4), (u[1] + v[1]) / 2 + r.normal(0, 4)); d.line([(e[0] * K, e[1] * K) for e in (u, c, v)], 230, int(K * 1.1))
    return np.asarray(I.resize((1024, 200), Image.LANCZOS), 'f4') / 255
de = np.zeros((200, 1024), 'f4')
for x, y, a in ((180, 120, .2), (830, 90, -.3)): u, v = (xx - x) * np.cos(a) + (yy - y) * np.sin(a), -(xx - x) * np.sin(a) + (yy - y) * np.cos(a); e = np.hypot(u / 62, v / 80); de += np.clip((1 - e) * 5, 0, 1) * (.5 + .5 * np.sin(np.hypot(u, v * .7) * .75 + n1)) * .10
pano = np.clip(nd.gaussian_filter(r.standard_normal((200, 1024)), (1.2, 40)) * 9, 0, 1) * .05; al = np.clip(de + pano + .02 + .10 * np.clip((yy - 184) / 14, 0, 1), 0, 1); cor = np.array([.78, .80, .74]); sv(np.concatenate([np.broadcast_to(cor, (200, 1024, 3)), al[..., None]], -1), 'T_tq_radio_vidro')
c = teia(P0, 13, 4); so = np.roll(nd.gaussian_filter(c, 1.4), (2, 2), (0, 1)); po = np.clip((13 + 3 * n1 - R) / 3, 0, 1) * (.6 + .4 * r.random((200, 1024))); A = np.clip(np.maximum(al, np.maximum(c * .95, po)) + .45 * so, 0, 1); k = np.clip(np.maximum(c, po), 0, 1)[..., None]; sv(np.concatenate([np.broadcast_to(cor, (200, 1024, 3)) * k * 1.15 + np.where((so > .1)[..., None] & (k < .3), .03, cor * .9) * (1 - k), A[..., None]], -1), 'T_tq_radio_vidro_trincado')
hh = nd.gaussian_filter(c, .8) * 1.6; gy, gx = np.gradient(hh); N = np.stack([-gx, gy, np.ones_like(gx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); sv(N * .5 + .5, 'T_tq_radio_vidro_trincado_normal')
