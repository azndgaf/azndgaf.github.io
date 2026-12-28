// Vida na rua: semáforos que mudam, carros, ônibus e motos que respeitam o sinal, pedestres com guarda-chuva e um helicóptero.
import { pede } from './placa.js?v=71';
import { THREE, R, pick, L, MUNDO, JAN, XS, U, std, glow, box, cyl, boxes, trees, stops, vendedores, groundH, inStreet, LAMP, ENVU } from './shared.js?v=71';
import { makePeople } from './people.js?v=71';
import { QUADRAS } from './quadras.js?v=71';
import { makeCars } from './cars.js?v=71';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';

const SPAN = 690, HALF = 345;

// rua viva (campo/sistemas)
const RUA_M = (pede('rua') || new URLSearchParams(location.search).get('missao') === '1') ? await import('./rua/jogo.js?v=71') : null;

export function makeLife(scene, GU, atmos){
  const RUA = RUA_M && RUA_M.criaRuaDoJogo();
  const M = new THREE.Matrix4(), q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), Math.PI), v3 = new THREE.Vector3(), one = new THREE.Vector3(1, 1, 1), col = new THREE.Color();
  let hi = 0; const H = (x, y, z, r, g, b, s) => { if (hi < atmos.dynCount) atmos.setHalo(hi++, x, y, z, r, g, b, s); };
  const nb = (g) => g.toNonIndexed();
  const IM = (g, m, n) => { const im = new THREE.InstancedMesh(g, m, n); im.frustumCulled = false; im.userData.part = 'carros'; scene.add(im); return im; };

  /* ---------- semáforos ---------- */
  // ciclo de 50 s: avenida verde 30 s, amarelo 3 s, vermelho 17 s (pedestres atravessam)
  const phase = (t) => { const c = t % 50; return c < 30 ? 0 : (c < 33 ? 1 : 2); };
  const heads = [];
  {
    const parts = [];
    for (const X of XS) for (const s of [-1, 1]){
      const x = X - s * 13.4;          // quem vai no sentido +x (z>0) para antes do cruzamento, em X-13,4
      const P = (g, px, py, pz) => { g.translate(px, py, pz); parts.push(g); };
      P(cyl(.09, .12, 6.2, 8), x, 3.25, s * 14.3); P(box(.11, .11, 6.2), x, 6.25, s * 11.2); P(box(.34, 1.15, .36), x, 5.75, s * 8.2);
      P(box(.3, .7, .3), x, 2.75, s * 14.3);
      heads.push({ x: x - s * .19, z: s * 8.2, dir: s });
      boxes.push([x - .15, x + .15, s * 14.3 - .15, s * 14.3 + .15, 6.5]);
    }
    scene.add(new THREE.Mesh(mergeGeometries(parts), std({ color: 0x1b1c1f, roughness: .5, metalness: .4 })));
  }
  const lampsI = IM(box(.05, .24, .24), new THREE.MeshBasicMaterial({ color: 0xffffff }), heads.length * 4);
  heads.forEach((h, i) => {
    for (let k = 0; k < 3; k++){ M.makeTranslation(h.x, 6.12 - k * .37, h.z); lampsI.setMatrixAt(i * 4 + k, M); }
    M.makeTranslation(h.x + h.dir * .19, 2.85, h.z + h.dir * 5.93); lampsI.setMatrixAt(i * 4 + 3, M);
  });
  const LC = [[5, .3, .2], [5, 3.2, .3], [.8, 5, 2]], LH = [[1.0, .07, .04], [1.0, .6, .07], [.12, 1.05, .45]];
  function updateSignals(ph){
    heads.forEach((h, i) => {
      const on = 2 - ph;
      for (let k = 0; k < 3; k++){ const c = k === on ? LC[k] : [.03, .03, .03]; lampsI.setColorAt(i * 4 + k, col.setRGB(c[0], c[1], c[2])); }
      const walk = ph === 2; lampsI.setColorAt(i * 4 + 3, col.setRGB(walk ? .5 : 4, walk ? 4 : .3, walk ? 1.6 : .2));
      H(h.x - h.dir * .1, 6.12 - on * .37, h.z, ...LH[on], 2.2);
      H(h.x + h.dir * .19, 2.85, h.z + h.dir * 5.8, walk ? .1 : .9, walk ? .9 : .06, walk ? .35 : .04, 1.2);
    });
    lampsI.instanceColor.needsUpdate = true;
  }

  /* ---------- veículos ---------- */
  // tipos: 0 hatch · 1 sedã · 2 SUV · 3 ônibus · 4 moto
  const LEN = [4.0, 4.5, 4.4, 12.4, 2.0];
  const veh = RUA ? RUA.veiculos() : [];
  if (!RUA){
    // cores pela frota registrada no Brasil em jan/2025 (Senatran, via imprensa; ver data/cores_frota.json): branca 21,7%, preta 18,9%, prata 16,5%, cinza 10,6%.
    // Os 32,3% restantes não têm divisão na fonte: a partilha entre vermelho, azul, verde, bege, vinho e amarelo é estimada.
    const CORES = [[0xf2f2f2, .217], [0x101114, .189], [0xb9bdc2, .165], [0x5a5e64, .106], [0x8a1216, .12], [0x1c2e52, .08], [0x23402e, .04], [0xb8a988, .04], [0x4a1218, .031], [0xd4a017, .012]];
    const corFrota = () => { let r = R(); for (const [h, w] of CORES){ if ((r -= w) <= 0) return h; } return CORES[0][0]; };
    for (const dir of [1, -1]){
      L.LANES.forEach((lz, li) => {
        const bus = li === 3, n = bus ? 2 : 5, v0 = (bus ? 8.5 : 10.5 + (2 - li) * 1.5) + R() * 1.2;
        for (let i = 0; i < n; i++){ const type = bus ? 3 : pick([0, 0, 0, 1, 1, 2]); veh.push({ x: -HALF + (i + .15 + R() * .6) * (SPAN / n), z: dir * (bus ? lz - .32 : lz), dir, v0: v0 + R(), v: v0, type, len: LEN[type], col: bus ? pick([0x8b1a1a, 0x1b4f8a, 0xa87412, 0x1f6b3a]) : corFrota(), lane: dir * (li + 1) }); }
      });
      [4.95, 7.9].forEach((lz, li) => { for (let i = 0; i < (li ? 1 : 2); i++) veh.push({ x: -HALF + R() * SPAN, z: dir * lz, dir, v0: 12.5 + R() * 3, v: 12, type: 4, len: 2, col: 0x101114, lane: dir * (10 + li) }); });
    }
  }
  function profile(pts, width, bevel){ const sh = new THREE.Shape(); pts.forEach(([x, y], i) => i ? sh.lineTo(x, y) : sh.moveTo(x, y)); sh.closePath(); const g = new THREE.ExtrudeGeometry(sh, { depth: width - bevel * 2, bevelEnabled: true, bevelSize: bevel, bevelThickness: bevel, bevelSegments: 3, curveSegments: 4 }); g.translate(0, 0, -(width - bevel * 2) / 2); return g; }
  const wheel = (x, z, r = .33, w = .24) => { const g = cyl(r, r, w, 16).toNonIndexed(); g.rotateX(Math.PI / 2); g.translate(x, r, z); return g; };
  const rim = (x, z, r = .2) => { const g = cyl(r, r, .03, 12).toNonIndexed(); g.rotateX(Math.PI / 2); g.translate(x, .33, z); return g; };
  const paintM = std({ color: 0xffffff, roughness: .18, metalness: .7 }), darkM = std({ color: 0x07090b, roughness: .1, metalness: .85 });
  // cada carroceria: lataria (perfil extrudado + teto), e partes escuras (vidros, pneus, saia, grade)
  const CAR = [
    { body: [[-1.98, .3], [1.9, .3], [2.0, .42], [1.98, .62], [1.78, .76], [1.0, .9], [-1.5, .98], [-1.95, .92], [-2.0, .6]], cab: [[1.0, .88], [.3, 1.4], [-1.1, 1.47], [-1.72, 1.36], [-1.93, .94]], roof: [1.35, -.42, 1.47], w: 1.76, wb: 1.28 },
    { body: [[-2.23, .3], [2.15, .3], [2.25, .42], [2.23, .62], [2.0, .76], [1.15, .9], [-1.3, .96], [-2.2, .94], [-2.25, .6]], cab: [[1.15, .88], [.42, 1.38], [-.75, 1.42], [-1.5, .95]], roof: [1.12, -.17, 1.42], w: 1.8, wb: 1.4 },
    { body: [[-2.18, .36], [2.1, .36], [2.2, .5], [2.18, .8], [1.95, .97], [1.05, 1.08], [-2.1, 1.12], [-2.2, .7]], cab: [[1.05, 1.06], [.5, 1.6], [-1.6, 1.66], [-2.05, 1.5], [-2.12, 1.1]], roof: [2.05, -.55, 1.66], w: 1.86, wb: 1.36 },
  ].map((c, t) => {
    const n = veh.filter((v) => v.type === t).length, r = t === 2 ? .36 : .33;
    const bodyG = mergeGeometries([profile(c.body, c.w, .09), nb(box(c.roof[0], .05, c.w - .4).translate(c.roof[1], c.roof[2], 0))]);
    const darkG = mergeGeometries([profile(c.cab, c.w - .2, .07), wheel(c.wb, c.w / 2 - .1, r), wheel(c.wb, -c.w / 2 + .1, r), wheel(-c.wb, c.w / 2 - .1, r), wheel(-c.wb, -c.w / 2 + .1, r),
      nb(box(LEN[t] - .1, .13, c.w + .02).translate(0, c.body[0][1] + .04, 0)), nb(box(.05, .2, 1.05).translate(LEN[t] / 2 + .01, .52, 0))]);
    const rimG = mergeGeometries([rim(c.wb, c.w / 2 + .03), rim(c.wb, -c.w / 2 - .03), rim(-c.wb, c.w / 2 + .03), rim(-c.wb, -c.w / 2 - .03)]);
    return { body: IM(bodyG, paintM, n), dark: IM(darkG, darkM, n), rim: IM(rimG, std({ color: 0x9a9da2, roughness: .3, metalness: .9 }), n), i: 0 };
  });
  // ônibus urbano: carroceria na cor da área, teto claro com ar-condicionado, portas do lado da calçada, letreiro de LED
  const nBus = veh.filter((v) => v.type === 3).length, nMoto = veh.filter((v) => v.type === 4).length;
  const busBody = IM(mergeGeometries([nb(box(12.4, 2.55, 2.5).translate(0, 1.85, 0)), nb(box(.5, 2.0, 2.3).translate(6.15, 1.55, 0))]), std({ color: 0xffffff, roughness: .35, metalness: .3 }), nBus);
  const busTop = IM(mergeGeometries([nb(box(12.3, .22, 2.4).translate(0, 3.22, 0)), nb(box(3.2, .32, 1.7).translate(-1.5, 3.46, 0)), nb(box(12.42, .5, 2.52).translate(0, 1.0, 0))]), std({ color: 0xb9bcc0, roughness: .5, metalness: .2 }), nBus);
  const busDark = IM(mergeGeometries([wheel(3.9, 1.14, .5, .32), wheel(3.9, -1.14, .5, .32), wheel(-3.3, 1.14, .5, .32), wheel(-3.3, -1.14, .5, .32),
    nb(box(12.3, .3, 2.46).translate(0, .62, 0)), nb(box(.08, 1.45, 2.3).translate(6.42, 2.25, 0)),
    nb(box(1.05, 2.05, .05).translate(4.7, 1.62, 1.27)), nb(box(1.05, 2.05, .05).translate(.3, 1.62, 1.27)), nb(box(1.05, 2.05, .05).translate(-4.3, 1.62, 1.27)), nb(box(.06, .9, 2.2).translate(-6.22, 2.4, 0))]), darkM, nBus);
  const busTex = (() => { const c = document.createElement('canvas'); c.width = 512; c.height = 64; const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, 64); gr.addColorStop(0, '#dfe8d6'); gr.addColorStop(1, '#7d8a78'); g.fillStyle = gr; g.fillRect(0, 0, 512, 64);
    g.fillStyle = '#0b0d0c'; for (let x = 0; x < 512; x += 64){ g.fillRect(x, 0, 9, 64); if (R() < .7){ const hx = x + 22 + R() * 24; g.beginPath(); g.arc(hx, 34, 9, 0, 7); g.fill(); g.fillRect(hx - 13, 42, 26, 22); } }
    g.fillRect(0, 0, 512, 5); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const busWin = IM(box(11.3, .95, 2.54).translate(-.3, 2.42, 0), new THREE.MeshBasicMaterial({ map: busTex, color: new THREE.Color(.7, .74, .66) }), nBus);
  const signTex = (() => { const c = document.createElement('canvas'); c.width = 256; c.height = 48; const g = c.getContext('2d'); g.fillStyle = '#050505'; g.fillRect(0, 0, 256, 48);
    g.fillStyle = '#ffa218'; g.font = '700 30px "Courier New", monospace'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('CIRCULAR PAULISTA', 128, 26); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t; })();
  const busSign = IM(box(.04, .34, 1.9).translate(6.47, 3.02, 0), new THREE.MeshBasicMaterial({ map: signTex, color: new THREE.Color(2.2, 2.2, 2.2) }), nBus);
  const motoBody = IM(mergeGeometries([nb(box(1.5, .45, .3).translate(0, .72, 0)), nb(box(.42, .72, .44).translate(-.15, 1.3, 0)), nb(new THREE.SphereGeometry(.15, 8, 6).translate(-.08, 1.78, 0)), wheel(.68, 0, .3, .12), wheel(-.68, 0, .3, .12)]), std({ color: 0x15161a, roughness: .35, metalness: .5 }), nMoto);
  const nLit = veh.length - nMoto;
  const headL = IM(mergeGeometries([box(.06, .12, .4).translate(2.2, .64, .58), box(.06, .12, .4).translate(2.2, .64, -.58)]), glow(7, 7, 7.6), nLit);
  const tailL = IM(mergeGeometries([box(.06, .1, .46).translate(-2.2, .74, .58), box(.06, .1, .46).translate(-2.2, .74, -.58)]), glow(5, .2, .12), nLit);
  const motoL = IM(mergeGeometries([box(.06, .14, .14).translate(.92, .95, 0), box(.05, .08, .12).translate(-.9, .85, 0)]), glow(6, 4.4, 3), nMoto);
  { const cnt = [0, 0, 0]; let b = 0; for (const c of veh){ col.setHex(c.col); if (c.type === 3) busBody.setColorAt(b++, col); else if (c.type < 3) CAR[c.type].body.setColorAt(cnt[c.type]++, col); } }
  const lanesMap = new Map();
  for (const c of veh){ if (!lanesMap.has(c.lane)) lanesMap.set(c.lane, []); lanesMap.get(c.lane).push(c); }
  const lanes = [...lanesMap.values()];
  const stopsP = XS.map((X) => X - 13.6), stopsN = XS.map((X) => X + 13.6);

  let cars = null, congela = false, camAtual = null; const zero = new THREE.Vector3(0, 0, 0);
  const carsReady = makeCars(scene, veh).then(async (c) => { cars = c; if (RUA) await RUA.prepara({ cars: c, scene, boxes, JAN, MUNDO, corredor: { zMax, cLo, iA, iB, rota }, hora: () => horaCena ? horaCena() : { h: 15, dia: 3 }, pessoas: () => people }); for (const C of CAR) for (const im of [C.body, C.dark, C.rim]) im.visible = false;
    if (c.tem(3)) for (const im of [busBody, busTop, busDark, busWin, busSign]) im.visible = false; if (c.tem(4)) for (const im of [motoBody, motoL]) im.visible = false; return true; }).catch((e) => { console.warn('Carros em GLB não carregaram, ficam os blocos:', e); return false; });
  const qRumo = new THREE.Quaternion(), eixoY = new THREE.Vector3(0, 1, 0); let tMuda = 0;
  // durante a mudança de faixa o carro aponta para onde vai (c.rumo); fora dela, reto
  const eixoZ = new THREE.Vector3(0, 0, 1), qLad = new THREE.Quaternion(), noChao = (x, z) => Math.min(0, groundH(x, z)), matCar = (c, m) => { if (c.fis) return m.copy(c.fis); const g = (c.dir > 0 ? 0 : Math.PI) + (c.rumo || 0), q = c.rumo ? qRumo.setFromAxisAngle(eixoY, g) : (c.dir > 0 ? q0 : q1); if (Math.abs(c.z) < 22) return m.compose(v3.set(c.x, 0, c.z), q, one); const e = c.len * .3, ux = Math.cos(g) * e, uz = -Math.sin(g) * e, a = noChao(c.x + ux, c.z + uz), b = noChao(c.x - ux, c.z - uz); if (!a && !b) return m.compose(v3.set(c.x, 0, c.z), q, one); return m.compose(v3.set(c.x, (a + b) / 2, c.z), qLad.setFromAxisAngle(eixoY, g).multiply(qTomb.setFromAxisAngle(eixoZ, Math.atan2(a - b, 2 * e))), one); }, qTomb = new THREE.Quaternion();
  let desvios = 0;
  const meiaLat = (o) => Math.abs(o.uz || 0) * o.len / 2 + Math.abs(o.ux === undefined ? 1 : o.ux) * .92;      // meia largura que o carro parado ocupa atravessado na pista
  function updateVehicles(dt, ph, cam){
    const saindo = veh.filter((v) => v.antiga), foras = veh.filter((v) => v.fora);
    for (const lane of lanes){
      lane.sort((a, b) => (a.x - b.x) * a.dir);
      const n = lane.length;
      for (let i = 0; i < n; i++){
        const c = lane[i], lead = lane[(i + 1) % n];
        let gap = n > 1 ? ((lead.x - c.x) * c.dir + SPAN) % SPAN - (lead.len + c.len) / 2 - 1.6 : 1e9;
        // quem está saindo desta faixa ainda ocupa espaço nela até cruzar a linha
        if (c.antiga) for (const o of c.antiga){ const d = ((o.x - c.x) * c.dir + SPAN) % SPAN; if (d < SPAN / 2) gap = Math.min(gap, d - (o.len + c.len) / 2 - .6); }      // e quem sai ainda respeita o carro que estava à sua frente
        for (const g of saindo) if (g.antiga === lane && g !== c){ const d = ((g.x - c.x) * c.dir + SPAN) % SPAN; if (d < SPAN / 2) gap = Math.min(gap, d - (g.len + c.len) / 2 - 1.6); }
        // carro que o jogador dirige ou largou: quem vem atrás, na mesma faixa, freia e espera
        c.atrasDe = null; { const zr = c.zAlvo !== undefined ? c.zAlvo : c.z; for (const o of foras){ if (Math.abs(o.z - zr) > 1.05 + meiaLat(o)) continue; const d = ((o.x - c.x) * c.dir + SPAN) % SPAN; if (d < SPAN / 2){ const g = d - (o.len + c.len) / 2 - 4.5; if (g < gap){ gap = g; if (g < 3) c.atrasDe = o; } } } }
        if (ph !== 0){
          const front = c.x + c.dir * c.len / 2;
          for (const line of (c.dir > 0 ? stopsP : stopsN)){
            const ds = (line - front) * c.dir;
            if (ds > -.6 && ds < 90 && (ph === 2 || ds > c.v * c.v / 9)) gap = Math.min(gap, ds);
          }
        }
        const target = gap <= .05 ? 0 : Math.min(c.v0, Math.sqrt(5.6 * gap)); c.folga = gap;
        c.brake = target < c.v - .2;
        c.v += THREE.MathUtils.clamp(target - c.v, -7 * dt, 2.2 * dt); if (c.v < .02) c.v = 0;
      }
    }
    // mudança de faixa: quem está preso atrás de um carro mais lento, ou de vez em quando por vontade, passa para a faixa ao lado se houver espaço (carros e motos da mesma mão)
    if ((tMuda += dt) > .6){ tMuda = 0;
      for (const c of veh){ const li = Math.abs(c.lane); c.espera = (c.espera || 0) - .6;
        // preso atrás de um carro batido ou largado: depois de uns 2 s, contorna pela faixa ao lado, se ela estiver livre ali
        if (!c.fora && c.atrasDe && c.v < .6 && c.zAlvo === undefined){ if ((c.tPreso = (c.tPreso || 0) + .6) > 1.8){ const distO = (o) => (((o.x - c.x) * c.dir) % SPAN + SPAN * 1.5) % SPAN - SPAN / 2;
            for (const novo of [li - 1, li + 1].filter((k) => k >= 1 && k <= 4)){ const zN = c.dir * L.LANES[novo - 1]; let alvo = lanesMap.get(c.dir * novo); if (!alvo){ alvo = []; lanesMap.set(c.dir * novo, alvo); lanes.push(alvo); }
              if (!alvo.every((o) => { const d = distO(o); return d > 8 || d < -(7 + o.v * .9); }) || foras.some((o) => Math.abs(o.z - zN) < 1.05 + meiaLat(o) && Math.abs(distO(o)) < 9)) continue;
              const atual = lanesMap.get(c.lane); atual.splice(atual.indexOf(c), 1); alvo.push(c); c.antiga = atual; c.espera = 12; c.lane = c.dir * novo; c.zAlvo = zN; c.desvio = true; c.tPreso = 0; desvios++; break; } } continue; } else c.tPreso = 0;
        if (c.fora || c.type >= 3 || li > 3 || c.zAlvo !== undefined || c.v < 4 || c.espera > 0) continue;
        // sair de trás de alguém leva uns 15 m de pista (1,6 m de lado a 11% da velocidade): mais perto que isso, espera
        if (c.folga < 15 || !((c.folga < 32 && c.v < c.v0 - 1.2) || Math.random() < .008)) continue;
        const op = [li - 1, li + 1].filter((k) => k >= 1 && k <= 3), novo = op[Math.floor(Math.random() * op.length)], alvo = lanesMap.get(c.dir * novo); if (!alvo) continue;
        const dist = (o) => (((o.x - c.x) * c.dir) % SPAN + SPAN * 1.5) % SPAN - SPAN / 2;
        if (!alvo.every((o) => { const d = dist(o); return d > 10 + c.v * .7 || d < -(9 + o.v * .9); })) continue;
        if (veh.some((o) => o.type === 4 && o.dir === c.dir && Math.abs(dist(o)) < 16)) continue;
        const atual = lanesMap.get(c.lane); atual.splice(atual.indexOf(c), 1); alvo.push(c); c.antiga = atual; c.espera = 18 + Math.random() * 22; c.lane = c.dir * novo; c.zAlvo = c.dir * L.LANES[novo - 1]; } }
    const cnt = [0, 0, 0]; let b = 0, m = 0, lb = 0;
    veh.forEach((c, i) => {
      if (!c.fora && !RUA) c.x += c.dir * c.v * dt; if (!c.fora && !RUA){ const rel = c.x - JAN.c; if (rel > HALF) c.x -= SPAN; else if (rel < -HALF) c.x += SPAN; }
      if (!c.fora && c.zAlvo !== undefined && dt > 0){
        // desliza para a faixa nova em cerca de 3 s; o rumo da carroceria e o esterço das rodas da frente saem da velocidade lateral
        const dz = c.zAlvo - c.z, vmax = c.desvio ? .9 : Math.max(.22, Math.min(1.15, c.v * .11)), vl = Math.abs(dz) < .03 ? 0 : THREE.MathUtils.clamp(dz * 1.1, -vmax, vmax); if (c.antiga && Math.abs(dz) < 1.3) c.antiga = null; c.vlat = (c.vlat || 0) + (vl - (c.vlat || 0)) * Math.min(1, dt * 2.2); c.z += c.vlat * dt;
        const rumoM = THREE.MathUtils.clamp(Math.atan2(c.vlat * c.dir, Math.max(c.v, 2)), -.14, .14), taxa = (rumoM - (c.rumoM || 0)) / dt; c.rumoM = rumoM; c.rumo = -rumoM;
        // esterço pela geometria (entre-eixos de 2,5 m), dobrado para dar para ver: na velocidade da avenida o ângulo real é de 1 a 3 graus
        c.steer = (c.steer || 0) + (-THREE.MathUtils.clamp(2 * Math.atan(2.5 * taxa / Math.max(c.v, 2)) + rumoM * .6, -.32, .32) - (c.steer || 0)) * Math.min(1, dt * 6);
        if (vl === 0 && Math.abs(c.vlat) < .03){ c.antiga = null; c.z = c.zAlvo; c.zAlvo = undefined; c.vlat = 0; c.rumo = 0; c.rumoM = 0; c.steer = 0; c.desvio = false; }
      }
      if (!c.fora) c.rod = (c.rod || 0) + c.v * dt;                       // metros rodados: é o que gira as rodas (no carro do jogador, a posição, o giro e o mergulho vêm da física, js/dirigir.js)
      if (dt > 0 && !c.fora){ const ac = (c.v - (c.vAnt ?? c.v)) / dt; c.vAnt = c.v; c.acS = (c.acS || 0) + (ac - (c.acS || 0)) * Math.min(1, dt * 5); c.pitch = Math.max(-.022, Math.min(.014, c.acS * .0035)) * (c.type === 3 ? .5 : 1); }
      const q = c.dir > 0 ? q0 : q1, ux = c.fora ? c.ux : (c.rux ?? c.dir), uz = c.fora ? c.uz : (c.ruz ?? 0), fx = c.x + ux * (c.len / 2 + .05), rx = c.x - ux * (c.len / 2 + .05), fz = c.z + uz * (c.len / 2 + .05), rz = c.z - uz * (c.len / 2 + .05), tb = c.brake || c.v < .5 ? 2.1 : 1;
      M.compose(v3.set(c.x, 0, c.z), q, one);
      if (c.type === 3){ busBody.setMatrixAt(b, M); busTop.setMatrixAt(b, M); busDark.setMatrixAt(b, M); busWin.setMatrixAt(b, M); busSign.setMatrixAt(b, M); b++; }
      else if (c.type < 3){ const k = cnt[c.type]++, C = CAR[c.type]; C.body.setMatrixAt(k, M); C.dark.setMatrixAt(k, M); C.rim.setMatrixAt(k, M); }
      else { motoBody.setMatrixAt(m, M); motoL.setMatrixAt(m, M); m++; }
      if (c.type < 4){
        const off = c.len / 2 - 2.2, ly = (c.type === 3 ? .35 : (c.type === 2 ? .2 : 0)) + (window.__augusta && !c.fora ? window.__augusta.pistaY(c.x, c.z) : 0);
        const sc = cars && cars.tem(c.type) ? zero : one;
        M.compose(v3.set(c.x + c.dir * off, ly, c.z), q, sc); headL.setMatrixAt(lb, M);
        M.compose(v3.set(c.x - c.dir * off, ly + (c.type === 3 ? .3 : 0), c.z), q, sc); tailL.setMatrixAt(lb, M); lb++;
        H(fx, .66 + ly, fz, .8, .78, .74, 3.4); H(rx, .76 + ly, rz, 1 * tb, .05 * tb, .03 * tb, 1.6);
      } else { H(fx, .95, c.z, .7, .62, .5, 2.6); H(rx, .85, c.z, .7 * tb, .04, .02, 1.1); }
      if (c.v > 4) H(rx - ux * 1.2, .5, rz - uz * 1.2, .016 * c.v, .018 * c.v, .022 * c.v, c.type === 3 ? 6 : 3.6);      // spray dos pneus
      if (i < GU.uCars.value.length) GU.uCars.value[i].set(c.x + c.dir * c.len / 2, c.z, c.dir, c.len);
    });
    if (cars && cam) cars.update(cam, window.__augusta ? (c, m) => window.__augusta.carro(c, matCar(c, m)) : matCar); else for (const C of CAR) for (const im of [C.body, C.dark, C.rim]) im.instanceMatrix.needsUpdate = true;
    for (const im of [busBody, busTop, busDark, busWin, busSign, motoBody, headL, tailL, motoL]) im.instanceMatrix.needsUpdate = true;
  }

  /* ---------- pedestres: corpo articulado, braço segurando o cabo do guarda-chuva ---------- */
  const NP = RUA ? RUA_M.GENTE : 300, peds = [];        // elenco máximo na rua; quantos aparecem depende da hora (data/pessoas_hora.json)
  let pedMesh;
  {
    // aKind: 0 casaco · 1 pele · 2 guarda-chuva · 3 escuro (cabelo, sapato, cabo) · 4 calça.
    // aPart: 0 fixo · 1/2 pernas · 3 braço livre · 4 braço erguido com o guarda-chuva (só com chuva) · 5 o mesmo braço solto (só sem chuva)
    const tag = (g, kind, part) => { const n = g.attributes.position.count; g.setAttribute('aKind', new THREE.BufferAttribute(new Float32Array(n).fill(kind), 1)); g.setAttribute('aPart', new THREE.BufferAttribute(new Float32Array(n).fill(part), 1)); return g; };
    const tube = (a, b, r, seg = 6) => { const va = new THREE.Vector3(...a), vb = new THREE.Vector3(...b), d = vb.clone().sub(va), g = cyl(r, r, d.length(), seg); g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), d.clone().normalize())); g.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2); return nb(g); };
    const hand = [.2, 1.28, -.15], top = [.06, 2.04, -.04];
    const dome = new THREE.SphereGeometry(.64, 8, 3, 0, 6.2832, 0, 1.13); dome.scale(1, .5, 1); dome.translate(top[0], top[1] - .29, top[2]);
    const torso = new THREE.CapsuleGeometry(.15, .4, 4, 10); torso.scale(.82, 1, 1.18); torso.translate(0, 1.2, 0);
    const hair = new THREE.SphereGeometry(.108, 8, 5, 0, 6.2832, 0, 1.75); hair.translate(-.008, 1.672, 0);
    const parts = [
      tag(nb(torso), 0, 0), tag(nb(cyl(.165, .2, .32, 10).translate(0, .88, 0)), 0, 0),
      tag(nb(new THREE.SphereGeometry(.1, 10, 8).translate(0, 1.66, 0)), 1, 0), tag(nb(hair), 3, 0), tag(nb(cyl(.045, .05, .1, 6).translate(0, 1.55, 0)), 1, 0),
      tag(nb(cyl(.078, .06, .86, 8).translate(0, .45, .085)), 4, 1), tag(nb(box(.24, .07, .095).translate(.05, .035, .085)), 3, 1),
      tag(nb(cyl(.078, .06, .86, 8).translate(0, .45, -.085)), 4, 2), tag(nb(box(.24, .07, .095).translate(.05, .035, -.085)), 3, 2),
      tag(nb(cyl(.048, .04, .6, 6).translate(0, 1.14, .215)), 0, 3), tag(nb(new THREE.SphereGeometry(.042, 6, 5).translate(0, .83, .215)), 1, 3),
      tag(tube([0, 1.43, -.21], [.05, 1.16, -.23], .048), 0, 4), tag(tube([.05, 1.16, -.23], hand, .042), 0, 4), tag(nb(new THREE.SphereGeometry(.045, 6, 5).translate(...hand)), 1, 4),
      tag(tube([hand[0] + .02, hand[1] - .1, hand[2]], top, .011, 5), 3, 4), tag(nb(dome), 2, 4),
      tag(nb(cyl(.048, .04, .6, 6).translate(0, 1.14, -.215)), 0, 5), tag(nb(new THREE.SphereGeometry(.042, 6, 5).translate(0, .83, -.215)), 1, 5),
    ];
    const g = mergeGeometries(parts);
    const ph = new Float32Array(NP * 2), cloth = new Float32Array(NP * 3), umb = new Float32Array(NP * 3);
    const coats = [0x14161c, 0x1d2330, 0x2b2d31, 0x3a3327, 0x4a1f22, 0x25332a, 0x6b6558, 0x8c7a2a, 0x202020, 0x34405a];
    const umbs = [0x0c0c0e, 0x0c0c0e, 0x0c0c0e, 0x101522, 0x7a1418, 0x12365a, 0xa8901a, 0x2a2a2e, 0x0f3d2c, 0x8a8d94, 0x5a2a6b];
    for (let i = 0; i < NP; i++){
      // a ordem do elenco é a ordem de entrada na rua: os primeiros estão sempre lá, os últimos só no pico. Um em cada sete espera no ponto de ônibus
      const s = i % 2 ? 1 : -1, wait = i % 7 === 0 && i / 7 < vendedores.length + stops.length * 6;
      const p = { x: (R() - .5) * 600, z: s * (17.5 + R() * 3.8), dir: R() < .5 ? 1 : -1, v: wait ? 0 : 1.05 + R() * .6, sc: .92 + R() * .14, ph: R() * 6.28 }; p.z0 = p.z;
      // os primeiros parados são os ambulantes, cada um atrás da sua mesa; os outros esperam nos pontos de ônibus
      if (wait && i / 7 < vendedores.length){ const vd = vendedores[i / 7]; p.x = vd[0]; p.z = p.z0 = vd[1]; p.vendedor = true; }
      else if (wait){ const st = stops[(i / 7) % stops.length]; p.x = st[0] - 4 + R() * 8; p.z = p.z0 = st[1] * (15.3 + R() * 1.1); }
      // mão de calçada: três em cada quatro andam pela direita de quem vai (como numa calçada cheia de verdade), o que evita a maior parte dos encontros de frente
      if (!wait && i % 4 !== 3){ const f = (Math.abs(p.z) - 17.5) / 3.8, fora = (p.dir > 0) === (s > 0); p.z = p.z0 = s * (17.5 + (fora ? 1.9 : 0) + f * 1.9); }
      peds.push(p); ph[i * 2] = p.ph; ph[i * 2 + 1] = p.v;
      col.setHex(pick(coats)); cloth.set([col.r, col.g, col.b], i * 3); col.setHex(pick(umbs)); umb.set([col.r, col.g, col.b], i * 3);
    }
    // duplas: uma em cada onze pessoas anda ao lado de outra da mesma calçada (a de trás na ordem do elenco segue a da frente); são elas que conversam
    for (let i = 2; i < NP; i++) if (!RUA && i % 11 === 5){ const f = peds[i], l = peds[i - 2]; if (f.v > 0 && l.v > 0 && l.lider === undefined && !l.vendedor){ f.lider = i - 2; l.seg = i; f.dzPar = (l.z0 > 0 ? -1 : 1) * .72; } }
    g.setAttribute('aPh', new THREE.InstancedBufferAttribute(ph, 2)); g.setAttribute('aCloth', new THREE.InstancedBufferAttribute(cloth, 3)); g.setAttribute('aUmb', new THREE.InstancedBufferAttribute(umb, 3));
    const mat = std({ color: 0xffffff, roughness: .5, side: THREE.DoubleSide }, (s) => {
      s.uniforms.uTime = U.time; s.uniforms.uRain = U.rain;
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 aPh; attribute vec3 aCloth, aUmb; attribute float aKind, aPart; uniform float uTime, uRain; varying vec3 vTint;')
        .replace('#include <begin_vertex>', `#include <begin_vertex>
          float ph = uTime*aPh.y*4.6 + aPh.x, mv = step(.01, aPh.y);
          float a = 0., piv = .9;
          if(aPart > .5 && aPart < 1.5) a = sin(ph)*.5; else if(aPart > 1.5 && aPart < 2.5) a = -sin(ph)*.5; else if(aPart > 2.5 && aPart < 3.5){ a = -sin(ph)*.4; piv = 1.44; } else if(aPart > 4.5){ a = sin(ph)*.4; piv = 1.44; }
          a *= mv;
          if(aPart > .5){ float dy = transformed.y - piv, dx = transformed.x, ca = cos(a), sa = sin(a); transformed.x = dx*ca - dy*sa; transformed.y = piv + dx*sa + dy*ca; }
          transformed.y += abs(sin(ph))*.022*mv;
          if((aPart > 3.5 && aPart < 4.5 && uRain < .06) || (aPart > 4.5 && uRain >= .06)) transformed = vec3(0.);      // sem chuva: guarda-chuva some e o braço desce
          vTint = aKind < .5 ? aCloth : (aKind < 1.5 ? vec3(.36,.27,.21) : (aKind < 2.5 ? aUmb : (aKind < 3.5 ? vec3(.02,.02,.022) : aCloth*.45+vec3(.012))));`);
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vTint;').replace('#include <color_fragment>', '#include <color_fragment>\ndiffuseColor.rgb *= vTint;');
    });
    pedMesh = IM(g, mat, NP); pedMesh.userData.part = 'pedestres';
  }
  if (RUA) RUA.elenco(peds);
  const blob = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2,
    uniforms: { ...ENVU() },
    vertexShader: LAMP + `varying vec2 vQ; varying float vK;
      void main(){ vec4 c = instanceMatrix*vec4(0.,0.,0.,1.); float sol = uShOn*sunShadow(c.xyz + vec3(0.,1.,0.));
        vec2 dir = normalize(-uSunDir.xz + vec2(1e-4)); float comp = mix(.62, clamp(1.7*sqrt(max(1.-uSunDir.y*uSunDir.y,0.))/max(uSunDir.y,.25), .62, 4.2), sol);
        // o quadrado vira uma elipse: largura fixa, comprimento conforme a altura do sol, começando nos pés
        vec2 q = position.xz; vec2 w = dir*(q.x*comp + (comp-.62)*.5) + vec2(-dir.y, dir.x)*q.y*.62;
        vQ = q*2.; vK = mix(.55, .6, sol); gl_Position = projectionMatrix*viewMatrix*vec4(c.x + w.x, c.y, c.z + w.y, 1.); }`,
    fragmentShader: `varying vec2 vQ; varying float vK; void main(){ float r = length(vQ); gl_FragColor = vec4(0.,0.,0., vK*(1. - smoothstep(.2, 1., r))); }` }), NP);
  blob.frustumCulled = false; blob.renderOrder = 20; blob.userData.part = 'pedestres'; scene.add(blob);
  // ---------- quanta gente há na rua agora: curva por hora (estimada), menos gente com chuva
  let HORA = { maximo: NP, chuva: .45, dia_util: [.04, .03, .02, .02, .03, .08, .22, .5, .75, .7, .65, .75, 1, .95, .75, .7, .75, .9, 1, .85, .6, .45, .28, .12] }; HORA.sabado = HORA.domingo = HORA.dia_util;
  fetch('data/pessoas_hora.json').then((r) => r.ok ? r.json() : null).then((j) => { if (j && j.dia_util) HORA = j; }).catch(() => {});
  let horaCena = null, tempAgora = null, nAtivos = -1, tAlvo = 0, tVida = 0;
  function alvoPessoas(){
    const hc = horaCena ? horaCena() : { h: 21, dia: 3 }, tab = hc.dia === 0 ? HORA.domingo : (hc.dia === 6 ? HORA.sabado : HORA.dia_util), h0 = Math.floor(hc.h) % 24, f = hc.h - Math.floor(hc.h);
    const v = tab[h0] + (tab[(h0 + 1) % 24] - tab[h0]) * f;
    return Math.round(Math.max(4, Math.min(NP, HORA.maximo) * v * (1 - HORA.chuva * Math.min(1, U.rain.value))));
  }
  // até onde a calçada vai em cada metro da avenida: a pessoa desvia do recuo e do avanço dos prédios (lotes de js/quadras.js; fora deles, 22 m)
  const zMax = [new Float32Array(MUNDO.n).fill(21.4), new Float32Array(MUNDO.n).fill(21.4)];
  for (const q of QUADRAS){ const lin = q.lado > 0 ? 1 : 0; for (let x = Math.max(-350, Math.floor(q.x0) - 1); x < Math.min(MUNDO.n - 350, q.x1 + 1); x++) zMax[lin][x + 350] = Math.min(zMax[lin][x + 350], Math.max(16.2, q.frente - .9)); }
  // quem anda desvia das mesas dos ambulantes
  for (const [vx, vz] of vendedores){ const lin = vz > 0 ? 1 : 0; for (let x = Math.round(vx) - 3; x <= Math.round(vx) + 3; x++) zMax[lin][x + 350] = Math.min(zMax[lin][x + 350], 20.6); }
  // ---------- esbarrão simples e conversa (tecla E): onde o jogador está a pé (main.js atualiza) e a grade de vizinhos
  const jog = { x: 0, z: 0, on: false, v: 0, parado: true }, cab = new Int16Array(302), prox = new Int16Array(NP), volta = (a) => a - Math.round(a / 6.2832) * 6.2832; let nDesvio = 0, vez = 0;
  // o que a pessoa p faz por causa de o (outra pessoa ou o jogador): guarda em urg, esc, sinal e vmax o caso mais urgente
  let urg = 0, esc = 0, sinal = 0, vmax = 0, toque = 0, nToque = 0;
  const VLADO = [.45, .75];      // passo para o lado, em m/s: desviando de quem vem, e saindo de quem encostou
  function ve(p, o, v, antes){
    const ax = (o.x - p.x) * p.dir; if (ax < -.55 || ax > 5) return; const dz = p.z - o.z, adz = Math.abs(dz); if (adz > .85) return;
    const anda = o.v > 0 && !o.parado, vem = anda && o.dir !== p.dir;
    if (ax < .55 && adz < .6){ const e = Math.min(1, (.6 - adz) / .25); toque += (adz > .03 ? Math.sign(dz) : (antes ? 1 : -1)) * e; nToque++; }      // encostado: afasta para o lado (soma de todos os que encostam: quem está no meio de dois fica)
    else if (ax > .05 && (vem || ax < (anda ? 2 : 3.2)) && (vem || !anda || (o.va ?? o.v) < v - .05)){ const e = Math.min(1, (.85 - adz) / .4), u = e * (1.2 - ax / 5);
      if (u > urg){ urg = u; esc = e; sinal = adz > .12 ? Math.sign(dz) : (p.dir > 0 ? 1 : -1) * (vem ? 1 : -1); } }                                                        // de frente, cada um vai para a sua direita; quem ultrapassa passa pela esquerda
    if (!vem && anda && antes && ax > -.3 && ax <= .05 && adz < .35){ if (v * .65 < vmax) vmax = v * .65; }                                                                    // um em cima do outro, no mesmo sentido: um dos dois fica para trás
    if (!vem && ax > .05 && ax < .75 && adz < .42 && (anda || o.parado)){ const vo = anda ? (o.va ?? o.v) : 0; if (vo < vmax) vmax = vo; }                                                  // logo atrás de alguém mais lento na mesma linha: segura o passo
  }
  // o que fica no meio do caminho (entrada do metrô, banca de jornal, estação de bicicletas, corpo de prédio): em cada metro, de onde até onde dá para andar e, se houver, a ilha no meio
  const cLo = [new Float32Array(MUNDO.n), new Float32Array(MUNDO.n)], iA = [new Float32Array(MUNDO.n), new Float32Array(MUNDO.n)], iB = [new Float32Array(MUNDO.n), new Float32Array(MUNDO.n)];
  for (const b of boxes){ if ((b[5] || 0) > 2 || b[4] < .8) continue; const lin = b[2] + b[3] > 0 ? 1 : 0, za = Math.min(Math.abs(b[2]), Math.abs(b[3])), zb = Math.max(Math.abs(b[2]), Math.abs(b[3])); if (b[2] * b[3] < 0 || zb < 16.4 || za > 21.9) continue;
    for (let x = Math.max(-350, Math.floor(b[0] - .6)); x <= Math.min(MUNDO.n - 351, Math.ceil(b[1] + .6)); x++){ const k = x + 350;
      if (zb >= 21.6) zMax[lin][k] = Math.min(zMax[lin][k], Math.max(16.2, za - .5));
      else if (za <= 17.2) cLo[lin][k] = Math.max(cLo[lin][k], zb + .5);
      else { iA[lin][k] = iA[lin][k] ? Math.min(iA[lin][k], za - .5) : za - .5; iB[lin][k] = Math.max(iB[lin][k], zb + .5); } } }
  // por qual lado se contorna cada ilha: pelo lado da rua se houver pelo menos 1 m livre em todo o trecho (6 m antes e depois); se uma banca de jornal fecha esse lado, um sentido vai rente aos prédios e o outro entre a banca e o meio-fio
  const rota = [new Uint8Array(MUNDO.n), new Uint8Array(MUNDO.n)];
  for (let lin = 0; lin < 2; lin++) for (let k = 0; k < MUNDO.n; k++){ if (!iB[lin][k]) continue; let k1 = k; while (k1 < MUNDO.n - 1 && iB[lin][k1 + 1]) k1++;
    let a = 99, b = 0, pe = 15.9; for (let j = k; j <= k1; j++){ a = Math.min(a, iA[lin][j]); b = Math.max(b, iB[lin][j]); }
    const j0 = Math.max(0, k - 6), j1 = Math.min(MUNDO.n - 1, k1 + 6); for (let j = j0; j <= j1; j++) pe = Math.max(pe, cLo[lin][j]);
    for (let j = j0; j <= j1; j++){ rota[lin][j] = a - pe >= 1 ? 1 : 2; iA[lin][j] = a; iB[lin][j] = b; } k = k1 + 7; }
  for (const t of trees){ const a = Math.abs(t[1]); if (a < 19.5 || a > 22) continue; const lin = t[1] > 0 ? 1 : 0; for (let x = Math.round(t[0]) - 1; x <= Math.round(t[0]) + 1; x++) if (x >= -350 && x < MUNDO.n - 350) zMax[lin][x + 350] = Math.min(zMax[lin][x + 350], a - .6); }      // árvores da calçada: ninguém atravessa o tronco
  /* ---------- CÉREBRO, camada rápida (recados CG, CM e DC 3): cada pessoa pensa cerca de uma vez por segundo, sem modelo de linguagem.
     A ficha sai de um sorteio fixo pelo número da pessoa (a mesma pessoa é sempre a mesma) e NUNCA de cor de pele, origem ou roupa.
     Intenção: pela hora e pelo dia. O que ela faz agora: pelo que acontece em volta (fome, ambulante, conhecido, chuva, carro, batida). ---------- */
  const rs = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
  const INT = { trabalho: 'indo trabalhar', almoco: 'saindo para almoçar', casa: 'voltando para casa', passeio: 'passeando', compras: 'fazendo compras', onibus: 'esperando o ônibus', vender: 'vendendo', metro: 'indo para o metrô', acompanha: 'acompanhando alguém' };
  let iPensa = 0, batida = null, compras = 0, encontros = 0, olharam = 0; const vendFim = [];
  function ficha(p, i, hc){
    const util = hc.dia >= 1 && hc.dia <= 5, h = hc.h, r = rs(i, 1); let it;
    if (p.vendedor) it = 'vender'; else if (p.v === 0) it = 'onibus'; else if (p.lider !== undefined) it = 'acompanha';
    else if (util && h >= 6 && h < 10) it = r < .6 ? 'trabalho' : r < .8 ? 'metro' : 'passeio';
    else if (h >= 11 && h < 14.5) it = r < .45 ? 'almoco' : r < .65 ? 'compras' : r < .85 ? 'trabalho' : 'passeio';
    else if (util && h >= 17 && h < 20.5) it = r < .5 ? 'casa' : r < .7 ? 'metro' : r < .85 ? 'compras' : 'passeio';
    else it = r < .5 ? 'passeio' : r < .75 ? 'compras' : r < .9 ? 'casa' : 'metro';
    p.ficha = { it, hora: Math.floor(h), pressa: rs(i, 2), fome: rs(i, 3) * (it === 'almoco' ? 1 : .6), sociavel: rs(i, 4), curioso: rs(i, 5), medroso: rs(i, 6), guarda: rs(i, 7) < .4, narua: rs(i, 10) < .12 };
  }
  function pensa(p, i, hc, chuva){
    if (!p.ficha || p.ficha.hora !== Math.floor(hc.h)){ const f0 = p.ficha ? p.ficha.fome : undefined; ficha(p, i, hc); if (f0 !== undefined) p.ficha.fome = f0; }
    const f = p.ficha, livre = !(p.paraT > 0) && !(p.caiT > 0) && p.v > 0 && p.lider === undefined && !p.crianca && !p.vendedor;
    f.fome = Math.min(1, f.fome + .004 * (f.it === 'almoco' ? 3 : 1));
    if (batida && tVida - batida.t < 1.5 && livre && Math.abs(p.x - batida.x) < 40 && Math.abs(p.z - batida.z) < 45){
      if (f.curioso > .6){ const T = 4 + f.curioso * 6; p.paraT = T; p.viuAte = tVida + T; p.fx = batida.x; p.fz = batida.z; olharam++; }
      else if (f.medroso > .55){ p.pressaT = 5; p.sustoAte = tVida + 5; }
      return; }
    if (!livre) return;
    // só parte das pessoas compra na rua (12% da ficha), e cada ambulante atende no máximo 3 de cada vez
    if (f.narua && (f.fome > .62 || (f.it === 'compras' && f.fome > .3))){ for (let k = 0; k < vendedores.length; k++){ const vx = vendedores[k][0], vz = vendedores[k][1]; if ((vz > 0) !== (p.z > 0) || Math.abs(vx - p.x) > 1.6 + (p.va || 1) * .5) continue;
        const fila = vendFim[k] = (vendFim[k] || []).filter((t) => t > tVida); if (fila.length >= 3) continue;
        const T = 7 + rs(i, 8) * 8; fila.push(tVida + T); p.paraT = T; p.compraAte = tVida + T; p.fx = vx; p.fz = vz; f.fome = 0; compras++; return; } }
    if (f.sociavel > .35){ const c = (p.z > 0 ? 151 : 0) + Math.max(0, Math.min(149, (p.x - JAN.c + 300) >> 2));
      for (let j = cab[c]; j >= 0; j = prox[j]){ if (j === i) continue; const o = peds[j];
        if (o.dir === p.dir || o.v === 0 || o.paraT > 0 || o.caiT > 0 || o.lider !== undefined || o.crianca || o.vendedor || !o.ficha || o.ficha.sociavel <= .35) continue;
        if (Math.abs(o.x - p.x) > 1.8 || Math.abs(o.z - p.z) > 1.6 || ((i * 31 + j * 17) % 461) !== 0 || p.papoAte > tVida - 300 || o.papoAte > tVida - 300) continue;
        const T = 6 + rs(i + j, 9) * 7; for (const [a, b] of [[p, o], [o, p]]){ a.paraT = T; a.papoAte = tVida + T; a.fx = b.x; a.fz = b.z; } encontros++; return; } }
    if (chuva > .35 && !f.guarda){ p.pressaT = Math.max(p.pressaT || 0, 2); p.chuvaAte = tVida + 2; }
  }
  function oQueFaz(p){
    const f = p.ficha;
    if (p.caiT > 0) return 'caiu, está no chão'; if (p.cai > 0) return 'levantando';
    if (p.alertaAte > tVida) return tVida >= p.reageEm ? 'fugindo do carro' : 'viu o carro vindo';
    if (p.viuAte > tVida) return 'parou para olhar a batida'; if (p.sustoAte > tVida) return 'afastando-se da batida';
    if (p.papoAte > tVida) return 'encontrou um conhecido e parou'; if (p.compraAte > tVida) return 'comprando no ambulante';
    if (p.vendedor) return 'atendendo'; if (p.v === 0) return 'olhando se o ônibus vem';
    if (p.paraT > 0) return 'parou para falar com você';
    if (p.chuvaAte > tVida) return 'apertando o passo na chuva'; if (p.pressaT > 0) return 'andando com pressa';
    return f.fome > .8 ? 'andando, com fome' : 'andando';
  }
  let perigos = [], atropelados = 0, fugas = 0, nCaidos = 0, aoAtropelar = null;
  function updatePeds(dt){
    // entra e sai gente aos poucos, sempre longe da câmera, para ninguém aparecer do nada na frente do jogador
    tVida += dt;
    if (RUA) nAtivos = RUA.n; else if (nAtivos < 0 || tVida < 6) nAtivos = alvoPessoas();      // nos primeiros segundos acerta de uma vez (a hora do endereço chega logo depois da primeira imagem)
    else if ((tAlvo += dt) > .5){ tAlvo = 0; const alvo = alvoPessoas(), cx = camAtual ? camAtual.position.x : 0;
      for (let k = 0; k < 8 && nAtivos < alvo; k++){ const p = peds[nAtivos]; if (p.v > 0 && p.lider === undefined){ let x = cx + (Math.random() < .5 ? -1 : 1) * (110 + Math.random() * 170); if (x > JAN.c + 300) x -= 600; if (x < JAN.c - 300) x += 600; if (Math.abs(x - cx) >= 110){ p.x = x; const k = Math.max(0, Math.min(MUNDO.n - 1, Math.round(x) + 350)); p.z = Math.sign(p.z0) * (zMax[p.z0 > 0 ? 1 : 0][k] + 1.6); } } nAtivos++; }      // sai de dentro de uma porta, andando, e entra na calçada
      for (let k = 0; k < 8 && nAtivos > alvo; k++){ if (Math.abs(peds[nAtivos - 1].x - cx) < 110) break; nAtivos--; } }
    const n = nAtivos, pronto = !!(people && people.retratos);     // os avatares só assumem quando os retratos de longe estão prontos; até lá, os bonecos simples
    pedMesh.visible = false; blob.visible = pronto;      // ninguém aparece até a caminhada estar pronta: melhor a rua vazia por um instante do que boneco deslizando
    // grade ao longo da avenida (4 m por casa, uma fileira por calçada): cada um acha quem vem pela frente sem olhar o elenco inteiro
    // carro com peso por perto (o do jogador ou um batido, js/dirigir.js): quem está no caminho sai para o lado; quem é atingido cai (queda simples, sem boneco físico ainda) e levanta depois, ou fica no chão se a pancada foi forte.
    // criança e quem anda acompanhando alguém nunca caem: são empurrados para fora do carro.
    if (dt > 0 && perigos.length) for (const g of perigos){ const vf = g.vx * g.ux + g.vz * g.uz;
      for (let i = 0; i < n; i++){ const p = peds[i]; if (Math.abs(p.x - g.x) > 20 || Math.abs(p.z - g.z) > 20 || p.caiT > 0) continue;
        const dx = p.x - g.x, dz = p.z - g.z, lx = dx * g.ux + dz * g.uz, lz = -dx * g.uz + dz * g.ux, s = lz >= 0 ? 1 : -1, frente = vf >= 0 ? lx : -lx;
        if (Math.abs(lx) < g.hl + .25 && Math.abs(lz) < g.hw + .25){
          if (p.crianca || (p.lider !== undefined && p.lider < n) || g.v < 2){ const e = g.hw + .35 - Math.abs(lz); p.x += -g.uz * s * e; p.z += g.ux * s * e; }
          else { p.caiT = g.v > 9 ? 1e9 : 6 + g.v * 1.3; p.cai = p.cai || 0; p.kx = g.vx * .6; p.kz = g.vz * .6; p.caiYaw = Math.atan2(g.vx, g.vz); p.paraT = Math.min(p.caiT, 1e6); atropelados++; nCaidos++;
            if (aoAtropelar && aoAtropelar(i, p, g)){ p.boneco = true; p.kx = 0; p.kz = 0; } }
          continue; }
        // quem está no caminho percebe o carro a uns 0,75 s de distância, leva de 0,35 a 0,67 s para reagir (cada um o seu tempo) e só então sai para o lado, a 3,2 m/s: devagar todos escapam; depressa, quem está bem na frente não dá tempo
        if (frente > 0 && frente < 2 + g.v * .75 && Math.abs(lz) < g.hw + 1.4){ if (!(p.alertaAte > tVida)){ p.reageEm = tVida + .35 + (i % 5) * .08; fugas++; } p.alertaAte = tVida + 1; p.pressaT = 1.5;
          if (tVida >= p.reageEm){ const passo = 3.2 * dt; p.x += -g.uz * s * passo; p.z += g.ux * s * passo; } } } }
    if (dt > 0 && nCaidos > 0){ nCaidos = 0; for (let i = 0; i < n; i++){ const p = peds[i]; if (!(p.caiT > 0)){ if (p.cai > 0){ p.cai = Math.max(0, p.cai - dt * 1.1); nCaidos++; } continue; }
        nCaidos++; p.caiT -= dt; p.cai = Math.min(1, (p.cai || 0) + dt * 3.4); p.x += p.kx * dt; p.z += p.kz * dt; const k = Math.exp(-dt * 3.2); p.kx *= k; p.kz *= k; if (p.caiT > 0) p.paraT = Math.max(p.paraT, .4); } }
    cab.fill(-1); for (let i = 0; i < n; i++){ const p = peds[i], c = (p.z > 0 ? 151 : 0) + Math.max(0, Math.min(149, (p.x - JAN.c + 300) >> 2)); prox[i] = cab[c]; cab[c] = i; }
    if (dt > 0 && n > 0){ const hc = horaCena ? horaCena() : { h: 15, dia: 3 }, chuva = U.rain.value, q = Math.max(1, Math.ceil(n * dt)); for (let k = 0; k < q; k++){ iPensa = (iPensa + 1) % n; pensa(peds[iPensa], iPensa, hc, chuva); } }
    nDesvio = 0; vez++; const camX = camAtual ? camAtual.position.x : 0;
    for (let i = 0; i < n; i++){ const p = peds[i], segue = p.lider !== undefined && p.lider < n;
      if (!RUA && p.v > 0 && !segue && !(p.caiT > 0)){ const rel = p.x - JAN.c; if (rel > 300) p.x -= 600; else if (rel < -300) p.x += 600; }      // a rua cheia acompanha o jogador: quem fica 300 m para trás reaparece 300 m à frente
      if (p.paraT > 0) p.paraT -= dt; else if (p.fx !== undefined) p.fx = undefined; if (p.pressaT > 0) p.pressaT -= dt;
      if (segue){ const Ld = peds[p.lider]; p.dir = Ld.dir; p.x = Ld.x - Ld.dir * .15; p.z = Ld.z + p.dzPar; p.parado = Ld.parado; p.pressaT = Ld.pressaT; p.va = Ld.va; p.espera = Ld.espera; }
      else { p.parado = p.paraT > 0;
        if (!RUA && p.v > 0 && !p.parado){
          const v = p.pressaT > 0 && people ? Math.max(p.v, people.vRapida(i)) * 1.12 : p.v;       // quem foi insultado aperta o passo
          // desvio: quem está encostado ou lado a lado, quem vem de frente (até 5 m) pela mesma linha, quem está parado ou mais lento logo adiante, e o jogador
          const lado = p.z > 0 ? 151 : 0, c0 = Math.max(0, Math.min(149, (p.x - JAN.c + 300) >> 2)); urg = 0; esc = 0; sinal = 0; vmax = v; toque = 0; nToque = 0;
          const par = p.seg !== undefined && p.seg < n ? peds[p.seg] : null;        // quem anda em dupla desvia pelos dois: o de trás acompanha o da frente
          if (p.x - camX > 75 || p.x - camX < -75){ p.dE = undefined; }                                                      // longe da câmera (figuras planas) ninguém vê o desvio: só vale o caminho em volta dos obstáculos
          else if (((i + vez) & 1) && p.dE !== undefined){ esc = p.dE; sinal = p.dS; urg = p.dU; vmax = Math.min(v, p.dV); }      // cada pessoa refaz a conta um quadro sim, um não (metade em cada quadro); no outro, repete a decisão
          else {
            for (let k = -1; k < 3; k++){ const c = c0 + k * p.dir; if (c < 0 || c > 149) continue;
              for (let j = cab[lado + c]; j >= 0; j = prox[j]){ const o = peds[j]; if (j === i || o === par) continue; ve(p, o, v, i < j); if (par) ve(par, o, v, i < j); } }
            if (jog.on && (jog.z > 0) === (p.z > 0)){ ve(p, jog, v, true); if (par) ve(par, jog, v, true); }
            // fila lado a lado: quem já tem três do mesmo rumo na sua linha (a calçada inteira, contando os pares) segura o passo até ficar para trás; quem tem o número menor segue. Assim a fila de quatro ou mais se desfaz em 1 ou 2 s
            { let lado3 = par ? 1 : 0; for (let k = -1; k < 2; k++){ const c = c0 + k; if (c < 0 || c > 149) continue; for (let j = cab[lado + c]; j >= 0; j = prox[j]){ const o = peds[j], dono = o.lider !== undefined && o.lider < n ? o.lider : j; if (dono < i && o.dir === p.dir && o.v > 0 && !o.parado){ const dx = (o.x - p.x) * p.dir; if (dx > -.35 && dx < 1.1) lado3++; } } } if (lado3 >= 3) vmax = Math.min(vmax, v * .45); }
            if (nToque){ esc = Math.min(1, Math.abs(toque)); sinal = Math.sign(toque); urg = 3; }
            if (nToque > 1 && !par && Math.abs(toque) < .3) vmax = Math.min(vmax, v * .5);      // espremido entre duas pessoas (ou no meio de uma dupla): segura o passo e sai por trás
            p.dE = esc; p.dS = sinal; p.dU = urg; p.dV = vmax;
          }
          const lin = p.z > 0 ? 1 : 0, k0 = Math.max(0, Math.min(MUNDO.n - 1, Math.round(p.x) + 350)), k1 = Math.max(0, Math.min(MUNDO.n - 1, Math.round(p.x + p.dir * 2) + 350)), k2 = Math.max(0, Math.min(MUNDO.n - 1, Math.round(p.x + p.dir * 4) + 350));
          const lim = Math.min(zMax[lin][k1], zMax[lin][k2]), chao0 = Math.max(cLo[lin][k0], cLo[lin][k1], cLo[lin][k2]), chao = chao0 && par ? chao0 + .72 : chao0, ka = iB[lin][k0] ? k0 : (iB[lin][k1] ? k1 : k2), ia = iA[lin][ka], ib = iB[lin][ka];
          let az = Math.abs(p.z0); if (az < chao) az = chao; if (az > lim) az = Math.max(lim, 16.2);
          const rt = ib ? rota[lin][ka] : 0, fr = (Math.abs(p.z0) - 17.5) / 3.8;
          if (rt === 1){ const pe = Math.max(chao, par ? 16.4 : 15.9); az = Math.min(ia, pe + fr * (ia - pe)); }       // ilha no meio da calçada (entrada do metrô): todos passam pelo lado da rua, cada um na sua mão
          else if (rt === 2) az = (p.dir > 0) !== (lin === 1) ? (par ? 15.3 : 14.95 + fr * .3) : ib + .05 + fr * .4 + (par ? .5 : 0);       // banca de jornal colada na entrada do metrô: quem vai num sentido passa rente aos prédios, quem vem no outro passa entre a banca e o meio-fio
          const alvoZ = Math.sign(p.z0) * az;
          const zAntes = p.z, aq = Math.abs(p.z), fora = rt === 2 ? Math.abs(aq - az) > .35 : (aq < chao - .05 || aq > lim + .2 || (rt === 1 && aq > ia + .05)); p.z += Math.max(-.6 * dt, Math.min(.6 * dt, (alvoZ - p.z) * Math.min(1, dt * 1.2))) * (fora ? 1 : 1 - esc);      // obstáculo fixo à frente manda mais do que o espaço entre as pessoas
          if (esc > 0){ nDesvio++; const passo = esc * (urg > 2 ? VLADO[1] : VLADO[0]) * dt, a0 = Math.abs(p.z); let hi = Math.max(a0, lim + .15), lo = Math.min(a0, Math.max(Math.min(17.1, lim - .6), chao - .15));
            if (rt === 1){ hi = Math.max(a0, Math.min(hi, ia + .15)); lo = Math.min(a0, Math.max(chao - .15, par ? 16.3 : 15.7)); } else if (rt === 2){ lo = Math.min(a0, az - .25); hi = Math.max(a0, az + .3); }      // o desvio não empurra ninguém para o meio-fio nem para dentro do prédio:
            let zn = p.z + sinal * passo, a1 = Math.abs(zn); if (a1 > hi || a1 < lo){ zn = p.z - sinal * passo; a1 = Math.abs(zn); }                                                // sem espaço daquele lado, vai pelo outro
            if (a1 <= hi && a1 >= lo) p.z = zn; }
          if (vmax < .2){ p.tEsp = (p.tEsp || 0) + dt; if (p.tEsp > 2.5) vmax = v * .6; if (p.tEsp > 5) p.tEsp = 0; } else p.tEsp = 0;       // paciência: depois de 2,5 s sem passagem, segue mesmo assim (melhor do que uma fila parada para sempre)
          if (vmax < .2) p.esperaT = .5; else if (p.esperaT > 0) p.esperaT -= dt; p.espera = p.esperaT > 0;       // sem passagem, espera atrás em vez de atravessar a pessoa
          if (dt > 0 && Math.abs(p.z - zAntes) > .8 * dt) p.z = zAntes + Math.sign(p.z - zAntes) * .8 * dt;      // ninguém escorrega de lado mais depressa do que um passo largo
          // o passo de lado ganha e perde velocidade aos poucos (2 m/s²): ninguém sai de lado num estalo
          if (dt > 0){ const vl = (p.z - zAntes) / dt, va = p.vl || 0; p.vl = va + Math.max(-2 * dt, Math.min(2 * dt, vl - va)); p.z = zAntes + p.vl * dt; }
          if (dt > 0) p.vz = (p.vz || 0) + ((p.z - zAntes) / dt - (p.vz || 0)) * Math.min(1, dt * 5);      // para o corpo virar um pouco para o lado em que desvia, em vez de deslizar de lado
          p.va = Math.min(v, vmax); p.x += p.dir * p.va * dt;
        }
      }
      // rosto: quem parou para falar vira para o jogador; depois volta aos poucos para onde estava olhando
      if (p.parado || (p.olha !== undefined && !RUA)){ const nat = p.v === 0 ? (p.z > 0 ? Math.PI : 0) : (p.dir > 0 ? 1.5708 : -1.5708);
        if (p.parado){ if (p.olha === undefined) p.olha = nat; p.olha += volta(Math.atan2((p.fx !== undefined ? p.fx : jog.x) - p.x, (p.fx !== undefined ? p.fz : jog.z) - p.z) - p.olha) * Math.min(1, dt * 7); }
        else { const d = volta(nat - p.olha); p.olha += d * Math.min(1, dt * 7); if (Math.abs(d) < .04) p.olha = undefined; } }
      const y = groundH(p.x, p.z);
      M.makeTranslation(p.x, y + .1, p.z); blob.setMatrixAt(i, M);
      if (!pronto && i < 84){ M.compose(v3.set(p.x, y, p.z), p.dir > 0 ? q0 : q1, one.set(p.sc, p.sc, p.sc)); pedMesh.setMatrixAt(i, M); }     // bonecos simples só enquanto os avatares não chegam, e no máximo 84 (cada um pesa 1,6 mil triângulos)
    }
    blob.count = n; blob.instanceMatrix.needsUpdate = true;
    if (!pronto){ one.set(1, 1, 1); pedMesh.count = Math.min(n, 84); pedMesh.instanceMatrix.needsUpdate = true; }
    else people.update(dt, camAtual, n);
  }
  // avatares com esqueleto: quando terminam de carregar, tomam o lugar dos bonecos de blocos
  let people = null;
  // só começam a baixar quando main.js pede (depois do cenário), para não disputar a rede e o processador com a primeira imagem
  let liberarPele = null; const peleLiberada = new Promise((ok) => { liberarPele = ok; });      // main.js libera o download dos modelos com esqueleto depois do cenário
  let pedir = null; const peopleReady = new Promise((ok) => { pedir = () => { pedir = () => {};
    makePeople(scene, peds, () => ({ ...(horaCena ? horaCena() : {}), chuva: U.rain.value, temp: tempAgora ? tempAgora() : 22 }), peleLiberada, RUA).then((p) => { people = p; return true; }).catch((e) => { console.warn('Avatares não carregaram, ficam os bonecos simples:', e); return false; }).then(ok); }; });

  return {
    rua: RUA,
    vehicles: veh,
    // o jogador assume um carro: ele sai da fila da faixa e passa a ser levado pela física; os outros o tratam como obstáculo
    tomar(c){ if (c.fora) return; if (RUA) RUA.toma(c); const l = lanesMap.get(c.lane); if (l){ const k = l.indexOf(c); if (k >= 0) l.splice(k, 1); } c.fora = true; c.antiga = null; c.zAlvo = undefined; c.vlat = 0; c.rumo = 0; c.rumoM = 0; c.pitch = 0; c.ux = c.dir; c.uz = 0; },
    // o carro batido volta para o trânsito, na faixa mais próxima da mão em que está
    devolver(c, mao){ if (RUA) return RUA.devolve(c, mao); const az = Math.abs(c.z); let k = 0; for (let i = 1; i < 4; i++) if (Math.abs(L.LANES[i] - az) < Math.abs(L.LANES[k] - az)) k = i; c.dir = mao; c.lane = mao * (k + 1); let l = lanesMap.get(c.lane); if (!l){ l = []; lanesMap.set(c.lane, l); lanes.push(l); } l.push(c); c.fora = false; c.zAlvo = mao * L.LANES[k]; c.vlat = 0; c.espera = 20; c.v = 0; c.brake = false; },
    set perigos(v){ perigos = v || []; },
    // endereço de teste: põe um adulto parado num ponto (longe da câmera ele é buscado; nunca criança, ambulante ou quem anda acompanhado)
    plantar(x, z, seg, desde = 0){ for (let i = desde; i < nAtivos; i++){ const p = peds[i]; if (p.v > 0 && !p.crianca && !p.vendedor && p.lider === undefined && p.seg === undefined && !(p.caiT > 0)){ p.x = x; p.z = z; p.z0 = z; p.paraT = seg; return i; } } return -1; }, set aoAtropelar(f){ aoAtropelar = f; }, acordaCaidos(){ nCaidos++; }, set batida(v){ batida = v ? { x: v.x, z: v.z, t: tVida } : null; },
    get cerebro(){ return { compras, encontros, olharam }; },
    // o que as pessoas mais próximas da câmera estão pensando e fazendo (tecla I): [{ x, y, z, txt }]
    pensamentos(cam, max = 24){ const out = [], cx = cam.position.x, cz = cam.position.z; for (let i = 0; i < nAtivos; i++){ const p = peds[i], d2 = (p.x - cx) * (p.x - cx) + (p.z - cz) * (p.z - cz); if (d2 < 1100 && p.ficha) out.push([d2, i]); }
      out.sort((a, b) => a[0] - b[0]); return out.slice(0, max).map(([, i]) => { const p = peds[i]; return { i, x: p.x, y: groundH(p.x, p.z) + 1.78 * p.sc * (1 - .8 * (p.cai || 0)) + .2, z: p.z, txt: INT[p.ficha.it] + ' · ' + oQueFaz(p) }; }); },
    intencoes(){ const c = {}; for (let i = 0; i < nAtivos; i++){ const f = peds[i].ficha; if (f) c[INT[f.it]] = (c[INT[f.it]] || 0) + 1; } return c; }, get atropelados(){ return atropelados; }, get desvios(){ return desvios; }, get fugas(){ return fugas; }, get caidos(){ return peds.filter((p, i) => i < nAtivos && p.caiT > 0).length; },
    set congela(v){ congela = !!v; }, carregarPessoas(){ pedir(); }, liberarPele(){ liberarPele(); }, set horaCena(f){ horaCena = f; }, set temperatura(f){ tempAgora = f; }, get pessoasNaRua(){ return Math.max(0, nAtivos); }, peopleReady, carsReady, get cars(){ return cars; }, peds, get people(){ return people; },
    jogador: jog, VLADO, corredor: { zMax, cLo, iA, iB, rota }, get desviando(){ return nDesvio; },
    // a pessoa mais próxima na frente de quem olha, até 2,4 m
    perto(px, pz, fx, fz){ let m = -1, md = 2.4 * 2.4; for (let i = 0; i < nAtivos; i++){ const p = peds[i], dx = p.x - px, dz = p.z - pz, d2 = dx * dx + dz * dz; if (d2 < md && d2 > .01 && dx * fx + dz * fz > .72 * Math.sqrt(d2)){ md = d2; m = i; } } return m; },
    // conversar: a pessoa (e o par dela) para e vira para o jogador; insultar: responde e aperta o passo. Sem empurrão: isso depende do boneco articulado
    // conversa em andamento: segura a pessoa parada e virada para o jogador por mais seg segundos; solta: segue a vida (brava aperta o passo; foge sai bem mais rápido)
    segura(i, seg){ const p = peds[i], dono = p.lider !== undefined && p.lider < nAtivos ? peds[p.lider] : p; if (!(dono.paraT > 0)) this.abordar(i, 'conversar'); dono.paraT = Math.max(dono.paraT, seg); },
    solta(i, brava, foge){ const p = peds[i], dono = p.lider !== undefined && p.lider < nAtivos ? peds[p.lider] : p; dono.paraT = foge ? .05 : brava ? .2 : .9; if (dono.v > 0 && (brava || foge)) dono.pressaT = foge ? 14 : 9; },
    abordar(i, tipo){ const p = peds[i], dono = p.lider !== undefined && p.lider < nAtivos ? peds[p.lider] : p; p.fx = dono.fx = undefined; dono.compraAte = dono.papoAte = dono.viuAte = 0; if (tipo === 'conversar') dono.paraT = 4.5; else { dono.paraT = 1.3; if (dono.v > 0) dono.pressaT = 9; } },
    // o jogador a pé não atravessa ninguém: é afastado para fora do corpo da pessoa; quem está andando cede um pouco para o lado
    esbarra(P, parado){ let quem = -1; const R = .55; for (let i = 0; i < nAtivos; i++){ const p = peds[i], dx = P.x - p.x; if (dx > R || dx < -R) continue; const dz = P.z - p.z, d2 = dx * dx + dz * dz; if (!(d2 < R * R)) continue;
        const d = Math.sqrt(d2), falta = R - d, nx = d > .002 ? dx / d : 0, nz = d > .002 ? dz / d : 1, cede = p.v > 0 && !p.parado && !(p.lider !== undefined && p.lider < nAtivos) ? .35 : 0;
        const dono = p.lider !== undefined && p.lider < nAtivos ? peds[p.lider] : p;      // quem anda em dupla se move pelo da frente
        if (parado && dono.v > 0 && !dono.parado){ dono.z -= nz * falta; dono.x -= nx * falta; if (dono !== p){ p.z -= nz * falta; p.x -= nx * falta; } } else { P.x += nx * falta; P.z += nz * falta; p.z -= nz * falta * cede; } quem = i; } return quem; },      // quem está parado não é arrastado pela multidão: é a pessoa que contorna
    update(dt, t, cam){
      hi = 0;
      const ph = phase(t);
      if (RUA) RUA.passo(congela ? 0 : dt, t, cam, { hora: horaCena, chuva: Math.min(1, U.rain.value), jogador: jog });
      camAtual = cam; updateSignals(ph); updateVehicles(congela ? 0 : dt, ph, cam); updatePeds(dt);
      // helicóptero ao longe
      const a = t * .035, hx = Math.cos(a) * 260, hz = -60 + Math.sin(a) * 200, bl = (t * 1.3) % 1 < .12 ? 1 : 0;
      H(hx, 190, hz, .9, .9, 1, 5); H(hx + 3, 189, hz, 1.6 * bl, .05, .05, 7); H(hx - 3, 189, hz, .05, 1.2 * (1 - bl), .2, 4);
      for (let i = hi; i < atmos.dynCount; i++) atmos.setHalo(i, 0, -99, 0, 0, 0, 0, 1);
    },
  };
}
