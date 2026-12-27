// O que o Rapier 0.19.3 oferece em JavaScript para juntas com motor (lido do próprio pacote)
import RAPIER from '@dimforge/rapier3d-compat'; await RAPIER.init();
const m = (c) => Object.getOwnPropertyNames(c.prototype).filter((n) => /Motor|Limits/.test(n));
console.log(JSON.stringify({ versao: RAPIER.version(), revoluta: m(Object.getPrototypeOf(RAPIER.RevoluteImpulseJoint)), esferica: m(RAPIER.SphericalImpulseJoint), generica: m(RAPIER.GenericImpulseJoint), esfericaMulticorpo: m(RAPIER.SphericalMultibodyJoint) }));
