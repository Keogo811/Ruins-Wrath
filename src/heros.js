// Le combattant du joueur : déplacements, double saut, esquive, tir, enchaînements, plongeon, spécial, exécution.
import * as T from 'three';import{Acteur,angle}from'./acteur.js';import{lire,direct,compiler}from'./corps.js';import{CLIPS,GARDES,COUPS,M,O,garde,vit}from'./mouvements.js';import{mix,locale,pivoter,viser,enLair,esquive,plongeon,touche,recharger,lisse}from'./poses.js';import{Trainee,TON}from'./effets.js';import{DUELS}from'./duels.js';import{son}from'./sons.js';
for(const n in CLIPS)for(const c in CLIPS[n]){const q=CLIPS[n][c];q.lame=n=='brother'?'L':'R';q.carte??=t=>t;if(q.k)compiler(q,GARDES);if(q.v)q.V=compiler({k:q.v},GARDES)}
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
// en combat, le pas normal est plus vif que la marche de présentation
Object.assign(O.marcheB,{S:.40,T:.84,appui:.58});Object.assign(O.marcheC,{S:.44,T:.94,appui:.59});
export const CHARGEUR=10,RECHARGE=1.15;
export const REGLAGES={ // vitesses en m/s, dégâts en points de vie, esquive en mètres
 brother:{course:7.2,marche:2.9,esq:5.4,tesq:.40,saut:7.4,degats:1.0,tir:7,cadence:.17,anim:1.26,ini:'B'},
 kitsune:{course:9.6,marche:3.5,esq:6.8,tesq:.36,saut:8.0,degats:1.05,tir:15,cadence:.36,anim:1.50,ini:'K'},
 cuman:{course:7.0,marche:2.9,esq:5.4,tesq:.41,saut:7.2,degats:1.15,tir:10,cadence:.27,anim:1.26,ini:'C'}};
const GRAV=20;
export class Heros extends Acteur{
 constructor(X,infos,nom,fx){super(X,infos,nom);this.r=REGLAGES[nom];this.lameE=nom=='brother'?'L':'R';this.tr=new Trainee(fx.groupe,TON[nom]);const c=CLIPS[nom],e=c.tir.ev.find(e=>e[1]=='tir')[0];this.ptir=lire(c.tir,e-.012);this.recul=[];for(let i=0;i<=10;i++)this.recul.push(lire(c.tir,e+i*.018));this.raz()}
 raz(){this.pv=100;this.fureur=30;this.vivant=true;this.pos.set(0,0,-4);this.vit.set(0,0,0);this.vy=0;this.air=false;this.sauts=0;this.act=null;this.etat='libre';this.phase=0;this.tg=0;this.vise=0;this.dtir=9;this.combo=-1;this.fenetre=0;this.tampon=0;this.inv=0;this.cap=0;this.flip=1;this.contre=0;this.esq=null;this.tesq=9;this.tsaut=9;this.mun=CHARGEUR;this.rech=0;this.vrech=0;this.vloc=0;this.lace=0;this.tremp=0;this.roule=0;this.ouf=0;this.der=null;this.M0=null;this.mode='';this.tr.h=[]}
 // ---------------------------------------------------------------- commandes
 commande(c,J){if(!this.vivant||this.etat=='exec')return;
  if(c.q=='saut')this.sauter(J);
  else if(c.q=='esquive'){if(this.etat=='plonge'||this.tesq<this.r.tesq-.02)return;this.elancer(c.dir,J)}
  else if(c.q=='recharge'){if(this.mun<CHARGEUR)this.recharger()}
  else if(c.q=='balle')this.balle=!this.rech;
  else if(c.q=='coup'){if(this.air&&this.pos.y-this.ysol>.9&&this.etat!='plonge')this.plonger(J);else this.tampon=.38}
  else if(c.q=='special')this.special(J)}
 /** Élan : chaque direction a son geste. Vers l'avant, avec un ennemi en face, c'est une charge qui frappe. */
 elancer([x,z],J){const D=DUELS[this.nom],dir=J.versMonde([x,z]),a=Math.atan2(dir.x,dir.z),n=this.nom,ci=z>0?J.cible(this.pos,a,8.5,.62):null;this.act=null;this.tesq=0;this.tremp=0;this.roule=0;son('esquive');J.fx.poussiere(this.pos,5,.17);
  if(ci&&!this.air){const q=J.parable(this);if(q){J.parfait(q,true);this.contrer(q,J);return}this.frapper(0,J,{cible:ci,clip:D.charge,elan:10,mul:1.5});this.passer('charge'+J.n++,.05);son('lame');J.recul=Math.max(J.recul,.45);return}
  const t=z>0?'avant':z<0?'arriere':n=='brother'?'roule':x<0?'gauche':'cote',c=n=='kitsune'&&z==0?null:D[t];this.etat='esquive';this.esq={t:0,dir,clip:c,T:c?c.dur:.40,D:this.r.esq*(z<0?.85:1),x,cap:z>0||t=='roule'?a:J.camCap,rouler:c?.rouler};this.vy=Math.max(this.vy,this.air?1.5:0);this.passer('esq'+J.n++,.05)}
 sauter(J){if(this.etat=='plonge')return;if(this.air&&this.sauts>=2)return;const d=this.air;this.sauts=d?2:1;this.air=true;this.vy=this.r.saut*(d?.95:1);this.act=null;this.etat='libre';this.tsaut=0;this.roule=0;if(d){const q=DUELS[this.nom].appui,v=this.dv&&this.vloc>.5?this.dv:null;if(q){this.tremp=q.dur;this.vsaut=this.vy;this.vy=0}else{this.flip=0;J.fx.onde(this.pos,1.1,.28)}if(this.nom=='brother'){J.fx.miroir(this.pos,v,this.cap);son('miroir')}else if(this.nom=='kitsune')J.fx.souffle(this.pos)}this.passer('air'+J.n++,.10);son('saut');if(!d)J.fx.poussiere(this.pos,3,.14)}
 recharger(){if(this.rech>0)return;this.rech=RECHARGE;this.balle=false;son('recharge')}
 plonger(J){this.act=null;this.etat='plonge';this.vy=Math.max(this.vy,3.2);this.tpl=0;this.passer('plonge',.10);const c=J.cible(this.pos,this.capVoulu(J),8,1.3);this.cpl=c;if(c)this.cap=Math.atan2(c.pos.x-this.pos.x,c.pos.z-this.pos.z)}
 capVoulu(J){const d=J.dir();return d.actif?Math.atan2(d.v.x,d.v.z):J.camCap}
 /** Lance un coup : le combattant se tourne vers la cible et comble la distance pendant l'élan. */
 frapper(i,J,o={}){const clip=o.clip||CLIPS[this.nom].combo,s=o.clip?[0,o.clip.dur]:COUPS[this.nom][i],t0=clip.carte(s[0]),t1=clip.carte(s[1]),ev=clip.ev.filter(e=>e[0]>t0&&e[0]<=t1+.01&&(e[1]=='coup'||e[1]=='gros')),th=ev.length?ev[0][0]:(t0+t1)/2,c=o.cible||J.cible(this.pos,this.capVoulu(J),o.portee||6.5,o.cible?4:1.25);
  this.act={clip,t:t0,t1,th,cible:c,mul:o.mul||1,large:o.large||0,i,p0:null,fin:Math.max(...ev.map(e=>e[0]),t0)+.10,duel:!!o.clip};this.etat='coup';this.combo=o.clip?-1:i;this.passer('coup'+J.n++,i?.05:.08);
  const w0=lire(clip,t0).w[1],w1=lire(clip,th).w[1],st=this.corps.U/J.Us,dv=clip.V?lire(clip.V,th).w[1]*st:1.5;this.act.portee=(dv-w1)*this.corps.U;
  if(c){const x=c.pos.x-this.pos.x,z=c.pos.z-this.pos.z;this.act.capv=Math.atan2(x,z);const D=Math.hypot(x,z)-(c.geant?c.rayon*.9:0),e=D-this.act.portee-(w1-w0)*this.corps.U;this.act.extra=Math.max(-.7,Math.min(o.elan||4.5,e))/Math.max(.05,th-t0)}else{this.act.capv=this.capVoulu(J);this.act.extra=0}}
 special(J){const f=J.faible(this.pos);if(f&&!this.air){this.executer(f,J);return}if(this.fureur<35){J.message('Fureur insuffisante');this.tampon=.38;return}this.fureur-=35;J.enc=.09;J.recul=1;
  if(this.nom=='kitsune'){const clip=CLIPS.kitsune.exec,t0=clip.carte(1.12),c=J.cible(this.pos,this.capVoulu(J),14,1.2);this.act={clip,t:t0,t1:clip.carte(1.62),th:clip.carte(1.28),fin:clip.carte(1.52),capv:c?Math.atan2(c.pos.x-this.pos.x,c.pos.z-this.pos.z):this.capVoulu(J),extra:0,trait:{a:this.pos.clone(),vus:new Set},mul:1,portee:2,ev0:1};this.etat='coup';this.combo=-1;this.passer('special'+J.n++,.05);this.inv=.6;son('lame')}
  else{const i=COUPS[this.nom].length-1;this.frapper(i,J,{mul:2.6,large:4.2,portee:9,elan:7});this.inv=.7}}
 executer(e,J){const clip=CLIPS[this.nom].exec,x=e.pos.x-this.pos.x,z=e.pos.z-this.pos.z;if(e.geant){this.frapper(COUPS[this.nom].length-1,J,{cible:e,mul:20,large:3,elan:9});J.enc=.12;return}
  const cap=Math.atan2(x,z),d=lire(clip.V,0).w[1]*this.corps.U,b=clip.ev.find(q=>q[1]=='brise')[0];this.cap=this.cap+angle(this.cap,cap);this.etat='exec';this.ex={e,clip,t:0,cap,p0:V(e.pos.x-Math.sin(cap)*d,this.pos.y,e.pos.z-Math.cos(cap)*d),de:this.pos.clone(),fin:b+(this.nom=='kitsune'?.5:.34)};e.scene=true;e.etat='exec';e.passer('exec',.12);e.pos.copy(this.ex.p0);e.cap=cap;this.passer('exec',.12);this.inv=99;this.act=null;J.execDebut(this)}
 /** Contre après une parade ou une esquive parfaite : une scène à deux, écrite d'avance. */
 contrer(e,J,direct){this.contre=0;if(e.geant||e.scene){J.enc=.08;son('lame');this.frapper(this.nom=='kitsune'?1:COUPS[this.nom].length-1,J,{cible:e,mul:e.geant?6:3,elan:12});this.inv=.6;return}const clip=DUELS[this.nom].contre,x=e.pos.x-this.pos.x,z=e.pos.z-this.pos.z,cap=Math.atan2(x,z),d=lire(clip.V,0).w[1]*this.corps.U,b=clip.ev.find(q=>q[1]=='brise')[0];
  this.cap=cap;this.etat='exec';this.act=null;this.air=false;this.vy=0;this.ex={e,clip,t:0,cap,p0:V(e.pos.x-Math.sin(cap)*d,J.monde.sol(e.pos.x,e.pos.z,this.pos.y),e.pos.z-Math.cos(cap)*d),de:this.pos.clone(),fin:b+(this.nom=='kitsune'?.34:.26),contre:true,app:Math.min(.075,.03+Math.hypot(x,z)*.008)};e.scene=true;e.etat='exec';e.passer('exec',.05);e.pos.copy(this.ex.p0);e.cap=cap;this.passer('exec'+J.n++,.05);this.inv=99;son('lame');J.recul=.55}
 // ---------------------------------------------------------------- mise à jour
 maj(dt,J){const D=J.dir(),r=this.r,cor=this.corps;this.ysol=J.monde.sol(this.pos.x,this.pos.z,this.pos.y);this.tesq+=dt;this.tsaut+=dt;this.dtir+=dt;this.inv-=dt;this.contre-=dt;this.tampon-=dt;this.fenetre-=dt;this.ouf-=dt;this.flip=Math.min(1,this.flip+dt/.42);if(this.rech>0&&(this.rech-=dt)<=0){this.rech=0;this.mun=CHARGEUR}let p,tr=false,vx=0,vz=0;
  if(!this.vivant){this.passer('mort',.4);p=plongeon(this.nom,true);p.t=[52,0,0];p.h=[20,0,0];this.afficher(p,dt);return}
  if(this.etat=='exec'){this.majExec(dt,J);return}
  // le coup demandé part dès que possible : coup libre ou suite de l'enchaînement
  if(this.tampon>0&&this.etat=='libre'&&!this.air){this.tampon=0;const q=J.parable(this);if(q){J.parfait(q,true);this.contrer(q,J);return}if(this.contre>0&&J.auteur?.vivant){this.contrer(J.auteur,J);return}else this.frapper(this.fenetre>0?(this.combo+1)%COUPS[this.nom].length:0,J)}
  const tire=(J.tir||this.balle)&&!this.rech&&this.etat!='coup'&&this.etat!='plonge';
  if(this.etat=='coup'){const a=this.act,t0=a.t;const va=a.duel?1:r.anim;a.frein=Math.max(0,(a.frein||0)-dt);a.t+=dt*va*(a.frein>0?.28:1);const ex=t0<a.th?a.extra*(Math.min(a.t,a.th)-t0):0;this.tourner(a.capv,30,dt);const q=lire(a.clip,Math.min(a.t,a.clip.dur-.001)),l=locale(q);tr=!!q.tr||a.trait;if(a.p0){let av=(l.z-a.p0)*cor.U;av+=ex;if(a.trait)av*=1.15;const f=this.avant();this.pos.addScaledVector(f,av);if(a.duel){const lx=(l.x-a.px)*cor.U;this.pos.x+=f.z*lx;this.pos.z-=f.x*lx}}else if(ex)this.pos.addScaledVector(this.avant(),ex);a.p0=l.z||1e-6;a.px=l.x;p=l.p;
   if(a.trait)J.trait(this,a);else for(const e of a.clip.ev)if(t0<e[0]&&a.t>=e[0]&&(e[1]=='coup'||e[1]=='gros'))J.coup(this,e,a);if(!a.siffle&&a.t>a.th-.07){a.siffle=1;son('lame')}
   if(a.t>a.fin&&this.tampon>0&&!a.trait){this.tampon=0;this.frapper((a.i+1)%COUPS[this.nom].length,J)}else if(a.t>=a.t1||(a.t>a.fin+.05&&D.actif)){this.act=null;this.etat='libre';this.fenetre=.45;this.vloc=0;this.passer('loco'+J.n++,.20)}}
  else if(this.etat=='esquive'){const e=this.esq;e.t+=dt;const u=e.t/e.T,v=u<.10?.55+4.5*u:1-.86*lisse((u-.10)/.90);this.pos.addScaledVector(e.dir,v*e.D/(e.T*.565)*dt);this.tourner(e.cap,34,dt);if(e.clip){p=lire(e.clip,Math.min(e.t,e.clip.dur-.001));this.roule=e.rouler?Math.min(1,Math.max(0,(e.t-e.rouler[0])/(e.rouler[1]-e.rouler[0]))):0}else p=esquive(this.nom,-e.x,0,u);tr=false;if(!e.mi&&u>.45&&!this.air){e.mi=1;J.fx.poussiere(this.pos,2,.12)}if(u>=1){this.etat='libre';this.vloc=D.actif?(J.court?r.course:r.marche):0;this.roule=0;this.passer(this.air?'air'+J.n++:'loco'+J.n++,.14)}}
  else if(this.etat=='plonge'){this.tpl+=dt;if(this.tpl<.20)this.vy-=GRAV*dt*.6;else{this.vy=-24;const c=this.cpl;if(c&&c.vivant){const x=c.pos.x-this.pos.x,z=c.pos.z-this.pos.z,l=Math.hypot(x,z),m=Math.max(0,l-1.0-c.rayon);if(l>.1){this.pos.x+=x/l*Math.min(m,16*dt);this.pos.z+=z/l*Math.min(m,16*dt)}}}p=plongeon(this.nom,false);tr=this.tpl>.18}
  else{ // libre : au sol ou en l'air
   const but=D.actif?(J.court?r.course:r.marche)*(this.vise>.5&&!this.air?.85:1):0;this.vloc+=(but-this.vloc)*(1-Math.exp(-(but>this.vloc?11:15)*dt));if(D.actif){this.dv=this.dv||V();this.dv.lerp(D.v,1-Math.exp(-(this.air?6:16)*dt)).setY(0);if(this.dv.length()>.01)this.dv.normalize()}
   if(this.dv){vx=this.dv.x*this.vloc;vz=this.dv.z*this.vloc}
   this.vise+=((this.dtir<.55||tire?1:0)-this.vise)*(1-Math.exp(-18*dt));if(this.vise<.002)this.vise=0;
   if(this.vise>.3)this.tourner(J.camCap,20,dt);else if(D.actif)this.tourner(Math.atan2(this.dv.x,this.dv.z),13,dt);
   if(this.air){if(this.tremp>0){const q=DUELS[this.nom].appui;p=lire(q,q.dur-this.tremp);this.tremp-=dt;if(this.tremp<=0){this.vy=this.vsaut;this.passer('air'+J.n++,.13)}else this.passer('appui',.03)}else{p=enLair(this.nom,this.vy);this.passer(this.mode.startsWith('air')?this.mode:'air'+J.n++,.14)}}
   else{let del=0,sens=1;if(this.vloc>.3&&this.dv){del=angle(this.cap,Math.atan2(this.dv.x,this.dv.z));if(Math.abs(del)>1.95){sens=-1;del=angle(0,del+Math.PI)}}
    const s=r.ini,mm=s=='K'?'pasK':'marche'+s,vm=vit(O[mm])*cor.U,vc=vit(O['course'+s])*cor.U,k=lisse((this.vloc-r.marche*1.06)/(r.course*.66-r.marche*1.06)),Tm=O[mm].T,Tc=O['course'+s].T,cad=(this.vloc/Math.max(.1,vm+(vc-vm)*k))/(Tm+(Tc-Tm)*k);const f0=((this.phase%1)+1)%1;this.phase+=dt*Math.min(3.1,cad)*sens;const f=((this.phase%1)+1)%1;if(this.vloc>1.4&&(f0<.03&&f>=.03||f0<.53&&f>=.53)){son('pas',{v:.55+.75*k});if(this.nom!='kitsune'&&k>.5)J.fx.poussiere(this.pos,1,.09,.5)}this.tg+=dt;
    const L=this.nom=='brother'?'L':'R',g=direct(garde[this.nom](this.tg),L),mr=Math.min(1,this.vloc/(vm*.8));p=g;if(mr>.01){const dm=direct(M[mm](((this.phase%40)+40)%40*Tm),L),q=k>.001?mix(dm,direct(M['course'+s](f*Tc),L),k):dm;p=mix(g,pivoter(q,del),lisse(mr))}if(this.mode.slice(0,4)!='loco')this.passer('loco'+J.n++,.14)}
   if(tire&&this.dtir>=r.cadence&&this.vise>.55){this.dtir=0;this.balle=false;this.mun--;J.balle(this);if(this.mun<=0)this.vide=.16}
   if(this.vide>0&&(this.vide-=dt)<=0)this.recharger();
   if(this.vise>0){const i=Math.min(10,this.dtir/.018),k=i/10;p=viser(p,this.dtir<.18?mix(this.recul[Math.floor(i)],this.recul[Math.min(10,Math.ceil(i))],i%1):this.ptir,lisse(this.vise),J.pente)}
   if(!(this.tremp>0)){this.pos.x+=vx*dt;this.pos.z+=vz*dt}}
  // rechargement : l'arme remonte contre la poitrine, canon levé, et encaisse le chargeur puis la culasse
  this.vrech+=((this.rech>.16?1:0)-this.vrech)*(1-Math.exp(-16*dt));if(this.vrech>.01&&this.etat!='coup'&&this.etat!='plonge'&&this.etat!='esquive')p=recharger(p,this.nom,lisse(this.vrech),RECHARGE-this.rech);
  if(this.ouf>0)p=mix(p,touche(this.nom),lisse(this.ouf/.3)*.7);
  // gravité, sol, réception
  J.monde.pousser(this.pos,.34);const sol=J.monde.sol(this.pos.x,this.pos.z,this.pos.y);
  if(this.air||this.pos.y>sol+.03){if(!this.air){if(this.pos.y-sol<.30&&this.etat!='plonge')this.pos.y=sol;else{this.air=true;this.sauts=Math.max(1,this.sauts);this.vy=0}}if(this.air){if(this.tremp>0)this.vy=0;else if(this.etat!='plonge')this.vy-=GRAV*(this.vy<0?1.25:1)*dt;this.pos.y+=this.vy*dt;if(this.pos.y<=sol&&this.vy<=0&&!(this.tremp>0)){this.pos.y=sol;const v=this.vy;this.air=false;this.sauts=0;this.vy=0;this.flip=1;if(this.etat=='plonge'){this.etat='sol';this.tpl=0;this.passer('sol',.04);J.impactSol(this)}else{this.choc=Math.min(.16,-v*.014);J.fx.poussiere(this.pos,4,.15);if(v<-6)son('sol')}}}}else this.pos.y=sol;
  if(this.etat=='sol'){this.tpl+=dt;p=plongeon(this.nom,true);if(this.tpl>.30||(this.tpl>.16&&(D.actif||this.tampon>0))){this.etat='libre';this.fenetre=0;this.passer('loco'+J.n++,.2)}}
  if(this.choc>.004){this.choc*=Math.exp(-9*dt);p={...p,c:[p.c[0],p.c[1]-this.choc,p.c[2]],t:[p.t[0]+this.choc*60,p.t[1],p.t[2]]}}
  this.piv.rotation.x=(this.flip<1?lisse(this.flip):this.roule>0&&this.roule<1?this.roule*(1.35-.35*this.roule):0)*Math.PI*2;if(this.roule>0&&this.roule<1){const q=this.piv.rotation.x,c=Math.cos(q),n=Math.sin(q),P=cor.P;let b=9;for(const k of['head','spine01','spine03','root','foot_L','foot_R','lowerleg01_L','lowerleg01_R','upperarm01_L','upperarm01_R'])b=Math.min(b,(P[k].y-this.hh)*c-P[k].z*n-(k=='head'?.13:k[0]=='s'||k=='root'?.15:.09));this.piv.position.y=this.hh+(-b-this.hh)*Math.min(1,Math.sin(Math.PI*this.roule)*3)}else this.piv.position.y=this.hh;this.corps.vent=Math.min(5,this.vloc*.55);this.afficher(p,dt);this.tr.maj(this.lame(),tr,dt)}
 majExec(dt,J){const x=this.ex,r=this.r,t0=x.t;x.t+=dt*(x.contre?1:r.anim/1.26);const q=lire(x.clip,Math.min(x.t,x.clip.dur-.001)),l=locale(q),c=Math.cos(x.cap),s=Math.sin(x.cap),U=this.corps.U,k=lisse(x.t/(x.app||.14));this.cap=x.cap;const b=V(x.p0.x+(l.x*c+l.z*s)*U,x.p0.y,x.p0.z+(-l.x*s+l.z*c)*U);this.pos.lerpVectors(x.de,b,k);J.monde.pousser(this.pos,.3);this.afficher(l.p,dt);this.tr.maj(this.lame(),!!q.tr,dt);
  const e=x.e;if(e.vivant){const v=lire(x.clip.V,x.t),m=U/e.U;for(const f of['pl','pr'])v[f]=[v[f][0]*m,v[f][1],v[f][2]*m,...v[f].slice(3)];v.w=[v.w[0]*m,v.w[1]*m,v.w[2]];e.afficher(v,dt)}
  for(const a of x.clip.ev)if(t0<a[0]&&x.t>=a[0])J.evExec(this,a,x);if(x.t>=x.fin){this.etat='libre';this.inv=.5;this.combo=-1;this.vloc=0;this.passer('loco'+J.n++,.3);J.execFin()}}
}
