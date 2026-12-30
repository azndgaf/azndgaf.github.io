"""Parede de fora dos blocos: 16 placas de 2,167 x 2,80 m, cada tipo com o escorrido saindo do SEU peitoril, mofo no pé do térreo, retoque de outra lata; e a folha de lasca.
Usa o rolo e o reboco cru da biblioteca de Materiais (prontos/materia). python3 placa_tex.py SAIDA"""
import sys, os, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, distance_transform_edt, zoom
S = sys.argv[1]; MT = os.path.dirname(os.path.abspath(__file__))+'/../../unreal/prontos/materia/'; N = 1024; W, H = 2.1667, 2.8; R = np.random.default_rng(41); sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
lin = lambda a: np.where(a <= .04045, a/12.92, ((a+.055)/1.055)**2.4); srgb = lambda a: np.where(a <= .0031308, a*12.92, 1.055*np.clip(a, 0, 1)**(1/2.4)-.055)
def ru(sx, sy, modo='wrap'): a = gaussian_filter(R.normal(size=(N, N)), (sy*N/H, sx*N/W), mode=modo); return (a-a.mean())/a.std()          # sigma em metros
X = (np.arange(N)+.5)/N*W; Yb = H-(np.arange(N)+.5)/N*H; xx, yy = np.meshgrid(X, Yb)
rolo = lin(np.asarray(Image.open(MT+'T_rolo_cor.jpg').convert('L').resize((1024, 1024)), float)/255); rolo /= rolo.mean()
JAN = [(W/2-.80, W/2+.80, .95, 2.15)]; BAN = [(.30, .92, 1.45, 2.10), (1.18, 1.90, 1.05, 2.10)]; P1 = [(W/2-.75, W/2+.75, 1.15, 2.15)]; P2 = [(W/2-.72, W/2-.12, 1.45, 2.10), (W/2+.12, W/2+.80, 1.15, 2.10)]
CEL = [(JAN, 0, 0), (JAN, 0, 1), (JAN, 0, 0), (BAN, 0, 0), (BAN, 0, 1), (P1, 0, 0), (P2, 0, 0), ([], 0, 0), ([], 0, 0), ([], 0, 1), (JAN, 1, 0), (JAN, 1, 1), (BAN, 1, 0), (P1, 1, 0), (P2, 1, 1), ([], 1, 0)]
COR = np.zeros((4*N, 4*N, 3)); ALT = np.zeros((4*N, 4*N)); RUG = np.zeros((4*N, 4*N))
for q, (vs, ter, ret) in enumerate(CEL):
    lx, ly = int(R.integers(N)), int(R.integers(N)); ro = np.tile(rolo, (4, 3))[(((H-yy)/.92*1024).astype(int)+ly) % 1024, ((xx/.92*1024).astype(int)+lx) % 1024]; n1, n2, n3 = ru(.35, .35), ru(.10, .14), ru(.012, .016)
    c = np.ones((N, N, 3))*.80; c *= (ro**.7*(1+.030*n1+.018*n2+.012*n3))[..., None]; suj = np.zeros((N, N)); al = np.zeros((N, N)); rg = .80+.03*n2
    # sol: a tinta fica giz em cima e guarda a cor embaixo do peitoril
    c *= (1+.03*sm(.2, 2.6, yy))[..., None]
    risco = .55*ru(.007, .9, 'nearest')+.45*ru(.022, 1.4, 'nearest')
    for a, b, d, e in vs:          # água suja que pinga do peitoril: forte nas duas pontas, falhada no meio, some descendo
        for x0, s, f, L in ((a-.05, .030, 1., R.uniform(.55, 1.3)), (b+.05, .030, 1., R.uniform(.55, 1.3)), *[(R.uniform(a+.1, b-.1), R.uniform(.02, .07), R.uniform(.25, .7), R.uniform(.2, .8)) for _ in range(4)]):
            t = (d-yy)/L; torto = .012*np.interp(yy, np.linspace(-1, 3, 30), np.cumsum(R.normal(size=30))*.4); lg = s*(1+.9*np.clip(t, 0, 1)); f_ = np.exp(-((xx-x0-torto)/lg)**2)*(t > 0)*np.clip(1-t, 0, 1)**.8*f*(.55+.45*sm(-1, 1.2, risco)); suj = np.maximum(suj, f_)
        suj = np.maximum(suj, .42*((xx > a-.04) & (xx < b+.04) & (yy < d))*np.exp(-(d-yy)/.16)*sm(-.6, 1.2, risco)); suj = np.maximum(suj, .30*np.exp(-np.maximum(0, np.hypot(np.maximum(0, np.maximum(a-xx, xx-b)), np.maximum(0, np.maximum(d-yy, yy-e))))/.045))          # encardido em volta do vão
    # junta de cima solta um fio de água; junta de baixo segura pó
    suj = np.maximum(suj, .34*np.exp(-(H-yy)/.30)*sm(.1, 1.7, risco)); suj = np.maximum(suj, .26*np.exp(-yy/.05)); suj = np.maximum(suj, .20*np.exp(-np.minimum(xx, W-xx)/.02))
    c = c*(1-suj[..., None]*np.array([.52, .57, .64])); rg += .08*suj
    if ter:          # térreo: respingo de terra, mofo que sobe do chão, marca de gente a meia altura
        hz = np.maximum(.13, .24+.07*ru(.16, 9, 'nearest')[N//2]); resp = sm(hz*1.7, hz*.2, yy)*(.62+.38*sm(-1.4, 1.2, n2+.18*n3)); c = c*(1-resp[..., None]*np.array([.40, .47, .58])); mf = sm(1., 1.9, n2+.35*n3)*sm(.75, .12, yy); c = c*(1-mf[..., None]*np.array([.60, .50, .58])); gen = np.exp(-((yy-1.05)/.22)**2)*sm(.2, 1.7, n2+.4*n1)*.16; c = c*(1-gen[..., None]*np.array([.7, .8, .9]))
    if ret:          # retoque: tinta de outra lata, borda de rolo
        x0, y0 = [(1.55, .12), (.10, .15), (.25, .5), (1.35, .1), (.12, .2)][q % 5]; w_, h_ = R.uniform(.45, .62), R.uniform(.5, .95); bo = .010*ru(.02, .05)+.004*n3; m = sm(-.006, .006, np.minimum(np.minimum(xx-x0, x0+w_-xx), np.minimum(yy-y0, y0+h_-yy))+bo); c = c*(1-m[..., None])+(c*.35+np.array([.80, .77, .71])*(.62 if q % 3 else .44)*ro[..., None])*m[..., None]*np.array([1.05, 1.03, .97]); rg -= .10*m; al += .00025*m
    # trinca longa, que engrossa e some; só em algumas
    if q in (1, 3, 8, 11, 15):
        a, b, d, e = vs[0] if vs else (.3, .3, .2, 1.4); P = np.array([(b if vs else .4), (e if vs and q % 2 else d)]); an = R.uniform(.5, 1.) if q % 2 else -R.uniform(.6, 1.1); pts = [P]
        for _ in range(60): an += R.normal(0, .16); P = P+.022*np.array([np.cos(an), np.sin(an)]); pts.append(P)
        pts = np.array(pts); dd = np.min(np.hypot(xx[..., None]-pts[None, None, ::1, 0], yy[..., None]-pts[None, None, ::1, 1]), axis=2) if False else distance_transform_edt(~np.isin(np.arange(N*N), [int(np.clip((H-py)/H*N, 0, N-1))*N+int(np.clip(px/W*N, 0, N-1)) for (p0, p1) in zip(pts, pts[1:]) for px, py in (p0+(p1-p0)*k/14 for k in range(14))]).reshape(N, N))*W/N; gr = .0016*sm(-1.2, 1.5, ru(.08, .08)); tr = sm(gr+.0018, gr*.4, dd); c = c*(1-.62*tr)[..., None]*(1-.14*np.exp(-dd/.02))[..., None]; al -= .0010*tr
    j, i = q//4, q % 4; s = np.s_[j*N:(j+1)*N, i*N:(i+1)*N]; COR[s] = c; ALT[s] = al+.00035*n2+.00012*n3+.0004*n1; RUG[s] = rg
im = Image.fromarray((np.clip(srgb(np.clip(COR, 0, 1)), 0, 1)*255+.5).astype(np.uint8)); im.save(S+'/T_conj_placa_cor.jpg', quality=91)
def normal(alt, mx, my, k=1): dx = (np.roll(alt, -1, 1)-np.roll(alt, 1, 1))/(2*mx)*k; dy = (np.roll(alt, -1, 0)-np.roll(alt, 1, 0))/(2*my)*k; V = np.stack([-dx, dy, np.ones_like(dx)], -1); V /= np.linalg.norm(V, axis=-1, keepdims=True); return Image.fromarray(((V*.5+.5)*255+.5).astype(np.uint8))
normal(ALT, W/N, H/N).resize((2048, 2048), Image.LANCZOS).save(S+'/T_conj_placa_normal.jpg', quality=91); r = np.clip(RUG, 0, 1)[::4, ::4]; Image.fromarray((np.stack([np.ones_like(r), r, np.zeros_like(r)], -1)*255).astype(np.uint8)).save(S+'/T_conj_placa_orm.jpg', quality=88)
# folha de lasca, 2 x 2: rodapé (1,0 x 0,30 m), quina (0,18 x 0,90), peitoril (0,5 x 0,30), junta (0,5 x 0,12). Buraco irregular, sem confete
M = 1024; reb = lin(np.asarray(Image.open(MT+'T_reboco_cru_cor.jpg').convert('RGB').resize((M, M)), float)/255); A = np.zeros((2*M, 2*M, 4)); Z = np.zeros((2*M, 2*M)); v, u = np.mgrid[0:M, 0:M]/M; v = 1-v
def r2(a): z = gaussian_filter(R.normal(size=(M, M)), a, mode='wrap'); return (z-z.mean())/z.std()
for q, (lar, alt, env) in enumerate((((1.0), .30, lambda n: .50*np.interp(u[0], np.linspace(0, 1, 9), [0, .55, .85, .35, .60, 1., .45, .25, 0])[None]-v), (.18, .90, lambda n: .55*np.interp(v[:, 0], np.linspace(0, 1, 9), [.0, .5, .95, .6, .35, .7, .4, .2, 0])[:, None]-u), (.5, .30, lambda n: .62*np.interp(u[0], np.linspace(0, 1, 8), [0, .3, .9, .6, .2, .5, .25, 0])[None]-(1-v)), (.5, .12, lambda n: .55*np.interp(u[0], np.linspace(0, 1, 8), [0, .5, .8, .3, .15, .7, .5, 0])[None]-(1-v)))):
    ax, ay = lar/M, alt/M; e = env(0); a1 = gaussian_filter(R.normal(size=(M, M)), (.030/ay, .030/ax)); a1 /= a1.std(); a2 = gaussian_filter(R.normal(size=(M, M)), (.006/ay, .006/ax)); a2 /= a2.std(); a3 = gaussian_filter(R.normal(size=(M, M)), (.0018/ay, .0018/ax)); a3 /= a3.std(); f = e+.085*a1+.035*a2+.014*a3-.02; bd = np.minimum(np.minimum(u, 1-u), np.minimum(v, 1-v)); fo = f > 0
    if q in (0,): bd = np.minimum(np.minimum(u, 1-u), 1-v)
    if q == 1: bd = np.minimum(np.minimum(v, 1-v), 1-u)
    if q in (2, 3): bd = np.minimum(np.minimum(u, 1-u), v)
    fo &= bd > .02; from scipy.ndimage import label; lb, nl = label(fo); sz = np.bincount(lb.ravel()); fo = np.isin(lb, [k for k in range(1, nl+1) if sz[k]*ax*ay > 2.2e-4]); din = distance_transform_edt(fo, sampling=(ay, ax)); dex = distance_transform_edt(~fo, sampling=(ay, ax)); bor = .0035*(1+.6*np.clip(a2, -1, 1)); cheio = fo | (dex < bor); c = reb*.82*(1+.10*a1)[..., None]; c = c*(1-.55*np.exp(-din/.0022))[..., None]; par = din > .010*(1+.8*a1); c = np.where((fo & ~par)[..., None], c*1.25+.03, c); c = np.where(fo[..., None], c, np.array([.66, .64, .59])*(1+.05*a2)[..., None]); s = np.s_[(q//2)*M:(q//2+1)*M, (q % 2)*M:(q % 2+1)*M]; ix = distance_transform_edt(~cheio, return_distances=False, return_indices=True); c = c[ix[0], ix[1]]; A[s] = np.concatenate([srgb(np.clip(c, 0, 1)), cheio[..., None]], -1); z = np.where(fo, -.0035*sm(0, .002, din)-.0025*par+.0009*a3, .0016*sm(bor, 0, dex)); n_ = np.asarray(normal(z, ax, ay)); Z_ = n_ if q == 0 else Z_; globals().setdefault('NM', np.zeros((2*M, 2*M, 3), np.uint8))[s] = n_
Image.fromarray((np.clip(A, 0, 1)*255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(S+'/T_conj_lasca.png'); Image.fromarray(NM).resize((1024, 1024), Image.LANCZOS).save(S+'/T_conj_lasca_normal.jpg', quality=92)
