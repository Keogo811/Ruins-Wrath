// Exécutions à deux : l'un tient, l'autre passe. Le partenaire bondit derrière la cible et frappe à l'instant exact où elle doit céder.
import * as T from 'three';import{lire}from'./corps.js';import{enLair,lisse}from'./poses.js';import{composer}from'./choregraphe.js';import{TECHNIQUES}from'./arts.js';import{TON}from'./effets.js';import{son,parler}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),PI=Math.PI,AV=[0,1,0],al=(a,b)=>a+(b-a)*Math.random();
const B=TECHNIQUES.brother,K=TECHNIQUES.kitsune,F=[[-.55,.15,.80],[-.15,1,-.05]],FR=[[-.70,.10,.60],[0,1,0]];
// il la présente à bout de bras. Puis il regarde ses mains vides
B.offre={d:1.02,a:'L',w:'mainL',fin:.0,k:[[.14,{b:[-2,0,0],t:[2,0,0],ml:[.10,.10,.74],mr:[.10,.10,.74],ol:F,or:FR,c:[0,-.12,.0]},['coup','torse',AV,.3,'tenu',0],[['range','R',1],['range','L',1]]],[.30,{b:[-8,0,0],t:[-6,0,0],h:[4,14,8],ml:[.10,.12,.80],mr:[.10,.12,.80],ol:F,or:FR,c:[0,-.12,-.06]},null,[[-.10,'ralenti',.24,.30]]],
 [.34,{b:[-2,0,0],t:[4,0,0],h:[20,0,0],ml:[.04,-.16,.62],mr:[.04,-.16,.62],ol:F,or:FR,c:[0,-.08,.0]}],[.34,{b:[0,0,0],t:[4,8,0],h:[16,10,12],ml:[.06,-.18,.60],mr:[.06,-.18,.60],ol:F,or:FR,c:[0,-.07,.0]}]]};
K.pied_v={...K.pied,d:1.30,k:K.pied.k.map((k,i)=>i==1?[k[0],k[1],['gros','torse',AV,1.6,'recul',1.25]]:k)};B.botte_v={...B.botte,k:B.botte.k.map((k,i)=>i==1?[k[0],k[1],['gros','torse',AV,2,'recul',1.35]]:k)};
const c=(n,S,o)=>composer(n,TECHNIQUES[n],S,{genre:'exec',plan:null,...o});
/** clip : ce que fait le joueur ; lui : ce que fait l'autre ; n : lequel de ses impacts brise la cible. */
const LISTE={brother:[
  {clip:c('brother',['empoigne','offre'],{titre:'Je t’en prie',brise:.42,z:[],cam:[[0,150,3.0,1.5,.5,1.2],[.35,84,3.4,1.1,.6,1.25],[.8,64,3.2,1.0,.55,1.25]]}),lui:c('kitsune',['passe','noto'],{debut:'debout',loin:2.7}),n:0,a:.42},
  {clip:c('brother',['coude','genou','botte_v'],{titre:'À toi',brise:.20,z:[],cam:[[0,-150,3.0,1.5,.5,1.2],[.4,-92,3.9,1.1,.7,1.2]]}),lui:c('kitsune',['iai','kesa'],{debut:'debout'}),n:0,a:.25}],
 kitsune:[
  {clip:c('kitsune',['kiriage','kesa_d','pied_v'],{titre:'À toi',debut:'debout',brise:.22,z:[],cam:[[0,150,3.2,1.5,.5,1.2],[.45,92,4.0,1.1,.7,1.2]]}),lui:c('brother',['pompe'],{debut:'debout'}),n:0,a:.0},
  {clip:c('kitsune',['embroche','leve_lame'],{titre:'Cible levée',debut:'debout',brise:.50,z:[],cam:[[0,-150,3.1,1.5,.5,1.2],[.35,-88,3.8,.8,.6,1.4]]}),lui:c('brother',['stg'],{debut:'debout'}),n:5,a:.35}]};
export const ENSEMBLE=LISTE;
const cible_=(e,y)=>e.a?e.a(y,V()):e.os('spine01').clone();
let der=-99,tour=0;
/** Peut-on la faire maintenant ? Rend la partition du joueur, et lance l'autre. */
export function ensemble(J,c,h,e){if(!c||c.ko>0||c.fige||!['libre','coup'].includes(c.etat)||J.temps-der<7||e.geant||e.fier||e.maree||e.type=='rival'||c.pos.distanceTo(h.pos)>16||h.pos.y>.4)return null;const L=LISTE[h.nom];if(!L)return null;der=J.temps;J.style.geste('duo');return L[tour++%L.length]}
/** h.ex vient d'être posé : on en déduit où et quand l'autre doit être. */
export function lancer(J,c,h,E){const x=h.ex,U=h.corps.U,br=x.clip.brise,z=lire(x.clip.V,br-.01).w[1]*U,T0=x.p0.clone().add(V(Math.sin(x.cap)*z,0,Math.cos(x.cap)*z)),tp=E.lui.impacts[E.n][3],cap=x.cap+PI+E.a,dv=lire(E.lui.V,tp).w[1]*c.corps.U,p=T0.clone().add(V(-Math.sin(cap)*dv,0,-Math.cos(cap)*dv));
 c.etat='ensemble';c.act=null;c.en={E,h,x,p,cap,a:c.pos.clone(),t:0,t0:Math.max(.12,br-tp),br,tp,dt:tp-br,k:0};c.passer('ens'+J.n++,.1);son('saut',{v:.6});J.fx.poussiere(c.pos,4,.14);c.fin=x.clip.brise}
/** Une image du partenaire. */
export function jouer(c,dt){const o=c.en,J=c.J,h=o.h;if(h.etat=='exec'&&h.ex===o.x)o.t=h.ex.t;else o.t+=dt;const u=o.t+o.dt;
 if(o.t<o.t0){const k=o.t/o.t0;c.pos.lerpVectors(o.a,o.p,lisse(k));c.pos.y=Math.sin(k*PI)*(.9+o.a.distanceTo(o.p)*.10);c.tourner(k<.6?Math.atan2(o.p.x-o.a.x,o.p.z-o.a.z):o.cap,22,dt);c.corps.vent=4;c.afficher(enLair(c.nom,(1-2*k)*5),dt);c.tr.maj(c.lame(),false,dt);return}
 const s=o.E.lui;if(!o.k){o.k=1;o.u0=Math.max(0,u-.01);c.pos.copy(o.p);c.cap=o.cap;c.passer('ens'+J.n++,.06)}
 const q=lire(s,Math.min(u,s.dur-.01));c.pos.copy(o.p);c.cap=o.cap;c.corps.vent=2;c.afficher(q,dt);c.tr.maj(c.lame(),!!q.tr,dt);
 for(const e of s.ev)if(e[0]>o.u0&&e[0]<=u){if(e[1]=='tir'){const m=c.canon();if(m){J.fx.tir(m.p,cible_(o.x.e,1.2));J.fx.eclat(m.p.clone().addScaledVector(m.d,.1),.6,TON[c.nom],.07)}son('tir',{v:.7})}else if(['coup','gros'].includes(e[1])&&u<o.tp+.3){const p=cible_(o.x.e,1.25);J.fx.eclat(p,.9,TON[c.nom]);J.part.etincelles(p,V(Math.sin(o.cap),.6,Math.cos(o.cap)),12,TON[c.nom][1],1);son('gros',{v:.8});if(c.nom=='kitsune')son('lame')}}
 o.u0=u;const fin=Math.min(s.dur-.02,(s.seg[s.seg.length-1][1])+.12);if(u>=fin){const w=q.w||[0,0,0],r=c.os('root');c.pos.set(r.x,0,r.z);c.cap=o.cap+(w[2]||0)*PI/180;c.etat='libre';c.en=null;c.v=0;c.rep=.6;c.M0=null;J.monde.pousser(c.pos,.34,true);c.passer('loco'+J.n++,.2)}}
