# Acabamento de fotografia: brilho em volta do claro, canto mais escuro, grão. python3 acaba.py ENTRA SAI [força]
import sys, numpy as np; from PIL import Image; from scipy.ndimage import gaussian_filter
a = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.float32) / 255; f = float(sys.argv[3]) if len(sys.argv) > 3 else 1; h, w = a.shape[:2]; b = np.clip((a - .72) / .28, 0, 1) ** 1.5
def bl(x, r): return gaussian_filter(x, (r, r, 0), mode='constant')
g = bl(b, w * .006) * .16 + bl(b, w * .025) * .16 + bl(b, w * .08) * .20; a = 1 - (1 - a) * (1 - np.clip(g * f, 0, 1) * np.array([1, .84, .62])); Y, X = np.mgrid[-1:1:h * 1j, -1:1:w * 1j]; a *= (1 - .30 * f * np.clip((X ** 2 * .8 + Y ** 2 * .9 - .45), 0, 1))[..., None]; m = a.mean(-1, keepdims=True); a = m + (a - m) * (1 + .06 * f); a += np.random.default_rng(1).normal(0, .008 * f, (h, w, 1)); Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).save(sys.argv[2], quality=93)
