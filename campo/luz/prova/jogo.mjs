import { serve, abre } from './nav.mjs'; import fs from 'fs';
// abre o jogo (pasta raiz em DIR) e devolve ajudantes
export async function jogo({ dir = '/home/claude/azndgaf.github.io', porta = 8101, w = 960, h = 540, q = 'med', extra = '' } = {}){
  const s = await serve(dir, porta); const { b, c } = await abre({ w, h });
  await c.addInitScript(() => { window.__STILL__ = true; window.__MODE__ = 'sol'; });
  const p = await c.newPage(); const erros = []; p.on('pageerror', (e) => { erros.push(e.message); console.log('ERR', e.message.slice(0, 600)); }); p.on('console', (m) => { if (m.type() === 'error' && !/vibrate|Failed to load/.test(m.text())) { erros.push(m.text()); console.log('C', m.text().slice(0, 1500)); } });
  await p.goto(`http://localhost:${porta}/paulista/?entrar=1&auto=0&q=${q}&res=100&hud=0&mouse=livre${extra}`);
  await p.waitForFunction(() => window.__tudoPronto && window.__frame, null, { timeout: 300000, polling: 1000 }); await p.waitForTimeout(3000);
  const foto = async (f, { modo = 'sol', hora = null, pose, t = 50, passos = 2, carro = null }) => {
    const u = await p.evaluate(({ modo, hora, pose, t, passos, carro }) => { const D = window.__dbg; D.env.setClock(hora); D.env.setMode(modo); D.env.update(0, t, true); window.__luz?.agora(); let ps = pose; if (carro) ps = window.__carroPose(...carro) || pose;
      for (let i = 0; i < passos; i++) window.__frame(t + i * .05, ps); return document.getElementById('c').toDataURL('image/jpeg', .9); }, { modo, hora, pose, t, passos, carro });
    fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); };
  return { p, b, s, foto, erros, fim: async () => { await b.close(); s.close(); } };
}
