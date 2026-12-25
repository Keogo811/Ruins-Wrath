// L'assaut : on quitte un mur en flèche et on tombe sur l'ennemi. Le même geste pour le joueur et pour ses rivaux.
import * as T from 'three';import{geste}from'./gestes.js';import{GARDES}from'./mouvements.js';import{compiler,lire}from'./corps.js';import{locale,lisse}from'./poses.js';import{son,parler}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),bas=o=>({w:[0,0,0],...o});
// en vol les pieds ne touchent rien : leur hauteur se donne en quatrième place
const B={main:'L',po:[.8,-.65,-.1],gd:[-.38,0,.93],gL:[0,1,0],gp:[.9,-.4,-.4]},K={g:[.40,-.30,-.30],gL:[.4,.3,.8]},C={po:[1,0,-.2],g:[.50,-.10,-.40],gd:[.5,-.2,-.8],gL:[.2,.9,0],gp:[.9,-.1,-.5]};
export const ASSAUT={
 /** Brother : le corps en bélier, le couteau tenu à deux mains au-dessus de la tête, puis tout s'abat. */
 brother:geste(.50,[[0,bas({y:-20,inc:34,bas:.30,m:[.24,-.50,-.30],L:[.1,-.3,-.9],g:[.30,-.50,-.30],gd:[.1,-.8,-.5],gL:[.1,-.3,.9],G:[.14,.26,6,.24,20],D:[-.16,-.36,20,.12,60]})],
  [.16,{y:-8,inc:-4,bas:-.10,m:[.10,.72,-.06],L:[0,-.10,-.99],po:[1,.4,0],g:[-.04,.70,-.02],gd:[0,.8,.3],gL:[.7,.1,-.6],gp:[1,.4,0],G:[.15,.16,6,.44,50],D:[-.16,-.62,14,.34,66]}],
  [.38,{y:-4,inc:-18,bas:-.12,hp:-14,m:[.02,.78,-.14],L:[0,-.34,-.94],po:[1,.4,0],g:[-.08,.74,-.10],gd:[0,.8,.3],gL:[.7,.1,-.6],gp:[1,.4,0],G:[.17,.40,6,.60,10],D:[-.17,-.50,14,.44,64]}],
  [.50,{y:0,inc:54,bas:.50,cz:.12,m:[-.08,-.48,.74],L:[0,-.96,.30],g:[-.16,-.42,.74],gd:[0,-.4,.9],gL:[.8,.2,0],G:[.20,.42,8],D:[-.18,-.46,24,.02,70]}],
  [.60,{y:2,inc:62,bas:.58,cz:.14,m:[-.08,-.58,.68],L:[0,-.96,.26],g:[-.16,-.52,.68],gd:[0,-.4,.9],gL:[.8,.2,0]}],
  [.92,{y:-34,inc:26,bas:.17,m:[.20,-.16,.70],L:[-.25,.80,.50],g:[.12,-.40,.44],G:[.15,.30,6],D:[-.17,-.30,48,0,14]}]],{base:B,tr:[[.38,.62]],ev:[[.50,'gros','torse',[0,-1,.4],1.7]],titre:'Du haut du mur',sol:1}),
 /** Red Kitsune : une vrille, le corps allongé derrière la lame, et la coupe s'ouvre à l'atterrissage. */
 kitsune:geste(.50,[[0,bas({y:-50,inc:26,bas:.26,m:[.40,-.30,-.34],L:[.70,-.10,-.70],G:[.06,.24,10,.20,20],D:[-.08,-.40,30,.10,60]})],
  [.14,{y:-44,inc:40,bas:-.04,cote:16,w:[0,0,90],m:[.46,.06,-.20],L:[.86,.20,-.46],po:[1,0,-.3],G:[.10,-.20,90,.40,50],D:[-.12,-.50,100,.34,60]}],
  [.28,{y:-30,inc:34,bas:-.10,cote:20,w:[0,0,230],m:[.48,.30,.0],L:[.80,.50,-.32],po:[1,.1,-.2],G:[.08,-.10,230,.50,50],D:[-.14,.20,240,.42,50]}],
  [.42,{by:0,ty:-44,inc:4,bas:-.06,w:[0,0,350],m:[.38,.60,.10],L:[.40,.66,-.64],po:[1,.2,-.1],g:[.30,.10,.60],gL:[.2,.8,-.4],G:[.10,.40,350,.46,0],D:[-.14,-.30,360,.44,50]}],
  [.50,{by:12,ty:16,inc:34,bas:.34,cz:.12,w:[0,0,360],m:[-.16,-.36,.86],L:[-.24,-.40,.88],g:[.54,-.20,-.50],gL:[.6,.4,-.4],G:[.14,.50,364],D:[-.16,-.60,400,0,40]}],
  [.58,{by:20,ty:36,inc:40,bas:.52,cz:.12,cote:-10,m:[-.48,-.50,.44],L:[-.90,-.26,-.34],g:[.56,-.30,-.46],gL:[.6,.4,-.4]}],
  [.92,{y:-34,inc:2,bas:.08,cz:-.02,m:[.24,-.80,.04],L:[.84,-.44,.26],g:[.13,-.80,.30],gL:[0,.54,.84],G:[.02,.26,364],D:[-.06,-.20,412]}]],{base:K,tr:[[.28,.62]],ev:[[.50,'gros','torse',[-.8,-1,0],1.6]],titre:'La chute du faucon'}),
 /** Rogue Cuman : les deux bottes d'abord, le sabre au retour. */
 cuman:geste(.44,[[0,bas({y:-10,inc:24,bas:.34,m:[.50,-.10,-.30],L:[.70,.30,-.64],G:[.14,.20,10,.22,20],D:[-.16,-.20,20,.14,50]})],
  [.16,{y:-14,inc:-20,bas:.02,m:[.60,.10,-.20],L:[.70,.50,-.50],G:[.12,.44,8,.62,-10],D:[-.12,.30,8,.56,-10]}],
  [.34,{y:-20,inc:-46,bas:.06,cz:-.20,hp:16,m:[.62,.20,-.20],L:[.66,.60,-.44],G:[.09,1.0,6,.80,-56],D:[-.10,.94,6,.72,-56]}],
  [.44,{y:-24,inc:-50,bas:.08,cz:-.16,hp:18,m:[.62,.26,-.18],L:[.62,.66,-.42],G:[.09,1.12,6,.78,-58],D:[-.10,1.06,6,.70,-58]}],
  [.56,{y:-60,inc:14,bas:.34,cz:.04,m:[.46,.16,-.10],L:[.50,.50,-.70],po:[1,.1,-.3],G:[.17,.44,12],D:[-.18,-.36,48,0,24]}],
  [.66,{by:10,ty:10,inc:22,bas:.36,cz:.12,m:[-.04,-.14,.94],L:[.10,-.06,.99],G:[.17,.52,10]}],
  [.74,{by:26,ty:44,inc:22,bas:.36,cz:.12,cote:-8,m:[-.50,-.30,.46],L:[-.90,-.20,-.36]}],
  [1.06,{y:-18,inc:-10,bas:.05,hp:4,m:[.22,-.34,.36],L:[.30,.80,-.52],po:[.6,-.5,-.6],g:[.26,-.80,.20],gd:[-.05,-.86,.50],gL:[.1,.5,.86],G:[.17,.20,22],D:[-.17,-.14,38]}]],{base:C,tr:[[.54,.78]],ev:[[.44,'gros','torse',[0,.2,1],1.6],[.66,'coup','torse',[1,-.1,0],1.3]],titre:'Les deux bottes'})};
for(const n in ASSAUT){const c=ASSAUT[n];c.lame=n=='brother'?'L':'R';c.carte=t=>t;c.id='assaut';compiler(c,GARDES)}
/** Pose en vol : u de 0 (le mur) à 1 (l'impact). */
export const enAssaut=(n,u)=>{const c=ASSAUT[n];return locale(lire(c,Math.min(c.touche-.002,u*c.touche))).p};
/** Le joueur quitte le mur (ou l'air, juste après) vers l'ennemi visé ; à défaut, droit devant. */
export function assaillir(h,J){const cap=J.camCap,c=J.cible(h.pos,cap,19,1.15,3.2),d=V(Math.sin(cap),0,Math.cos(cap)),p1=c?c.pos.clone():h.pos.clone().addScaledVector(d,9);if(c){d.set(c.pos.x-h.pos.x,0,c.pos.z-h.pos.z);const l=d.length()||1;d.divideScalar(l);p1.copy(h.pos).addScaledVector(d,Math.max(.5,l-c.rayon-.85))}else{const l=J.monde.libre(h.pos,d.x,d.z,9);p1.copy(h.pos).addScaledVector(d,Math.max(1.5,l-.5))}
 J.monde.limite.serrer(p1,.5);const L=Math.hypot(p1.x-h.pos.x,p1.z-h.pos.z);p1.y=J.monde.sol(p1.x,p1.z,Math.max(h.pos.y,1)+.3);h.mur=null;h.act=null;h.esq=null;h.etat='assaut';h.air=true;h.sauts=2;h.vy=0;h.imp.set(0,0,0);h.flip=1;h.tremp=0;h.roule=0;h.tmur=9;h.tsaut=0;h.cap=Math.atan2(d.x,d.z);h.as={t:0,T:Math.max(.17,Math.min(.36,L/34)),p0:h.pos.clone(),p1,c,L};h.inv=Math.max(h.inv,h.as.T+.18);h.passer('assaut'+J.n++,.04);son('saut',{v:1.1});son('lame',{v:.9,h:.8});J.fx.trait(h.os('spine01'),9);J.fx.debris(h.pos.clone().addScaledVector(d,-.4),d.clone().multiplyScalar(-3),12,.015,.05);J.fx.poussiere(h.pos,6,.2);parler('effort',{p:2,c:1});J.recul=Math.max(J.recul,.6);J.nommer('Depuis le mur',ASSAUT[h.nom])}
export function majAssaut(h,dt,J){const a=h.as,c=a.c;a.t+=dt;const u=Math.min(1,a.t/a.T);if(c?.vivant&&u<.8){const x=c.pos.x-a.p0.x,z=c.pos.z-a.p0.z,l=Math.hypot(x,z)||1,m=Math.max(.5,l-c.rayon-.85)/l;a.p1.x=a.p0.x+x*m;a.p1.z=a.p0.z+z*m;h.tourner(Math.atan2(x,z),30,dt)}
 const k=.35*u+.65*u*u,H=.35+a.L*.045;h.pos.x=a.p0.x+(a.p1.x-a.p0.x)*k;h.pos.z=a.p0.z+(a.p1.z-a.p0.z)*k;h.pos.y=a.p0.y+(a.p1.y-a.p0.y)*u*u+H*Math.sin(Math.PI*Math.min(1,u*1.04));if(u>=1){h.pos.y=a.p1.y;h.air=false;h.sauts=0;h.murD=h.murV=null;const q=ASSAUT[h.nom],e=q.ev[0];h.act={clip:q,t:q.touche,t1:q.ev.at(-1)[0]+.16,th:q.touche,cible:c?.vivant?c:null,mul:2.4,large:2.9,portee:1.7,i:0,p0:null,fin:q.ev.at(-1)[0]+.02,duel:true,rouge:1,capv:h.cap,extra:0};h.etat='coup';h.combo=-1;h.fureur=Math.min(100,h.fureur+7);J.coup(h,e,h.act);J.choc(.03,.02);J.part.fissure(h.pos,2.4);J.fx.debris(h.pos.clone().setY(h.pos.y+.1),V(0,2.6,0),14,.015,.05);son('sol')}
 return enAssaut(h.nom,u)}
