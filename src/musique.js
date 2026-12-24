// Musique : un thème par combattant, un pour les géants, un pour le calme. Fondus enchaînés, boucle sans trou.
const F={kitsune:'shiroi-kaze',cuman:'atash',brother:'frater-ferrum',combat:'sanguis-lapis',geant:'kolossos',calme:'requiem-saxi'},FONDU=2.2;
let vol=.5,muet=false,nom=null,pistes=[],h=0;
const piste=n=>{const a=new Audio(new URL(`../musiques/${F[n]}.mp3`,import.meta.url).href);a.preload='auto';a.volume=0;return{a,n,k:0,but:1}};
const lancer=n=>{const p=piste(n);pistes.push(p);p.a.play().catch(()=>{p.mort=true})};
/** Passe au thème demandé ; ne fait rien s'il joue déjà. */
export function jouer(n){if(n===nom)return;nom=n;for(const p of pistes)p.but=0;if(n)lancer(n);if(!h)h=setInterval(maj,50)}
export const volume=v=>{if(v!==undefined)vol=v;return vol},couperMusique=m=>{muet=m};
let bas=1;export const baisser=x=>{bas=x};
function maj(){for(const p of pistes){p.k+=Math.sign(p.but-p.k)*Math.min(Math.abs(p.but-p.k),.05/FONDU);const d=p.a.duration;if(p.but&&!p.suite&&d&&p.a.currentTime>d-FONDU-1.2){p.suite=true;p.but=0;lancer(p.n)}p.a.volume=muet?0:Math.max(0,Math.min(1,vol*bas*Math.sin(p.k*Math.PI/2)));if(!p.but&&p.k<=0||p.mort){p.a.pause();p.a.removeAttribute('src');p.fin=true}}pistes=pistes.filter(p=>!p.fin)}
export const etatMusique=()=>({nom,pistes:pistes.map(p=>({n:p.n,k:+p.k.toFixed(2),t:p.a.currentTime,v:p.a.volume}))});
