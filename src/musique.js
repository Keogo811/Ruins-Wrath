// Musique : chaque situation a plusieurs morceaux. On joue toujours celui qu'on a entendu il y a le plus longtemps ; à la fin d'un morceau, le suivant s'enchaîne.
// L'ouverture a son propre thème, « Lycoris », en trois couches jouées ensemble : le fond, la course, le combat. L'action règle leur volume.
import{contexte}from'./sons.js';
const F={kitsune:['shiroi-kaze','shiroi-kaze-ii'],cuman:['atash','atash-ii'],brother:['frater-ferrum','frater-ferrum-ii'],combat:['sanguis-lapis','umbrae','ira','saltatio'],geant:['kolossos','aurum'],calme:['requiem-saxi','vesper'],duel:['duellum','ira'],champion:['rex-ruinae'],ombres:['umbrae','aurum','sanguis-lapis'],course:['pharos','saltatio'],triste:['vesper'],
 'duel-kitsune':['duellum','shiroi-kaze-ii','shiroi-kaze'],'duel-brother':['frater-ferrum-ii','duellum','frater-ferrum'],'duel-cuman':['atash-ii','duellum','atash']},FONDU=2.2,CLE='rw-ecoute';
let ouies=[];try{ouies=JSON.parse(localStorage.getItem(CLE))||[]}catch(e){}
/** Le morceau de cette situation entendu il y a le plus longtemps. */
const tirer=n=>{const L=F[n]||F.combat,f=L.slice().sort((a,b)=>ouies.lastIndexOf(a)-ouies.lastIndexOf(b))[0];ouies=ouies.filter(x=>x!==f);ouies.push(f);try{localStorage.setItem(CLE,JSON.stringify(ouies))}catch(e){}return f};
let vol=.5,muet=false,nom=null,pistes=[],h=0;
let encours='sanguis-lapis';
const piste=(n,f)=>{const a=new Audio(new URL(`../musiques/${f}.mp3`,import.meta.url).href);a.preload='auto';a.volume=0;if(n!='calme'&&n!='triste')encours=f;return{a,n,f,k:0,but:1}};
const lancer=(n,f=tirer(n))=>{const p=piste(n,f);pistes.push(p);p.a.play().catch(()=>{p.mort=true})};
/** Passe au thème demandé ; ne fait rien s'il joue déjà. */
export function jouer(n){if(n===nom)return;nom=n;for(const p of pistes)p.but=0;L.but=n=='lycoris'?1:0;if(n&&!L.but)lancer(n);if(!h)h=setInterval(maj,50)}
/** Fichier du thème en cours, pour le montage. */
export const morceau=()=>encours;
export const volume=v=>{if(v!==undefined)vol=v;return vol},couperMusique=m=>{muet=m};
// ---- les couches
const NOMS=['fond','course','combat'],MIX=[[1.75,0,0],[1.35,1.25,0],[1.05,1.0,1.0]],L={but:0,k:0,n:0,brut:null,b:null,s:null,g:null,m:null,v:[1.75,0,0]};
export const preparerLycoris=async()=>{if(L.brut||L.b)return;try{L.brut=await Promise.all(NOMS.map(n=>fetch(new URL(`../musiques/lycoris-${n}.ogg`,import.meta.url).href).then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()})))}catch(e){console.warn('Lycoris indisponible',e)}};
/** 0 : on marche ; 1 : on court, on guette ; 2 : on se bat. */
export const intensite=n=>{L.n=n};
function couches(){const c=contexte();if(!c)return;if(L.brut&&c.state=='running'){const b=L.brut;L.brut=null;Promise.all(b.map(x=>c.decodeAudioData(x))).then(r=>{L.b=r}).catch(e=>console.warn('Lycoris illisible',e))}
 if(L.but&&L.b&&!L.s){L.m=c.createGain();L.m.gain.value=0;L.m.connect(c.destination);L.v=[...MIX[L.n]];L.g=L.v.map(v=>{const g=c.createGain();g.gain.value=v;g.connect(L.m);return g});const t=c.currentTime+.05;L.s=L.b.map((b,i)=>{const s=c.createBufferSource();s.buffer=b;s.loop=true;s.connect(L.g[i]);s.start(t);return s})}
 if(!L.s)return;L.k+=Math.max(-.05/FONDU,Math.min(.05/.8,L.but-L.k));const t=c.currentTime;L.m.gain.setTargetAtTime(muet?0:vol*bas*1.15*Math.sin(L.k*Math.PI/2),t,.03);
 MIX[L.n].forEach((v,i)=>{L.v[i]+=(v-L.v[i])*(v>L.v[i]?.075:.018);L.g[i].gain.setTargetAtTime(L.v[i],t,.03)});if(!L.but&&L.k<=0){for(const s of L.s)s.stop();L.m.disconnect();L.s=null}}
let bas=1;export const baisser=x=>{bas=x};
function maj(){couches();for(const p of pistes){p.k+=Math.sign(p.but-p.k)*Math.min(Math.abs(p.but-p.k),.05/FONDU);const d=p.a.duration;if(p.but&&!p.suite&&d&&p.a.currentTime>d-FONDU-1.2){p.suite=true;p.but=0;lancer(p.n)}p.a.volume=muet?0:Math.max(0,Math.min(1,vol*bas*Math.sin(p.k*Math.PI/2)));if(!p.but&&p.k<=0||p.mort){p.a.pause();p.a.removeAttribute('src');p.fin=true}}pistes=pistes.filter(p=>!p.fin)}
export const etatMusique=()=>({nom,morceau:pistes.at(-1)?.f,lycoris:{pret:!!L.b,joue:!!L.s,k:+L.k.toFixed(2),n:L.n,v:L.v.map(x=>+x.toFixed(2))},pistes:pistes.map(p=>({n:p.n,k:+p.k.toFixed(2),t:p.a.currentTime,v:p.a.volume}))});
