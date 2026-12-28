// d_abre.js no jogo: um Worker que devolve o carro pronto. Usa um THREE de mentira (tres-minimo.js), porque Worker não enxerga o importmap da página
import { lePac, afina, termina, empacota } from './abre.js';
self.onmessage = async ({ data: { n, b, info, vaos } }) => { try { const [pac, T] = empacota(termina(afina(await lePac(b), info, vaos))); self.postMessage({ n, pac }, T); } catch (e){ self.postMessage({ n, erro: String(e && e.stack || e) }); } };
