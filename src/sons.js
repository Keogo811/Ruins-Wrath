// Sons : une seule banque d'enregistrements réels (sons/banque.ogg, index sons/banque.json, sources dans sons/SOURCES.md).
let c=null,sortie,bus,bande=null,ix=null,brut=null,vt=null;export let muet=false,qui='brother';
// volume, départ dans l'extrait, écart de hauteur au hasard
const R={tir:[1.15,0,.025],recharge:[.95,0,.01],vide:[.6,0,.02],lame:[.62,.045,.07],esquive:[.75,.05,.05],coup:[.80,0,.07],gros:[1.05,0,.05],balle:[.50,0,.08],brise:[1.0,0,.05],geant:[1.2,0,.03],pasgeant:[.9,0,.05],alerte:[.60,0,0],parfait:[1.0,0,0],touche:[1.0,0,.04],sol:[.75,0,.06],pas:[.26,0,.08],saut:[.45,.03,.05],miroir:[.80,0,.05],parade:[1.05,0,.04],tranche:[.95,0,.05],ombre:[.75,0,.10],surprise:[1.0,0,.08],encre:[1.0,0,.08],fusil:[.95,0,.04],roc:[1.1,0,.05],renvoi:[1.1,0,.04],feu:[.5,0,.1]};
export const precharger=async()=>{try{const u=n=>new URL('../sons/'+n,import.meta.url).href;[ix,brut]=await Promise.all([fetch(u('banque.json')).then(r=>r.json()),fetch(u('banque.ogg')).then(r=>r.arrayBuffer())])}catch(e){console.warn('Sons indisponibles',e)}};
export async function reveiller(){if(!c){try{c=new(window.AudioContext||window.webkitAudioContext)({latencyHint:'interactive'})}catch{return}
  const k=c.createDynamicsCompressor(),g=c.createGain();k.threshold.value=-9;k.knee.value=6;k.ratio.value=8;k.attack.value=.004;k.release.value=.14;g.gain.value=.85;sortie=c.createGain();bus=c.createGain();bus.connect(sortie);sortie.connect(k).connect(g).connect(c.destination)}
 c.resume?.();if(!bande&&brut){const b=brut;brut=null;try{bande=await c.decodeAudioData(b)}catch(e){console.warn('Banque illisible',e)}}}
export const couper=()=>(muet=!muet,c&&(sortie.gain.value=muet?0:1),muet),voix=n=>qui=n;
const der={},vu={};export const etat=()=>({c:c?.state,bande:bande?.duration,der:{...der}});
/** Joue un son ; o.v : volume, o.h : hauteur, o.x : gauche/droite (-1 à 1). */
export function son(n,o={}){if(!bande||muet||c.state!='running')return;const t=c.currentTime;if(t-(der[n]??-1)<.028)return;der[n]=t;const f=ix[n+':'+qui]||ix[n],r=R[n];if(!f)return;
 let i=Math.random()*f.length|0;if(f.length>1&&i==vu[n])i=(i+1)%f.length;vu[n]=i;const s=c.createBufferSource(),g=c.createGain();s.buffer=bande;s.playbackRate.value=(o.h||1)*(1+(Math.random()*2-1)*r[2]);g.gain.value=r[0]*(o.v??1);let q=s.connect(g);
 if(o.x&&c.createStereoPanner){const p=c.createStereoPanner();p.pan.value=Math.max(-.8,Math.min(.8,o.x));q=q.connect(p)}
 q.connect(n=='tir'||n=='parfait'||n=='parade'?sortie:bus);s.start(t,f[i][0]+r[1],f[i][1]-r[1]);
 // un tir coupe la traîne du précédent et fait un creux dans le reste : il claque toujours
 if(n=='tir'){if(vt){vt.gain.setValueAtTime(vt.gain.value,t);vt.gain.linearRampToValueAtTime(vt.gain.value*.35,t+.03)}vt=g;bus.gain.cancelScheduledValues(t);bus.gain.setValueAtTime(.45,t);bus.gain.linearRampToValueAtTime(1,t+.16)}}
