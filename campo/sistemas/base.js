// Peças comuns dos sistemas: sorteio por semente, contas curtas e a grade de vizinhos.
// Módulo puro: sem Three.js, sem DOM, sem Math.random. A mesma semente dá sempre a mesma cidade.
export const lim = (v, a, b) => v < a ? a : v > b ? b : v;
export const mix = (a, b, t) => a + (b - a) * t;
export const dist2 = (ax, az, bx, bz) => (ax - bx) * (ax - bx) + (az - bz) * (az - bz);

export function criaSorte(semente = 1){
  let s = (Number(semente) * 2654435761) | 0;
  const r = () => { s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  r.entre = (a, b) => a + (b - a) * r();
  r.int = (a, b) => a + Math.floor(r() * (b - a + 1));
  r.chance = (p) => r() < p;
  r.um = (l) => l[Math.floor(r() * l.length)];
  // pares [valor, peso]
  r.peso = (l) => { let t = 0; for (const [, w] of l) t += w; let x = r() * t; for (const [v, w] of l) if ((x -= w) <= 0) return v; return l[l.length - 1][0]; };
  r.estado = () => s; r.poe = (v) => { s = v | 0; };
  return r;
}

// Grade de vizinhos em lista encadeada: refeita a cada quadro sem criar objeto.
export class Grade {
  constructor({ x0 = -400, z0 = -300, x1 = 1000, z1 = 300, lado = 10, max = 512 } = {}){
    this.x0 = x0; this.z0 = z0; this.lado = lado; this.nx = Math.ceil((x1 - x0) / lado); this.nz = Math.ceil((z1 - z0) / lado);
    this.cab = new Int32Array(this.nx * this.nz).fill(-1); this.prox = new Int32Array(max);
  }
  casa(x, z){ return lim(Math.floor((x - this.x0) / this.lado), 0, this.nx - 1) + lim(Math.floor((z - this.z0) / this.lado), 0, this.nz - 1) * this.nx; }
  monta(l){ if (this.prox.length < l.length) this.prox = new Int32Array(l.length * 2); this.cab.fill(-1); for (let i = 0; i < l.length; i++){ const p = l[i], c = this.casa(p.x, p.z); this.prox[i] = this.cab[c]; this.cab[c] = i; } }
  // chama f(i) para quem está nas casas que tocam o círculo (a conta exata da distância é de quem chama); f devolve true para parar
  perto(x, z, r, f){
    const L = this.lado, a = lim(Math.floor((x - r - this.x0) / L), 0, this.nx - 1), b = lim(Math.floor((x + r - this.x0) / L), 0, this.nx - 1), c = lim(Math.floor((z - r - this.z0) / L), 0, this.nz - 1), d = lim(Math.floor((z + r - this.z0) / L), 0, this.nz - 1);
    for (let k = c; k <= d; k++) for (let i = a; i <= b; i++) for (let j = this.cab[i + k * this.nx]; j >= 0; j = this.prox[j]) if (f(j) === true) return;
  }
}

// Fila de acontecimentos: cada sistema põe, o jogo lê e esvazia uma vez por quadro. Tem teto para nunca crescer sem ninguém lendo.
export function criaFila(max = 400){ let l = []; return { poe(e){ if (l.length < max) l.push(e); }, le(){ const a = l; l = []; return a; }, get n(){ return l.length; } }; }

// Placa de jogo: três letras, dois números, letra, número. O padrão brasileiro é outro (ABC1D23), então nunca coincide com a de um carro real.
const LET = 'ABCDEFGHJKLMNPRSTUVWXYZ';
export const placaDe = (r, final) => r.um(LET) + r.um(LET) + r.um(LET) + r.int(0, 9) + r.int(0, 9) + r.um(LET) + (final === undefined ? r.int(0, 9) : final);

// Luz do dia (0 noite, 1 dia claro) pela hora: serve de padrão; o jogo pode mandar a dele
export const luzDaHora = (h) => lim(Math.min((h - 5.2) / 1.3, (19.1 - h) / 1.3), 0, 1);
