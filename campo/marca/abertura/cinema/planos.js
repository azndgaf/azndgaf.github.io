// Os planos da abertura: onde, com que luz, o que se mexe e o único movimento de câmera de cada um. Tempos em segundos do tema, sempre em cima da batida (76 por minuto).
//   cada plano: { id, de, ate, monta() uma vez, entra(), passo(t, dt), cam(u, t) -> { p, a, fov, foco: { d, f } }, sai() }     u = 0 a 1 dentro do plano, t = segundos desde o corte
const lim = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), suave = (a, b, x) => { x = lim((x - a) / (b - a)); return x * x * (3 - 2 * x); }, mix = (a, b, k) => a + (b - a) * k, mixV = (a, b, k) => a.map((v, i) => mix(v, b[i], k));
export const BATE = 60 / 76.02, FORTE = 25.35, batida = (n) => FORTE + n * BATE;      // batida(0) = onde a música entra com tudo
export const TEMPO = { neblina: [0, batida(-24)], barreira: [batida(-24), batida(-17)], padaria: [batida(-17), 17.05], lata: [17.05, FORTE], augusta: [FORTE, batida(5)], volante: [batida(5), batida(10)], vultos: [batida(10), batida(15)], titulo: [batida(15), 45] };
export const QUEDAS = [1.05, 1.05 + 1.5 * BATE];      // quando cada bala solta, contado do título; bate no chão 0,40 s depois
// três aberturas: [modo do tempo, hora] de cada plano. `noite` é o cenário fixo das 21 h com chuva
export const VERSOES = {
  chuva: { neblina: ['neblina', '05:10'], barreira: ['noite'], padaria: ['garoa', '05:08'], augusta: ['noite'], volante: ['noite'], vultos: ['noite'], titulo: ['noite'] },
  seca: { neblina: ['neblina', '05:24'], barreira: ['seca', '22:40'], padaria: ['nublado', '05:06'], augusta: ['seca', '22:40'], volante: ['seca', '22:40'], vultos: ['seca', '22:40'], titulo: ['seca', '22:40'] },
  fimdetarde: { neblina: ['neblina', '05:00'], barreira: ['garoa', '19:16'], padaria: ['garoa', '05:04'], augusta: ['garoa', '19:16'], volante: ['garoa', '19:24'], vultos: ['garoa', '19:24'], titulo: ['garoa', '19:30'] },
};
// altura da Augusta no eixo da pista descendo
const LADEIRA = [[24, 0], [29, -.03], [37, -.41], [45, -.74], [53, -1.06], [61, -1.38], [69, -1.69], [77, -2.03], [85, -2.41], [93, -2.82], [101, -3.26], [109, -3.71], [117, -4.16], [125, -4.67], [133, -5.2]];
const ladeira = (z) => { for (let i = 1; i < LADEIRA.length; i++) if (z < LADEIRA[i][0]){ const a = LADEIRA[i - 1], b = LADEIRA[i]; return a[1] + (b[1] - a[1]) * (z - a[0]) / (b[0] - a[0]); } return -5.2 - .06 * (z - 133); };

export function criaPlanos(op, pecas){
  const { THREE: T, S, life, luz, env, U } = op, grupo = op.grupo, P = [];
  const olha = (p, giro, alt) => [p[0] - Math.sin(giro) * Math.cos(alt) * 10, p[1] + Math.sin(alt) * 10, p[2] - Math.cos(giro) * Math.cos(alt) * 10], no = (G) => (v) => new T.Vector3(...v).applyMatrix4(G.matrixWorld).toArray();
  const novo = (id, o) => { const G = new T.Group(); G.visible = false; grupo.add(G); const [de, ate] = TEMPO[id]; P.push(Object.assign({ id, de, ate, G, monta(){}, entra(){}, passo(){}, sai(){}, zona: null }, o(G, ate - de))); };

  // ---------- a Paulista na neblina, de madrugada. Movimento: desce
  novo('neblina', () => ({
    zona: null, hora: 5.9, neblina: .78, ceuNeblina: [.29, .215, .165],
    cam: (u) => { const p = mixV([-94, 29, -7.4], [-88, 20.5, -6.6], u); return { p, a: [p[0] + 92, p[1] - 16, p[2] + 18], fov: 42, foco: { d: 95, f: 4 } }; } }));

  // ---------- rente ao asfalto, barreira de obra. Movimento: anda de lado
  novo('barreira', (G, dur) => { let b, x; return {
    zona: [[-74, 40, 2.1, 5.9]], gente: [-69.5, -58.5, 1, 6.6], hora: 5.9,
    async monta(){ G.position.set(-60.8, 0, 4); G.rotation.y = -1.35; b = await pecas.barreira(); b.rotation.y = -Math.PI / 2; x = await pecas.pixo('asen', 1.93, .48, -30); x.position.set(0, .568, .135); x.rotation.x = -.104; G.add(b, x); },
    passo(t){ x.escreve(lim((t - .55) / 2.25)); },
    cam: (u) => { const p = [-70, .27, mix(3.62, 2.86, u)]; return { p, a: olha(p, -1.80, .10), fov: 22, foco: { d: 9.6, f: 1.6 } }; } }; });

  // ---------- a padaria abre. Movimento: chega perto
  novo('padaria', (G, dur) => { let pt, x, lz, vp, w; const ABRE = dur - 3 * BATE, H = 2.72; return { entra(){ this.a0 = undefined; }, sai(){ op.portaAnda && op.portaAnda(null, 0); }, zona: [[561, 575, 78, 108]], gente: [570, 576.3, 91.6, 98.4], hora: 5.9, chave: .55,
    async monta(){ G.position.set(576.112, -2.629, 95.4); G.rotation.y = -1.596697; pt = await pecas.porta(4.42, H); x = await pecas.pixo('sao-paulo', 3.2, 1.165); lz = pecas.vazaLuz(); vp = pecas.vapor(); G.add(pt, x, lz, vp); G.updateMatrixWorld(true); w = no(G); },
    passo(t){ const k = lim((t - ABRE) / 2.2), a = .68 * (k < .12 ? k * k / .24 : k - .06) / .94 + (k > 0 && k < 1 ? .006 * Math.sin(t * 34) : 0); pt.sobe(a); op.portaAnda && op.portaAnda(G, a - (this.a0 ?? a)); this.a0 = a; x.position.set(-.34, a + 1.60, -.012); x.escreve(lim((t - .35) / 2.05)); lz.forca(1.25 * suave(0, .6, a)); pt.brilha(a); vp.passo(t, suave(.1, .55, a)); },
    cam: (u) => ({ p: w(mixV([-3.35, .40, 4.95], [-2.75, .46, 4.15], u)), a: w([.62, 1.34, 0]), fov: 48, foco: { d: mix(5.9, 5.1, u), f: 2.8 } }) }; });

  // ---------- o Lampião desce a Augusta. Movimento: segue o carro, que vai abrindo distância
  const V = 6.6, X = 567.2, Z0 = 75; let L = null, guardado = null; const zCarro = (t) => Z0 + V * t, desdeAugusta = (id, t) => t + TEMPO[id][0] - TEMPO.augusta[0], R = Math.PI / 2, m1 = new T.Matrix4(), m2 = new T.Matrix4();
  function pegaCarro(){ if (L) return; const M = life.cars.modelos, k = M.findIndex((m) => m.id === 'renegociado'), serve = (c) => !c.fora && !c.meu && !c.servico && c.type < 3; L = life.vehicles.find((c) => serve(c) && c.model === k) || life.vehicles.find(serve); if (!L) return; guardado = { model: L.model, col: L.col, dirt: L.dirt, age: L.age, len: L.len, x: L.x, z: L.z, dir: L.dir }; life.tomar(L); L.model = k; L.len = M[k].len || L.len; L.col = 0xe0561a; L.dirt = .1; L.age = 0; L.golpes && (L.golpes.length = 0); L.rod4 = [0, 0, 0, 0]; }
  function soltaCarro(){ if (!L) return; const c = L, g = guardado; L = null; Object.assign(c, { model: g.model, col: g.col, dirt: g.dirt, age: g.age, len: g.len, steer: 0, fis: undefined, x: -260, z: 6.4 }); delete c.rod4; try { life.devolver(c, 1); } catch (e){ console.warn('Abertura: carro não voltou ao trânsito', e); } }
  function andaCarro(t, dt){ if (!L) return; const z = zCarro(t), y = ladeira(z), i = Math.atan((ladeira(z + 1.3) - ladeira(z - 1.3)) / 2.6), jogo = .035 * Math.sin(t * 1.15) + .014 * Math.sin(t * 2.7); L.x = X; L.z = z; L.v = V; L.ux = 0; L.uz = 1; L.brake = false; L.steer = jogo; for (let k = 0; k < 4; k++) L.rod4[k] = z / .29;
    L.fis = (L.fis || new T.Matrix4()).makeRotationY(-R).multiply(m1.makeRotationZ(i + .002 * Math.sin(t * 9.3))).multiply(m2.makeRotationX(.0025 * Math.sin(t * 7.1 + 1))).setPosition(X, y + .004 * Math.sin(t * 11.7), z); }
  const zonaCarro = [[X - 1.7, X + 1.9, Z0 - 16, Z0 + 92]];
  novo('augusta', () => ({ hora: 20, chave: .8, zona: zonaCarro, meu: () => L, entra: pegaCarro,
    passo(t, dt){ andaCarro(t, dt); if (L) op.motorista && op.motorista(L, false); },
    cam: (u, t) => { const z = zCarro(t) - mix(8.3, 10.1, suave(0, 1, u)), p = [569.5, ladeira(z) + 1.62, z]; return { p, a: olha(p, 3.10, -.045), fov: 32, foco: { d: mix(6.6, 8.4, u), f: 2.4 } }; } }));

  // ---------- mãos no volante, giroflex no espelho. Movimento: a câmera, presa no carro, chega um palmo
  novo('volante', (G) => { let esp, mat, vaga = null; const inv = new T.Matrix4(), pt = new T.Vector3();
    // o vidro do retrovisor do próprio carro: acha as pontas dele na malha e põe a rua de trás, com o giroflex, um milímetro à frente
    function poeEspelho(){ const v = (life.cars.cheios || []).flatMap((c) => c.t.vagas).find((q) => q.dono === L); esp.visible = !!v; if (!v) return; if (vaga !== v){ vaga = v; v.raiz.updateMatrixWorld(true); inv.copy(v.raiz.matrixWorld).invert(); let b = null; v.raiz.traverse((m) => { if (!m.isMesh || !m.geometry.index) return; const L1 = Array.isArray(m.material) ? m.material : [m.material], ix = m.geometry.index, a = m.geometry.attributes.position, M = inv.clone().multiply(m.matrixWorld), gs = m.geometry.groups.length && L1.length > 1 ? m.geometry.groups : [{ start: 0, count: ix.count, materialIndex: 0 }]; for (const g of gs) if (L1[g.materialIndex || 0]?.name === 'espelho') for (let i = g.start; i < Math.min(ix.count, g.start + g.count); i++){ pt.fromBufferAttribute(a, ix.getX(i)).applyMatrix4(M); if (Math.abs(pt.z) < .3 && pt.y > 1.1 && pt.x > 0 && pt.x < 1.2) (b ||= []).push(pt.clone()); } });
        if (!b){ vaga = null; esp.visible = false; return; } const c = new T.Box3().setFromPoints(b), t = c.getSize(new T.Vector3()), n = c.getCenter(new T.Vector3()); esp._c = n; esp._t = t; esp._i = Math.atan2(t.x, t.y) || 0; }
      const c = esp._c, t = esp._t; esp.position.set(c.x - .012, c.y, c.z).applyMatrix4(L.fis); esp.quaternion.setFromRotationMatrix(L.fis).multiply(new T.Quaternion().setFromEuler(new T.Euler(0, -R, 0))); esp.scale.set(t.z * .97, t.y * .95, 1); } const dentro = (v) => new T.Vector3(v[2], v[1], -v[0]).applyMatrix4(L.fis).toArray(); return {
    hora: 20, chave: .5, zona: zonaCarro, meu: () => L, entra: pegaCarro,
    async monta(){ const c = document.createElement('canvas'); c.width = 512; c.height = 256; const g = c.getContext('2d'), luz = (x, y, r, k, a) => { const q = g.createRadialGradient(x, y, 0, x, y, r); q.addColorStop(0, `rgba(255,255,255,${a})`); q.addColorStop(.12, `rgba(${k},${a})`); q.addColorStop(.4, `rgba(${k},${a * .35})`); q.addColorStop(1, `rgba(${k},0)`); g.fillStyle = q; g.fillRect(0, x < 0 ? 0 : (y > 128 ? 128 : 0), 512, 128); };
      g.fillStyle = '#07090d'; g.fillRect(0, 0, 512, 256); for (const y of [0, 128]){ for (let i = 0; i < 14; i++) luz(40 + i * 34, y + 34 + ((i * 37) % 19), 8, '255,214,150', .5); luz(236, y + 98, 26, '255,244,225', .95); luz(272, y + 98, 26, '255,244,225', .95); } luz(214, 64, 95, '255,28,24', 1); luz(292, 192, 95, '40,90,255', 1);
      const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.repeat.set(1, .5); mat = new T.MeshBasicMaterial({ map: t }); { const r = .5, f = new T.Shape(), k = .22, h = .5; f.moveTo(-r + k, -h); f.lineTo(r - k, -h); f.quadraticCurveTo(r, -h, r, 0); f.quadraticCurveTo(r, h, r - k, h); f.lineTo(-r + k, h); f.quadraticCurveTo(-r, h, -r, 0); f.quadraticCurveTo(-r, -h, -r + k, -h); const g2 = new T.ShapeGeometry(f, 10), p = g2.attributes.position, uv = g2.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, p.getX(i) + .5, p.getY(i) + .5); esp = new T.Mesh(g2, mat); } G.add(esp); },
    passo(t, dt){ andaCarro(desdeAugusta('volante', t), dt); if (!L) return; mat.map.offset.y = Math.floor(t * 5.2) % 2 ? 0 : .5; op.motorista && op.motorista(L, true); poeEspelho(); },
    sai(){ op.motorista && op.motorista(L, false); },
    cam: (u) => ({ p: dentro([mix(-.10, -.06, u), 1.40, mix(-.16, -.02, u)]), a: dentro([.22, 1.17, .9]), fov: 54, foco: { d: .82, f: 5.6 } }) }; });

  // ---------- dois vultos passam o muro da Rua Jatobá-Mirim. O muro é o da casa e16, da Obra. Movimento: acompanha de lado
  novo('vultos', (G) => { const A = [681.04, 168.39], D = [.9285, -.3714], N = [-D[1], D[0]], ALT = 2.31, chao = (x, z) => S.groundH(x, z), em = (s, f, y) => { const x = A[0] + D[0] * s + N[0] * f, z = A[1] + D[1] * s + N[1] * f; return [x, chao(A[0] + D[0] * s + N[0] * .4, A[1] + D[1] * s + N[1] * .4) + y, z]; }; let C = null; const corre = [{ s: 2.75, t: .95, sexo: 'm', corpo: 'Male_Adult_18' }, { s: 1.15, t: .05, sexo: 'f', corpo: 'Female_Adult_14' }];
    return { hora: 20, chave: 1.2, gente: [676, 692, 165.5, 175], async monta(){ C = await op.corpos(corre, G); },
      entra(){ if (!C) return; corre.forEach((o, i) => { const b = em(o.s, 0, 0), F = C.banco.fichas['parkour-' + o.sexo], v = F.parede_1.v0 || 4.7, a = C.atores[i], /* 1,2 m de topo no papel: o clipe que passa por cima de muro fino ainda não está no decisor, e o corte vem antes de a pessoa descer */ plano = C.decide({ base: b, rumo: Math.atan2(-N[0], -N[1]), alt: ALT, fundo: 1.2 }, { v, cansaco: 0, sexo: o.sexo }, F); o.a = a; o.v = v; o.falta = plano && plano.mov !== 'nada' ? null : 1; a.rig.visible = !o.falta; if (o.falta){ console.warn('Abertura: o muro não tem plano', C.porque()); a.rig.visible = false; return; } o.K = C.novo({ ator: a, plano }); const p = o.K.inicio, r = Math.atan2(-N[0], -N[1]); o.dx = Math.sin(r); o.dz = Math.cos(r); o.pos = { x: p.x - o.dx * 4.6, y: p.y, z: p.z - o.dz * 4.6, v }; a.acao = null; a.fica(null); a.muda(o.pos.x, o.pos.y, o.pos.z, r); a.temTela = false; a.v = v; a.trava = [null, null]; a.fase = .1 + i * .4; o.fase = 'corre'; o.rel = 0; o.espera = o.t; }); if (C) for (let k = 0; k < 24; k++) this.move(1 / 60); },
      move(dt){ for (const o of corre){ if (o.falta || !o.a) continue; o.rel += dt; if (o.fase === 'corre'){ if (o.rel < o.espera + .4){ o.a.rig.visible = false; continue; } o.a.rig.visible = true; if (o.K.prepara(dt, o.pos)){ o.fase = 'sobe'; } else { o.pos.x += o.dx * o.v * dt; o.pos.z += o.dz * o.v * dt; o.pos.y = chao(o.pos.x, o.pos.z); o.a.anda(dt, { x: o.pos.x, y: o.pos.y, z: o.pos.z, vx: o.dx * o.v, vz: o.dz * o.v, sent: o.K.prep.k, olhar: 0 }); continue; } } if (!o.K.pronto) o.K.passo(dt); } },
      passo(t, dt){ for (let r = Math.min(dt, .2); r > 1e-4; r -= 1 / 60) this.move(Math.min(r, 1 / 60)); },
      cam: (u) => ({ p: em(mix(-3.0, -2.1, u), 3.5, .42), a: em(mix(2.2, 2.6, u), .4, 1.52), fov: 45, foco: { d: 5.6, f: 2 } }) }; });

  // ---------- título, em silêncio. Movimento: chega devagar
  novo('titulo', (G) => { let t0, w; const CAI = QUEDAS; return {
    zona: [[-70, 60, -14.5, 0]], hora: 20, gente: [-27, -13, -13.5, 0],
    async monta(){ G.position.set(-20, 0, -7); G.rotation.y = 2.4; t0 = await pecas.titulo(); G.add(t0); G.updateMatrixWorld(true); w = no(G); },
    passo(t){ for (let i = 0; i < 2; i++) t0.bala(i, t - CAI[i]); },
    cam: (u) => ({ p: w(mixV([-.70, .15, 3.32], [-.58, .15, 2.96], u)), a: w([-.01, .31, 0]), fov: 30.5, foco: { d: mix(3.36, 3.0, u), f: 2 } }) }; });
  return { planos: P, soltaCarro }; }
