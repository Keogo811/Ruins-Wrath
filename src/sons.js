// Sons et voix. Sons : une seule banque d'enregistrements réels (sons/banque.ogg, index sons/banque.json, sources dans sons/SOURCES.md).
let c=null,sortie,bus,bande=null,ix=null,brut=null,vt=null;export let muet=false,qui='brother';
// volume, départ dans l'extrait, écart de hauteur au hasard
const R={tir:[1.15,0,.025],recharge:[.95,0,.01],vide:[.6,0,.02],lame:[.62,.045,.07],esquive:[.75,.05,.05],coup:[.80,0,.07],gros:[1.05,0,.05],balle:[.50,0,.08],brise:[1.0,0,.05],geant:[1.2,0,.03],pasgeant:[.9,0,.05],alerte:[.60,0,0],parfait:[1.0,0,0],touche:[1.0,0,.04],sol:[.75,0,.06],pas:[.26,0,.08],saut:[.45,.03,.05],miroir:[.80,0,.05],parade:[1.05,0,.04],tranche:[.95,0,.05],ombre:[.75,0,.10],surprise:[1.0,0,.08],encre:[1.0,0,.08],fusil:[.95,0,.04],roc:[1.1,0,.05],renvoi:[1.1,0,.04],feu:[.5,0,.1]};
// ---- voix : une seule à la fois, la plus importante passe devant ; le souffle du masque comble les silences
let iv=null,bv=null,brv=null,gv=null,enc=null,vol=.9;const dv={},vv={};
/** Pour l'enregistreur : chaque son entendu, avec de quoi le rejouer. */
export const journal={f:null},tampons=async()=>{if(!c)await reveiller();return{b:bande,v:bv,r:br}};
const NIV={effort:.80,rage:1.0,mal:.95,mort:1.0,parade:1.0,peur:1.0,fierte:1.0,rire:.95,souffle:.55,halete:.80};
export const volumeVoix=v=>{vol=v;if(gv)gv.gain.value=v};
/** Fait parler le combattant. p : priorité, c : chance, cd : silence minimal avant la même réplique, v : volume. */
export function parler(n,{p=1,c:ch=1,cd=0,v=1,de,h:ht=0}={}){const qi=de||qui;temoin.f?.('voix:'+n,v,1,p,ch,cd);if(!bv||muet||c.state!='running'||Math.random()>ch)return false;const t=c.currentTime,f=iv[qi+':'+n]||iv[qi+':'+({parade:'effort',peur:'halete',fierte:'rage'}[n])];if(!f||t-(dv[n]??-99)<cd)return false;if(enc&&t<enc.fin){if(p<=enc.p&&!(p==enc.p&&p==1&&t>enc.fin-.25))return false;enc.g.gain.cancelScheduledValues(t);enc.g.gain.setValueAtTime(enc.v,t);enc.g.gain.linearRampToValueAtTime(0,t+.05);enc.s.stop(t+.06);if(enc.j)enc.j.d=Math.max(.02,(t+.05-enc.t))}
 let i=Math.random()*f.length|0;if(f.length>1&&i==vv[qui+n])i=(i+1)%f.length;vv[qui+n]=i;dv[n]=t;const s=c.createBufferSource(),g=c.createGain(),w=NIV[n]*v;s.buffer=bv;s.playbackRate.value=(ht||1)+(Math.random()-.5)*.05;g.gain.value=w;s.connect(g).connect(gv);s.start(t,f[i][0],f[i][1]);enc={s,g,p,v:w,fin:t+f[i][1]/(ht||1),n,t,j:journal.f?.({b:'v',o:f[i][0],d:f[i][1],h:ht||1,v:w*vol})};der['voix:'+n]=t;return true}
export const precharger=async()=>{try{const u=n=>new URL('../sons/'+n,import.meta.url).href;[ix,brut]=await Promise.all([fetch(u('banque.json')).then(r=>r.json()),fetch(u('banque.ogg')).then(r=>r.arrayBuffer())]);[iv,brv]=await Promise.all([fetch(u('voix.json')).then(r=>r.json()),fetch(u('voix.ogg')).then(r=>r.arrayBuffer())])}catch(e){console.warn('Sons indisponibles',e)}};
export const contexte=()=>c;
export async function reveiller(){if(!c){try{c=new(window.AudioContext||window.webkitAudioContext)({latencyHint:'interactive'})}catch{return}
  const k=c.createDynamicsCompressor(),g=c.createGain();k.threshold.value=-9;k.knee.value=6;k.ratio.value=8;k.attack.value=.004;k.release.value=.14;g.gain.value=.85;sortie=c.createGain();bus=c.createGain();bus.connect(sortie);gv=c.createGain();gv.gain.value=vol;gv.connect(sortie);sortie.connect(k).connect(g).connect(c.destination)}
 c.resume?.();if(!bande&&brut){const b=brut;brut=null;try{bande=await c.decodeAudioData(b)}catch(e){console.warn('Banque illisible',e)}}if(!bv&&brv){const b=brv;brv=null;try{bv=await c.decodeAudioData(b)}catch(e){console.warn('Voix illisibles',e)}}}
export const couper=()=>(muet=!muet,c&&(sortie.gain.value=muet?0:1),muet),voix=n=>qui=n;
// ---- récit : ambiances en boucle et bruits de mise en scène, chargés seulement pour l'histoire
let ir=null,brr=null,br=null;const bou={};
export const chargerRecit=async()=>{if(ir)return;try{const u=n=>new URL('../sons/'+n,import.meta.url).href;[ir,brr]=await Promise.all([fetch(u('recit.json')).then(r=>r.json()),fetch(u('recit.ogg')).then(r=>r.arrayBuffer())])}catch(e){console.warn('Récit sans bruitages',e)}};
// la campagne a sa propre banque, chargée seulement quand on y entre
let ir2=null,br2=null,brr2=null;export const chargerCampagne=async()=>{if(ir2)return;try{const u=n=>new URL('../sons/'+n,import.meta.url).href;[ir2,brr2]=await Promise.all([fetch(u('campagne.json')).then(r=>r.json()),fetch(u('campagne.ogg')).then(r=>r.arrayBuffer())])}catch(e){console.warn('Campagne sans sons',e)}};
/** Durée d'une réplique, pour caler le plan et le sous-titre. */
export const duree=n=>ir2?.[n]?.[0]?.[1]||0;
const ou=n=>ir2?.[n]&&br2?[ir2[n],br2]:ir?.[n]&&br?[ir[n],br]:null;
const pret=async()=>{if(!br2&&brr2&&c){const b=brr2;brr2=null;try{br2=await c.decodeAudioData(b)}catch(e){console.warn('Campagne illisible',e)}}if(!br&&brr&&c){const b=brr;brr=null;try{br=await c.decodeAudioData(b)}catch(e){console.warn('Récit illisible',e)}}};
export async function bruit(n,{v=1,h=1}={}){temoin.f?.('recit:'+n,v,h);await pret();const K=ou(n);if(!K||muet||c.state!='running')return;const f=K[0][Math.random()*K[0].length|0],s=c.createBufferSource(),g=c.createGain();s.buffer=K[1];s.playbackRate.value=h;g.gain.value=v*(n[1]=='_'?.75+.25*vol:1);s.connect(g).connect(sortie);s.start(0,f[0],f[1]);journal.f?.({b:'r',o:f[0],d:f[1],h,v});der['recit:'+n]=c.currentTime}
/** Ambiance en boucle : v = 0 l'éteint. d : durée du fondu. */
export async function ambiance(n,v,d=1.5){v*=.34; // la musique porte la scène, le décor reste dessous
 await pret();const K=ou(n);if(!K)return;let b=bou[n];if(!b){if(!v)return;const f=K[0][0],s=c.createBufferSource(),g=c.createGain();s.buffer=K[1];s.loop=true;s.loopStart=f[0]+.02;s.loopEnd=f[0]+f[1]-.02;g.gain.value=0;s.connect(g).connect(sortie);s.start(0,f[0]+Math.random()*f[1]*.5);b=bou[n]={g,v:0}}if(b.v==v)return;b.v=v;const t=c.currentTime;b.g.gain.cancelScheduledValues(t);b.g.gain.setValueAtTime(b.g.gain.value,t);b.g.gain.linearRampToValueAtTime(v,t+d)}
export const silence=(d=1)=>{for(const n in bou)ambiance(n,0,d)},etatRecit=()=>Object.fromEntries(Object.entries(bou).map(([n,b])=>[n,b.v]));
const der={},vu={};export const etat=()=>({c:c?.state,bande:bande?.duration,der:{...der}});
/** Joue un son ; o.v : volume, o.h : hauteur, o.x : gauche/droite (-1 à 1). */
export const temoin={f:null};
export function son(n,o={}){temoin.f?.(n,o.v??1,o.h||1);if(!bande||muet||c.state!='running')return;const t=c.currentTime;if(t-(der[n]??-1)<.028)return;der[n]=t;const f=ix[n+':'+qui]||ix[n],r=R[n];if(!f)return;
 let i=Math.random()*f.length|0;if(f.length>1&&i==vu[n])i=(i+1)%f.length;vu[n]=i;const s=c.createBufferSource(),g=c.createGain();s.buffer=bande;s.playbackRate.value=(o.h||1)*(1+(Math.random()*2-1)*r[2]);g.gain.value=r[0]*(o.v??1);let q=s.connect(g);
 if(o.x&&c.createStereoPanner){const p=c.createStereoPanner();p.pan.value=Math.max(-.8,Math.min(.8,o.x));q=q.connect(p)}
 q.connect(n=='tir'||n=='parfait'||n=='parade'?sortie:bus);s.start(t,f[i][0]+r[1],f[i][1]-r[1]);journal.f?.({b:'b',o:f[i][0]+r[1],d:f[i][1]-r[1],h:s.playbackRate.value,v:g.gain.value});
 // un tir coupe la traîne du précédent et fait un creux dans le reste : il claque toujours
 if(n=='tir'){if(vt){vt.gain.setValueAtTime(vt.gain.value,t);vt.gain.linearRampToValueAtTime(vt.gain.value*.35,t+.03)}vt=g;bus.gain.cancelScheduledValues(t);bus.gain.setValueAtTime(.45,t);bus.gain.linearRampToValueAtTime(1,t+.16)}}
