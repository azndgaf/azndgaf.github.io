// o pouco de THREE que a conta da lataria usa, sem a biblioteca de 670 KB
export class Vector3 { constructor(x = 0, y = 0, z = 0){ this.x = x; this.y = y; this.z = z; } fromArray(a, o = 0){ this.x = a[o]; this.y = a[o + 1]; this.z = a[o + 2]; return this; } }
export class Box3 { constructor(){ this.min = new Vector3(Infinity, Infinity, Infinity); this.max = new Vector3(-Infinity, -Infinity, -Infinity); }
  expandByPoint(p){ for (const e of ['x', 'y', 'z']){ if (p[e] < this.min[e]) this.min[e] = p[e]; if (p[e] > this.max[e]) this.max[e] = p[e]; } return this; }
  union(b){ return this.expandByPoint(b.min).expandByPoint(b.max); } }
export class BufferAttribute { constructor(array, itemSize){ this.array = array; this.itemSize = itemSize; } }
export class BufferGeometry { constructor(){ this.attributes = {}; this.index = null; } setAttribute(n, a){ this.attributes[n] = a; return this; } setIndex(i){ this.index = Array.isArray(i) ? { array: i } : i; return this; } }
export const DoubleSide = 2; export class MeshBasicMaterial {}
