// Atmosfera: céu nublado com o brilho da cidade, halos, cones de luz, chuva em camadas, respingos e vapor.
import { THREE, R, NOISE, LAMP, U, ENVU, halos, lamps, MASP } from './shared.js?v=34';

const haloMat = new THREE.ShaderMaterial({
  transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  uniforms: { uTime: U.time, uScale: U.pscale, uFogDensity: U.fogDensity, uHalo: U.halo },
  vertexShader: `attribute vec3 aColor; attribute float aSize, aBlink; uniform float uTime, uScale, uFogDensity, uHalo; varying vec3 vC;
    void main(){ vec4 mv = modelViewMatrix*vec4(position,1.); gl_Position = projectionMatrix*mv; float d = max(-mv.z,.1);
      gl_PointSize = min(aSize*uScale/d, uScale*.3);
      float ph = fract(uTime*.6+aBlink); float bl = aBlink > 0. ? smoothstep(.45,.5,ph)*smoothstep(1.,.9,ph) : 1.;
      float fd = uFogDensity*d*.55; vC = aColor*uHalo*bl*exp(-fd*fd)*smoothstep(.3,2.5,d)*mix(.08,1.,smoothstep(3.,32.,d)); }`,
  fragmentShader: `varying vec3 vC; void main(){ float r = length(gl_PointCoord-.5)*2.; if(r>1.) discard;
      float a = exp(-r*r*18.)*.8 + pow(1.-r,3.)*.11; gl_FragColor = vec4(vC*a,1.); }`,
});
function haloPoints(scene, list){
  const n = list.length, g = new THREE.BufferGeometry(), P = new Float32Array(n * 3), C = new Float32Array(n * 3), S = new Float32Array(n), B = new Float32Array(n);
  list.forEach((h, i) => { P.set(h.slice(0, 3), i * 3); C.set(h.slice(3, 6), i * 3); S[i] = h[6]; B[i] = h[7] || 0; });
  g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('aColor', new THREE.BufferAttribute(C, 3));
  g.setAttribute('aSize', new THREE.BufferAttribute(S, 1)); g.setAttribute('aBlink', new THREE.BufferAttribute(B, 1));
  const p = new THREE.Points(g, haloMat); p.frustumCulled = false; p.renderOrder = 5; p.userData.part = 'halos'; scene.add(p); return p;
}

export function makeAtmosphere(scene, vents){
  /* céu: nunca preto; nuvens baixas iluminadas por baixo pelo laranja-acinzentado da cidade */
  const sky = new THREE.Mesh(new THREE.SphereGeometry(2600, 32, 16), new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, fog: false,
    uniforms: { uTime: U.time, uFlash: U.flash, uFogColor: U.fogColor, uZen: U.zen, uHor: U.hor, uCloud: U.cloud, uDay: U.day, uSunDir: U.sunDir, uSunCol: U.sunCol, uSunDisc: U.sunDisc, uWind: U.wind },
    vertexShader: `varying vec3 vDir; void main(){ vDir = position; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
    fragmentShader: NOISE + `varying vec3 vDir; uniform float uTime, uFlash, uCloud, uDay, uSunDisc; uniform vec3 uFogColor, uZen, uHor, uSunDir, uSunCol; uniform vec2 uWind;
      void main(){ vec3 d = normalize(vDir); float h = d.y;
        vec2 drift = uTime*(vec2(.014,.006) + uWind*.0012);
        vec2 cuv = d.xz/(max(h,0.)+.18); float c = fbm(cuv*1.1+drift), c2 = fbm(cuv*2.7-drift*1.4), n = c*.7+c2*.3;
        // noite: nuvens baixas acesas por baixo pela cidade. dia: azul ou cinza, com nuvens que cobrem conforme a nebulosidade
        vec3 night = mix(uHor, uZen, smoothstep(0.,.75,h))*(.7+.6*smoothstep(.3,.75,n)*mix(.25,1.,uCloud));
        vec3 col = night;
        if(uDay > .002){                                   // a parte de dia só é calculada quando há luz do dia
          float sd = clamp(dot(d,uSunDir),0.,1.);
          vec3 sky = mix(uHor, uZen, pow(clamp(h,0.,1.)+1e-4,.55));
          sky += uSunCol*(pow(sd,6.)*.06 + pow(sd,48.)*.25);
          float lo = mix(.78,.2,uCloud), cov = smoothstep(lo,lo+.26,n)*smoothstep(-.02,.12,h);
          float thick = smoothstep(lo,lo+.5,n);
          vec3 cl = mix(uHor*1.25+uSunCol*.16*(1.+2.*pow(sd,4.)), uZen*mix(.55,.8,uCloud)+uHor*.25, thick*mix(.55,.9,uCloud));
          sky = mix(sky, cl, cov);
          sky += uSunCol*uSunDisc*(1.-cov*.97)*(smoothstep(.99965,.9998,sd)*14. + pow(sd,900.)*1.2);
          col = mix(night, sky, uDay);
        }
        col += uFlash*vec3(.55,.6,.82)*(.2+1.3*smoothstep(.4,.8,c))*smoothstep(-.1,.2,h);
        if(h < 0.) col = uFogColor;
        gl_FragColor = vec4(col,1.); }`,
  }));
  sky.frustumCulled = false; sky.renderOrder = 10; sky.userData.part = 'ceu'; scene.add(sky);       // por último: só pinta onde não há prédio

  haloPoints(scene, halos);
  // halos que se movem (faróis, semáforos, helicóptero)
  const DN = 220, dyn = haloPoints(scene, Array.from({ length: DN }, () => [0, -99, 0, 0, 0, 0, 1, 0]));
  const dp = dyn.geometry.attributes.position, dc = dyn.geometry.attributes.aColor, ds = dyn.geometry.attributes.aSize;
  const setHalo = (i, x, y, z, r, g, b, size) => { dp.setXYZ(i, x, y, z); dc.setXYZ(i, r, g, b); ds.setX(i, size); };

  /* cones de luz sob os postes: é onde a chuva mais aparece */
  {
    const g = new THREE.ConeGeometry(4.8, 10.1, 24, 1, true), pos = [];
    for (const [x, z] of lamps) pos.push([x, 5.2, z]);
    const m = new THREE.InstancedMesh(g, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.DoubleSide,
      uniforms: { uTime: U.time, uFogDensity: U.fogDensity, uLampOn: U.lampOn, uRain: U.rain },
      vertexShader: `varying vec3 vN, vW; varying float vH; void main(){ vec4 w = modelMatrix*instanceMatrix*vec4(position,1.); vW = w.xyz; vN = normalize(mat3(modelMatrix)*mat3(instanceMatrix)*normal); vH = uv.y; gl_Position = projectionMatrix*viewMatrix*w; }`,
      fragmentShader: NOISE + `varying vec3 vN, vW; varying float vH; uniform float uTime, uFogDensity, uLampOn, uRain;
        void main(){ vec3 V = cameraPosition - vW; float d = length(V); V /= d; float e = abs(dot(normalize(vN), V));
          float streak = .45+1.1*pow(vnoise(vec2(vW.x*7.+vW.z*7., vW.y*.5+uTime*10.)),2.);
          float a = pow(e,1.5)*(.06+.94*vH*vH*vH)*.12*mix(.55,streak,uRain)*uLampOn*mix(.35,1.,uRain); float fd = uFogDensity*d; a *= exp(-fd*fd)*smoothstep(1.,6.,d);
          gl_FragColor = vec4(vec3(.86,.94,1.)*a,1.); }`,
    }), pos.length);
    const M = new THREE.Matrix4(); pos.forEach((p, i) => { M.makeTranslation(...p); m.setMatrixAt(i, M); }); m.frustumCulled = false; m.renderOrder = 4; m.userData.part = 'halos'; scene.add(m);
  }

  /* chuva, camada 1: riscos perto da câmera, inclinados pelo vento */
  const RAIN_N = 22000;
  const P = new Float32Array(RAIN_N * 6), E = new Float32Array(RAIN_N * 2), S = new Float32Array(RAIN_N * 2);
  for (let i = 0; i < RAIN_N; i++){ const x = R() * 54, y = R() * 38, z = R() * 54, s = R(); P.set([x, y, z, x, y, z], i * 6); E.set([0, 1], i * 2); S.set([s, s], i * 2); }
  const rg = new THREE.BufferGeometry(); rg.setAttribute('position', new THREE.BufferAttribute(P, 3)); rg.setAttribute('aEnd', new THREE.BufferAttribute(E, 1)); rg.setAttribute('aSeed', new THREE.BufferAttribute(S, 1));
  const rain = new THREE.LineSegments(rg, new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
    uniforms: { uTime: U.time, uCam: U.cam, uFlash: U.flash, uWind: U.wind, uRain: U.rain, ...ENVU() },
    vertexShader: LAMP + `attribute float aEnd, aSeed; uniform float uTime, uFlash, uRain; uniform vec3 uCam; uniform vec2 uWind; varying vec3 vC;
      const vec3 BOX = vec3(54.,38.,54.);
      void main(){ vec3 vel = vec3(uWind.x,-(23.+aSeed*9.),uWind.y); vec3 p = position + vel*uTime;
        p = mod(p-uCam+BOX*.5, BOX) - BOX*.5 + uCam; p -= normalize(vel)*aEnd*(.5+aSeed*.5);
        vec4 mv = viewMatrix*vec4(p,1.); gl_Position = projectionMatrix*mv;
        float a = smoothstep(27.,16.,length(p.xz-uCam.xz))*smoothstep(.4,2.5,-mv.z);
        if(p.y < .1 || (abs(p.x)<35. && p.z>17. && p.z<47. && p.y<8.2)) a = 0.;
        vC = (vec3(.4,.45,.55)*(.010+uFlash*.4) + uAmb*uDay*.05 + lampGlow(p)*.02)*a*mix(.45,1.,uRain); }`,
    fragmentShader: `varying vec3 vC; void main(){ gl_FragColor = vec4(vC,1.); }`,
  }));
  rain.frustumCulled = false; rain.layers.set(1); rain.renderOrder = 6; rain.userData.part = 'chuva'; scene.add(rain);

  /* chuva, camada 2: cortinas mais distantes, visíveis onde há luz */
  const curtains = [];
  for (const [rad, k] of [[13, 1], [32, .7]]){
    const m = new THREE.Mesh(new THREE.CylinderGeometry(rad, rad, 44, 48, 1, true), new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, side: THREE.BackSide,
      uniforms: { uTime: U.time, uFlash: U.flash, uK: { value: k }, uRad: { value: rad }, uRain: U.rain, ...ENVU() },
      vertexShader: `varying vec3 vW; varying vec2 vUv; void main(){ vUv = uv; vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`,
      fragmentShader: NOISE + LAMP + `varying vec3 vW; varying vec2 vUv; uniform float uTime, uFlash, uK, uRad, uRain;
        void main(){ float u = vUv.x*uRad*6.2831; float n = vnoise(vec2(u*26.+vW.y*1.4, vW.y*.2+uTime*(4.5+uK*2.)));
          float s = pow(n,7.)*smoothstep(0.,.15,vUv.y)*smoothstep(1.,.7,vUv.y);
          if(abs(vW.x)<35. && vW.z>17. && vW.z<47. && vW.y<8.2) s = 0.;
          gl_FragColor = vec4((vec3(.4,.45,.55)*(.006+uFlash*.4) + uAmb*uDay*.035 + lampGlow(vW)*.014)*s*uK*step(.1,vW.y)*smoothstep(.2,.8,uRain), 1.); }`,
    }));
    m.frustumCulled = false; m.layers.set(1); m.renderOrder = 6; m.userData.part = 'chuva'; scene.add(m); curtains.push(m);
  }

  /* respingos no chão */
  {
    const N = 3500, SP = new Float32Array(N * 3), SS = new Float32Array(N);
    for (let i = 0; i < N; i++){ SP.set([R() * 44, .04, R() * 44], i * 3); SS[i] = R(); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(SP, 3)); g.setAttribute('aSeed', new THREE.BufferAttribute(SS, 1));
    const m = new THREE.Points(g, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      uniforms: { uTime: U.time, uCam: U.cam, uScale: U.pscale, uRain: U.rain, ...ENVU() },
      vertexShader: LAMP + `attribute float aSeed; uniform float uTime, uScale, uRain; uniform vec3 uCam; varying vec3 vC; varying float vL;
        void main(){ vec3 p = position; float k = uTime*(1.6+aSeed)+aSeed*17.; float life = fract(k); vL = life;
          p.xz += (vec2(fract(aSeed*91.), fract(aSeed*37.))-.5)*floor(k)*.37;
          p.xz = mod(p.xz-uCam.xz+22., 44.) - 22. + uCam.xz;
          float az = abs(p.z); p.y = az <= 2. ? .22 : (az > 13.8 ? .19 : .04);
          vec4 mv = viewMatrix*vec4(p,1.); gl_Position = projectionMatrix*mv; gl_PointSize = (.04+.15*life)*uScale/max(-mv.z,.1);
          float a = (1.-life)*smoothstep(22.,12.,length(p.xz-uCam.xz));
          if(abs(p.x)<35. && p.z>17. && p.z<47.) a = 0.;
          vC = (vec3(.006) + uAmb*uDay*.05 + lampGlow(p)*.02)*a*step(aSeed, uRain*1.15); }`,
      fragmentShader: `varying vec3 vC; varying float vL; void main(){ float r = length(gl_PointCoord-.5)*2.; float ring = smoothstep(.25,0.,abs(r-(.5+.4*vL)))+smoothstep(.3,0.,r)*(1.-vL); gl_FragColor = vec4(vC*ring,1.); }`,
    }));
    m.frustumCulled = false; m.layers.set(1); m.renderOrder = 6; scene.add(m);
  }

  /* vapor saindo de bueiros e exaustores */
  {
    const per = 34, N = vents.length * per, VP = new Float32Array(N * 3), VS = new Float32Array(N);
    vents.forEach((v, j) => { for (let i = 0; i < per; i++){ VP.set(v, (j * per + i) * 3); VS[j * per + i] = R(); } });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(VP, 3)); g.setAttribute('aSeed', new THREE.BufferAttribute(VS, 1));
    const m = new THREE.Points(g, new THREE.ShaderMaterial({
      transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
      uniforms: { uTime: U.time, uScale: U.pscale, uFogDensity: U.fogDensity, ...ENVU() },
      vertexShader: LAMP + `attribute float aSeed; uniform float uTime, uScale, uFogDensity; varying vec3 vC;
        void main(){ float life = fract(uTime*(.14+aSeed*.08)+aSeed*31.); vec3 p = position;
          p += vec3(-1.6*life*life + sin(aSeed*40.+uTime*.7)*.5*life, life*5.2, .7*life*life + cos(aSeed*23.+uTime*.6)*.5*life);
          vec4 mv = viewMatrix*vec4(p,1.); gl_Position = projectionMatrix*mv; float d = max(-mv.z,.1);
          gl_PointSize = min((.5+2.6*life)*uScale/d, 320.); float fd = uFogDensity*d;
          vC = (vec3(.5,.5,.56)*.006 + uAmb*uDay*.02 + min(lampGlow(p), vec3(2.))*.007)*sin(3.1416*life)*exp(-fd*fd)*smoothstep(2.,11.,d); }`,
      fragmentShader: `varying vec3 vC; void main(){ float r = length(gl_PointCoord-.5)*2.; gl_FragColor = vec4(vC*pow(max(1.-r,0.),1.5),1.); }`,
    }));
    m.frustumCulled = false; m.renderOrder = 6; scene.add(m);
  }

  return {
    setHalo, dynCount: DN, rainN: RAIN_N,
    // frac = limite da qualidade; amt = intensidade da chuva agora (0 = seco)
    setRain(frac, amt = 1){ rain.visible = amt > .02; rain.geometry.setDrawRange(0, Math.floor(RAIN_N * frac * Math.min(1, .25 + amt * .9)) * 2); curtains.forEach((c, i) => { c.visible = amt > .2 && (frac >= 1 || (i === 0 && frac > .35)); }); },
    update(cam){ sky.position.copy(cam.position); for (const c of curtains) c.position.set(cam.position.x, 18, cam.position.z); dp.needsUpdate = dc.needsUpdate = ds.needsUpdate = true; },
  };
}
