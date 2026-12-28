// Ambiente: hora do dia e tempo. "Noite de chuva" (fixo), "Ao vivo" (hora real de São Paulo + Open-Meteo) e modos de teste.
import { THREE, U, FOG, nightGlows, nightEmis } from './shared.js?v=66';
import { hdr, hdrs, pedeCeus, EQUI } from './assets.js?v=66';

export const LAT = -23.5614, LON = -46.6559;
const RAD = Math.PI / 180, sm = THREE.MathUtils.smoothstep, mix = THREE.MathUtils.lerp, clamp = THREE.MathUtils.clamp;
const BEAR = 312 * RAD;      // rumo do eixo +x da cena (Paraíso → Consolação), em graus a partir do norte

// Posição do Sol (fórmulas de baixa precisão do Astronomical Almanac; erro bem menor que 1 grau)
export function sunPos(date){
  const d = date.getTime() / 86400000 + 2440587.5 - 2451545.0;
  const g = (357.529 + 0.98560028 * d) * RAD, q = 280.459 + 0.98564736 * d;
  const Ls = (q + 1.915 * Math.sin(g) + 0.020 * Math.sin(2 * g)) * RAD, e = (23.439 - 0.00000036 * d) * RAD;
  const ra = Math.atan2(Math.cos(e) * Math.sin(Ls), Math.cos(Ls)), dec = Math.asin(Math.sin(e) * Math.sin(Ls));
  const gmst = (18.697374558 + 24.06570982441908 * d) % 24;
  const ha = (gmst * 15 + LON) * RAD - ra, lat = LAT * RAD;
  const elev = Math.asin(Math.sin(lat) * Math.sin(dec) + Math.cos(lat) * Math.cos(dec) * Math.cos(ha));
  const az = Math.atan2(-Math.sin(ha), Math.tan(dec) * Math.cos(lat) - Math.sin(lat) * Math.cos(ha));
  return { elev: elev / RAD, az: (az / RAD + 360) % 360 };
}
// direção geográfica (azimute a partir do norte, em graus) para os eixos x,z da cena
const toScene = (azDeg) => { const a = azDeg * RAD; return [Math.sin(a) * Math.sin(BEAR) + Math.cos(a) * Math.cos(BEAR), Math.sin(a) * Math.sin(BEAR + Math.PI / 2) + Math.cos(a) * Math.cos(BEAR + Math.PI / 2)]; };

// estado do tempo: altura e azimute do sol, nuvens, chuva, chão molhado, vento (km/h e de onde vem), neblina, trovoada
const S = (o) => ({ elev: -40, az: 180, cloud: 1, rain: 0, wet: 0, wind: 8, windDir: 135, fog: 0, storm: 0, ...o });
export const MODES = {
  noite: { nome: 'Noite de chuva', s: S({ rain: .85, wet: 1, wind: 16, windXZ: [-4, 1.8], storm: 1 }) },
  vivo: { nome: 'Ao vivo' },
  sol: { nome: 'Teste: dia de sol', s: S({ elev: 50, az: 55, cloud: .18, wind: 10 }) },
  nublado: { nome: 'Teste: dia nublado', s: S({ elev: 44, az: 40, cloud: 1, wet: .35 }) },
  garoa: { nome: 'Teste: garoa de dia', s: S({ elev: 40, az: 40, cloud: 1, rain: .25, wet: 1, wind: 12 }) },
  temporal: { nome: 'Teste: temporal de dia', s: S({ elev: 38, az: 300, cloud: 1, rain: 1, wet: 1, wind: 38, windDir: 160, storm: 1 }) },
  tarde: { nome: 'Teste: entardecer', s: S({ elev: 3.5, az: 247, cloud: .3, wet: .25 }) },
  seca: { nome: 'Teste: noite seca', s: S({ cloud: .25, wind: 6 }) },
  neblina: { nome: 'Teste: neblina', s: S({ elev: 16, az: 95, cloud: 1, fog: 1, wet: .6, wind: 3 }) },
};

/* ---------- do estado para luz, céu, neblina ---------- */
const c3 = (a, b, t) => [mix(a[0], b[0], t), mix(a[1], b[1], t), mix(a[2], b[2], t)], mul = (a, k) => [a[0] * k, a[1] * k, a[2] * k];
const NIGHT = [FOG.r, FOG.g, FOG.b];
let LUZ = null, dataCena = null; export const ligaLuz = (l) => { LUZ = l; };
function derive(s){ const o = derive0(s); return LUZ ? LUZ.deriva(s, o, dataCena || new Date()) : o; }
function derive0(s){
  const day = sm(s.elev, -6, 5), low = 1 - sm(s.elev, 2, 24), clear = 1 - s.cloud, dim = 1 - .4 * s.rain - .25 * s.fog;
  const sunK = sm(s.elev, -1, 9) * Math.pow(clear, 1.2) * (1 - s.fog * .85) * (1 - s.rain);
  const dusk = low * day * (.25 + .75 * clear);
  let zen = c3([.15, .33, .72], mul([.5, .53, .58], dim), s.cloud), hor = c3([.6, .73, .9], mul([.66, .68, .71], dim), s.cloud);
  zen = c3(zen, [.2, .22, .42], dusk * .7); hor = c3(hor, [1., .56, .3], dusk * .75);
  const nk = .68 + .32 * s.cloud;                         // noite sem nuvem reflete menos a luz da cidade
  const zenN = [NIGHT[0] * .6 * nk, NIGHT[1] * .6 * nk, NIGHT[2] * .7 * nk], horN = mul(NIGHT, 1.08 * (.7 + .3 * s.cloud));
  const fogN = mul(NIGHT, .82 + .18 * s.cloud), ambN = mul(fogN, 1.3);       // a luz ambiente da noite é um pouco mais forte que a cor da neblina
  const ambD = c3(c3([.55, .68, .95], [1., .78, .6], dusk * .6), mul([1., 1.04, 1.1], 1.05 * dim), s.cloud);
  const [sx, sz] = toScene(s.az), ce = Math.cos(Math.max(s.elev, 1) * RAD), se = Math.sin(Math.max(s.elev, 1) * RAD);
  const [wx, wz] = s.windXZ || toScene(s.windDir + 180).map((v) => v * Math.min(s.wind / 3.6, 13));
  return {
    day, cloud: s.cloud, rain: s.rain, wet: s.wet, storm: s.storm, fogAmt: s.fog,
    sunDir: [sx * ce, se, sz * ce], sunCol: mul(c3([1, .95, .86], [1, .5, .22], low), 2.5 * sunK), sunDisc: sm(s.elev, -1, 4) * (1 - s.fog * .7),
    zen: c3(zenN, zen, day), hor: c3(horN, hor, day), fog: c3(fogN, mul(hor, .96), day), amb: c3(ambN, ambD, day),
    dens: mix(.0020, .0012, day) + .0024 * s.rain + .0006 * s.cloud + .019 * s.fog,
    lampOn: 1 - sm(s.elev, -5, 2), halo: mix(1, .1, day), exposure: mix(1, .8, day), bloom: mix(.42, .13, day),
    wind: [wx, wz],
  };
}
const TC = new THREE.Color();
const NUM = ['day', 'cloud', 'rain', 'wet', 'fogAmt', 'dens', 'lampOn', 'halo', 'exposure', 'bloom', 'sunDisc'], VEC = ['sunDir', 'sunCol', 'zen', 'hor', 'fog', 'amb'];

/* ---------- Open-Meteo ---------- */
const BASE = `https://api.open-meteo.com/v1/forecast?latitude=${LAT}&longitude=${LON}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,cloud_cover,wind_speed_10m,wind_direction_10m,wind_gusts_10m&timezone=America%2FSao_Paulo`;
const WMO = { 0: 'Céu limpo', 1: 'Poucas nuvens', 2: 'Parcialmente nublado', 3: 'Nublado', 45: 'Neblina', 48: 'Neblina com geada', 51: 'Garoa fraca', 53: 'Garoa', 55: 'Garoa forte', 56: 'Garoa gelada', 57: 'Garoa gelada forte',
  61: 'Chuva fraca', 63: 'Chuva moderada', 65: 'Chuva forte', 66: 'Chuva gelada', 67: 'Chuva gelada forte', 71: 'Neve fraca', 73: 'Neve', 75: 'Neve forte', 77: 'Grãos de neve', 80: 'Pancadas de chuva fracas', 81: 'Pancadas de chuva', 82: 'Pancadas de chuva fortes',
  85: 'Pancadas de neve', 86: 'Pancadas de neve fortes', 95: 'Trovoada', 96: 'Trovoada com granizo', 99: 'Trovoada com granizo forte' };
const RAINCODE = { 51: .12, 53: .2, 55: .3, 56: .15, 57: .3, 61: .38, 63: .65, 65: 1, 66: .4, 67: .9, 80: .4, 81: .7, 82: 1, 95: .9, 96: 1, 99: 1 };
export function weatherToState(w, date){
  const c = w.current, code = c.weather_code, mmh = (c.precipitation || 0) * 3600 / (c.interval || 900);
  let rain = RAINCODE[code] || 0; if (mmh > 0) rain = Math.max(rain, clamp(.12 + mmh / 12, 0, 1));
  let recent = 0; const h = w.hourly;
  if (h && h.precipitation){ const now = c.time; h.time.forEach((t, i) => { if (t <= now) recent += (h.precipitation[i] || 0) * Math.max(0, 1 - (h.time.length - 1 - i) / 6); }); }
  const fog = code === 45 || code === 48 ? 1 : (c.relative_humidity_2m >= 97 && c.wind_speed_10m < 6 ? .22 : 0);
  return S({ ...sunPos(date), cloud: Math.max((c.cloud_cover ?? 60) / 100, rain > 0 ? .9 : 0), rain, wet: Math.max(rain > 0 ? 1 : 0, clamp(recent / .5, 0, 1) * .85), wind: c.wind_speed_10m || 0, windDir: c.wind_direction_10m || 0, fog, storm: code >= 95 ? 1 : 0 });
}
const hhmm = (d) => new Intl.DateTimeFormat('pt-BR', { timeZone: 'America/Sao_Paulo', hour: '2-digit', minute: '2-digit' }).format(d);

/* ---------- o controlador ---------- */
export function makeEnv({ renderer, scene, hemi, sun, bloom, onText }){
  let mode = 'noite', cur = null, tgt = derive(MODES.noite.s), live = null, liveErr = '', liveAt = null, timer = 0, lastFetch = 0, pmAt = -1e9, pmKey = '', clockOff = 0;
  const agora = () => new Date(Date.now() + clockOff);        // relógio da cena: o real, ou deslocado para teste (parâmetro hora, teclas O e P)
  const simul = () => clockOff ? ' (hora simulada)' : '';
  // ambiente dos reflexos (lataria, vidro): o céu atual, pré-filtrado
  // com os céus HDRI do Poly Haven: de dia o reflexo é o céu fotografado (nublado ou de sol); à noite entra um resto das luzes do panorama noturno
  const eu = { uZen: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uNight: { value: 1 }, uCloud: { value: 1 }, uHdr: { value: 0 }, tPano: { value: null },
    tN: { value: hdr('hdri/noite_urbana/hdri.hdr') }, tO: { value: hdr('hdri/dia_nublado/hdri.hdr') }, tS: { value: hdr('hdri/dia_sol/hdri.hdr') } };
  const es = new THREE.Scene();
  es.add(new THREE.Mesh(new THREE.SphereGeometry(10, 24, 12), new THREE.ShaderMaterial({ side: THREE.BackSide, uniforms: eu,
    vertexShader: `varying vec3 vD; void main(){ vD = position; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: EQUI + `varying vec3 vD; uniform vec3 uZen, uHor; uniform float uNight, uCloud, uHdr; uniform sampler2D tN, tO, tS, tPano;
      void main(){ vec3 dn = normalize(vD); float h = dn.y; vec3 c = mix(uHor*mix(1.,1.5,uNight), mix(uZen, vec3(.03,.028,.035), uNight), smoothstep(0.,.6,h));
        c += vec3(.15,.145,.15)*uNight*smoothstep(.02,-.25,h)*smoothstep(-.6,-.2,h); c = mix(c, uHor*.35, (1.-uNight)*smoothstep(0.,-.3,h));
        { vec2 q = equi(vec3(dn.x, max(dn.y, .01), dn.z)); vec3 ceu = min(textureLod(tPano, q, 1.).rgb, vec3(20.)); c = mix(uHor*.3*(1.-uNight) + c*uNight, ceu, smoothstep(-.03,.06,h)); c += min(textureLod(tN, equi(dn), 2.).rgb, vec3(6.))*.06*uNight; }
        if(false){ vec2 q = equi(dn); vec3 dia = min(mix(textureLod(tS, q, 2.).rgb, textureLod(tO, q, 2.).rgb, uCloud), vec3(24.))*.85*(uHor+uZen)/(dot(uHor+uZen, vec3(.333))+1e-3);
          c = mix(c*.8 + min(textureLod(tN, q, 2.).rgb, vec3(6.))*.06, mix(c, dia, smoothstep(-.05,.1,h)), 1.-uNight); }
        gl_FragColor = vec4(c,1.); }` })));
  { const g = new THREE.Mesh(new THREE.BoxGeometry(), new THREE.MeshBasicMaterial({ name: 'PMREM.Background', side: THREE.BackSide, depthWrite: false, depthTest: false })); g.scale.setScalar(0); g.frustumCulled = false; g.renderOrder = -9; es.add(g); }
  const pm = new THREE.PMREMGenerator(renderer); let envRT = null, fundoPronto = false; es.children[0].onAfterRender = () => { if (fundoPronto) return; const p = renderer.info.programs.find((q) => q.name === 'PMREM.Background'); if (p){ p.usedTimes++; fundoPronto = true; } };
  function bake(t, force){
    const key = VEC.slice(2, 4).map((k) => cur[k].map((v) => v.toFixed(2)).join()).join('|') + cur.day.toFixed(2) + cur.cloud.toFixed(1) + U.tex.value + hdrs.n;
    if (LUZ){ eu.tPano.value = LUZ.ceu.pano.texture; if (force) pmKey = ""; } if ((key === pmKey && !(LUZ && t - pmAt > 20)) || (!force && t - pmAt < 1.5)) return; pmKey = key; pmAt = t;
    eu.uZen.value.setRGB(...cur.zen); eu.uHor.value.setRGB(...cur.hor); eu.uNight.value = 1 - cur.day; eu.uCloud.value = cur.cloud; eu.uHdr.value = U.tex.value;
    const rt = pm.fromScene(es, 0.03); scene.environment = rt.texture; if (envRT) envRT.dispose(); envRT = rt;
  }
  function push(){
    U.day.value = cur.day; U.cloud.value = cur.cloud; U.rain.value = cur.rain; U.wet.value = cur.wet; U.lampOn.value = cur.lampOn; U.halo.value = cur.halo; U.sunDisc.value = cur.sunDisc;
    U.fogDensity.value = cur.dens; U.fogColor.value.setRGB(...cur.fog); U.amb.value.setRGB(...cur.amb); U.zen.value.setRGB(...cur.zen); U.hor.value.setRGB(...cur.hor);
    U.sunDir.value.set(...cur.sunDir).normalize(); U.sunCol.value.setRGB(...cur.sunCol); U.wind.value.set(...tgt.wind);
    scene.fog.color.copy(U.fogColor.value); scene.fog.density = cur.dens;
    renderer.toneMappingExposure = cur.exposure; bloom.strength = cur.bloom;
    hemi.intensity = .16; hemi.color.setRGB(.27, .255, .29).lerp(TC.setRGB(...cur.amb), cur.day); hemi.groundColor.setRGB(.05, .05, .07).lerp(TC.setRGB(.16, .15, .14), cur.day);
    sun.position.set(...cur.sunDir).multiplyScalar(400); sun.color.setRGB(...cur.sunCol); sun.intensity = cur.day > .01 ? 1.1 : 0;
    for (const [m, base, dayK] of nightGlows) m.color.copy(base).multiplyScalar(mix(dayK, 1, cur.lampOn));
    for (const [m, base, dayK] of nightEmis) m.emissiveIntensity = base * mix(dayK, 1, cur.lampOn);
  }
  function text(mudou){
    const out = onText; onText = (o) => out({ ...o, mudou: !!mudou }); try { text2(); } finally { onText = out; }
  }
  function text2(){
    if (mode !== 'vivo'){ onText({ mode, titulo: clockOff && mode !== 'noite' ? 'Teste: ' + ({ sol: 'tempo aberto', seca: 'tempo aberto', tarde: 'tempo aberto', nublado: 'nublado', garoa: 'garoa', temporal: 'temporal', neblina: 'neblina' })[mode] + ', ' + hhmm(agora()) : MODES[mode].nome, linha: mode === 'noite' ? 'Cenário fixo, sempre igual' : 'Cenário de teste, não é o tempo real', fonte: clockOff && mode !== 'noite' ? `Sol na posição das ${hhmm(agora())} (hora simulada)` : '' }); return; }
    const now = agora();
    if (!live){ onText({ mode, titulo: `Ao vivo · São Paulo ${hhmm(now)}${simul()}`, linha: liveErr || 'Buscando o tempo na Avenida Paulista…', fonte: liveErr ? 'Só a hora é real: o céu usa um tempo nublado padrão' : '' }); return; }
    const c = live.current, tempo = WMO[c.weather_code] || 'Tempo indefinido';
    onText({ mode, titulo: `Ao vivo · São Paulo ${hhmm(now)}${simul()}`,
      linha: `${Math.round(c.temperature_2m)} °C · ${tempo} · vento ${Math.round(c.wind_speed_10m)} km/h · umidade ${Math.round(c.relative_humidity_2m)}%`,
      fonte: `Fonte: Open-Meteo.com (modelo de previsão, não é estação no local) · dado das ${c.time.slice(11, 16)} · lido às ${hhmm(liveAt)}${liveErr ? ' · ' + liveErr : ''}` });
  }
  function liveTarget(){ const now = agora(); dataCena = now; tgt = derive(live ? weatherToState(live, now) : S({ ...sunPos(now), cloud: .7 })); }
  function fixedTarget(){ dataCena = agora(); tgt = derive(clockOff && mode !== 'noite' ? { ...MODES[mode].s, ...sunPos(agora()) } : MODES[mode].s); }
  async function fetchLive(){
    lastFetch = Date.now();
    try {
      let r = await fetch(BASE + '&hourly=precipitation&past_hours=6&forecast_hours=1', { cache: 'no-store' });
      if (!r.ok) r = await fetch(BASE, { cache: 'no-store' });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const j = await r.json(); if (!j.current) throw new Error('resposta sem dados');
      live = j; liveAt = new Date(); liveErr = '';
    } catch (e) { liveErr = live ? 'última leitura falhou, mantendo a anterior' : 'Não consegui ler o Open-Meteo daqui (funciona na versão publicada no GitHub)'; }
    if (mode === 'vivo'){ liveTarget(); text(); }
  }
  function setMode(m){
    if (!MODES[m]) m = 'noite'; mode = m; clearInterval(timer);
    if (m === 'vivo'){ liveTarget(); if (Date.now() - lastFetch > 60000) fetchLive(); timer = setInterval(() => { if (!document.hidden && Date.now() - lastFetch > 595000) fetchLive(); else { liveTarget(); text(); } }, 20000); }
    else fixedTarget();
    text(true); try { localStorage.setItem('paulista-modo', m); } catch (_) {}
  }
  document.addEventListener('visibilitychange', () => { if (!document.hidden && mode === 'vivo' && Date.now() - lastFetch > 600000) fetchLive(); });
  return {
    setMode, get mode(){ return mode; }, get state(){ return cur; }, get clockOff(){ return clockOff; },
    // hora simulada: 'HH:MM' no horário de São Paulo, ou null para voltar ao relógio real
    setClock(hm){
      if (!hm){ clockOff = 0; } else { const [h, mi] = hm.split(':').map(Number); if (!isFinite(h)) return; const sp = new Date(Date.now() - 3 * 3600e3); clockOff = Date.UTC(sp.getUTCFullYear(), sp.getUTCMonth(), sp.getUTCDate(), h + 3, mi || 0) - Date.now(); }
      if (mode === 'vivo') liveTarget(); else fixedTarget(); text();
    },
    shiftClock(hours){ clockOff += hours * 3600e3; if (mode === 'vivo') liveTarget(); else fixedTarget(); text(); },
    horaTxt(){ return hhmm(agora()); },
    // hora e dia da semana que a cena representa (horário de São Paulo): no Ao vivo e com hora simulada, o relógio; na noite fixa, 21 h de dia útil; nos outros testes, 13 h de dia útil
    // temperatura do ar para escolher a roupa das pessoas: a real no modo Ao vivo (quando o Open-Meteo já respondeu); nos cenários fixos, um valor de referência (estimado)
    temperatura(){ return mode === 'vivo' && live && live.current ? live.current.temperature_2m : (mode === 'noite' ? 18 : 23); },
    horaCena(){ if (mode !== 'vivo' && !clockOff) return { h: mode === 'noite' ? 21 : (mode === 'tarde' ? 17.5 : 13), dia: 3 }; const d = new Date(agora().getTime() - 3 * 3600e3); return { h: d.getUTCHours() + d.getUTCMinutes() / 60, dia: d.getUTCDay() }; }, _mock(j){ live = j; liveAt = new Date(); liveErr = ''; lastFetch = Date.now(); if (mode === 'vivo'){ liveTarget(); text(); } },
    // aproxima o estado atual do alvo (transição suave) e envia aos shaders
    update(dt, t, snap){
      const k = !cur || snap ? 1 : 1 - Math.exp(-dt * .9);
      if (!cur) cur = JSON.parse(JSON.stringify(tgt));
      for (const n of NUM) cur[n] += (tgt[n] - cur[n]) * k;
      for (const n of VEC) for (let i = 0; i < 3; i++) cur[n][i] += (tgt[n][i] - cur[n][i]) * k;
      cur.storm = tgt.storm; pedeCeus(tgt.day, tgt.cloud); push(); bake(t, snap);
    },
  };
}
