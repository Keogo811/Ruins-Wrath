// Poses : mélange, recentrage sur le combattant, visée superposée, poses en l'air et en esquive.
import * as T from 'three';
import{direct}from'./corps.js';import{GARDES}from'./mouvements.js';
const TAB=['w','c','b','t','h','ml','mr','el','er','pl','pr'],SCA=['deux','appui','rg','k','g'],D=Math.PI/180;
export const lisse=x=>{x=Math.min(1,Math.max(0,x));return x*x*(3-2*x)};
/** Mélange de deux poses (k=0 : a, k=1 : b). */
export function mix(a,b,k){if(k<=0)return a;if(k>=1)return b;const r={tr:b.tr,sain:Math.max(a.sain||0,b.sain||0),arme:b.arme};for(const c of TAB){const A=a[c],B=b[c],n=Math.max(A.length,B.length);r[c]=Array.from({length:n},(_,i)=>(A[i]||0)+((B[i]||0)-(A[i]||0))*k)}for(const c of SCA)r[c]=a[c]+(b[c]-a[c])*k;for(const c of['ol','or'])r[c]=a[c].clone().slerp(b[c],k);return r}
/** Retire le déplacement de la partition : c'est le jeu qui déplace le combattant. Renvoie aussi ce déplacement. */
export function locale(p){const[x,z,a]=p.w,n=Math.round(a/360)*360,r={...p,w:[0,0,a-n]};for(const c of['pl','pr']){r[c]=[...p[c]];r[c][0]-=x;r[c][2]-=z;r[c][3]-=n}return{p:r,x,z}}
/** Pose de scène ramenée sur le personnage lui-même : place et cap retirés, pieds à son échelle. */
export function tourne(p,m=1){const[x,z,a]=p.w,c=Math.cos(-a*D),s=Math.sin(-a*D),r={...p,w:[0,0,0]};for(const k of['pl','pr']){const f=[...p[k]],X=(f[0]-x)*m,Z=(f[2]-z)*m;f[0]=X*c+Z*s;f[2]=-X*s+Z*c;f[3]-=a;r[k]=f}return r}
/** Tourne les jambes vers la direction de marche, le buste gardant son cap. */
export function pivoter(p,a){if(!a)return p;const c=Math.cos(a),s=Math.sin(a),r={...p,b:[...p.b],t:[...p.t]};for(const k of['pl','pr']){const f=[...p[k]],x=f[0],z=f[2];f[0]=x*c+z*s;f[2]=-x*s+z*c;f[3]+=a/D;r[k]=f}r.b[1]+=a/D*.75;r.t[1]-=a/D*.75;return r}
/** Le haut du corps vise, les jambes continuent de courir. */
export function viser(p,q,k,pente){if(k<=.001)return p;const cap=q.b[1]+q.t[1],h=(cap-p.b[1])*.35,r=mix(p,{...q,w:p.w,pl:p.pl,pr:p.pr,c:p.c,b:[p.b[0]*.6,p.b[1]+h,p.b[2]],t:[q.b[0]+q.t[0]-p.b[0]*.6-pente*.62,cap-p.b[1]-h,q.t[2]],h:[q.h[0]-pente*.30,q.h[1],q.h[2]]},k);return r}
const fab=(n,o)=>direct({...structuredClone(GARDES[n]),...o},n=='brother'?'L':n=='statue'?'':'R');
export function enLair(n,vy,plane=0){const a=enLair_(n,vy);if(plane<.01)return a;/* chute planée : buste droit, bras ouverts, jambes qui traînent */const q={...a,b:[a.b[0]-7,a.b[1],a.b[2]],t:[a.t[0]-9,a.t[1],a.t[2]],h:[a.h[0]+12,a.h[1],a.h[2]],ml:[a.ml[0]+.16,a.ml[1]+(n=='brother'?.18:.26),a.ml[2]*.5],mr:[a.mr[0]+.12,a.mr[1]+(n=='cuman'?.0:.24),a.mr[2]*.7],pl:[a.pl[0],a.pl[1]+.06,a.pl[2]-.10,a.pl[3],26],pr:[a.pr[0],a.pr[1]-.04,a.pr[2]-.04,a.pr[3],58]};return mix(a,q,plane)}
function enLair_(n,vy){const m=Math.max(-1,Math.min(1,vy/6)),h=.5+.5*m; // montée : genoux hauts ; chute : jambes qui s'ouvrent
 const j={c:[0,.02,0],b:[4+10*h,n=='cuman'?-10:0,0],t:[6+12*h,0,0],h:[-14,0,0],pl:[.10,.16+.40*h,.30,6,20],pr:[.13,.10+.16*h,-.34,12,46]};
 if(n=='kitsune')return fab(n,{...j,pl:[.02,.12+.44*h,.26,4,40],pr:[.06,.04+.08*h,-.30,8,64],mr:[.52,-.42,-.42],or:[[.2,-.8,.3],[.80,.10,-.60]],ml:[.62,-.10,-.10],ol:[[.8,-.3,.3],[.1,.9,.2]]});
 if(n=='cuman')return fab(n,{...j,mr:[.66,.10,.10],or:[[.5,.3,.6],[.45,.75,-.45]],ml:[.60,-.30,.30],ol:[[.4,-.2,.9],[0,1,.2]]});
 return fab(n,{...j,ml:[.50,-.05,.34],ol:[[.1,-.3,.9],[.1,.9,.3]],mr:[.30,-.40,.40],or:[[0,-.1,1],[0,1,0]]})}
export function esquive(n,dx,dz,u){const e=Math.sin(Math.PI*Math.min(1,u*1.05)),r=n=='kitsune'?lisse(u*1.15)*360*(dx<0?1:-1):0;
 const p=fab(n,{c:[0,-.10-.22*e,0],b:[(8+18*e)*(dz>=0?1:-.7),0,-dx*20*e],t:[(6+10*e)*(dz>=0?1:-.2),0,-dx*8*e],h:[-14*e,0,dx*12*e],pl:[.16+.10*Math.max(0,dx)*e,.02,.36*e*(dz>=0?1:-1)+.08,6,0],pr:[.16+.10*Math.max(0,-dx)*e,.02,-.40*e*(dz>=0?1:-1)-.06,20,24*e]});
 if(!r)return p;const c=Math.cos(r*D),s=Math.sin(r*D);p.w=[0,0,r];for(const k of['pl','pr']){const[x,,z]=p[k];p[k][0]=x*c+z*s;p[k][2]=-x*s+z*c;p[k][3]+=r}return p}
/** Plongeon : arme levée, puis plantée au sol. */
export function plongeon(n,sol){const m=n=='brother'?'l':'r',o=sol?{c:[0,-.44,.06],b:[20,0,0],t:[34,0,0],h:[-30,0,0],pl:[.18,0,.36,10,0],pr:[.20,0,-.40,24,50]}:{c:[0,.0,0],b:[14,0,0],t:[-8,0,0],h:[6,0,0],pl:[.10,.46,.22,4,20],pr:[.12,.30,-.24,10,50]};
 o['m'+m]=sol?[-.16,-.44,.80]:[.0,.72,.06];o['o'+m]=sol?[[0,-1,0],[0,-.20,1]]:[[0,.9,.4],[.05,.50,-.86]];if(n=='kitsune'){o.deux=[1];o.rg=[1]}return fab(n,o)}
/** Rechargement, posé par-dessus le mouvement en cours : seul le bras du pistolet change. */
export function recharger(p,n,k,t){const g=n=='brother'?'r':'l',a=(x,d)=>Math.max(0,1-Math.abs(t-x)/d),c=a(.50,.09),u=a(.96,.10),e=n=='brother'?-.10:-.04,y=n=='brother'?-.20:-.34;
 const q=fab(n,{['m'+g]:[e+.05,y+.10*c-.03*u,.47-.10*u],['o'+g]:[[-.20,.62-.25*c-.42*u,.76],[-.45,.62,-.60]]});q.rg=0;q.deux=p.deux;const r={...p,rg:p.rg*(1-k)},m=mix(p,q,k);r['m'+g]=m['m'+g];r['o'+g]=m['o'+g];r['e'+g]=m['e'+g];r.h=[p.h[0]+7*k,p.h[1]+(g=='r'?-8:8)*k,p.h[2]];return r}
export const touche=n=>fab(n,{b:[-10,14,0],t:[-16,10,6],h:[-10,-8,0],c:[0,-.12,-.10]});
