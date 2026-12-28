// Ponto único de entrada da luz: junta céu, sombra, sondas, noite e revelação. O jogo só fala com este arquivo.
import { THREE, QUALIDADES, APELIDO_Q, relogio } from './base.js?v=2612282233';
import { Fumaca } from './fumaca.js?v=2612282233';
import { Neblina } from './neblina.js?v=2612282233';
import { uniformesSombra, GLSL_SOMBRA, SombraSol } from './sombra.js?v=2612282233';
import { uniformesNoite, GLSL_NOITE, Noite } from './noite.js?v=2612282233';
import { uniformesSonda, GLSL_SONDA, Sondas } from './rebatida.js?v=2612282233';
import { uniformesCeu, uniformesNuvemRua, GLSL_NUVEM_RUA, Ceu } from './ceu.js?v=2612282233';
import { Revelacao, tomDe } from './cor.js?v=2612282233';
import { Mapa } from './mapa.js?v=2612282233';
import { Assado } from './assado.js?v=2612282233';
import { Lataria } from './lataria.js?v=2612282233';
const SC = new THREE.Color();
import * as ASTRO from './astro.js?v=2612282233';
export { ASTRO, QUALIDADES };
export * from './noite.js?v=2612282233';
export * from './pedir.js?v=2612282233';

// uniforms que todo material da cidade recebe (junto dos que ele já tem: uSunDir, uSunCol, uAmb, uLampOn, uDay)
export const ULUZ = { uFsN: { value: 0 }, uFsA: { value: [0, 1, 2].map(() => new THREE.Vector4()) }, uFsB: { value: [0, 1, 2].map(() => new THREE.Vector4()) }, uFsR: { value: [0, 1, 2].map(() => new THREE.Vector2()) }, ...uniformesSombra(), ...uniformesNoite(), ...uniformesSonda(), ...uniformesNuvemRua() };
// Trecho de GLSL que substitui o LAMP do shared.js. Mantém os nomes antigos (sunLight, sunShadow, lampLight, lampGlow, vitrineLight, parkLight), então nenhum shader precisa ser reescrito.
export const GLSL_LUZ = /* glsl */`
precision highp sampler3D;
uniform float uShOn;
const vec3 LAMP_COL = vec3(0.93, 0.97, 1.0);
uniform float uLampOn, uDay; uniform vec3 uSunDir, uSunCol, uAmb;
${GLSL_SOMBRA}${GLSL_NOITE}${GLSL_SONDA}${GLSL_NUVEM_RUA}
vec3 sunLight(vec3 N){ return uSunCol*max(dot(N, uSunDir), 0.); }
// sombra da coluna de fumaça: do ponto ao sol, quanto passa perto do eixo dela. Sem fumaça, um teste só
uniform int uFsN; uniform vec4 uFsA[3], uFsB[3]; uniform vec2 uFsR[3];
float sombraFumaca(vec3 w){ float s = 0.; for(int i = 0; i < 3; i++){ if(i >= uFsN) break; vec3 a = uFsA[i].xyz, e = uFsB[i].xyz - a, d = uSunDir, r = a - w; if(dot(r.xz, r.xz) > 900.) continue; float b = dot(d, e), ee = dot(e, e), dn = max(ee - b*b, 1e-3), k = clamp((b*dot(d, r) - dot(e, r))/dn, 0., 1.), t = max(dot(a + e*k - w, d), 0.); vec3 q = a + e*k - w - d*t; float R = mix(uFsR[i].x, uFsR[i].y, k), m = dot(q, q)/(R*R); s += uFsA[i].w*exp(-m*1.6)*(.72 + .28*sin(k*17. - uFsB[i].w + q.x*2.)); } return exp(-s); }
float sunShadow(vec3 w, vec3 N){ if(uSunDir.y < -.02) return 1.; float s = sombraSol(w, N)*nuvemSombra(w); if(uFsN > 0 && s > .01) s *= sombraFumaca(w); return s; }
float sunShadow(vec3 w){ return sunShadow(w, uSunDir*.8); }
vec3 lampLight(vec3 P, vec3 N){ return luzes(P, N, 1.); }
vec3 lampGlow(vec3 P){ return luzesNoAr(P); }
vec3 parkLight(vec3 P){ return vec3(0.); }          // os postes do parque agora são luzes da grade
vec3 vitrineLight(vec3 P, vec3 N){ float lado = P.z > 0. ? 1. : -1., az = abs(P.z); if(az < 13.5 || az > 40. || P.y > 9. || uLampOn < .02) return vec3(0.);
  float d = max(23. - az, 0.); return vec3(1., .8, .55)*(loja(P.x, lado)*uLampOn*(1./(1. + d*d*.09))*(.35 + .65*max(dot(N, vec3(0., 0., lado)), 0.))*exp(-max(P.y - 3., 0.)*.5)); }
`;

const mix = THREE.MathUtils.lerp, sm = THREE.MathUtils.smoothstep, c3 = (a, b, t) => a.map((v, i) => mix(v, b[i], t)), vz = (a, k) => a.map((v) => v * k);

export class Luz {
  // U: uniforms globais do jogo (shared.js). luzesFixas: lista de noite.js. loja(x, lado): brilho da vitrine naquele metro
  constructor({ renderer, scene, camera, U, qualidade = 'alta', area, pegaLuzes = () => [], loja = null }){
    this.r = renderer; this.scene = scene; this.cam = camera; this.U = U; this.q = QUALIDADES[APELIDO_Q[qualidade] || qualidade]; this.nome = APELIDO_Q[qualidade] || qualidade; this.rel = relogio(renderer);
    this.mapa = new Mapa(area); this.sombra = new SombraSol({ renderer, scene, uniforms: ULUZ, qualidade: this.q }); this.noite = new Noite({ uniforms: ULUZ, mapa: this.mapa, qualidade: this.q }); this.sondas = new Sondas({ uniforms: ULUZ, mapa: this.mapa }); this.uCeu = uniformesCeu(); this.ceu = new Ceu({ renderer, scene, uniforms: this.uCeu, uniformsRua: ULUZ, U, qualidade: this.q }); this.revela = new Revelacao({ renderer, camera, uniformsLuz: ULUZ, qualidade: this.q, relogio: this.rel });
    this.fumaca = new Fumaca({ renderer, camera, U, uniforms: ULUZ, glsl: GLSL_LUZ, base: new URL('./fumaca-', globalThis.LUZ_DADOS || import.meta.url).href }); this.revela.fumaca = this.fumaca; this.revela.baixa = this.baixa = new Neblina({ camera, U, uniforms: ULUZ, glsl: GLSL_LUZ }); this.cena = [];
    this.pegaLuzes = pegaLuzes; this.loja = loja; this.pronta = false; this.antes = new THREE.Vector3(1e9, 0, 0); this.yaw = null; this.vivas = [];
  }
  qualidade(n){ n = APELIDO_Q[n] || n; if (n === this.nome || !QUALIDADES[n]) return; this.nome = n; this.q = QUALIDADES[n]; this.sombra.qualidade(this.q); this.noite.qualidade(this.q); this.ceu.qualidade(this.q); this.revela.qualidade(this.q); }
  // chamar quando a cidade terminou de montar (e de novo se ela mudar): mapa de alturas, luzes fixas e paredes
  assa(){ this.sombra.varre(); this.sombra.sincroniza(false); this.mapa.captura(this.r, this.sombra.palco); this.base = this.pegaLuzes(); this.lista = this.base.concat(...(this.donos ? this.donos.values() : [])); this.sujo = false; const cheias = this.noite.assa(this.lista); if (this.loja) this.noite.lojas(this.loja); this.sondas.fase = 0; this.sondas.tarefa = null; this.sondas.solFeito.set(0, 0, 0); this.pronta = true; return { luzes: this.noite.fixas.length, casasCheias: cheias }; }
  // Do tempo para a luz. s: { elev, az, cloud, rain, fog, wet, windXZ } como em env.js; velho: o que o env.js já calculava (vale à noite)
  deriva(s, velho, data = new Date()){
    const cob = s.cloud, turvo = 2.4 + 1.6 * (1 - Math.abs(cob - .4)) + s.fog * 3, el = ASTRO.refrata(s.elev), C = this.ceu.mede(Math.max(el, -14), turvo), cheio = sm(cob, .78, .99), dia = velho.day, alto = Math.max(0, Math.sin(Math.max(el, 0) * Math.PI / 180)), E = this.uCeu.uE0.value / Math.PI;
    const sol = vz(C.sol, (1 - cheio) * (1 - s.fog * .85) * (1 - Math.min(1, s.rain * 1.6))), cinza = E * (.05 + .3 * Math.pow(alto, .9)) * sm(el, -7, 6) * (1 - .45 * s.rain - .15 * s.fog), nub = [cinza * .95, cinza, cinza * 1.07];
    const amb = c3(vz(C.amb, 1.3 + cob * .4), nub, cheio).map((v, i) => v + velho.amb[i] * (1 - dia) * .34), hor = c3(c3(C.hor, C.frente, .35), vz(nub, .92), Math.max(cheio, s.fog)), nebl = hor.map((v, i) => v * .9 + velho.fog[i] * (1 - dia) * (.075 + .055 * cob));
    for (const [v, k] of [[amb, .5 - .22 * dia], [hor, .5], [nebl, .5]]){ const g = v[0] * .3 + v[1] * .55 + v[2] * .15; for (let i = 0; i < 3; i++) v[i] = g + (v[i] - g) * k; }      // o olho (e a câmera) compensa parte do azul da sombra
    const L = ASTRO.lua(data); this.e = { solDir: ASTRO.paraCena(s.az, el), solElev: el, luaDir: ASTRO.paraCena(L.az, L.elev), luaFase: L.fase, luaElev: L.elev, sideral: ASTRO.sideral(data), cob, chuva: s.rain, neblina: s.fog, turvo, vento: velho.wind, nebl, solCru: C.sol, solNuvem: vz(C.sol, 1 - s.rain * .55), ambNuvem: c3(C.amb, nub, cheio * .8).map((v) => v * 1.05), cidade: [.0058, .0045, .0037].map((v) => v * (1 - sm(el, -8, 1)) * Math.max(.8, 2.3 - 1.5 * cob)) };
    const d = this.e.solDir; if (d[1] < .02) d[1] = Math.max(d[1], el * Math.PI / 180); this.tom = tomDe({ elev: el, cob, chuva: s.rain });
    return { ...velho, sunDir: [...d], sunCol: sol, amb, hor, fog: nebl, zen: c3(C.amb, nub, cheio).map((v, i) => v * .8 + velho.zen[i] * (1 - dia)), sunDisc: 1, exposure: 1, bloom: 0, dens: velho.dens * mix(.62, .8 - .38 * (1 - Math.min(1, cob + s.rain + s.fog * 4)), dia) };
  }
  // o tempo muda aos poucos: o que o céu mostra persegue o alvo no mesmo ritmo do env.js
  suave(dt, tudo){ const a = this.e, k = tudo || !this.v ? 1 : 1 - Math.exp(-dt * .9); if (!this.v) this.v = JSON.parse(JSON.stringify(a)); const v = this.v; for (const n in a){ if (Array.isArray(a[n])) for (let i = 0; i < a[n].length; i++) v[n][i] += (a[n][i] - v[n][i]) * k; else if (n === 'sideral') v[n] = a[n]; else v[n] += (a[n] - v[n]) * k; }
    if (!this.tv || tudo) this.tv = JSON.parse(JSON.stringify(this.tom)); else for (const n in this.tom){ if (Array.isArray(this.tom[n])) this.tom[n].forEach((x, i) => { this.tv[n][i] += (x - this.tv[n][i]) * k; }); else this.tv[n] += (this.tom[n] - this.tv[n]) * k; } return v; }
  // no próximo quadro, tudo assenta na hora (teste, foto, teleporte)
  agora(){ this.pede = true; }
  // uma vez por quadro, antes de desenhar. tudo = sem suavizar nada (teleporte, teste, troca seca de hora)
  update(dt, t, tudo = false){ if (this.cinema) this.cinema(dt, t);
    const U = this.U, c = this.cam; if (!this.e) return; if (this.pede){ tudo = true; this.pede = false; } this.rel.quadro(); const e = this.suave(dt, tudo); const longe = this.antes.distanceTo(c.position) > 60; this.antes.copy(c.position); if (longe) tudo = true;
    c.updateMatrixWorld(); const sd = U.sunDir.value, solVe = Math.min(1, Math.max(U.sunCol.value.r, U.sunCol.value.g) / .25) * sm(sd.y, -.005, .03); ULUZ.uNoiteOn.value = U.lampOn.value; ULUZ.uSol2.value.copy(U.sunCol.value).multiplyScalar(1.15);
    this.rel.mede('ceu', () => this.ceu.update(c, e, dt, t, tudo)); this.rel.mede('sombra', () => this.sombra.update(c, sd, solVe > .02 ? Math.min(1, solVe * 1.5) : 0, t, tudo));
    if (this.sujo && this.pronta){ this.sujo = false; this.lista = this.base.concat(...this.donos.values()); this.noite.assa(this.lista); if (this.noite.cheias) console.warn(`Luz: ${this.noite.cheias} casas de 8 m com mais de 16 luzes paradas; as mais fracas dali não entram`); }
    const trocou = this.escolheTrecho(tudo); if (this.ass){ const nt = this.ass.j.lampadas ? 1 : 1 - Math.min(1, U.lampOn.value * 1.5); ULUZ.uAs0.value.w = this.semAssado ? 0 : nt; if (nt > .003 && !this.semAssado) this.rel.mede('assado', () => this.ass.passo(sd, SC.copy(U.sunCol.value).multiplyScalar(solVe > .02 ? 1 : 0), U.amb.value, U.lampOn.value, trocou)); }
    if (this.ardem && this.ardem.length) for (const a of this.ardem) this.fumaca.arde(a.c, a.info);      // carros em chamas: { c, info }, do main.js. Volume da cabine e coluna
    { const S = this.fumaca.viva ? this.fumaca.sombras : [], n = ULUZ.uFsN.value = sd.y > .02 ? Math.min(3, S.length) : 0; for (let i = 0; i < n; i++){ const s = S[i]; ULUZ.uFsA.value[i].set(s.x, s.y, s.z, s.k); ULUZ.uFsB.value[i].set(s.tx, s.ty, s.tz, t * 1.7 % 6283); ULUZ.uFsR.value[i].set(s.r0, s.r1); } }
    if (this.fumaca.viva){ this.fumaca.passo(dt, t); const n = this.scene.fog; this.revela.nev = n ? { r: n.color.r, g: n.color.g, b: n.color.b, d: Math.min(n.density, .004) } : null; }
    else if (!this.fumaca.quente && this.pronta && (this.espFum = (this.espFum || 0) + dt) > 12) this.fumaca.aquece().catch(() => {});
    { const F = this.fumaca, Q = [...(this.ardem && this.ardem.length ? F.clarao(this.ardem, dt, t, U.lampOn.value) : []), ...(F.viva ? F.luzes : []), ...this.cena], D = (l) => (l.cor[0] + 2) * l.alc / (60 + (l.x - c.position.x) ** 2 + (l.z - c.position.z) ** 2); if (Q.length > 6) Q.sort((a, b) => D(b) - D(a)); const n = ULUZ.uFoN.value = Math.min(6, Q.length); for (let i = 0; i < n; i++){ const l = Q[i]; ULUZ.uFoP.value[i].set(l.x, l.y, l.z, l.alc); ULUZ.uFoC.value[i].set(...l.cor, l.mole ?? 1); const k = l.carro; if (k){ ULUZ.uFoA.value[i].set(k.x, k.z, k.topo, 1); ULUZ.uFoD.value[i].set(k.dx, k.dz, k.c, k.l); } else ULUZ.uFoA.value[i].w = 0; } }
    this.noite.anda(U.lampOn.value > .02 ? this.vivas : [], c); if (this.pronta) this.sondas.passo(sd, U.day.value * (solVe > .02 ? 1 : 0), this.lista, tudo ? Infinity : this.sondas.fase < 2 || !ULUZ.uSoOn.value ? 5 : 1);
    const y = Math.atan2(c.matrixWorld.elements[8], c.matrixWorld.elements[10]); let g = this.yaw === null ? 0 : y - this.yaw; g -= Math.round(g / 6.28318) * 6.28318; this.yaw = y; if (tudo) this.revela.zera = true;
    this.revela.ajusta({ tom: this.tomCena ? { ...this.tv, chave: this.tv.chave * (this.tomCena.chave || 1), max: this.tv.max * (this.tomCena.max || 1), contraste: this.tv.contraste * (this.tomCena.contraste || 1), sat: this.tv.sat * (this.tomCena.sat || 1) } : this.tv, solDir: sd, solCor: U.sunCol.value, solVe, neblina: e.neblina, dens: U.fogDensity.value, dt, t, chuva: this.q.taps ? sm(U.rain.value, .05, .4) * .8 : 0, feixes: U.lampOn.value > .05 ? { fixas: this.lista || [], vivas: this.vivas, forca: U.lampOn.value * (.0014 + .0085 * U.rain.value + .02 * (e.neblina || 0)) } : null, giro: [Math.max(-.02, Math.min(.02, g * .35)), 0] });
    // carros: { x, y (chão), z, dx, dz (para onde aponta), c (comprimento), l (largura), h (altura), vao (vão livre), cai (caída do chão por metro no eixo) }; os 24 mais perto
    { const A = this.carrosP ||= []; A.length = 0; for (const k of this.carros || []){ k._d = Math.hypot(k.x - c.position.x, k.z - c.position.z); if (k._d < 62) A.push(k); } A.sort((a, b) => a._d - b._d); const u = this.revela.mTela.uniforms, n = Math.min(24, A.length);
      for (let i = 0; i < n; i++){ const k = A[i]; u.uCa.value[i].set(k.x, k.y || 0, k.z, k.vao || .2); u.uCb.value[i].set(k.c / 2, k.l / 2, k.dx, k.dz); u.uCc.value[i].set(k.cai || 0, (k.h || 1.45) * .62); } u.uCaN.value = n; }
    // gente: { x, y (chão), z, r }; as 28 mais perto fazem sombra de contato
    { const G = this.gente || [], A = this.genteP ||= []; A.length = 0; for (const p of G){ const d = Math.hypot(p.x - c.position.x, p.z - c.position.z); if (d < 45){ p._d = d; A.push(p); } } A.sort((a, b) => a._d - b._d); const u = this.revela.mTela.uniforms, n = Math.min(28, A.length); for (let i = 0; i < n; i++) u.uPe.value[i].set(A[i].x, A[i].y || 0, A[i].z, A[i].r || .27); u.uPeN.value = n; }
    if (this.q.lataria && this.pronta && !this.semLataria){ this.lataria ||= new Lataria({ renderer: this.r, scene: this.scene, U, lado: this.q.lataria }); this.rel.mede('lataria', () => this.lataria.queima(this.fumaca), this.lataria.passo(c, t, tudo, this.ceu.mCeu.uniforms)); }
    this.revela.treme();
  }
  // cabine: { x, y, z, dx, dz, teto: [altura, frente, trás], peitoril, meia, parabrisa } do carro em que a câmera está; null desliga. porta: { x, y, z, nx, nz, meia, aberta, recuo, alto, cor }
  get clarao(){ return this.ceu.clarao || 1; } set clarao(k){ this.ceu.clarao = k; }      // quanto a cidade clareia o céu, na hora, sem esperar o tempo assentar
  set cabine(k){ const u = ULUZ; if (!k){ u.uCabP.value.w = 0; return; } u.uCabP.value.set(k.x, k.y, k.z, 1); u.uCabD.value.set(k.dx, k.dz, k.teto[1], k.teto[2]); u.uCabH.value.set(k.teto[0], k.peitoril, k.meia, k.parabrisa); }
  set porta(k){ const u = ULUZ; if (!k){ u.uPoA.value.w = 0; return; } u.uPoA.value.set(k.x, k.y, k.z, k.aberta); u.uPoN.value.set(k.nx, k.nz, k.meia, k.recuo ?? 2.3); u.uPoC.value.set(...k.cor, k.alto ?? 2.6); }
  // foco de cinema (foco.js): { d: metros até o nítido, f: abertura } ou null
  set foco(v){ this.revela.focoOp = v; } get foco(){ return this.revela.focoOp; }
  // ---- pedidos dos colegas ----
  // luzes paradas de alguém (letreiros de uma loja, uma obra): chave é o dono; lista vazia tira. Rebate na grade no próximo quadro, uma vez só por mais que chamem
  fixa(chave, lista){ (this.donos ||= new Map()).set(chave, lista || []); this.sujo = true; }
  // o que chega do lado de fora de uma janela agora: { dirSol, sol, ceu, veSol }. j: { x, y, z, nx, nz } com a normal para DENTRO
  pelaJanela(j){ const U = this.U, m = Math.hypot(j.nx, j.nz) || 1, px = j.x - j.nx / m * 2, pz = j.z - j.nz / m * 2, S = this.sondas, q = this.mapa.idx(px, pz), sd = U.sunDir.value, sc = U.sunCol.value, a = U.amb.value; let ve = sd.y > 0 && -(sd.x * j.nx + sd.z * j.nz) / m > 0 ? 1 : 0; if (ve && q >= 0) ve = Math.max(0, Math.min(1, (j.y - S.alt[q]) / 1.5 + .5));
    let ceu = [a.r, a.g, a.b]; if (ULUZ.uSoOn.value){ const k = Math.max(0, Math.min(S.ny - 1, Math.round(Math.log2(1 + Math.max(j.y - .4, 0) / 3) / .65))), i = Math.max(0, Math.min(S.nx - 1, Math.floor((px - this.mapa.x0) / 6))), z = Math.max(0, Math.min(S.nz - 1, Math.floor((pz - this.mapa.z0) / 6))), p = ((k * S.nz + z) * S.nx + i) * 4, f = (A) => Math.max(0, A[p] - (A[p + 1] * j.nx + A[p + 3] * j.nz) / m), c = f(S.ceu) + S.ceu[p] * .5 + .1, b = f(S.sol), n = U.lampOn.value; ceu = [a.r * c + sc.r * b * 1.15 + S.rua[p] * n, a.g * c + sc.g * b * 1.15 + S.rua[p + 1] * n, a.b * c + sc.b * b * 1.15 + S.rua[p + 2] * n]; }
    return { dirSol: [sd.x, sd.y, sd.z], sol: [sc.r * ve, sc.g * ve, sc.b * ve], ceu, veSol: ve }; }
  // para os Interiores: o lado de fora de um cômodo, no formato de casa.ambiente(). p: ponto da janela na rua { x, y, z }. À noite o chão da rua vem dos postes de verdade
  comodo(p){ const U = this.U, v = this.v || this.e, S = U.sunDir.value, c = U.sunCol.value, a = U.amb.value, n = U.lampOn.value, E = [a.r * .55, a.g * .55, a.b * .55], f = Math.max(c.r, c.g, c.b); for (let k = 0; k < 3; k++) E[k] += [c.r, c.g, c.b][k] * Math.max(S.y, 0) * .45;
    if (n > .02) for (const l of this.lista || []){ const dx = l.x - p.x, dz = l.z - p.z, d2 = dx * dx + dz * dz; if (d2 > 900 || l.y < 3) continue; const y = l.y, r2 = d2 * .5 + y * y, j = Math.max(0, 1 - r2 / (l.alc * l.alc)); for (let k = 0; k < 3; k++) E[k] += n * .44 * l.cor[k] * j * j / (r2 + l.mole) * y / Math.sqrt(r2) * .5 * .16; }      // .16: na rua a lâmpada é mais forte que na vida, para a noite ser legível; dentro de casa volta à proporção
    const h = U.hor.value, z = U.zen.value, m = n * .16 + (1 - n); return { mundo: S.toArray(), dir: S.toArray(), claro: U.day.value, zenite: [z.r * m, z.g * m, z.b * m], horizonte: [h.r * m, h.g * m, h.b * m].map((q, k) => q + E[k] * .05 * n), chao: E.map((q) => q * .2), sol: { cor: f > 0 ? [c.r / f, c.g / f, c.b / f] : [1, .95, .85], forca: S.y > 0 ? f : 0 } }; }
  // para o Som e quem mais precisar saber que luz está fazendo
  estado(){ const U = this.U, v = this.v || this.e || {}; return { solElev: v.solElev, dia: U.day.value, postes: U.lampOn.value, chuva: U.rain.value, nuvem: v.cob, neblina: v.neblina, raio: U.flash.value }; }
  // postes acesos, para o zumbido: [{ x, y, z, tipo: 'led' | 'sodio' }]
  postes(){ return (this.lista || []).filter((l) => l.dir && l.dir[1] === -1).map((l) => ({ x: l.x, y: l.y, z: l.z, tipo: l.cor[2] < l.cor[0] * .5 ? 'sodio' : 'led' })); }
  // luz rebatida assada fora do jogo (assado.js). Vale para qualquer hora: soma céu, sol e lâmpadas com a cor do momento. Fora da área assada seguem as sondas
  // junto = true soma um trecho novo (outra quadra) sem tirar os outros: vale o que estiver mais perto da câmera
  async assado(url, junto = false){ const a = await Assado.abre(this.r, url), L = this.trechos ||= []; if (!junto) for (const v of L.splice(0)) v.solta(); L.push(a); this.ass = null; }
  escolheTrecho(tudo){ const L = this.trechos; if (!L || !L.length) return false; const P = this.cam.position; let m = null, d = 1e9; for (const a of L){ const j = a.j, x = Math.max(j.x0 - P.x, 0, P.x - j.x0 - j.nx * j.dx), z = Math.max(j.z0 - P.z, 0, P.z - j.z0 - j.nz * j.dz), q = Math.hypot(x, z) - (a === this.ass ? 25 : 0); if (q < d){ d = q; m = a; } } if (!m) return false; if (m === this.ass) return tudo; this.ass = m; m.liga(ULUZ); return true; }
  // milissegundos de placa por etapa (só onde o navegador deixa medir)
  tempos(liga){ this.rel.liga(liga); return this.rel.ms; }
}
