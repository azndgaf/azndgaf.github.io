// CENAS do exemplo. entra: posiciona; passo: dirige (devolva false para só frear); depois: depois da física; desenha: a cada quadro.
const ult = (p, tipo) => { const l = p.fis.eventos; for (let i = l.length - 1; i >= 0; i--) if (l[i].tipo === tipo) return l[i]; };
export const CENAS = [
  { nome: 'Acelera, desvia e freia', texto: 'A frente levanta, a carroceria deita na curva e mergulha na freada.', dura: 13, camera: [-5.6, 1.7, 3.4], entra(p){ p.poe(-70, 1.5, 0); }, passo(p){ const x = p.c.estado().x; if (x > 26) return false; p.vai(x + 11, x < -34 ? 1.5 : x < -20 ? -2.4 : x < -6 ? 2.4 : x < 8 ? -2.4 : 0, 62); return true; } },
  { nome: 'Sobe a guia', texto: 'A 18 km/h a roda sobe o degrau de 15 cm. O carro sacode e não é lançado.', dura: 6, camera: [-3.6, 1.1, 4.6], entra(p){ p.poe(0, -1.5, -Math.PI / 2 + .35, 14); }, passo(p){ const e = p.c.estado(); if (e.z > 9) return false; p.vai(e.x + 1.6, e.z + 5, 18); return true; } },
  { nome: 'Muro a 45 km/h', texto: 'A frente esmaga e segura o carro.', dura: 7, camera: [-1.2, 1.7, 5.4], entra(p){ p.poe(66, 0, 0, 45); }, passo(p){ const g = ult(p, 'batida'); if (g){ p.anota = `Bateu a ${(g.v * 3.6).toFixed(0)} km/h: amassou ${(g.fundoA * 100).toFixed(0)} cm em ${(g.dura * 1000).toFixed(0)} ms.`; return false; } p.vai(100, 0, 45); return true; } },
];
