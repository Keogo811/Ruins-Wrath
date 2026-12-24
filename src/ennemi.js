// Statues : elles approchent, annoncent leur coup par un éclat, frappent, s'agenouillent et éclatent.
import * as T from 'three';import{Acteur,angle}from'./acteur.js';import{lire,compiler,direct}from'./corps.js';import{ENNEMI,GARDES,O}from'./mouvements.js';import{locale}from'./poses.js';import{TON}from'./effets.js';import{son}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random();for(const c of['frappe','revers'])compiler(ENNEMI[c],GARDES);
/** Durée de la fenêtre d'esquive parfaite avant l'impact, et durée du cercle qui l'annonce (secondes réelles). */
export const FENETRE=.52,ANNONCE=1.15;
export class Ennemi extends Acteur{
 constructor(X,infos){super(X,infos,'statue');this.vivant=false;this.g.visible=false}
 naitre(x,z,geant){this.geant=geant;this.ech=geant?4.6:al(.98,1.12);this.g.scale.setScalar(this.ech);this.pv=this.pv0=geant?760:80;this.pos.set(x,0,z);this.vit.set(0,0,0);this.cap=Math.atan2(-x,-z);this.etat='marche';this.t=al(0,3);this.att=al(.6,2.2);this.sonne=0;this.vivant=true;this.g.visible=true;this.mode='';this.der=null;this.M0=null;this.naissance=0;this.faible=0;const r=this.corps.rx;for(const k in r)r[k].set(0,0,0)}
 /** Temps restant avant l'impact, ou null si aucune attaque n'est en cours. */
 get menace(){return this.vivant&&!this.scene&&this.etat=='frappe'&&!this.touche&&this.reste>0?this.reste:null}
 get rayon(){return .30*this.ech}get haut(){return 1.72*this.ech}
 centre(o=V()){return this.os('spine03',o)}
 /** Point du corps le plus proche d'une hauteur donnée (pour viser ou frapper un géant à la jambe). */
 a(y,o=V()){return o.set(this.pos.x,Math.max(.25*this.ech,Math.min(y,this.haut*.9)),this.pos.z)}
 maj(dt,J){if(!this.vivant||this.scene)return;const h=J.heros,d=V().copy(h.pos).sub(this.pos),D=Math.hypot(d.x,d.z),cap=Math.atan2(d.x,d.z),v=(this.geant?.62:.86)*(J.ecole?.rythme||1),f0=this.t/O.marcheS.T;this.naissance+=dt;this.vit.multiplyScalar(Math.exp(-5*dt));this.pos.addScaledVector(this.vit,dt);let p;
  if(this.naissance<(this.geant?2.2:.9)){const k=this.naissance/(this.geant?2.2:.9);this.pos.y=-(1-k*(2-k))*this.haut*1.05;this.att=Math.max(this.att,.4);this.vit.set(0,0,0);p=direct(ENNEMI.attente(this.t));if(Math.random()<dt*22)J.fx.poussiere(V(this.pos.x,.05,this.pos.z),1,.12*this.ech,.6*this.ech);this.afficher(p,dt);return}this.pos.y=0;
  if(this.etat=='marche'){this.att-=dt;const port=this.geant?4.2+this.rayon:1.35+this.rayon*.5;this.tourner(cap,this.geant?1.6:5,dt);if(D>port){this.t+=dt*(this.geant?.75:1.35);this.pos.addScaledVector(this.avant(),dt*(this.geant?2.1:2.5));p=direct(ENNEMI.marche(this.t));if(this.geant&&Math.floor(f0*2)!=Math.floor(this.t/O.marcheS.T*2)){son('pasgeant',{v:Math.max(.15,1-D/26)});J.secouer(.010*Math.max(0,1-D/16))}}else{this.t+=dt;p=direct(ENNEMI.attente(this.t));this.passer('attente',.25)}if(D>port)this.passer('marche',.25);
   if(D<port+.5&&this.att<=0&&h.vivant&&h.pos.y<this.haut&&J.jeton()){this.etat='frappe';this.clip=!this.geant&&!J.ecole&&Math.random()<.45?ENNEMI.revers:ENNEMI.frappe;this.t=0;this.touche=false;this.lueur=false;this.x0=null;this.passer('frappe'+Math.random(),.12)}}
  else if(this.etat=='frappe'){const c=this.clip,t0=this.t;this.t+=dt*v;if(this.t<c.touche-.22)this.tourner(cap,this.geant?1.8:6,dt);
   // l'éclat annonce la fenêtre d'esquive
   this.reste=(c.touche-this.t)/v;if(!this.lueur&&this.reste<=FENETRE){this.lueur=true;const q=this.os('wrist_R').add(this.os('wrist_L')).multiplyScalar(.5);if(c==ENNEMI.revers)this.os('wrist_R',q);J.fx.eclat(q,.62*Math.sqrt(this.ech),TON.pierre,.30);son('alerte')}
   if(!this.touche&&this.t>=c.touche){this.touche=true;J.coupRecu(this)}const q=lire(c,Math.min(this.t,c.dur-.001)),l=locale(q);if(this.x0)this.pos.addScaledVector(this.avant(),(l.z-this.x0)*this.U);this.x0=l.z||1e-6;p=l.p;if(this.t>=c.dur){this.etat='marche';this.att=J.ecole?.9:al(1.0,2.6)*(this.geant?.7:1);this.passer('marche',.25)}}
  else if(this.etat=='sonne'){this.sonne-=dt;this.t+=dt;p=direct(ENNEMI.attente(this.t));this.passer('attente',.12);if(this.sonne<=0){this.etat='marche';this.att=Math.max(this.att,al(.3,1.1))}}
  else{this.t+=dt;this.faible-=dt;p=direct(ENNEMI.genou(this.t));this.passer('genou',.28);if(this.faible<=0){this.etat='marche';this.pv=this.pv0*.45;this.att=1}}
  // elles s'écartent les unes des autres et du décor
  for(const o of J.ennemis)if(o!=this&&o.vivant){const x=this.pos.x-o.pos.x,z=this.pos.z-o.pos.z,l=Math.hypot(x,z)||.01,m=(this.rayon+o.rayon)*1.35;if(l<m){const k=(m-l)*(o.geant&&!this.geant?1:this.geant?.05:.5);this.pos.x+=x/l*k;this.pos.z+=z/l*k}}
  {const m=this.rayon+.34;if(D<m&&h.pos.y<this.haut*.9){const k=(m-D)/(D||.01);if(this.geant){h.pos.x+=d.x*k;h.pos.z+=d.z*k}else{this.pos.x-=d.x*k;this.pos.z-=d.z*k}}}
  J.monde.pousser(this.pos,Math.min(.9,this.rayon));if(this.geant)for(const c of J.monde.colonnes)if(c.pv>0&&Math.hypot(c.x-this.pos.x,c.z-this.pos.z)<this.rayon+c.r+.35)J.briserColonne(c,this.avant());
  this.afficher(p,dt)}
 blesser(deg,zone,dir,f,elan,J){if(!this.vivant||this.scene)return false;if(J.ecole){if(J.ecole.brise){this.mourir(J,elan);return true}deg=0}const av=this.pv;this.pv-=deg;this.corps.choc(zone,dir,f*(this.geant?.35:1));if(!this.geant)this.vit.addScaledVector(elan,1);
  if(this.pv<=this.pv0*.25&&av>this.pv0*.25&&this.etat!='faible'){this.pv=Math.max(this.pv,this.pv0*.12);this.etat='faible';this.faible=this.geant?9:6.5;J.jetonLibre();return false}
  if(this.pv<=0){this.mourir(J,elan);return true}if(!this.geant&&this.etat!='faible'){this.etat='sonne';this.sonne=Math.max(this.sonne,.35+.12*f)}return false}
 mourir(J,elan){if(!this.vivant)return;this.vivant=false;const c=this.centre();J.fx.briser(this.corps.X,c,this.geant?330:120,this.ech,elan);J.fx.eclat(c,(this.geant?4.5:1.4),J.ton);J.fx.onde(V(this.pos.x,.03,this.pos.z),this.geant?9:2.8,.5);J.fx.poussiere(V(this.pos.x,.1,this.pos.z),this.geant?16:6,this.geant?1:.25,this.geant?4:1);this.g.visible=false;this.scene=null;son(this.geant?'geant':'brise');J.mort(this)}
}
