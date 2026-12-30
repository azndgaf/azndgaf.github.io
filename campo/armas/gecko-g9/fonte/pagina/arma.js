// O corpo e o jeito da V9: tempo, movimento, trava, estojos, fumaça. Medidas em mm, tempo em s. Serve à página e ao vídeo.
import * as T from 'three';
export const ESTADOS = { nova_na_caixa: { nome: 'Nova na Caixa', trava: 0, ap: [0, 0], solto: 0 }, seminova: { nome: 'Seminova', trava: 0, ap: [0, 0], solto: 0 }, usada: { nome: 'Usada', trava: .001, ap: [2, 3], solto: .2 }, bem_usada: { nome: 'Bem Usada', trava: .015, ap: [3, 5], solto: .55 }, velharia: { nome: 'Velharia', trava: .08, ap: [4, 7], solto: 1 } };
const CURSO = 36, PRESO = 11.5, PENTE = 15, CHAO = -172, EIXO = new T.Vector3(.375, 0, .927), PUNHO = new T.Vector3(-50, 0, -45), lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mist = (a, b, t) => a + (b - a) * t, sv = x => { x = lim(x); return x * x * (3 - 2 * x); }, sino = x => x <= 0 || x >= 1 ? 0 : Math.sin(Math.PI * x) ** 1.3;
export function semente(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// caminho por pontos [tempo, valor], com saída e chegada macias
const trilho = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t < k[i][0]) { const u = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]); return mist(k[i - 1][1], k[i][1], k[i][2] ? k[i][2](u) : sv(u)); } return k[k.length - 1][1]; };
const cai = u => u * u, freia = u => 1 - (1 - u) * (1 - u);
// Jeitos de destravar. f(u) devolve: s ferrolho, x y z empurrão, gx rolar, gy bico (+ desce), gz virar, p pente, c estojo mexe. A pistola tem seis; o último é só dela.
export const GESTOS = [
  { id: 'puxa', d: .42, bate: [.30, .66], f: u => ({ s: trilho([[0, 0], [.30, 13], [.42, 13], [.66, -1.5, cai], [1, 0]], u), x: -5 * sino(u * 1.4) + 4 * sino((u - .6) * 3), gy: -.05 * sino(u), gx: .10 * sino(u), c: sino(u) }) },
  { id: 'palma', d: .34, bate: [.28], f: u => ({ s: trilho([[0, 0], [.22, 0], [.30, -4, cai], [.5, 1.4], [1, 0]], u), x: trilho([[0, 0], [.22, -3], [.32, 9, freia], [1, 0]], u), gy: trilho([[0, 0], [.32, .07, freia], [1, 0]], u), c: .5 * sino((u - .2) * 2) }) },
  { id: 'fundo', d: .40, bate: [.34], pente: true, f: u => ({ p: trilho([[0, 0], [.2, 3.2], [.34, -.4, cai], [.5, 0]], u), z: trilho([[0, 0], [.2, -4], [.36, 9, freia], [1, 0]], u), gy: -.10 * sino((u - .25) * 1.5), s: 1.6 * sino((u - .3) * 2.4), c: .7 * sino((u - .3) * 2) }) },
  { id: 'sacode', d: .58, bate: [.36, .58, .78], f: u => ({ gx: trilho([[0, 0], [.26, 1.15], [.80, 1.15], [1, 0]], u), z: 6 * Math.sin(u * 34) * sv((u - .22) * 8) * sv((.88 - u) * 8), y: 4 * Math.sin(u * 34 + 1) * sv((u - .22) * 8) * sv((.88 - u) * 8), s: 1.2 * Math.sin(u * 34) * sv((u - .22) * 8) * sv((.88 - u) * 8), c: Math.sin(u * 34) * sino(u) }) },
  { id: 'olha', d: .62, bate: [.52], f: u => ({ gx: .62 * trilho([[0, 0], [.34, 1], [.72, 1], [1, 0]], u), gz: .26 * trilho([[0, 0], [.34, 1], [.72, 1], [1, 0]], u), gy: -.16 * trilho([[0, 0], [.34, 1], [.72, 1], [1, 0]], u), s: 5 * sino((u - .40) * 3), c: .6 * sino((u - .4) * 3) }) },
  { id: 'patada', d: .50, bate: [.40, .64], f: u => ({ gy: trilho([[0, 0], [.26, -.20], [.42, .34, cai], [.6, .28], [1, 0]], u), z: trilho([[0, 0], [.26, 9], [.42, -12, cai], [1, 0]], u), s: trilho([[0, 0], [.28, 0], [.42, 16, cai], [.52, 15], [.64, -1.5, cai], [1, 0]], u), x: trilho([[0, 0], [.42, 8, cai], [1, 0]], u), c: sino((u - .2) * 1.4) }) }];
export class V9 {
  constructor(cena, malha, som, { rnd = semente(40918) } = {}) {
    this.som = som; this.rnd = rnd; this.cena = cena; this.t = 0; this.lento = false; this.estado = 'nova_na_caixa';
    this.raiz = new T.Group(); this.raiz.rotation.x = -Math.PI / 2; cena.add(this.raiz); this.arma = new T.Group(); this.raiz.add(this.arma); // de z para cima (ateliê) para y para cima (cena)
    this.pele = new T.MeshPhysicalMaterial({ metalness: 1, roughness: 1 }); this.ppente = new T.MeshPhysicalMaterial({ metalness: 1, roughness: 1 }); this.pfita = new T.MeshStandardMaterial({ metalness: 1, roughness: 1 }); this.p = {}; this.geo = {};
    for (const n in malha) {
      const m = malha[n], bin = s => { const a = atob(s), u = new Uint8Array(a.length); for (let i = 0; i < a.length; i++) u[i] = a.charCodeAt(i); return u.buffer; }, vb = bin(m.v), b = new T.InterleavedBuffer(new Int16Array(vb), 14), q = new T.InterleavedBuffer(new Uint16Array(vb), 14), g = this.geo[n] = new T.BufferGeometry();
      g.setAttribute('position', new T.InterleavedBufferAttribute(b, 3, 0, true)); g.setAttribute('normal', new T.InterleavedBufferAttribute(b, 3, 4, true)); g.setAttribute('tangent', new T.InterleavedBufferAttribute(b, 4, 8, true)); g.setAttribute('uv', new T.InterleavedBufferAttribute(q, 2, 12, true)); g.setIndex(new T.BufferAttribute(new Uint16Array(bin(m.i)), 1));
      const o = new T.Mesh(g, n === 'fita' ? this.pfita : n === 'carregador' ? this.ppente : this.pele); o.position.fromArray(m.c); o.scale.setScalar(m.e); o.castShadow = o.receiveShadow = true; const h = new T.Group(); h.add(o); this.p[n] = h; h.name = n;
    }
    this.move = new T.Group(); ['ferrolho', 'mira_tras', 'mira_frente'].forEach(n => this.move.add(this.p[n])); this.pente = new T.Group(); this.bala = new T.Group(); this.bala.add(this.p.latao, this.p.ponta); this.bala.position.set(-31, 0, -3.4); this.bala.rotation.y = -.05; this.pente.add(this.p.carregador, this.bala);
    this.pivo = new T.Group(); this.pivo.position.set(4, 0, -20); this.p.gatilho.position.set(-4, 0, 20); this.pivo.add(this.p.gatilho); this.preso = this.p.estojo; this.preso.visible = false; this.p.fita.visible = false;
    this.arma.add(this.move, this.pente, this.pivo, this.preso); ['cano', 'haste', 'corpo', 'retem', 'botao', 'desmonte', 'pinos', 'fita'].forEach(n => this.arma.add(this.p[n]));
    const alma = new T.Mesh(new T.CircleGeometry(5.1, 40), new T.MeshBasicMaterial({ color: 0x030303 })); alma.rotation.y = Math.PI / 2; alma.position.set(98.4, 0, 3.4); this.p.cano.add(alma); this.soltos = []; this.fum = []; this.filaT = []; this.gestos = []; this.mola = { a: 0, v: 0, x: 0, vx: 0, r: 0, vr: 0 }; this.reinicia(); this.efeitos();
  }
  reinicia() { this.balas = PENTE; this.camara = true; this.modo = 'pronta'; this.tiros = 0; this.desde = 9; this.tFer = null; this.tRec = null; this.gat = 0; this.cx = { a: 1.2, j: 0 }; this.gestos = []; this.filaT = []; this.ultimo = -1; this.apertos = 0; this.preso.visible = false; this.bala.visible = true; this.pente.visible = true; this.fila = false; this.sFixo = 0; this.primeira = true; this.solta = null; this.vez = 3 + Math.floor(this.rnd() * 3); this.tFogo = undefined; this.s = 0; }
  efeitos() {
    const tela = (l, f) => { const c = document.createElement('canvas'); c.width = c.height = l; f(c.getContext('2d'), l); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t; }, r = semente(7);
    this.tFum = tela(128, (x, l) => { for (let i = 0; i < 46; i++) { const a = r() * 6.28, d = r() ** .7 * 34, R = 10 + r() * 20, X = 64 + Math.cos(a) * d, Y = 64 + Math.sin(a) * d, g = x.createRadialGradient(X, Y, 0, X, Y, R); g.addColorStop(0, 'rgba(255,255,255,.085)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, l, l); } });
    const clarao = tela(256, (x, l) => { x.translate(128, 128); x.globalCompositeOperation = 'lighter'; for (let i = 0; i < 15; i++) { x.save(); x.rotate(i / 15 * 6.28 + r() * .4); const L = 46 + r() * 70, g = x.createLinearGradient(0, 0, L, 0); g.addColorStop(0, 'rgba(255,214,150,.55)'); g.addColorStop(.4, 'rgba(255,140,50,.25)'); g.addColorStop(1, 'rgba(255,90,20,0)'); x.fillStyle = g; x.beginPath(); x.moveTo(0, -9); x.quadraticCurveTo(L * .5, -7, L, 0); x.quadraticCurveTo(L * .5, 7, 0, 9); x.fill(); x.restore(); } const g = x.createRadialGradient(0, 0, 0, 0, 0, 60); g.addColorStop(0, 'rgba(255,250,230,1)'); g.addColorStop(.3, 'rgba(255,190,100,.6)'); g.addColorStop(1, 'rgba(255,120,30,0)'); x.fillStyle = g; x.fillRect(-128, -128, 256, 256); });
    this.fogo = new T.Sprite(new T.SpriteMaterial({ map: clarao, blending: T.AdditiveBlending, depthWrite: false, transparent: true, toneMapped: false })); this.fogo.visible = false; this.cena.add(this.fogo); this.luz = new T.PointLight(0xffa860, 0, 700, 1.4); this.cena.add(this.luz);
  }
  mundo(x, y, z, pai = this.arma) { this.raiz.updateMatrixWorld(true); return pai.localToWorld(new T.Vector3(x, y, z)); }
  direcao(x, y, z) { return new T.Vector3(x, y, z).transformDirection(this.arma.matrixWorld); }
  toca(n, v = 1, tom = 1, quando = 0) { this.som && this.som(n, v, tom, quando); }
  depois(dt, f) { this.filaT.push({ t: this.t + dt, f }); }
  // ---- botões
  aperta() {
    if (this.modo === 'presa') return this.destrava(); if (this.modo === 'soltando') { this.fila = true; return; }
    if (this.modo === 'recarga') return; if (this.modo === 'aberta' || !this.camara) { this.gat = this.t; this.toca('seco', .5, 1.1); return; }
    if (this.tFer !== null && this.t - this.tFer < .13) { this.fila = true; return; } this.atira();
  }
  atira() {
    const E = ESTADOS[this.estado], n = 1 + Math.floor(this.rnd() * 5); this.tiros++; this.desde++; this.gat = this.t; this.tFer = this.t + .012; this.tTiro = this.t; this.camara = false; const tom = .97 + this.rnd() * .06;
    this.toca('tiro' + n, 1, tom); this.toca('eco', .16, 1); if (E.solto) this.toca('fecha', .22 * E.solto, 1.25 + this.rnd() * .2, .05);
    let trava = this.rnd() < E.trava; if (this.estado === 'velharia' && this.primeira && this.tiros >= this.vez) trava = true; if (this.tiros < 2 || this.desde < 2 || this.balas < 1) trava = false; if (this.forca !== undefined) { trava = this.forca; this.forca = undefined; } // nunca no primeiro, nunca duas seguidas
    this.vaiTravar = trava; this.jogou = false; this.mola.v += 5.2; this.mola.vx -= 330; this.mola.vr += (this.rnd() - .5) * 2.6; this.fogo.material.rotation = this.rnd() * 6; this.tFogo = this.t; const k = this.mundo(108, 0, 4), d = this.direcao(1, 0, 0);
    for (let i = 0; i < 18; i++) { const q = this.rnd(); this.fuma(k, d.clone().multiplyScalar(40 + 1150 * q * q), 7 + 16 * q + this.rnd() * 5, .35 + this.rnd() * .7, .19); }
    for (let i = 0; i < 16; i++) this.depois(.09 + i * .035, () => this.fuma(this.mundo(100, 0, 5), this.direcao(1, 0, 0).multiplyScalar(26 * (1 - i / 16)), 4.5 + this.rnd() * 3, .7 + this.rnd() * .5, .17 * (1 - i / 20), .18)); // fio que sobe do cano
  }
  fuma(p, v, tam, vida, op, esp = 1) { const s = new T.Sprite(new T.SpriteMaterial({ map: this.tFum, transparent: true, depthWrite: false, color: 0xdfe2e6, opacity: 0, rotation: this.rnd() * 6 })); s.position.copy(p); this.cena.add(s); this.fum.push({ s, v: v.add(new T.Vector3((this.rnd() - .5) * 60 * esp, (this.rnd() - .4) * 60 * esp, (this.rnd() - .5) * 60 * esp)), tam, vida, op, n: this.t, g: (this.rnd() - .5) * 2 }); }
  destrava() {
    this.apertos++; let g; do g = Math.floor(this.rnd() * GESTOS.length); while (g === this.ultimo); this.ultimo = g; const G = GESTOS[g], fim = this.apertos >= this.preciso; this.gestos.push({ G, t: this.t, sinal: this.rnd() < .5 ? .85 : 1.1 }); this.gat = this.t;
    this.toca('seco', .7, .9 + this.rnd() * .25); G.bate.forEach((b, i) => this.toca(G.pente && !i ? 'entra' : 'preso' + (1 + Math.floor(this.rnd() * 3)), .55 + this.rnd() * .25, .88 + this.rnd() * .24, b * G.d));
    this.depois(G.bate[0] * G.d, () => { this.cx.j += (this.rnd() - .5) * .22; this.cx.a = lim(this.cx.a + (this.rnd() - .5) * .22, .9, 1.55); });
    if (fim) { this.modo = 'soltando'; this.depois(G.bate[0] * G.d * .9, () => { this.solta = { t: this.t, de: this.s }; this.toca('soltou', 1, 1); this.toca('fecha', .9, 1.02, .07); this.depois(.03, () => { this.preso.visible = false; this.joga(1.1); }); this.depois(.115, () => { this.solta = null; this.sFixo = 0; this.camara = this.balas > 0; if (this.camara) this.balas--; this.modo = 'pronta'; this.mola.v -= 1.2; this.avisa && this.avisa('solta'); }); }); }
    this.avisa && this.avisa('aperto', this.apertos);
  }
  joga(f = 1) { // estojo sai pela janela, para a direita e um pouco para trás
    const o = new T.Mesh(this.geo.estojo, this.pele), g = new T.Group(); o.position.copy(this.p.estojo.children[0].position); o.scale.copy(this.p.estojo.children[0].scale); o.castShadow = o.receiveShadow = true; g.add(o); g.position.copy(this.mundo(-2, -9, 9)); this.arma.getWorldQuaternion(g.quaternion); this.cena.add(g); const r = this.rnd, v = this.direcao(-.22 - r() * .2, -.78, .62).multiplyScalar((520 + r() * 230) * f);
    this.soltos.push({ g, v, w: this.direcao(.4 - r() * .8, 1.2 - r() * .4, .9).multiplyScalar(26 + r() * 18), raio: 4.9, meio: 9.5, quica: .46, som: 'tilinta', n: this.t }); this.poda('tilinta', 40);
    for (let i = 0; i < 4; i++) this.fuma(this.mundo(-2, -6, 9), this.direcao(-.1, -.5, .8).multiplyScalar(30 + r() * 90), 5 + r() * 5, .5 + r() * .6, .20);
  }
  poda(som, max) { const l = this.soltos.filter(o => o.som === som); if (l.length > max) { const v = l[0]; this.cena.remove(v.g); this.soltos.splice(this.soltos.indexOf(v), 1); } }
  recarrega() {
    if (this.modo === 'recarga' || this.modo === 'presa' || this.modo === 'soltando' || (this.balas === PENTE && this.camara)) return false; const aberta = this.modo === 'aberta'; this.modo = 'recarga'; this.tRec = this.t; this.recAberta = aberta; this.sai = false; this.entrou = false;
    this.depois(.20, () => { this.toca('sai', .9); }); this.depois(.305, () => { const g = this.pente.clone(true); g.traverse(o => { if (o.isMesh) o.castShadow = true; }); const w = new T.Group(); this.raiz.updateMatrixWorld(true); const c = this.mundo(-58, 0, -58, this.pente); w.position.copy(c); this.arma.getWorldQuaternion(w.quaternion); g.position.set(58, 0, 58); g.rotation.set(0, 0, 0); w.add(g); this.cena.add(w); const v = this.direcao(-.375, 0, -.927).multiplyScalar(1500).add(this.direcao(1, .12, 0).multiplyScalar(880)); this.soltos.push({ g: w, v, w: this.direcao(.2, -1.4, .5).multiplyScalar(1.6), raio: 12.6, meio: 46, eixo: EIXO, caixa: true, quica: .22, som: 'pente', n: this.t, passa: .1 }); this.poda('pente', 2); this.pente.visible = false; this.sai = true; });
    this.depois(.80, () => { this.pente.visible = true; this.bala.visible = true; }); this.depois(1.10, () => { this.toca('entra', 1); this.mola.v += 1.1; this.entrou = true; this.balas = PENTE; });
    const fim = aberta ? 1.75 : 1.5; if (aberta) this.depois(1.40, () => { this.toca('fecha', 1); this.solta = { t: this.t, de: CURSO - 2, d: .055 }; this.depois(.055, () => { this.solta = null; this.sFixo = 0; this.camara = true; this.balas--; this.mola.v -= 1.6; this.mola.vx += 90; }); }); this.depois(fim, () => { this.modo = 'pronta'; this.tRec = null; this.avisa && this.avisa('cheia'); }); return true;
  }
  // ---- um passo do relógio; dt já vem com a câmera lenta
  passo(dt) {
    this.t += dt; const t = this.t; let i; while ((i = this.filaT.findIndex(e => e.t <= t)) >= 0) { const e = this.filaT.splice(i, 1)[0]; e.f(); }
    let s = this.sFixo; // ferrolho: vai em 34 ms, volta em 46
    if (this.tFer !== null) { const u = t - this.tFer; if (u >= 0) { const top = this.vaiTravar ? CURSO : CURSO; s = u < .034 ? top * freia(u / .034) : top;
      if (u > .026 && !this.jogou && !this.vaiTravar) { this.jogou = true; this.joga(); }
      if (u >= .040) { const w = (u - .040) / .046; if (this.vaiTravar) { this.preso.visible = true; s = mist(CURSO, PRESO, cai(lim(w * 1.4))); if (w * 1.4 >= 1) { this.tFer = null; this.sFixo = PRESO; this.modo = 'presa'; this.primeira = false; this.desde = 0; this.apertos = 0; const [a, b] = ESTADOS[this.estado].ap; this.preciso = Math.max(2, a + Math.floor(this.rnd() * (b - a + 1))); this.cx = { a: 1.22, j: 0 }; this.mola.v += .8; this.toca('preso1', .9, .9); this.fila = false; this.avisa && this.avisa('presa'); } }
        else if (this.balas < 1) { s = mist(CURSO, CURSO - 2, sv(w * 2)); if (w > .5) { this.tFer = null; this.sFixo = CURSO - 2; this.modo = 'aberta'; this.bala.visible = false; this.toca('preso2', .5, 1.2); this.avisa && this.avisa('aberta'); } }
        else { s = CURSO * (1 - cai(lim(w))); if (w >= 1) { this.tFer = null; this.sFixo = 0; s = 0; this.balas--; this.camara = true; this.mola.v -= 1.5; this.avisa && this.avisa('tiro'); } } } } }
    if (this.solta) { const u = (t - this.solta.t); s = this.solta.d ? this.solta.de * (1 - cai(lim(u / this.solta.d))) : u < .045 ? mist(this.solta.de, CURSO - 4, freia(u / .045)) : (CURSO - 4) * (1 - cai(lim((u - .05) / .06))); }
    const a = { s: 0, x: 0, y: 0, z: 0, gx: 0, gy: 0, gz: 0, p: 0, c: 0 }; this.gestos = this.gestos.filter(g => t - g.t < g.G.d); for (const g of this.gestos) { const r = g.G.f((t - g.t) / g.G.d); for (const k in r) a[k] += r[k] * g.sinal; } if (!this.solta && this.modo !== 'pronta') s = lim(s + a.s, 0, CURSO); s = this.s = s;
    // molas do coice: sobe rápido, volta devagar
    const m = this.mola, q = Math.max(1, Math.ceil(dt / .002)), h = dt / q; for (let j = 0; j < q; j++) { m.v += (-170 * m.a - 17 * m.v) * h; m.a += m.v * h; m.vx += (-300 * m.x - 24 * m.vx) * h; m.x += m.vx * h; m.vr += (-190 * m.r - 15 * m.vr) * h; m.r += m.vr * h; }
    let rx = 0, ry = 0, rz = 0, zz = 0; if (this.tRec !== null) { const u = t - this.tRec, f = this.recAberta ? 1.75 : 1.5, k = sv(u / .22) * (1 - sv((u - f + .32) / .32)); rx = .34 * k; ry = -.20 * k; rz = .10 * k; zz = 46 * k + 7 * sino((u - 1.08) / .16); }
    this.arma.rotation.set(m.r + a.gx + rx, -m.a + a.gy + ry, a.gz + rz, 'XYZ'); const P = PUNHO.clone().applyEuler(this.arma.rotation); this.arma.position.set(PUNHO.x - P.x + m.x + a.x, -P.y + a.y, PUNHO.z - P.z + a.z + zz); // gira em torno do punho
    this.move.position.x = -s; const c = lim(s / 5); this.p.cano.position.set(-1.6 * c, 0, -.9 * c); this.p.cano.rotation.y = -.012 * c; const ab = this.modo === 'aberta' || (this.modo === 'recarga' && s > 20); this.p.retem.position.z += ((ab ? 1.4 : 0) - this.p.retem.position.z) * lim(dt * 60);
    const g = t - this.gat; this.pivo.rotation.y = g < .2 && this.t > .2 ? .20 * (g < .02 ? g / .02 : 1 - sv((g - .07) / .13)) : 0; let pp = a.p; if (this.tRec !== null) { const u = t - this.tRec; this.p.botao.position.y = -1.5 * sino((u - .12) / .22); if (!this.sai && u > .2) pp = 300 * (u - .2) + 6200 * (u - .2) ** 2; if (this.sai) pp = u < 1.10 ? trilho([[.78, 124], [1.02, 16], [1.10, -.6, cai]], u) : trilho([[1.10, -.6], [1.16, 0]], u); }
    this.pente.position.set(-EIXO.x * pp, 0, -EIXO.z * pp); this.bala.position.z = -3.4 + (s > 20 || this.modo === 'presa' ? 0 : -1.0);
    if (this.preso.visible) { this.preso.position.set(-3.2 - (s - PRESO) * .22 + a.c * .8, -1.6 + this.cx.j * 3, 12.6 + a.c * .9); this.preso.rotation.set(-.42 + this.cx.j + a.c * .16, -this.cx.a + a.c * .12, 0, 'XYZ'); }
    const tf = this.tFogo === undefined ? 9 : t - this.tFogo, ff = this.lento ? .012 : .030, br = tf < ff ? 1 - tf / (ff * 1.13) : 0; this.fogo.visible = br > 0; if (br) { this.fogo.position.copy(this.mundo(112, 0, 4)); this.fogo.scale.setScalar(56 + 46 * tf / ff); this.fogo.material.opacity = br; } this.luz.intensity = 90000 * br; if (br) this.luz.position.copy(this.mundo(122, 0, 10));
    this.fisica(dt); this.fum = this.fum.filter(f => { const u = (t - f.n) / f.vida; if (u >= 1) { this.cena.remove(f.s); f.s.material.dispose(); return false; } const k = Math.exp(-dt * 5.5); f.v.multiplyScalar(k); f.v.y += 190 * dt; f.s.position.addScaledVector(f.v, dt); f.s.scale.setScalar(f.tam * (1 + 4.2 * freia(u))); f.s.material.opacity = f.op * lim(u * 14) * (1 - u) ** 1.6; f.s.material.rotation += f.g * dt; return true; });
    if (this.modo === 'pronta' && this.fila && this.tFer === null) { this.fila = false; if (this.camara) this.atira(); }
  }
  fisica(dt) {
    const eixo = new T.Vector3(), up = new T.Vector3(0, 1, 0), q = new T.Quaternion();
    for (const o of this.soltos) {
      if (o.dorme) continue; let r = dt; while (r > 1e-6) {
        const h = Math.min(r, .004); r -= h; o.v.y -= 9810 * h * (o.passa && this.t - o.n < .03 ? .3 : 1); o.g.position.addScaledVector(o.v, h); const w = o.w.length(); if (w > 1e-4) { q.setFromAxisAngle(eixo.copy(o.w).divideScalar(w), w * h); o.g.quaternion.premultiply(q); }
        eixo.copy(o.eixo || new T.Vector3(1, 0, 0)).applyQuaternion(o.g.quaternion); const sy = Math.abs(eixo.y), lat = o.caixa ? new T.Vector3(0, 1, 0).applyQuaternion(o.g.quaternion) : null, alt = lat ? sy * 48 + Math.abs(lat.y) * 11 + Math.abs(lat.clone().cross(eixo).y) * 21 : sy * o.meio + Math.sqrt(1 - sy * sy) * o.raio, fundo = CHAO + alt;
        if (o.g.position.y < fundo) { const vy = -o.v.y; o.g.position.y = fundo; if (vy > 60) { this.toca(o.som, lim(vy / 1700, .06, .8), .92 + this.rnd() * .2); } o.v.y = vy > 90 ? vy * o.quica : 0; const at = vy > 90 ? .72 : Math.exp(-h * (o.caixa ? 6.5 : 5)); o.v.x *= at; o.v.z *= at;
          const tq = new T.Vector3().crossVectors(eixo, up).multiplyScalar(-Math.sign(eixo.y || 1)); if (vy > 90) { o.w.multiplyScalar(.55).addScaledVector(tq, -sy * vy * .02).add(new T.Vector3((this.rnd() - .5) * 7, (this.rnd() - .5) * 14, (this.rnd() - .5) * 7)); } else { // deitado: rola e para
            o.w.multiplyScalar(Math.exp(-h * 7)); const alvo = eixo.clone().setY(0).normalize(); q.setFromUnitVectors(eixo, alvo); const k = 1 - Math.exp(-h * 22), id = new T.Quaternion(); id.slerp(q, k); o.g.quaternion.premultiply(id); if (lat) { q.setFromUnitVectors(lat, new T.Vector3(0, Math.sign(lat.y || 1), 0)); id.identity().slerp(q, 1 - Math.exp(-h * 16)); o.g.quaternion.premultiply(id); } if (o.v.length() < 5 && sy < .02 && (!lat || Math.abs(lat.y) > .999) && o.w.length() < .4) { o.dorme = true; break; } } }
      }
    }
  }
}
export { CHAO, PENTE };
