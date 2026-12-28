// Contas de corpo rígido, sem biblioteca. Eixos do jogo: +X frente, +Y cima, +Z direita (mão direita). Unidades SI.
export const G = 9.81, GRAU = Math.PI / 180, KMH = 1 / 3.6;
export const lim = (v, a, b) => v < a ? a : v > b ? b : v;
export const mistura = (a, b, t) => a + (b - a) * t;
export const suave = (a, b, x) => { const t = lim((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
export const volta = (a) => Math.atan2(Math.sin(a), Math.cos(a));
// ruído suave e repetível (não usa Math.random: o mesmo comando dá sempre o mesmo resultado)
const sem = (i, j) => { let n = Math.imul(i, 374761393) + Math.imul(j, 668265263); n = Math.imul(n ^ (n >>> 13), 1274126177); return ((n ^ (n >>> 16)) >>> 0) / 4294967295 * 2 - 1; };
export function ruido(x, z){ const i = Math.floor(x), j = Math.floor(z), u = x - i, v = z - j, a = u * u * (3 - 2 * u), b = v * v * (3 - 2 * v); const p = sem(i, j), q = sem(i + 1, j), r = sem(i, j + 1), s = sem(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; }
export function sorteio(semente = 1){ let s = semente >>> 0 || 1; return () => { s ^= s << 13; s >>>= 0; s ^= s >>> 17; s ^= s << 5; s >>>= 0; return s / 4294967296; }; }

// Corpo rígido. (x, y, z) é o CENTRO DE MASSA. Matriz r: coluna 0 = frente, 1 = cima, 2 = direita.
export class Corpo {
  constructor(m, Ix, Iy, Iz){
    this.m = m; this.im = 1 / m; this.Ix = Ix; this.Iy = Iy; this.Iz = Iz; this.x = this.y = this.z = 0; this.qx = this.qy = this.qz = 0; this.qw = 1;
    this.vx = this.vy = this.vz = 0; this.wx = this.wy = this.wz = 0; this.r00 = this.r11 = this.r22 = 1; this.r01 = this.r02 = this.r10 = this.r12 = this.r20 = this.r21 = 0;
  }
  matriz(){
    const { qx: x, qy: y, qz: z, qw: w } = this; this.r00 = 1 - 2 * (y * y + z * z); this.r01 = 2 * (x * y - w * z); this.r02 = 2 * (x * z + w * y);
    this.r10 = 2 * (x * y + w * z); this.r11 = 1 - 2 * (x * x + z * z); this.r12 = 2 * (y * z - w * x); this.r20 = 2 * (x * z - w * y); this.r21 = 2 * (y * z + w * x); this.r22 = 1 - 2 * (x * x + y * y);
  }
  yaw(y){ this.qx = this.qz = 0; this.qy = Math.sin(y / 2); this.qw = Math.cos(y / 2); this.matriz(); }
  get rumo(){ return Math.atan2(-this.r20, this.r00); }
  // impulso (N·s) num ponto dado pela distância ao centro de massa
  impulso(jx, jy, jz, rx, ry, rz){ this.vx += jx * this.im; this.vy += jy * this.im; this.vz += jz * this.im; this.torcao(ry * jz - rz * jy, rz * jx - rx * jz, rx * jy - ry * jx); }
  // impulso angular (N·m·s) em eixos do mundo
  torcao(tx, ty, tz){
    const a = (this.r00 * tx + this.r10 * ty + this.r20 * tz) / this.Ix, b = (this.r01 * tx + this.r11 * ty + this.r21 * tz) / this.Iy, c = (this.r02 * tx + this.r12 * ty + this.r22 * tz) / this.Iz;
    this.wx += this.r00 * a + this.r01 * b + this.r02 * c; this.wy += this.r10 * a + this.r11 * b + this.r12 * c; this.wz += this.r20 * a + this.r21 * b + this.r22 * c;
  }
  // inverso da massa sentida num ponto, na direção n
  invMassa(nx, ny, nz, rx, ry, rz){
    const cx = ry * nz - rz * ny, cy = rz * nx - rx * nz, cz = rx * ny - ry * nx, a = this.r00 * cx + this.r10 * cy + this.r20 * cz, b = this.r01 * cx + this.r11 * cy + this.r21 * cz, c = this.r02 * cx + this.r12 * cy + this.r22 * cz;
    return this.im + a * a / this.Ix + b * b / this.Iy + c * c / this.Iz;
  }
  anda(h){
    this.x += this.vx * h; this.y += this.vy * h; this.z += this.vz * h; const { qx, qy, qz, qw } = this, a = this.wx * h * .5, b = this.wy * h * .5, c = this.wz * h * .5;
    let x = qx + a * qw + b * qz - c * qy, y = qy + b * qw + c * qx - a * qz, z = qz + c * qw + a * qy - b * qx, w = qw - a * qx - b * qy - c * qz; const l = 1 / Math.sqrt(x * x + y * y + z * z + w * w);
    this.qx = x * l; this.qy = y * l; this.qz = z * l; this.qw = w * l; this.matriz();
  }
  energia(){ const a = this.r00 * this.wx + this.r10 * this.wy + this.r20 * this.wz, b = this.r01 * this.wx + this.r11 * this.wy + this.r21 * this.wz, c = this.r02 * this.wx + this.r12 * this.wy + this.r22 * this.wz; return .5 * this.m * (this.vx ** 2 + this.vy ** 2 + this.vz ** 2) + .5 * (this.Ix * a * a + this.Iy * b * b + this.Iz * c * c); }
  valido(){ return Number.isFinite(this.x + this.y + this.z + this.qx + this.qy + this.qz + this.qw + this.vx + this.vy + this.vz + this.wx + this.wy + this.wz); }
}
