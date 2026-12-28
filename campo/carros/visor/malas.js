// malas.js: o que está dentro do porta-malas numa batida. Cada volume é um corpo simples preso no vão medido do carro (F.malas):
// bate na parede, sobe na soleira e, se a tampa estiver aberta, vai para a rua. Sem Three.js e sem DOM. Eixos do ateliê (+Z frente), metros, kg.
//   const carga = new Carga(F.malas);  carga.poe([{ id: 'b1', tipo: 'bolsa' }, { id: 'a1', tipo: 'arma', comp: 1.05 }]);
//   dano.guarda(carga);      e o dano avisa 'derruba' { id, item, p, v, giro } quando um volume sai
const lim = (x, a, b) => x < a ? a : x > b ? b : x;
export const VOLUME = { bolsa: { m: [.30, .15, .16], massa: 9 }, arma: { m: [.52, .035, .09], massa: 3.6 }, estojo: { m: [.55, .06, .15], massa: 5.5 } };
export class Carga {
  constructor(malas, semente = 1){ this.M = malas; this.L = []; this.s = semente * 7919 + 31; const b = malas.encaixe_bolsa || [], a = malas.encaixe_arma || [], zs = [...b, ...a].map((v) => v[2]), meio = zs.length ? (Math.min(...zs) + Math.max(...zs)) / 2 : -1.5; this.z0 = meio - malas.comp / 2; this.z1 = meio + malas.comp / 2; this.x = malas.larg / 2; this.y0 = malas.piso_z; this.sol = malas.boca?.soleira ?? this.y0 + .2; this.y1 = this.y0 + malas.alt; }
  rnd(){ this.s = (Math.imul(this.s, 1103515245) + 12345) & 0x7fffffff; return this.s / 0x7fffffff; }
  // põe volumes nos encaixes do ateliê. Devolve os que não couberam
  poe(itens){ const M = this.M, fora = []; let nb = this.L.filter((i) => i.tipo === 'bolsa').length, na = this.L.length - nb; for (const it of itens){ const V = VOLUME[it.tipo] || VOLUME.bolsa, m = it.meia || (it.comp ? [it.comp / 2, V.m[1], V.m[2]] : V.m); let p; if (it.tipo === 'bolsa'){ const e = (M.encaixe_bolsa || [])[nb]; if (!e || nb >= (M.bolsas ?? 9)){ fora.push(it); continue; } nb++; p = [e[0], e[1] + m[1], e[2]]; } else { if (m[0] * 2 > (M.arma_max || 9)){ fora.push(it); continue; } const e = (M.encaixe_arma || [])[na]; if (!e){ fora.push(it); continue; } na++; const y = nb ? (M.arma_sobre_bolsa_z ?? e[1] + .3) : e[1]; p = [e[0], y + m[1], e[2]]; }
      this.L.push({ id: it.id, tipo: it.tipo, item: it, m, massa: it.massa ?? V.massa, p, v: [0, 0, 0], a: [0, 0, 0], w: [0, 0, 0], dentro: true }); } return fora; }
  tira(id){ const i = this.L.findIndex((x) => x.id === id); return i < 0 ? null : this.L.splice(i, 1)[0]; }
  massa(){ return this.L.reduce((s, i) => s + (i.dentro ? i.massa : 0), 0); }
  // acel e grav no eixo do carro (m/s²); aberta = ângulo da tampa em rad. saiu(item) recebe quem foi para a rua; bate(item, força) serve ao som
  passo(dt, { acel = [0, 0, 0], grav = [0, -9.81, 0], aberta = 0, encolheu = 0, solta = false, empurra = null }, saiu, bate){
    const n = Math.max(1, Math.ceil(dt / .006)), h = dt / n, z0 = this.z0 + (this.enc = Math.min(encolheu, (this.enc || 0) + dt * 9)), livre = aberta > .38;
    for (const o of this.L){ if (!o.dentro) continue; let boca = livre || o.abriu > 0; if (o.abriu > 0) o.abriu -= dt; for (let k = 0; k < n && o.dentro; k++){ for (let t = 0; t < 3; t++){ o.v[t] = lim(o.v[t] + (grav[t] - acel[t]) * h, -16, 16); o.p[t] += o.v[t] * h; o.a[t] += o.w[t] * h; }
        const hit = (e, lado) => { const f = Math.abs(o.v[e]); if (Math.sign(o.v[e]) === lado){ if (f > 1.2 && bate) bate(o, lim(f / 9, 0, 1)); o.v[e] *= -.16; } return f; };
        if (Math.abs(o.p[0]) + o.m[0] > this.x){ const s = Math.sign(o.p[0]) || 1; o.p[0] = s * Math.max(0, this.x - o.m[0]); hit(0, s); }
        const piso = this.y0 + o.m[1] + (o.tipo !== 'bolsa' && this.L.some((q) => q !== o && q.dentro && q.tipo === 'bolsa' && Math.abs(q.p[0] - o.p[0]) < q.m[0] + o.m[0] && Math.abs(q.p[2] - o.p[2]) < q.m[2]) ? .29 : 0); if (o.p[1] < piso){ o.p[1] = piso; hit(1, -1); const c = Math.exp(-h * 7); o.v[0] *= c; o.v[2] *= c; for (let t = 0; t < 3; t++) o.w[t] *= Math.exp(-h * 9); }
        if (!boca && o.p[1] + o.m[1] > this.y1){ o.p[1] = Math.max(piso, this.y1 - o.m[1]); hit(1, 1); } if (o.p[2] + o.m[2] > this.z1){ o.p[2] = this.z1 - o.m[2]; hit(2, 1); }
        // sem trinco, a própria carga empurra a tampa e abre caminho
        if (!boca && solta && o.p[2] - o.m[2] < z0 && o.v[2] < -2.2){ boca = true; o.abriu = .5; if (empurra) empurra(-o.v[2], o.massa); if (bate) bate(o, lim(-o.v[2] / 9, 0, 1)); }
        if (o.p[2] - o.m[2] < z0){ const passa = boca && o.p[1] - o.m[1] > this.sol - .05; if (!passa){ o.p[2] = z0 + o.m[2]; const f = Math.abs(o.v[2]); if (boca && o.v[2] < -1.3){ o.v[1] += f * .62; o.v[2] *= .55; o.w[0] -= f * 1.2; o.p[2] = z0 + o.m[2] + .001; o.gira = 1; } else hit(2, -1); } }
        // passou da soleira, ou o carro virou com a tampa aberta
        if (boca && (o.p[2] < z0 - .02 || o.p[1] > this.y1 + .12)){ o.dentro = false; o.w = [o.w[0] - 1 - this.rnd() * 2, (this.rnd() - .5) * 3, (this.rnd() - .5) * 3]; saiu(o); } } } }
}
