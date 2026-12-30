// Grava o vídeo 360 a partir da própria página: 1080p, 30 quadros, cada quadro é a média de N passadas (borrão de movimento, borda lisa, sombra macia).
// uso: NODE_PATH=... node filme.js pasta_saida cena[,cena] [N] [passo]     (passo > 1 = rascunho, pula quadros)
const P = require('puppeteer-core'), fs = require('fs'), path = require('path');
const CENAS = {
  giro: { skin: 0, estado: 3, dur: 5.4, cam: t => ({ az: 180 + 360 * (.62 * t / 5.4 + .38 * E(t / 5.4)), el: 5 + 9 * Math.sin(Math.PI * t / 5.4), d: 610, y: -58 }) },
  tiros: { skin: 0, estado: 3, dur: 3.4, cam: t => ({ az: 30 + 4 * t, el: 14, d: 580, x: 24, y: -58 }), acao: [[.45, 'atira'], [1.15, 'atira'], [1.85, 'atira']] },
  lento: { skin: 0, estado: 3, dur: 5.2, cam: t => ({ az: 10 + 9 * E(t / 5.2), el: 13, d: 430 - 24 * t / 5.2, x: 12, y: -18 }), acao: [[.35, 'lento']] },
  recarga: { skin: 0, estado: 3, dur: 4.0, ini: "A.balas=0;A.bala.visible=false", cam: t => ({ az: 24 - 5 * t, el: 11, d: 790, x: 14, y: -44 }), acao: [[.4, 'atira'], [1.35, 'recarrega']] },
  trava: { skin: 0, estado: 4, dur: 5.0, cam: t => ({ az: 20 + 3 * t, el: 24, d: 460, x: 0, y: -30 }), acao: [[.35, 'trava'], [1.2, 'aperta'], [1.75, 'aperta'], [2.3, 'aperta'], [2.9, 'aperta'], [3.3, 'aperta']] },
  peles: { dur: 6.6, trocas: [[0, 1, 0], [1.32, 2, 2], [2.64, 0, 4], [3.96, 1, 4], [5.28, 0, 0]], cam: t => ({ az: 205 + 330 * t / 6.6, el: 8 + 5 * Math.sin(t), d: 600, y: -58 }) } };
const E = u => { u = Math.min(1, Math.max(0, u)); return u * u * (3 - 2 * u); }, FPS = 30, [, , SAI, nomes, N = 10, PULA = 1] = process.argv;
(async () => {
  const b = await P.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', protocolTimeout: 0, args: ['--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files'] });
  for (const nome of nomes.split(',')) {
    const c = CENAS[nome], p = await b.newPage(), dir = path.join(SAI, nome); fs.mkdirSync(dir, { recursive: true }); p.on('pageerror', e => console.log('ERRO', e.message)); await p.setViewport({ width: 1920, height: 1080 }); const [s0, e0] = c.trocas ? [c.trocas[0][1], c.trocas[0][2]] : [c.skin, c.estado];
    await p.goto('file://' + path.resolve(__dirname, '../../ver.html') + '?filme&skin=' + ['de_fabrica', 'cromo_baile', 'fita'][s0] + '&estado=' + ['nova_na_caixa', 'seminova', 'usada', 'bem_usada', 'velharia'][e0]); await p.evaluate(() => V9P.pronto);
    await p.evaluate((ini) => { const A = arma; A.estado = V9P.NOMES[V9P.vez.estado]; for (let i = 0; i < 100; i++) A.passo(.01); A.tiros = 5; A.desde = 9; A.primeira = false; if (ini) eval(ini);
      window.W = 1920; window.H = 1080; const gl = V9P.R.getContext(), px = new Uint8Array(W * H * 4), cv = document.createElement('canvas'); cv.width = W; cv.height = H; const cx = cv.getContext('2d'), G = Math.PI / 180, hal = (i, b) => { let f = 1, r = 0; while (i) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
      window.age = a => { if (a === 'atira') { A.forca = false; A.aperta(); } if (a === 'trava') { A.forca = true; A.aperta(); A.presoFim = 1; } if (a === 'lento') { A.lento = true; A.forca = false; A.aperta(); V9P.lentoPor(.24); } if (a === 'recarrega') A.recarrega(); if (a === 'aperta') { if (A.modo === 'presa') { A.preciso = 4; } else A.forca = false; A.aperta(); } };
      window.quadro = (cs, N, grava) => { const soma = new Uint16Array(W * H * 4); for (let i = 0; i < N; i++) { const o = cs[i]; let r = V9P.ritmo(1 / 30 * (i ? .45 / (N - 1) : .55)); while (r > 0) { const h = Math.min(r, .004); A.passo(h); r -= h; } if (!grava) continue;
          const T = V9P.orb.target; T.set(o.x === undefined ? 6 : o.x, o.y, 0); const ce = Math.cos(o.el * G); V9P.cam.position.set(T.x + Math.sin(o.az * G) * ce * o.d, T.y + Math.sin(o.el * G) * o.d, Math.cos(o.az * G) * ce * o.d); V9P.cam.lookAt(T); V9P.cam.setViewOffset(W, H, hal(i + 1, 2) - .5, hal(i + 1, 3) - .5, W, H); V9P.luzSegue();
          const k = V9P.cena.children.find(l => l.isDirectionalLight), a = i * 2.39996, q = 58 * Math.sqrt((i + .5) / N); k.position.x += Math.cos(a) * q; k.position.z += Math.sin(a) * q; V9P.R.render(V9P.cena, V9P.cam); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, px); for (let j = 0; j < px.length; j++) soma[j] += px[j]; }
        if (!grava) return null; const im = cx.createImageData(W, H); for (let y = 0; y < H; y++) { let s = (H - 1 - y) * W * 4, d = y * W * 4; for (let x = 0; x < W; x++, s += 4, d += 4) { const g = Math.random() - .5; im.data[d] = soma[s] / N + g; im.data[d + 1] = soma[s + 1] / N + g; im.data[d + 2] = soma[s + 2] / N + g; im.data[d + 3] = 255; } } cx.putImageData(im, 0, 0); return cv.toDataURL('image/jpeg', .97); }; }, c.ini);
    const n = Math.round(c.dur * FPS), ac = (c.acao || []).slice(), tr = (c.trocas || []).slice(1), t0 = Date.now();
    for (let f = 0; f < n; f++) { const t = f / FPS; while (tr.length && tr[0][0] <= t + 1e-6) { const [, s, e] = tr.shift(); await p.evaluate((s, e) => { V9P.vez.skin = s; V9P.vez.estado = e; return V9P.troca(); }, s, e); } while (ac.length && ac[0][0] <= t + 1e-6) await p.evaluate(a => age(a), ac.shift()[1]);
      const cs = Array.from({ length: +N }, (_, i) => c.cam(t + (i / N) * .45 / FPS)), g = f % PULA === 0, u = await p.evaluate((cs, N, g) => quadro(cs, N, g), cs, +N, g); if (u) fs.writeFileSync(path.join(dir, String(f).padStart(4, '0') + '.jpg'), Buffer.from(u.split(',')[1], 'base64')); }
    fs.writeFileSync(path.join(SAI, nome + '.json'), JSON.stringify({ dur: n / FPS, som: await p.evaluate(() => V9P.som.diario) })); console.log(nome, n, 'quadros', ((Date.now() - t0) / 1000).toFixed(0), 's'); await p.close();
  }
  await b.close();
})().catch(e => { console.log(e); process.exit(1); });
