# v70: a camera nunca entra em nada (js/camera3.js)
import sys,shutil; D=sys.argv[1]+'/'; shutil.copy('/home/claude/dev67/camera3.js',D+'js/camera3.js')
def ed(p,l):
    s=open(D+p).read()
    for a,b in l:
        assert s.count(a)==1,(p,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+p,'w').write(s)
ed('js/main.js',[("import { livre as raioLivre, braco, PE } from './camera3.js","import { livre as raioLivre, braco, PE, semGente, medeCarro } from './camera3.js"),
("f = bracoPe.passo(dt, Math.min(1, raioLivre(P.x, y0, P.z, dx, dy, dz, life.vehicles)), comp);","f = semGente(P.x, y0, P.z, dx, dy, dz, bracoPe.passo(dt, Math.min(1, raioLivre(P.x, y0, P.z, dx, dy, dz, life.vehicles)), comp), life.peds, groundH);"),
("const pAnt = { x: 0, z: 0 }; function passoCorpo(dt){","medeCarro((c) => { const m = life.cars && life.cars.modelos[c.model]; return m && (m.info || m); });\nconst pAnt = { x: 0, z: 0 }; function passoCorpo(dt){")])
ed('js/dirigir.js',[("import { livre as raio } from './camera3.js","import { livre as raio, semGente } from './camera3.js"),
("const folga = .28 / dist; if (fCam > alvo + folga)","const folga = .045 / dist; if (fCam > alvo + folga)"),
("    py = Math.max(py, groundH(px, pz) + .35); if (!Number.isFinite(px + py + pz + th)){","""    py = Math.max(py, groundH(px, pz) + .35);
    // o ponto final saiu da reta (subiu, ou o chão empurrou): confere de novo até ele, e tira a câmera de dentro de gente e do próprio carro
    { let k = Math.min(1, raio(ax, ay, az, px - ax, py - ay, pz - az, life.vehicles, c) + .045 / dist); k = semGente(ax, ay, az, px - ax, py - ay, pz - az, k, life.peds, groundH); px = ax + (px - ax) * k; py = ay + (py - ay) * k; pz = az + (pz - az) * k; const ux = Math.cos(c.yawF), uz = -Math.sin(c.yawF), lx = (px - e.x) * ux + (pz - e.z) * uz, lz = -(px - e.x) * uz + (pz - e.z) * ux; if (Math.abs(lx) < info.len / 2 + .15 && Math.abs(lz) < info.larg / 2 + .15) py = Math.max(py, e.y + info.alt + .2); }
    if (!Number.isFinite(px + py + pz + th)){""")])
# o transito anda depois de a camera ser posta: confere de novo com todo mundo no lugar final do quadro
ed('js/main.js',[("life.update(dt, t, camera); if (MISSAO) MISSAO.passo(dt); const a1","life.update(dt, t, camera); confereCam(); if (MISSAO) MISSAO.passo(dt); const a1"),
("medeCarro((c) => {","""function confereCam(){ const d = dirigir.dirigindo; if (fly || !entered || (d ? dirigir.camModo === 1 : !camPe || !corpo)) return; const c = d ? dirigir.meu : null, i = c && life.cars.modelos[c.model], x = c ? c.x : P.x, z = c ? c.z : P.z, y = c ? (c.yF || 0) + ((i.info || i).alt || 1.45) * .62 + .4 : P.y - .04, p = camera.position, dx = p.x - x, dy = p.y - y, dz = p.z - z, comp = Math.hypot(dx, dy, dz); if (!(comp > .3)) return;
  const l = raioLivre(x, y, z, dx, dy, dz, life.vehicles, c), f = semGente(x, y, z, dx, dy, dz, Math.min(1, l + .045 / comp), life.peds, groundH); if (f < 1){ p.set(x + dx * f, y + dy * f, z + dz * f); U.cam.value.copy(p); GU.uCam.value.copy(p); } }
medeCarro((c) => {""")])
# carro batido que sai de cena: a lista de pancadas sumia sem avisar o contador; quebrava o quadro ou deixava o proximo carro da vaga ja amassado
ed('js/rua/jogo.js',[("c.sim = 0; c.golpes = null; c.ficha = null;","c.sim = 0; if (c.golpes && c.golpes.length){ c.golpes = []; c.danoV = (c.danoV || 0) + 1; } c.ficha = null;")])
ed('js/cars.js',[("resumo(c.golpes, dadosD, c.iDano * 64)","resumo(c.golpes || [], dadosD, c.iDano * 64)")])
