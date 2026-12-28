// Lê dados/masp-paradas.json e devolve a mesma lista de concentracoes() (campo/sistemas/rotina.js), com a vaga de cada um. Sem Three, sem DOM.
// paradas(dado, { dia: 0..6, hora, chuva: 0..1, sinal: false }) -> [{ tipo, x, z, n, forma, lugar, cria, troca, gente: [{ x, z, ux, uz, clipe }] }]
const DIAS = ['domingo', 'segunda', 'terca', 'quarta', 'quinta', 'sexta', 'sabado'];
export function paradas(dado, { dia = 3, hora = 15, chuva = 0, sinal = true } = {}){
  const d = DIAS[dia], h = Math.floor(hora) % 24, l = [];
  for (const p of dado.paradas){
    if (p.cria === false && !sinal) continue;
    const n = Math.min(p.cabe, Math.round(p.por_hora[d][h] * (1 + (p.chuva - 1) * chuva)));      // p.chuva: quanto sobra debaixo de temporal
    if (n > 0) l.push({ tipo: p.tipo, x: p.x, z: p.z, n, forma: p.forma || p.tipo, lugar: p.id, cria: p.cria !== false, troca: p.troca || null, altura: p.altura || 0, gente: p.vagas.slice(0, n).map(([x, z, ux, uz, clipe]) => ({ x, z, ux, uz, clipe })) });
  } return l; }
// a vaga livre mais perto, para quem vai parar no sinal: ocupadas é um Set de índices
export function vagaNoSinal(dado, x, z, ocupadas = new Set()){ let m = null, b = 36; for (const p of dado.paradas) if (p.tipo === 'sinal' && Math.sign(p.z) === Math.sign(z)) p.vagas.forEach((v, i) => { const k = p.id + i, q = (v[0] - x) ** 2 + (v[1] - z) ** 2; if (q < b && !ocupadas.has(k)){ b = q; m = { chave: k, x: v[0], z: v[1], ux: v[2], uz: v[3], clipe: v[4] }; } }); return m; }
