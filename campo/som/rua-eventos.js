// O que acontece na avenida fora do trânsito simulado: obra, avião, portão, guarda, passarinho, buzina e sirene ao longe. Cada coisa em um lugar, nenhuma ordem se repete.
//   const rua = criaRua(som, { semente: 7 });
//   rua.quadro(dt, { x, z }, { hora, dia, chuva });      // depois de som.ouvinte e antes de som.quadro, uma vez por quadro. dia: 0 domingo
// O trânsito de perto (carro, moto, ônibus, buzina de quem está ali) continua com campo/sistemas/escuta.js. Eixos do som.js: X ao longo da avenida, calçadas em z de 14 a 20.
const lim = (v, a, b) => Math.min(b, Math.max(a, v)), faixa = (h, a, b, r = .5) => { const f = (q) => lim(Math.min((q - a) / r, (b - q) / r), 0, 1); return Math.max(f(h), f(h + 24), f(h - 24)); };
function sorteio(s){ s = (s * 2654435761) >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }
// media: segundos entre uma vez e outra na hora cheia. quando(h, dia): de 0 a 1. ref: distância em que toca cheio
export const EVENTOS = {
  obra:       { som: ['obra-rompedor'], media: 55, ref: 16, vol: .9, quando: (h, d) => d === 0 || d === 6 ? 0 : faixa(h, 8, 17.2), lugar: 'fixo', vezes: [3, 7], pausa: [1.2, 5.5] },
  aviao:      { som: ['aviao'], media: 150, ref: 420, vol: .8, quando: (h) => faixa(h, 6, 23), lugar: 'ceu' },
  guarda:     { som: ['apito-guarda'], media: 95, ref: 9, vol: .8, quando: (h) => faixa(h, 22, 5), lugar: 'transversal', vezes: [2, 4], pausa: [5, 10] },
  passarinho: { som: ['passarinho'], media: 14, ref: 3.2, vol: .5, quando: (h, d) => faixa(h, 5.4, 18.4) * (d === 0 ? 1 : .7), lugar: 'arvore', vezes: [2, 6], pausa: [.35, 1.8], seco: true },
  portao:     { som: ['portao'], media: 80, ref: 5, vol: .8, quando: (h) => Math.max(faixa(h, 6, 10), faixa(h, 17.5, 23), .12 * faixa(h, 9, 19)), lugar: 'fachada' },
  buzina:     { som: ['buzina-hatch', 'buzina-scooter', 'buzina-moto', 'buzina-van', 'buzina-onibus'], media: 17, ref: 12, vol: .75, quando: (h, d) => (.22 + .78 * faixa(h, 7, 21, 1.5)) * (d === 0 ? .4 : 1), lugar: 'longe', vezes: [1, 3], pausa: [.25, 1.1] },
  onibus:     { som: ['onibus-passa', 'onibus-sai'], media: 38, ref: 10, vol: .8, quando: (h) => .12 + .88 * faixa(h, 5, 23, 1), lugar: 'transversal' },
  moto:       { som: ['moto-corredor', 'moto-passa'], media: 26, ref: 10, vol: .8, quando: (h) => .3 + .7 * faixa(h, 7, 23, 1), lugar: 'transversal' },
  gari:       { som: ['gari-varre'], media: 34, ref: 3, vol: .55, quando: (h, d) => faixa(h, 4.5, 8.5) + .25 * faixa(h, 13, 16), lugar: 'calcada', vezes: [4, 9], pausa: [.2, 1.4] },
  lixo:       { som: ['caminhao-lixo'], media: 210, ref: 9, vol: .85, quando: (h, d) => d === 0 ? 0 : faixa(h, 20, 1.5), lugar: 'transversal' },
  cachorro:   { som: ['cachorro'], media: 75, ref: 9, vol: .6, quando: (h) => .35 + .65 * faixa(h, 19, 7), lugar: 'longe', vezes: [1, 4], pausa: [.5, 3.5] },
  papel:      { som: ['papel-vento'], media: 26, ref: 2, vol: .5, quando: (h) => .4 + .6 * faixa(h, 18, 8), lugar: 'calcada', seco: true },
  pinga:      { som: ['pinga-ar'], media: 30, ref: 1.6, vol: .55, quando: (h) => faixa(h, 9, 22), lugar: 'calcada', vezes: [6, 16], pausa: [.7, 2.1], seco: true },
  sirene:     { som: ['sirene-uivo'], media: 260, ref: 26, vol: .7, quando: () => 1, lugar: 'corre', laco: [14, 26] },
};
export function criaRua(som, { semente = 11, acaso, fora = [], volume = 1, ritmo = 1 } = {}){
  const r = acaso || sorteio(semente), entre = (a, b) => a + (b - a) * r(), tem = new Set(som.eventos()), porEv = new Map(); for (const a of som.lista){ const e = a.evento || a.id; if (!porEv.has(e)) porEv.set(e, []); porEv.get(e).push(a.id); }
  const est = { tocou: 0, ultimos: [], diario: [] }, vivos = []; let T = 0, trava = 0, O = { x: 0, z: 0 };
  // saco de sorteio: toda variação toca uma vez antes de qualquer uma voltar, e a volta nunca começa pela última
  const saco = (L) => { let q = [], ult = null; return () => { if (!q.length){ q = [...L]; for (let i = q.length - 1; i > 0; i--){ const j = Math.floor(r() * (i + 1)); [q[i], q[j]] = [q[j], q[i]]; } if (q.length > 1 && q[q.length - 1] === ult) q.unshift(q.pop()); } return ult = q.pop(); }; };
  const E = Object.entries(EVENTOS).filter(([k, e]) => !fora.includes(k) && e.som.some((s) => tem.has(s))).map(([k, e]) => { const ids = e.som.flatMap((s) => porEv.get(s) || []); return { k, ...e, tira: e.laco ? saco(e.som) : saco(ids), prox: e.media * ritmo * r() * .8, resta: 0, onde: null, casa: k === 'obra' ? { x: entre(-260, 260), y: 2, z: (r() < .5 ? -1 : 1) * entre(45, 110) } : null }; });
  function lugar(e){ const l = r() < .5 ? -1 : 1, m = r() < .5 ? -1 : 1; switch (e.lugar){
    case 'fixo': return { ...e.casa, vx: 0, vz: 0 };
    case 'ceu': return { x: O.x + l * 700, y: 620, z: O.z + entre(-260, 260), vx: -l * 62, vz: entre(-12, 12) };
    case 'arvore': return { x: O.x + l * entre(4, 26), y: entre(4, 8), z: m * entre(13, 18), vx: 0, vz: 0 };
    case 'fachada': return { x: O.x + l * entre(12, 70), y: 1.4, z: m * entre(19, 22), vx: 0, vz: 0 };
    case 'calcada': return { x: O.x + l * entre(3, 22), y: .3, z: m * entre(15.5, 20), vx: 0, vz: 0 };
    case 'transversal': return { x: O.x + l * entre(55, 150), y: 1, z: m * entre(30, 80), vx: 0, vz: -m * entre(1, 6) };
    case 'corre': return { x: O.x + l * entre(260, 420), y: 1.5, z: m * entre(60, 220), vx: -l * entre(9, 16), vz: 0 };
    default: return { x: O.x + l * entre(45, 190), y: .8, z: m * entre(3, 40), vx: 0, vz: 0 }; } }
  function toca(e){ const p = e.onde; e.usa = e.k === 'buzina' && e.usa ? e.usa : e.tira(); est.tocou++; est.ultimos.unshift(e.k + ':' + e.usa); if (est.ultimos.length > 40) est.ultimos.pop(); est.diario.push([+T.toFixed(2), e.k, e.usa, Math.round(p.x - O.x), Math.round(p.z - O.z)]); if (est.diario.length > 400) est.diario.shift();
    const o = { x: p.x, y: p.y, z: p.z, vx: 0, vz: 0, vol: e.vol * volume * entre(.75, 1), ref: e.ref, alcance: Math.max(400, e.ref * 9), validade: 2.5, varia: .03 };
    if (e.laco){ const f = som.fonte(e.usa, { ...o, entra: 1.2 }); vivos.push({ f, p: { ...p }, ate: T + entre(...e.laco), vol: o.vol }); return; }
    som.toca(e.usa, o).then((c) => { if (c && c.dono) vivos.push({ c, v: c.dono, p: { ...p }, ate: T + 40 }); }); }
  function quadro(dt, ouv, { hora = 15, dia = 3, chuva = 0 } = {}){ T += dt; O = ouv; trava -= dt; const molha = chuva > .15 ? .35 : 1;
    for (const e of E){ const q = e.quando(hora, dia) * (e.seco || e.k === 'obra' ? molha : 1); if (e.resta > 0){ if ((e.esp -= dt) <= 0){ e.resta--; toca(e); e.esp = entre(...e.pausa) + (e.k === 'obra' ? 3 : 0); } continue; }
      if (q <= .01) continue; e.prox -= dt * q; if (e.prox > 0 || trava > 0) continue; e.onde = lugar(e); e.usa = null; const n = e.vezes ? Math.round(entre(...e.vezes)) : 1; e.resta = n - 1; e.esp = (e.pausa ? entre(...e.pausa) : 0) + (e.k === 'obra' ? 3 : 0); toca(e);
      // espera: nunca menos de 35% da média, e às vezes bem mais, como na rua
      e.prox = e.media * ritmo * (.35 - .65 * Math.log(1 - r() * .96)); trava = entre(.4, 1.6); }
    for (let i = vivos.length; i--;){ const v = vivos[i]; v.p.x += v.p.vx * dt; v.p.z += v.p.vz * dt; if (v.f){ if (T > v.ate){ v.f.para(3); vivos.splice(i, 1); } else v.f.poe({ x: v.p.x, z: v.p.z, vx: v.p.vx, vz: v.p.vz, vol: v.vol }); } else if (v.c.dono !== v.v || T > v.ate) vivos.splice(i, 1); else { v.v.x = v.p.x; v.v.z = v.p.z; } } }
  // baixa antes o que pode tocar nesta hora
  const prepara = (hora = 15, dia = 3) => Promise.all(E.filter((e) => e.quando(hora, dia) > .01).flatMap((e) => e.som.filter((s) => tem.has(s)).map((s) => som.carrega(s))));
  return { quadro, prepara, est, para(){ for (const v of vivos) if (v.f) v.f.para(.3); vivos.length = 0; } }; }

// chuva em cada superfície, no lugar dela: os pontos mais próximos tocam. pontos: [{ tipo: 'poca' | 'lata' | 'bueiro' | 'toldo' | 'carro', x, y, z }]
//   const ch = criaChuva(som, pontos);  ch.quadro({ x, z }, chuva);      // chuva de 0 a 1. O fundo continua em som.ambiente (chuva-asfalto)
const PISO = { poca: ['chuva-poca', 2.2, .8], lata: ['chuva-lata', 2.6, .8], bueiro: ['chuva-bueiro', 2, .9], toldo: ['chuva-guarda-chuva', 3, .7], carro: ['chuva-lata', 2.2, .45], guarda: ['chuva-guarda-chuva', 1.1, .55] };
export function criaChuva(som, pontos = [], { max = 5, alcance = 16 } = {}){ const vivos = new Map(); let P = pontos; return { set pontos(l){ P = l; }, get tocando(){ return vivos.size; },
  quadro(o, chuva){ const q = chuva > .08 ? P.map((p, i) => ({ p, i, d: Math.hypot(p.x - o.x, p.z - o.z) * (vivos.has(p) ? .8 : 1) })).filter((k) => k.d < alcance).sort((a, b) => a.d - b.d).slice(0, max) : [], fica = new Set(q.map((k) => k.p));
    for (const [p, f] of vivos) if (!fica.has(p)){ f.para(.6); vivos.delete(p); } for (const { p } of q){ const [ev, ref, vol] = PISO[p.tipo] || PISO.poca, v = vol * Math.pow(Math.min(1, chuva), .8); let f = vivos.get(p); if (!f) vivos.set(p, f = som.fonte(ev, { x: p.x, y: p.y ?? .1, z: p.z, ref, alcance: alcance * 1.6, vol: 0, entra: .5, tom: .94 + .12 * ((Math.abs(p.x * 13.7 + p.z * 7.3)) % 1) })); f.poe({ vol: v }); } },
  para(){ for (const f of vivos.values()) f.para(.3); vivos.clear(); } }; }
