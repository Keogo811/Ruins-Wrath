// Ennemis de pierre : base commune (apparition, prise, blessure, mort), statues et colosse.
import * as T from 'three';import{Acteur,angle}from'./acteur.js';import{lire,compiler,direct}from'./corps.js';import{ENNEMI,GARDES,O}from'./mouvements.js';import{locale,tourne}from'./poses.js';import{TON}from'./effets.js';import{son}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);export const al=(a,b)=>a+(b-a)*Math.random();
/** Bond en avant, poings joints : la statue ferme la distance d'un coup. */
ENNEMI.assaut={dur:1.5,touche:.60,sol:1,k:[[0,{de:'statue'}],[.26,{b:[16,0,0],t:[10,0,0],c:[0,-.30,-.12],h:[-10,0,0],ml:[.10,-.40,-.30],mr:[.10,-.40,-.30]}],[.36,{b:[20,0,0],t:[8,0,0],c:[0,-.30,-.02]}],
 [.50,{w:[0,1.75,0],b:[-4,0,0],t:[-18,0,0],c:[0,.05,0],ml:[.0,.76,-.02],mr:[.0,.76,-.02],pl:[.15,.22,.30,8,10],pr:[.15,.16,-.34,10,50]}],[.61,{w:[0,2.7,0],pl:[.17,0,.36,10,0],pr:[.17,0,-.36,20,40],b:[24,0,0],t:[42,0,0],h:[-18,0,0],ml:[-.10,-.46,.84],mr:[-.10,-.46,.84],c:[0,-.30,.12]}],[.95,{ancre:'LR',c:[0,-.28,.10]}],[1.35,{de:'statue',w:[0,2.7,0]}],[1.5,{de:'statue',w:[0,2.7,0]}]]};
ENNEMI.frappe.sol=1;for(const c of['frappe','revers','assaut'])compiler(ENNEMI[c],GARDES);
/** Durée de la fenêtre d'esquive parfaite avant l'impact, et durée du cercle qui l'annonce (secondes réelles). */
export const FENETRE=.52,ANNONCE=1.15;
export class Ennemi extends Acteur{
 constructor(X,infos,type='statue'){super(X,infos,'statue');this.type=type;this.vivant=false;this.g.visible=false;this.marques=[];this.fen=FENETRE;this.ann=ANNONCE;this.pvs=80;this.absente=false;this.loin=8}
 get colosse(){return this.geant&&this.type=='statue'}
 naitre(x,z,geant){this.geant=geant;this.ech=geant?4.6:al(.98,1.12);this.g.scale.setScalar(this.ech);this.pv=this.pv0=geant?760:this.pvs;this.pos.set(x,0,z);this.vit.set(0,0,0);this.cap=Math.atan2(-x,-z);this.etat='marche';this.t=al(0,3);this.att=al(.4,1.6);this.sonne=0;this.vivant=true;this.g.visible=true;this.mode='';this.der=null;this.M0=null;this.naissance=0;this.faible=0;const r=this.corps.rx;for(const k in r)r[k].set(0,0,0);for(const m of this.marques)m.visible=false;this.duo=null;this.scene=null;this.touche=true;this.nh=0;this.reste=0;this.dt0=geant?2.2:.8}
 /** Le coup la prend : tant qu'il dure, elle joue sa part de la scène, réglée sur la lame qui la traverse. */
 saisir(h,a){const v=lire(a.clip.V,a.t),w=lire(a.clip,a.t).w,c=Math.cos(h.cap),s=Math.sin(h.cap),U=h.corps.U,o=V(h.pos.x-(a.duel?w[0]*c+w[1]*s:w[1]*s)*U,0,h.pos.z-(a.duel?-w[0]*s+w[1]*c:w[1]*c)*U),e=V(o.x+v.w[1]*s*U,0,o.z+v.w[1]*c*U);this.duo={h,a,o,cap:h.cap,U,d:V(this.pos.x-e.x,0,this.pos.z-e.z),t:a.t};this.etat='pris';this.vit.set(0,0,0);this.lache();this.passer('pris'+Math.random(),.045)}
 /** Ce qu'elle tenait ou préparait est perdu. */
 lache(){}
 /** Une scène à deux commence : elle lâche tout. */
 surprendre(){this.lache();this.arr=0}
 /** Lancée dans son attaque, elle ne se laisse plus interrompre par un coup ordinaire. */
 get blinde(){return!this.J?.ecole&&this.type!='ombre'&&(this.etat=='frappe'&&!this.touche&&this.reste<this.fen+.12||this.etat=='vise'&&this.arr<this.fen&&this.arr>0)}
 /** Frappée trop longtemps sans être achevée, elle se dégage et riposte. */
 riposter(J){this.nh=0;this.duo=null;this.att=0;this.fuir?this.fuir(J,Math.PI):this.attaquer(ENNEMI.revers,.10);if(this.etat!='frappe')this.etat='marche';J.fx.onde(V(this.pos.x,.05,this.pos.z),2.4,.3);J.part.etincelles(this.centre(),V(0,1,0),16)}
 /** Temps restant avant l'impact, ou null si aucune attaque n'est en cours. */
 get menace(){return this.vivant&&!this.scene&&this.etat=='frappe'&&!this.touche&&this.reste>0?this.reste:null}
 get rayon(){return .30*this.ech}get haut(){return 1.72*this.ech}
 centre(o=V()){return this.os('spine03',o)}
 /** Point du corps le plus proche d'une hauteur donnée (pour viser ou frapper un géant à la jambe). */
 a(y,o=V()){return o.set(this.pos.x,Math.max(.25*this.ech,Math.min(y,this.haut*.9)),this.pos.z)}
 maj(dt,J){if(!this.vivant||this.scene)return;const h=J.heros,d=V().copy(h.pos).sub(this.pos),D=Math.hypot(d.x,d.z),cap=Math.atan2(d.x,d.z);this.J=J;this.naissance+=dt;this.vit.multiplyScalar(Math.exp(-5*dt));this.pos.addScaledVector(this.vit,dt);
  if(this.naissance<this.dt0){const p=this.surgir(dt,J,this.naissance/this.dt0);if(p)this.afficher(p,dt);return}this.pos.y=0;
  if(this.etat=='pris'){const u=this.duo,b=h.act;if(b&&b!==u.a&&b.cible===this&&b.clip===u.a.clip&&b.t>=u.t-.02)u.a=b;
   if(b===u.a&&h.etat=='coup'&&b.t<b.clip.dur-.03){u.t=b.t;const q=lire(u.a.clip.V,b.t),c=Math.cos(u.cap),s=Math.sin(u.cap),k=Math.exp(-18*dt);u.d.multiplyScalar(k);const cb=u.cap+Math.PI;this.tourner(cb,26,dt);this.pos.set(u.o.x+(q.w[0]*c+q.w[1]*s)*u.U+u.d.x,0,u.o.z+(-q.w[0]*s+q.w[1]*c)*u.U+u.d.z);J.monde.pousser(this.pos,this.rayon);this.afficher(tourne(q,u.U/this.U),dt);return}
   this.etat='sonne';this.sonne=J.ecole?.55:.40;this.duo=null;this.passer('attente',.40);this.mode='attente'}
  const p=this.agir(dt,J,h,D,cap,d);
  // ils s'écartent les uns des autres et du décor
  for(const o of J.ennemis)if(o!=this&&o.vivant&&!o.absente){const x=this.pos.x-o.pos.x,z=this.pos.z-o.pos.z,l=Math.hypot(x,z)||.01,m=(this.rayon+o.rayon)*1.35;if(l<m){const k=(m-l)*(o.geant&&!this.geant?1:this.geant?.05:.5);this.pos.x+=x/l*k;this.pos.z+=z/l*k}}
  if(!(h.act?.clip.passe&&h.act.cible===this)&&!this.vole){const m=this.rayon+.34,D=Math.hypot(h.pos.x-this.pos.x,h.pos.z-this.pos.z);if(D<m&&h.pos.y<this.haut*.9){const k=(m-D)/(D||.01);d.copy(h.pos).sub(this.pos);if(this.geant){h.pos.x+=d.x*k;h.pos.z+=d.z*k}else{this.pos.x-=d.x*k;this.pos.z-=d.z*k}}}
  J.monde.pousser(this.pos,Math.min(.9,this.rayon));if(this.geant)for(const c of J.monde.colonnes)if(c.pv>0&&Math.hypot(c.x-this.pos.x,c.z-this.pos.z)<this.rayon+c.r+.35)J.briserColonne(c,this.avant());
  if(p)this.afficher(p,dt)}
 /** Sortie du sol. */
 surgir(dt,J,k){this.pos.y=-(1-k*(2-k))*this.haut*1.05;this.att=Math.max(this.att,.3);this.vit.set(0,0,0);if(Math.random()<dt*24){J.fx.poussiere(V(this.pos.x,.05,this.pos.z),1,.12*this.ech,.6*this.ech);J.fx.debris(V(this.pos.x,.1,this.pos.z),V(0,3,0),2,.02*this.ech**.5,.06*this.ech**.5)}if(!this.sorti&&k>.05){this.sorti=1;J.part.fissure(this.pos,this.rayon*4)}if(k>.95)this.sorti=0;return direct(ENNEMI.attente(this.t))}
 // ---------------------------------------------------------------- briques de comportement
 /** Lance une attaque : clip avec `touche`, l'instant de l'impact. */
 attaquer(clip,f=.12){this.etat='frappe';this.clip=clip;this.t=0;this.touche=false;this.lueur=false;this.x0=null;this.reste=9;this.passer('frappe'+Math.random(),f)}
 /** Joue l'attaque en cours ; renvoie null quand elle est finie. */
 jouerFrappe(dt,J,cap,v,tour=6,o={}){const c=this.clip;this.t+=dt*v;if(this.t<c.touche-.20)this.tourner(cap,tour,dt);
  this.reste=(c.touche-this.t)/v;if(!this.lueur&&this.reste<=this.fen){this.lueur=true;const q=o.main?this.os(o.main):this.os('wrist_R').add(this.os('wrist_L')).multiplyScalar(.5);J.fx.eclat(q,.62*Math.sqrt(this.ech),TON.pierre,.30);J.part.etincelles(q,V(0,1,0),6);son('alerte')}
  if(!this.touche&&this.t>=c.touche){this.touche=true;J.coupRecu(this,o)}const q=lire(c,Math.min(this.t,c.dur-.001)),l=locale(q);if(this.x0!==null)this.pos.addScaledVector(this.avant(),(l.z-this.x0)*this.U*(o.pas??1));this.x0=l.z;return this.t>=c.dur?null:l.p}
 /** États communs : sonnée, à genoux. */
 subir(dt){if(this.etat=='sonne'){this.sonne-=dt;this.t+=dt;this.passer('attente',.12);if(this.sonne<=0){this.etat='marche';this.att=Math.max(this.att,al(.05,.45))}return direct(ENNEMI.attente(this.t))}
  this.t+=dt;this.faible-=dt;this.passer('genou',.28);if(this.faible<=0){this.etat='marche';this.pv=this.pv0*.45;this.att=.6}return direct(ENNEMI.genou(this.t))}
 /** Statue ordinaire et colosse. */
 agir(dt,J,h,D,cap){const v=(this.geant?.62:.90)*(J.ecole?.rythme||J.dif.v),f0=this.t/O.marcheS.T;
  if(this.etat=='marche'){this.att-=dt;const port=this.geant?4.2+this.rayon:1.35+this.rayon*.5;this.tourner(cap,this.geant?1.6:5,dt);let p;if(D>port){this.t+=dt*(this.geant?.75:1.6);this.pos.addScaledVector(this.avant(),dt*(this.geant?2.1:3.0));p=direct(ENNEMI.marche(this.t));if(this.geant&&Math.floor(f0*2)!=Math.floor(this.t/O.marcheS.T*2)){son('pasgeant',{v:Math.max(.15,1-D/26)});J.secouer(.010*Math.max(0,1-D/16))}}else{this.t+=dt;p=direct(ENNEMI.attente(this.t));this.passer('attente',.25)}if(D>port)this.passer('marche',.25);
   if(this.att<=0&&h.vivant&&h.pos.y<this.haut){if(D<port+.5&&J.jeton(this)){this.attaquer(!this.geant&&!J.ecole&&Math.random()<.45?ENNEMI.revers:ENNEMI.frappe);this.suite=!this.geant&&!J.ecole&&Math.random()<J.dif.suite?1:0}else if(!this.geant&&!J.ecole&&D>3.2&&D<5.2&&Math.random()<dt*1.6&&J.jeton(this)){this.attaquer(ENNEMI.assaut);this.suite=0}}return p}
  if(this.etat=='frappe'){const p=this.jouerFrappe(dt,J,cap,v,this.geant?1.8:6,{main:this.clip==ENNEMI.revers?'wrist_R':null,sol:this.clip.sol});if(this.suite&&this.touche&&this.t>this.clip.touche+.26&&D<3.4){this.suite=0;const c=this.clip==ENNEMI.revers?ENNEMI.frappe:ENNEMI.revers;this.attaquer(c,.16);this.t=.16;return this.der}
   if(p)return p;this.etat='marche';this.nh=0;this.att=J.ecole?.9:al(.5,1.5)*(this.geant?.8:1)/J.dif.v;this.passer('marche',.25);return this.der}
  return this.subir(dt)}
 blesser(deg,zone,dir,f,elan,J,plan){if(!this.vivant||this.scene)return false;if(J.ecole){if(J.ecole.brise){this.mourir(J,elan,plan);return true}deg=0}const av=this.pv,fer=this.blinde;this.pv-=deg;this.corps.choc(zone,dir,f*(this.geant?.35:1));if(!this.geant)this.vit.addScaledVector(elan,this.etat=='pris'||fer?0:1);
  if(!this.sansGenou&&this.pv<=this.pv0*.25&&av>this.pv0*.25&&this.etat!='faible'){this.pv=Math.max(this.pv,this.pv0*.12);this.lache();this.etat='faible';this.faible=this.geant?9:6;return false}
  if(this.pv<=0){this.mourir(J,elan,plan);return true}if(!this.geant&&!fer&&this.etat!='faible'&&this.etat!='pris'){this.lache();this.etat='sonne';this.sonne=Math.max(this.sonne,.30+.12*f)}return false}
 /** plan : [point, normale] quand une lame l'a tranchée de part en part. */
 mourir(J,elan,plan){if(!this.vivant)return;this.lache();this.vivant=false;const c=this.centre();if(plan&&!this.geant)J.fx.trancher(this.corps.X,plan[0],plan[1],elan,J.ton);else J.fx.briser(this.corps.X,c,this.geant?330:120,this.ech,elan);J.fx.eclat(c,1.4*Math.min(3.2,this.ech),J.ton);J.fx.onde(V(this.pos.x,.03,this.pos.z),this.geant?2*this.ech:2.8,.5);J.fx.poussiere(V(this.pos.x,.1,this.pos.z),this.geant?16:6,this.geant?1:.25,this.geant?4:1);J.part.etincelles(c,elan.clone().normalize(),this.geant?50:22,J.ton[1],1.3);J.part.fissure(this.pos,this.geant?5:1.8);this.g.visible=false;this.scene=null;this.duo=null;if(plan&&!this.geant)son('tranche');else son(this.geant?'geant':'brise');J.mort(this)}
}
