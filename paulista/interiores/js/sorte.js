// Sorteio com semente: a mesma semente devolve sempre a mesma casa. Cada assunto puxa a sua própria fila,
// então mudar a cozinha não troca o sofá.
export function criaSorte(semente){
  let a = (semente * 2654435761) >>> 0 || 1;
  const r = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  r(); r();
  r.entre = (x, y) => x + (y - x) * r();
  r.int = (x, y) => Math.floor(r.entre(x, y + 1));
  r.um = (l) => l[Math.floor(r() * l.length)];
  r.chance = (p) => r() < p;
  r.peso = (l) => { let s = 0; for (const [, p] of l) s += p; let v = r() * s; for (const [k, p] of l) if ((v -= p) <= 0) return k; return l[l.length - 1][0]; };
  r.mistura = (l) => { const o = l.slice(); for (let i = o.length - 1; i > 0; i--){ const j = Math.floor(r() * (i + 1)); [o[i], o[j]] = [o[j], o[i]]; } return o; };
  return r;
}
export const fila = (semente, nome) => { let h = 2166136261; for (const c of nome) h = Math.imul(h ^ c.charCodeAt(0), 16777619); return criaSorte((semente * 7919 ^ h) >>> 0); };
