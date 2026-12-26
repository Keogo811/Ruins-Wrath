// Danseuse, soldat et golem : trois façons d'attaquer, sur la même base que les statues.
import * as T from 'three';import{Ennemi,al}from'./ennemi.js';import{compiler,direct,lire}from'./corps.js';import{ENNEMI,GARDES,M,O}from'./mouvements.js';import{pivoter,mix,lisse}from'./poses.js';import{angle}from'./acteur.js';import{TON}from'./effets.js';import{son}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),HD=c=>new T.Color(c).multiplyScalar(10);
export const MOBS={
 // deux tours sur la pointe, bras tranchants
 toupie:{dur:1.25,touche:.56,k:[[0,{de:'statue'}],[.24,{w:[0,0,28],c:[0,-.20,-.04],b:[4,0,0],t:[8,34,0],h:[-4,-30,0],mr:[-.30,-.12,.55],ml:[.66,-.20,-.34],pl:[.10,0,.18,0,10],pr:[.10,0,-.16,20,40]}],[.40,{w:[0,.45,-120],c:[0,.02,0],b:[2,0,0],t:[2,-10,0],h:[0,10,0],mr:[.98,.02,.10],ml:[.90,.10,.10],pl:[.03,0,.02,0,48],pr:[.10,.42,.18,10,40]}],
  [.56,{w:[0,1.0,-330],mr:[.99,.0,.12],ml:[.92,.06,.10],pl:[.03,0,.02,0,50],pr:[.12,.46,.20,10,40]}],[.76,{w:[0,1.2,-600],mr:[.86,-.10,.2],ml:[.80,.0,.2]}],[.92,{w:[0,1.3,-720],c:[0,-.22,0],pl:[.12,0,.26,6,0],pr:[.12,0,-.28,20,44],mr:[.70,-.30,-.30],ml:[.60,-.20,.40]}],[1.15,{de:'statue',w:[0,1.3,-720]}],[1.25,{de:'statue',w:[0,1.3,-720]}]]},
 // coup de pied fouetté à hauteur de tête
 fouet:{dur:1.05,touche:.44,k:[[0,{de:'statue'}],[.20,{b:[-2,-40,0],t:[2,-20,0],h:[0,54,0],c:[0,-.12,-.05],ml:[.50,-.10,.30],mr:[.50,-.30,-.20],pr:[.14,0,-.30,30,30]}],[.34,{w:[0,.25,0],b:[-14,-10,10],t:[-4,-6,8],c:[0,.0,0],pl:[.06,0,.04,30,30],pr:[.55,.78,.30,30,30],ml:[.62,.10,-.10],mr:[.62,-.20,-.30]}],
  [.44,{w:[0,.40,0],b:[-20,44,16],t:[-6,10,6],h:[6,-40,0],pl:[.06,0,.04,50,34],pr:[-.02,1.24,.96,0,20],ml:[.66,.05,-.20],mr:[.60,-.40,-.40]}],[.58,{pr:[-.40,.70,.62,-20,20],b:[-10,60,10]}],[.80,{de:'statue',w:[0,.45,0]}],[1.05,{de:'statue',w:[0,.45,0]}]]},
 // grand saut, talon en avant
 envol:{dur:1.45,touche:.74,sol:1,k:[[0,{de:'statue'}],[.22,{c:[0,-.40,-.05],b:[14,0,0],t:[18,0,0],h:[-20,0,0],ml:[.50,-.40,-.60],mr:[.50,-.40,-.60]}],[.36,{w:[0,.7,0],c:[0,.30,0],b:[-6,0,0],t:[-14,0,0],ml:[.60,.70,.10],mr:[.60,.70,.10],pl:[.08,.36,.10,0,60],pr:[.08,.90,.20,0,50]}],
  [.62,{w:[0,2.6,0],c:[0,.24,0],b:[-26,0,0],t:[4,0,0],ml:[.90,.20,-.20],mr:[.90,.20,-.20],pl:[.06,.50,-.10,0,40],pr:[.04,.86,.92,0,-10]}],[.74,{w:[0,3.4,0],c:[0,-.10,0],b:[-16,0,0],t:[14,0,0],pl:[.10,0,-.10,6,20],pr:[.06,.30,.90,0,-10],ml:[.80,-.10,-.30],mr:[.80,-.10,-.30]}],[.86,{w:[0,3.6,0],c:[0,-.40,.04],b:[16,0,0],t:[16,0,0],pl:[.14,0,-.30,20,50],pr:[.12,0,.36,4,0]}],[1.25,{de:'statue',w:[0,3.6,0]}],[1.45,{de:'statue',w:[0,3.6,0]}]]},
 // fusil épaulé
 epaule:{dur:9,touche:9,k:[[0,{c:[0,-.12,0],b:[5,-46,0],t:[7,-6,0],h:[6,48,14],pl:[.10,0,.26,6,0],pr:[.20,0,-.24,50,0],mr:[-.10,-.10,.44],or:[[-.76,-.39,.58],[-.12,.96,.24]],ml:[.10,-.16,.84],ol:[[.3,.55,.78],[-.7,.6,-.2]],er:[1,-.25,-.2],el:[.3,-1,-.1]}],[9,{}]]},
 port:{dur:9,touche:9,k:[[0,{mr:[.16,-.62,.36],or:[[-.62,.26,.74],[.2,.95,-.1]],ml:[.02,-.40,.66],ol:[[-.2,.6,.75],[-.7,.4,-.4]],er:[.9,-.5,-.4],el:[.8,-.7,.0]}],[9,{}]]},
 verrou:{dur:.62,touche:9,k:[[0,{}],[.16,{mr:[.06,-.10,.38]}],[.30,{mr:[.10,-.12,.20]}],[.44,{mr:[.02,-.10,.40]}],[.62,{}]]},
 estoc:{dur:.95,touche:.36,k:[[0,{de:'statue',mr:[.20,-.55,.10],or:[[-.10,.0,1],[0,1,0]],ml:[.05,-.46,.50],ol:[[-.2,.6,.75],[-.7,.4,-.4]]}],[.20,{b:[4,-34,0],t:[6,-14,0],h:[0,44,0],mr:[.26,-.50,-.16],or:[[-.70,.0,.72],[0,1,0]],ml:[.10,-.42,.40],c:[0,-.14,-.10]}],[.36,{w:[0,.75,0],pl:[.14,0,.50,8,0],b:[14,-6,0],t:[16,8,0],h:[-14,0,0],mr:[-.08,-.24,.86],or:[[-.08,.0,1],[0,1,0]],ml:[.06,-.30,.96],c:[0,-.22,.16]}],[.52,{}],[.80,{de:'statue',w:[0,.75,0],mr:[.16,-.62,.36],or:[[-.62,.26,.74],[.2,.95,-.1]],ml:[.02,-.40,.66]}],[.95,{}]]},
 // le golem empoigne, arrache, soulève, puis lance
 arrache:{dur:1.25,touche:9,k:[[0,{de:'statue'}],[.36,{b:[26,0,0],t:[38,0,0],h:[-20,0,0],c:[0,-.34,.04],pl:[.22,0,.24,14,0],pr:[.22,0,-.16,20,0],ml:[-.02,-.66,.72],mr:[-.02,-.66,.72]}],[.62,{c:[0,-.38,.0],t:[42,0,0]}],[.86,{b:[4,0,0],t:[10,0,0],h:[0,0,0],c:[0,-.12,-.02],ml:[.02,-.10,.86],mr:[.02,-.10,.86]}],[1.10,{b:[-8,0,0],t:[-14,0,0],h:[4,0,0],c:[0,-.04,-.05],ml:[.10,.84,.16],mr:[.10,.84,.16]}],[1.25,{}]]},
 jet:{dur:1.30,touche:.42,k:[[0,{de:'statue',b:[-8,0,0],t:[-14,0,0],h:[4,0,0],c:[0,-.04,-.05],ml:[.10,.84,.16],mr:[.10,.84,.16]}],[.28,{b:[-14,0,0],t:[-28,0,0],h:[14,0,0],c:[0,-.12,-.12],ml:[.10,.80,-.24],mr:[.10,.80,-.24],pl:[.20,.10,.30,10,-10]}],[.42,{w:[0,.25,0],pl:[.20,0,.44,10,0],b:[16,0,0],t:[16,0,0],h:[-14,0,0],c:[0,-.18,.10],ml:[.02,.40,.86],mr:[.02,.40,.86]}],[.56,{b:[24,0,0],t:[40,0,0],ml:[.0,-.40,.86],mr:[.0,-.40,.86],c:[0,-.24,.14]}],[1.10,{de:'statue',w:[0,.25,0]}],[1.30,{de:'statue',w:[0,.25,0]}]]}};
for(const n in MOBS){const c=MOBS[n];if(!c.k[0][1].de)c.k[0][1].de='statue';compiler(c,GARDES)}
MOBS.envol.rouge=1;ENNEMI.arrache=MOBS.arrache;ENNEMI.jet=MOBS.jet;
const melange=(p,q,L)=>{const r={...p};for(const k of L)r[k]=q[k];return r},BRAS=['ml','mr','ol','or','el','er'];
/** Statue féminine : elle tourne autour de sa proie, s'envole, enchaîne deux coups. */
export class Danseuse extends Ennemi{
 constructor(X,i){super(X,i,'danseuse');this.pvs=62;this.fen=.44;this.ann=.95;this.sens=1;const c=(k,o)=>this.corps.onduler(t=>direct(M[k](t)),o.T,.4);this.onde=[c('pasK',O.pasK),c('courseK',O.courseK)]}
 naitre(x,z){super.naitre(x,z,false);this.ech=al(1.0,1.06);this.g.scale.setScalar(this.ech);this.ph=Math.random();this.v=0;this.esqt=0}
 agir(dt,J,h,D,cap){const v=J.ecole?.rythme||J.dif.v;if(this.etat=='lance'||this.jeter(J,h,D))return this.lancer(dt,J,h,D,cap);
  if(this.esqt>0){this.esqt-=dt;this.pos.addScaledVector(this.ed,dt*9*Math.max(.2,this.esqt/.26));this.tourner(cap,20,dt);const u=1-this.esqt/.26,p=lire(MOBS.toupie,.40);p.w=[0,0,(u*360)%360-360];for(const k of['pl','pr'])p[k]=[...p[k]];return p}
  if(this.etat=='marche'){this.att-=dt;if((this.ch=(this.ch||0)-dt)<0){this.ch=al(.8,2.2);if(Math.random()<.5)this.sens*=-1}
   const but=J.ecole?1.4:this.att<.35?1.5:3.6,a=D>but+1?0:D<but-.8?Math.PI:Math.PI/2*this.sens*(this.att<.3?0:1),fin=Math.abs(D-but)<.35&&this.att<.3,vb=fin?0:D>7?6.2:a==0?4.4:2.6;this.v+=(vb-this.v)*(1-Math.exp(-7*dt));this.tourner(cap,8,dt);const g=this.cap+a;this.da=(this.da||0)+angle(this.da||0,a)*(1-Math.exp(-8*dt));this.pos.x+=Math.sin(this.cap+this.da)*this.v*dt;this.pos.z+=Math.cos(this.cap+this.da)*this.v*dt;
   const k=lisse((this.v-3.6)/2),T0=O.pasK.T,T1=O.courseK.T;this.ph+=dt*(k>.5?1.25:Math.max(.5,this.v/3.0));const f=((this.ph%1)+1)%1;let p=direct(M.pasK(f*T0));p.c=[p.c[0],p.c[1]-this.onde[0](f),p.c[2]];if(k>0){const q=direct(M.courseK(f*T1));q.c=[q.c[0],q.c[1]-this.onde[1](f),q.c[2]];p=mix(p,q,k)}const im=1-lisse(this.v/1.2),e=direct(ENNEMI.attente(this.t+=dt));let r=Math.abs(this.da)>1.95?angle(0,this.da+Math.PI):this.da;p=pivoter(p,r);p=mix(p,e,im);
   const s=Math.sin(this.ph*6.283);p={...p,ml:[.52,-.30+.05*s,.24],mr:[.60,-.42-.05*s,-.16],ol:e.ol,or:e.or,el:e.el,er:e.er};this.passer('marche',.2);
   if(this.att<=0&&h.vivant&&h.pos.y<2){if(D<2.5&&J.jeton(this)){this.attaquer(Math.random()<.55||J.ecole?MOBS.fouet:MOBS.toupie,.10);this.n=J.ecole?0:Math.random()<J.dif.suite+.15?1:0}else if(D>3.6&&D<6.2&&!J.ecole&&Math.random()<dt*2.4&&J.jeton(this)){this.attaquer(MOBS.envol,.10);this.n=0}}return p}
  if(this.etat=='frappe'){const p=this.jouerFrappe(dt,J,cap,v,9,{main:this.clip==MOBS.toupie?'wrist_R':'foot_R',sol:this.clip.sol,port:this.clip==MOBS.toupie?2.2:2.1,large:this.clip==MOBS.toupie});if(this.n&&this.touche&&this.t>this.clip.touche+.16){this.n=0;this.attaquer(this.clip==MOBS.fouet?MOBS.toupie:MOBS.fouet,.14);this.t=.10;return this.der}
   if(p)return p;this.etat='marche';this.att=J.ecole?.9:al(.9,2.1)/J.dif.v;if(!J.ecole&&D<3)this.fuir(J,Math.PI+al(-.6,.6));this.passer('marche',.2);return this.der}
  return this.subir(dt)}
 fuir(J,a){this.esqt=.26;this.ed=V(Math.sin(this.cap+a),0,Math.cos(this.cap+a));this.passer('esq'+J.n++,.05);son('esquive',{v:.5,h:1.2});J.fx.poussiere(this.pos,3,.14)}
 /** Une fois de temps en temps, elle pivote hors d'atteinte. */
 esquiver(J,q){if(J.ecole||this.etat!='marche'||this.esqt>0||J.temps<(this.libre||0)||Math.random()>J.dif.esquive*.45)return false;this.libre=J.temps+2.4;this.fuir(J,Math.PI/2*(Math.random()<.5?1:-1)+(q=='balle'?0:Math.PI*.25*Math.sign(Math.random()-.5)));return true}
}
const laserM=()=>new T.MeshBasicMaterial({color:HD('#ff2a18'),transparent:true,depthWrite:false});
/** Soldat pétrifié : garde ses distances, vise d'un trait rouge, tire vite, charge à la crosse si on l'approche. */
export class Tireur extends Ennemi{
 constructor(X,i){super(X,i,'soldat');this.pvs=54;this.fen=.36;this.ann=.80;this.loin=34;this.degats=13;this.arr=0;this.las=new T.Mesh(new T.BoxGeometry(1,1,1).translate(0,0,.5),laserM());this.las.visible=false;this.sens=1}
 naitre(x,z){super.naitre(x,z,false);this.arr=0;this.salve=0;this.att=al(.8,1.8);this.v=0;this.da=0;this.verr=9;this.voit=false;this.tv=0}
 lache(){this.las.visible=false;if(this.arr>0&&!this.parti)this.arr=0}
 get menace(){return this.vivant&&!this.scene&&this.arr>0?this.arr:super.menace}
 maj(dt,J){this.J=J;if(this.arr>0)this.arr-=dt*(this.etat=='vise'?(J.ecole?.rythme?1:1):1);super.maj(dt,J)}
 agir(dt,J,h,D,cap){const ec=!!J.ecole;this.verr+=dt;if((this.tv-=dt)<0){this.tv=.25;const a=this.pos.clone().setY(1.45),b=h.pos.clone();b.y+=1.2;this.voit=!J.monde.barre(a,b)}
  if(this.etat=='marche'){this.att-=dt;this.tourner(cap,7,dt);if((this.ch=(this.ch||0)-dt)<0){this.ch=al(.7,1.8);this.sens=Math.random()<.5?1:-1}
   const a=D<6.5?Math.PI:D>14||!this.voit&&D>9?.35*this.sens:Math.PI/2*this.sens,vb=ec?(D<7||!this.voit?2.6:0):D<6.5?4.2:this.att<.25&&this.voit?0:2.5;this.v+=(vb-this.v)*(1-Math.exp(-8*dt));this.da+=angle(this.da,a)*(1-Math.exp(-7*dt));this.pos.x+=Math.sin(this.cap+this.da)*this.v*dt;this.pos.z+=Math.cos(this.cap+this.da)*this.v*dt;
   this.t+=dt*Math.max(.3,this.v*.55);let r=this.da,s=1;if(Math.abs(r)>1.95){r=angle(0,r+Math.PI);s=-1}const m=direct(ENNEMI.marche(((s*this.t)%1.25+1.25)%1.25)),e=direct(ENNEMI.attente(this.t));let p=mix(e,pivoter(m,r),lisse(this.v/1.4));p=melange(p,lire(MOBS.port,1),BRAS);this.passer('marche',.2);
   if(h.vivant&&D<2.5&&this.att<.5&&!ec&&J.jeton(this,1)){this.attaquer(MOBS.estoc,.08)}
   else if(this.att<=0&&this.voit&&h.vivant&&D<26&&J.jeton(this)){this.etat='vise';this.t=0;this.salve=ec?0:J.dif.salve>Math.random()?1:0;this.T0=ec?.95:.78/J.dif.v;this.parti=false;this.arr=this.T0+D/46;this.lueur=false;this.passer('vise'+J.n++,.16);son('recharge',{v:.35,h:1.3})}return p}
  if(this.etat=='vise'){this.t+=dt;this.tourner(cap,this.t<this.T0-.08?16:3,dt);const p=lire(MOBS.epaule,1),pen=Math.atan2(h.pos.y+1.15-1.40*this.ech,Math.max(2,D));p.t=[p.t[0]-pen*45,p.t[1],p.t[2]];const u=Math.max(0,1-this.verr/.20);if(u>0){p.t[0]-=10*u;p.mr=[p.mr[0],p.mr[1]+.02*u,p.mr[2]-.10*u]}const c=this.canon();
   const tir=this.t<this.T0;if(c&&tir){const but=J.viseeTir(this,c.p,46);this.las.visible=this.t>.14;this.las.position.copy(c.p);this.las.lookAt(but);const k=this.t/this.T0,w=.004+.010*k*(k>.8?(Math.floor(this.t*40)%2):1);this.las.scale.set(w,w,Math.min(30,c.p.distanceTo(but)));this.arr=this.T0-this.t+c.p.distanceTo(but)/46;
     if(!this.lueur&&this.arr<=this.fen){this.lueur=true;J.fx.eclat(c.p,.5,TON.pierre,.2);son('alerte',{h:1.25})}}
   if(!tir&&!this.parti){this.parti=true;this.las.visible=false;if(c){const but=J.viseeTir(this,c.p,46);this.arr=c.p.distanceTo(but)/46;J.proj.balle(this,c.p.clone(),but,46);J.fx.eclat(c.p.clone().addScaledVector(c.d,.1),.75,['#ffffff','#ff9a3a'],.08);J.part.fumee(c.p,3,.10,c.d);J.part.etincelles(c.p,c.d,7,'#ffb04a');son('fusil',{v:Math.max(.35,1-D/34)})}this.verr=0}
   if(this.parti&&this.t>this.T0+.34){if(this.salve>0){this.salve--;this.t=this.T0*.42;this.parti=false;this.lueur=false;const c=this.canon();this.arr=this.T0*.58+D/46}else{this.etat='marche';this.att=ec?1.4:al(1.4,2.6)/J.dif.v;this.passer('marche',.25)}}return p}
  if(this.etat=='frappe'){const p=this.jouerFrappe(dt,J,cap,J.dif.v,10,{main:'wrist_R',port:2.3});if(p)return p;this.etat='marche';this.att=al(.9,1.6);this.passer('marche',.2);return this.der}
  const p=this.subir(dt);return this.etat=='faible'?p:melange(p,lire(MOBS.port,1),BRAS)}
}
/** Golem : il arrache une colonne ou un bloc du sol et le lance ; de près, il écrase et balaie. */
export class Golem extends Ennemi{
 constructor(X,i){super(X,i,'golem');this.fen=.44;this.ann=1.15;this.loin=34;this.degats=24;this.arr=0;this.tenu=null}
 get rayon(){return .40*this.ech}get haut(){return 1.70*this.ech}
 naitre(x,z){super.naitre(x,z,true);this.ech=2.45;this.g.scale.setScalar(this.ech);this.pv=this.pv0=360;this.arr=0;this.lache();this.att=al(1.2,2.2);this.dt0=1.5;this.vise=null}
 get menace(){return this.vivant&&!this.scene&&this.arr>0?this.arr:super.menace}
 lache(){if(this.tenu){const o=this.tenu;this.tenu=null;o.parent?.remove(o);this.J?.fx.debris(o.position,V(0,1,0),14,.06,.22,3,4)}if(!this.vol)this.arr=0}
 maj(dt,J){this.J=J;if(this.arr>0){this.arr-=dt;if(this.arr<=0)this.vol=false}super.maj(dt,J)}
 porter(){const o=this.tenu;if(!o)return;const a=this.os('wrist_L').add(this.os('wrist_R')).multiplyScalar(.5),k=lisse((this.t2-.62)/.45);o.position.copy(a);o.position.y+=.30*this.ech*k;o.position.addScaledVector(this.avant(),.18*this.ech*(1-k));o.rotation.y=this.cap;o.rotation.z=(o.incl||0)*k}
 agir(dt,J,h,D,cap){const v=(J.ecole?.rythme?.8:J.dif.v),pas=(g)=>{const f0=this.t/O.marcheS.T;this.t+=dt*1.05;if(Math.floor(f0*2)!=Math.floor(this.t/O.marcheS.T*2)){son('pasgeant',{v:.5*Math.max(.2,1-D/24),h:1.25});J.secouer(.006*Math.max(0,1-D/12));J.fx.poussiere(this.pos,2,.2)}this.pos.addScaledVector(this.avant(),dt*g);this.passer('marche',.25);return direct(ENNEMI.marche(this.t))};
  if(this.etat=='marche'){this.att-=dt;const port=2.0+this.rayon;
   if(this.col){const c=this.col,x=c.x-this.pos.x,z=c.z-this.pos.z,l=Math.hypot(x,z);if(c.pv<=0||(this.tcol-=dt)<0){this.col=null}else{this.tourner(Math.atan2(x,z),4,dt);if(l>this.rayon+c.r+.55)return pas(3.6);this.arracher(J,c);return this.der||direct(ENNEMI.attente(this.t))}}
   this.tourner(cap,2.4,dt);if(this.att<=0&&h.vivant){if(D<port+1.0&&!J.ecole&&J.jeton(this)){this.attaquer(Math.random()<.5?ENNEMI.frappe:ENNEMI.revers,.16)}else if(D>(J.ecole?0:4.2)&&J.jeton(this,0,1)){let b=null,bd=J.ecole?0:7;for(const c of J.monde.colonnes){const l=Math.hypot(c.x-this.pos.x,c.z-this.pos.z);if(c.pv>0&&l<bd&&Math.hypot(c.x-h.pos.x,c.z-h.pos.z)>1.5){bd=l;b=c}}if(b){this.col=b;this.tcol=3.5}else this.arracher(J,null)}}
   if(D>port&&!(J.ecole&&D<11))return pas(2.5);this.t+=dt;this.passer('attente',.25);return direct(ENNEMI.attente(this.t))}
  if(this.etat=='arrache'){const t0=this.t2;this.t2+=dt*v;if(t0<.58&&this.t2>=.58)this.prendre(J);if(this.t2>.80)this.tourner(cap,5,dt);const p=lire(MOBS.arrache,Math.min(1.24,this.t2));if(this.t2>=1.25){this.etat='jette';this.t2=1.25;this.tj=0;this.lueur=false;this.T=.62+D*.022;this.arr=.42/v+this.T;this.passer('jet'+J.n++,.05)}return p}
  if(this.etat=='jette'){const t0=this.tj;this.tj+=dt*v;if(this.tj<.36)this.tourner(cap,9,dt);if(!this.lueur&&this.arr<=this.fen+.02&&this.arr>0){this.lueur=true;son('alerte');J.fx.eclat(this.os('spine01'),1.0,TON.pierre,.25)}
   if(t0<.42&&this.tj>=.42&&this.tenu){const o=this.tenu;this.tenu=null;const but=J.viseeTir(this,o.position,D/this.T*1.5);but.y=J.monde.sol(but.x,but.z,h.pos.y);this.T=.62+Math.hypot(but.x-this.pos.x,but.z-this.pos.z)*.022;this.arr=this.T;this.vol=true;J.proj.bloc(this,o,but,this.T,o.gros?2.5:2.1,o.gros);son('roc');J.secouer(.008)}
   const p=lire(MOBS.jet,Math.min(1.29,this.tj));if(this.tj>=1.30){this.etat='marche';this.att=J.ecole?1.4:al(1.2,2.6)/J.dif.v;this.passer('marche',.25)}return p}
  if(this.etat=='frappe'){const p=this.jouerFrappe(dt,J,cap,v*.80,4,{main:this.clip==ENNEMI.revers?'wrist_R':null,sol:this.clip.sol,port:4.3,large:true,deg:20,avance:1.9});if(p)return p;this.etat='marche';this.att=al(.7,1.6)/J.dif.v;this.passer('marche',.25);return this.der}
  return this.subir(dt)}
 afficher(p,dt){super.afficher(p,dt);if(this.tenu)this.porter()}
 arracher(J,c){this.etat='arrache';this.t2=0;this.cible=c;this.col=null;this.passer('arrache'+J.n++,.2);son('pasgeant',{v:.6})}
 prendre(J){const c=this.cible,q=this.os('wrist_L').add(this.os('wrist_R')).multiplyScalar(.5);let o;if(c&&c.pv>0){o=J.monde.arracher(c);o.gros=true}else{o=J.monde.rocher();J.creuser(q.clone().setY(0),1.15);J.part.fissure(q.clone().setY(0),2.6)}o.incl=Math.PI/2;this.tenu=o;J.scene.add(o);J.fx.poussiere(V(q.x,.1,q.z),10,.5,2.2);J.fx.debris(V(q.x,.3,q.z),V(0,4,0),20,.05,.18,2.5,3);J.secouer(.016);son('brise')}
}
