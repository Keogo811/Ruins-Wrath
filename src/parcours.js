// Parcours : course sur les murs, montée d'une paroi, rétablissement, escalade des géants. Tout s'enclenche tout seul.
import * as T from 'three';import{direct,compiler,lire}from'./corps.js';import{GARDES,M,O,garde}from'./mouvements.js';import{mix,lisse,enLair,plongeon}from'./poses.js';import{angle}from'./acteur.js';import{son,parler}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),CR=.40,CV=.62;
/** v : vitesse sur le mur ; t : durée ; haut : vitesse de montée ; ecart, saut : détente depuis le mur. */
export const PARCOURS={brother:{v:8.8,t:1.6,haut:7.6,ecart:6.2,saut:8.4},kitsune:{v:11.2,t:1.9,haut:8.4,ecart:7.0,saut:8.8},cuman:{v:8.9,t:1.6,haut:7.6,ecart:6.4,saut:8.4}};
// prise du rebord, puis passage du genou ; l'arme reste en main
const PRISE={};for(const n of['brother','kitsune','cuman'])PRISE[n]=compiler({dur:1,k:[
 [0,{de:n,c:[0,.02,0],b:[-4,0,0],t:[-6,0,0],h:[-16,0,0],ml:[.12,.78,.44],mr:[.12,.78,.44],ol:[[0,.5,.86],[0,.86,-.5]],or:[[0,.5,.86],[0,.86,-.5]],pl:[.10,.10,.18,4,50],pr:[.12,.34,.28,8,30]}],
 [.38,{c:[0,-.04,.06],b:[26,0,0],t:[26,0,0],h:[-30,0,0],ml:[.22,-.20,.62],mr:[.22,-.20,.62],pl:[.10,.18,-.10,6,60],pr:[.16,.62,.36,14,0]}],
 [.70,{c:[0,-.30,.10],b:[26,0,0],t:[24,0,0],h:[-30,0,0],ml:[.34,-.62,.30],mr:[.34,-.62,.30],pl:[.12,.10,-.22,6,60],pr:[.15,.02,.30,12,0]}],[1,{de:n,c:[0,-.16,.03],b:[12,0,0],t:[12,0,0],h:[-16,0,0]}]]},GARDES),PRISE[n].lame=n=='brother'?'L':'R';
const clipPrise=n=>PRISE[n];
const course=(h,dt,v)=>{const s=h.r.ini,o=O['course'+s],f0=((h.phase%1)+1)%1;h.phase+=dt*Math.min(3.0,v/h.r.course/o.T);const f=((h.phase%1)+1)%1,pas=f0<.03&&f>=.03||f0>f||f0<.53&&f>=.53,p=direct(M['course'+s](f*o.T),h.nom=='brother'?'L':'R');p.c=[p.c[0],p.c[1]-h.onde[1](f),p.c[2]];return{p,pas}};
/** Cherche une prise dans la direction voulue. Renvoie true si le combattant vient de s'accrocher. */
export function accrocher(h,J,D,v){const s=v.length();if(h.tacc>0||!D.actif||s<2.4)return false;const P=h.pos;
 if(h.air&&P.y-h.ysol>.30)for(const k of J.ennemis){if(!k.vivant||!k.geant||k.scene||k.naissance<k.dt0+.1||k===h.kder&&h.tk>0)continue;const x=k.pos.x-P.x,z=k.pos.z-P.z,l=Math.hypot(x,z)||.01;if(l<k.rayon+1.0&&(x*v.x+z*v.z)/l/s>.35&&P.y<k.haut*.9){monter(h,k,J);return true}}
 const m=J.monde.mur(P,.80);if(!m)return false;const vn=(v.x*m.n.x+v.z*m.n.z)/s,H=m.h-P.y,vite=J.court||h.air||s>5;if(!vite)return false;
 if(vn<-.30&&m.d<.55&&H>.45&&H<=(h.air?1.75:1.45)){grimper(h,m,J,s);return true}
 if(H<1.2||m.d>(h.air?.74:.44))return false;
 if(vn<-.76||H<2&&vn<-.30&&!h.air){if(h.murV===m.o)return false;h.murV=m.o;h.murD=null;h.mur={q:'paroi',...m,t:0,v:s,vy:Math.max(PARCOURS[h.nom].haut,h.vy*.8)};entrer(h,J);return true}
 if(!m.plat||H<(h.air?1.4:2)||h.murD===m.cle||vn>(h.air?.25:-.10))return false;const tx=-m.n.z,tz=m.n.x,vt=(v.x*tx+v.z*tz)/s;if(Math.abs(vt)<.45)return false;const e=Math.sign(vt),reste=e*((e>0?m.b:m.a)-(P.x*tx+P.z*tz));if(reste<1.6)return false;
 h.murD=m.cle;h.murV=null;h.mur={q:'mur',...m,t:0,sens:e,tx,tz,v:Math.max(s,h.r.course),vy:h.air?Math.max(2.4,Math.min(5,h.vy*.75)):4.4,cote:0};entrer(h,J);return true}
function entrer(h,J){h.air=true;h.sauts=1;h.act=null;h.esq=null;h.etat='libre';h.roule=0;h.flip=1;h.tremp=0;h.imp.set(0,0,0);h.elanAir=0;h.passer('mur'+J.n++,.10);son('pas',{v:1.4});J.fx.poussiere(h.pos,2,.12)}
function grimper(h,m,J,s){const H=m.h-h.pos.y,b=m.plat?V(m.pt.x-m.n.x*Math.min(.5,m.prof/2),m.h,m.pt.z-m.n.z*Math.min(.5,m.prof/2)):V(m.o.x,m.h,m.o.z);h.act=null;h.etat='libre';h.imp.set(0,0,0);h.mur={...m,q:'rebord',t:0,T:H<1.1?.27:.40,bas:H<1.1,p0:h.pos.clone(),p1:b,v:s};h.air=true;h.sauts=1;h.passer('rebord'+J.n++,.07);son('esquive',{v:.45,h:.85});if(H>1.1)parler('effort',{p:1,c:.5,cd:1.2})}
/** Quitte le mur ; o : détente vers l'extérieur, vy : vitesse verticale. */
export function lacher(h,J,o=0,vy=null){const m=h.mur;if(!m)return;h.mur=null;h.air=true;h.sauts=1;h.vy=vy??Math.max(-2,m.vy||0);h.tacc=.16;if(o&&m.n)h.imp.copy(m.n).multiplyScalar(o);h.vloc=m.q=='mur'?m.v:h.r.course*.6;h.elanAir=1;h.passer('air'+J.n++,.12)}
/** Saut depuis un mur ou depuis un géant. */
export function detente(h,J){const r=PARCOURS[h.nom],D=J.dir();if(h.juche){if(h.juche.t<.30)return;descendre(h,J,D.actif?D.v:V(Math.sin(J.camCap),0,Math.cos(J.camCap)),10.2);return}
 const m=h.mur;if(m.q!='rebord'&&m.t<.09)return;if(m.q=='rebord'){h.pos.y=Math.max(h.pos.y,m.h);h.mur=null;h.air=false;h.sauts=0;h.vloc=m.v;return h.sauter(J)}
 const f=m.q=='mur'?V(m.tx*m.sens,0,m.tz*m.sens):m.n.clone();h.tsaut=0;lacher(h,J,r.ecart,r.saut);h.dv=f;h.vloc=m.q=='mur'?Math.max(m.v,r.v):r.ecart*.7;if(m.q!='mur')h.cap=Math.atan2(m.n.x,m.n.z);son('saut');son('pas',{v:1.6});J.fx.onde(h.pos,.9,.22);J.fx.poussiere(h.pos,4,.14);parler('effort',{p:1,c:.35,cd:1.5})}
// ---------------------------------------------------------------- géants
function monter(h,k,J){h.act=null;h.esq=null;h.etat='libre';h.imp.set(0,0,0);h.vy=0;h.air=true;h.sauts=1;h.flip=1;h.tremp=0;h.roule=0;h.mur=null;const y=Math.max(.1,k.haut*.8-h.pos.y);h.juche={k,t:0,T:Math.min(.95,.22+y*.11),p0:h.pos.clone(),a:Math.atan2(h.pos.x-k.pos.x,h.pos.z-k.pos.z),r:Math.hypot(h.pos.x-k.pos.x,h.pos.z-k.pos.z),taille:0,ts:9};k.monte=h;k.tmonte=0;if(!k.blinde){k.lache();if(k.etat!='faible'&&k.etat!='sonne')k.etat='marche'}h.passer('juche'+J.n++,.10);son('pas',{v:1.6});J.message('Clic droit : planter. Espace : sauter');parler('effort',{p:2,c:1})}
const epaules=(k,o)=>{const a=k.os('upperarm01_L'),b=k.os('upperarm01_R');o.addVectors(a,b).multiplyScalar(.5);o.y=Math.max(a.y,b.y)+.10*k.ech;return o.addScaledVector(k.avant(V()),-.10*k.ech)};
export function descendre(h,J,dir,vy){const k=h.juche?.k;h.juche=null;if(k)k.monte=null;h.kder=k;h.tk=1.0;h.tacc=.3;h.air=true;h.sauts=1;h.tsaut=0;h.vy=vy;h.dv=dir.clone();h.vloc=h.r.course;h.imp.copy(dir).multiplyScalar(2.5);h.elanAir=1;h.cap=Math.atan2(dir.x,dir.z);h.passer('air'+J.n++,.10);son('saut');J.fx.onde(h.pos,1.2,.25)}
/** Coup planté dans la nuque du géant. */
export function planter(h,J,fin){const u=h.juche;if(!u||u.t<u.T||u.ts<.30)return;u.ts=0;u.fait=false;u.fin=fin;son('lame');h.passer('plante'+J.n++,.05);parler(fin?'rage':'effort',{p:fin?3:1,c:fin?1:.6,cd:.8})}
function majGeant(h,dt,J,tire){const u=h.juche,k=u.k,P=h.pos;u.t+=dt;u.ts+=dt;h.phase+=0;if(!k.vivant||k.scene){descendre(h,J,h.avant(V()).negate(),7.5);return null}
 const but=epaules(k,V());let p,tr=false;
 if(u.t<u.T){const q=u.t/u.T,e=q*q*(3-2*q);const a=u.a+Math.sin(q*Math.PI)*.35,r=Math.max(k.rayon*.95,u.r*(1-q)+k.rayon*.95*q)*(1-lisse((q-.72)/.28)),y=u.p0.y+(but.y-u.p0.y)*e;const c=V(k.pos.x+Math.sin(a)*r,y,k.pos.z+Math.cos(a)*r);P.copy(c).lerp(but,lisse((q-.75)/.25));h.cap=h.cap+angle(h.cap,a+Math.PI)*(1-Math.exp(-20*dt));const w=course(h,dt,9);p=w.p;if(w.pas){son('pas',{v:1});J.fx.debris(P,V(0,1,0),2,.02,.05)}h.bascule=-1.0*(1-lisse((q-.66)/.3))}
 else{P.lerp(but,1-Math.exp(-40*dt));h.bascule*=Math.exp(-12*dt);const D=J.dir();h.tourner(D.actif?Math.atan2(D.v.x,D.v.z):J.camCap,14,dt);
  p=mix(direct(garde[h.nom](h.tg+=dt),h.nom=='brother'?'L':'R'),plongeon(h.nom,true),.62);if(u.ts<.34){const w=u.ts;p=w<.12?mix(p,plongeon(h.nom,false),lisse(w/.09)):plongeon(h.nom,true);tr=w>.07&&w<.17;if(!u.fait&&w>=.13){u.fait=true;const c=k.os('neck01'),n=h.avant(V());J.toucher(k,c,(u.fin?k.pv+5:26)*h.r.degats,'tete',[0,1,0],1.3,true,n.multiplyScalar(.5),true);J.part.etincelles(c,V(0,1,0),16,J.ton[1],1.2);J.choc(.05,.014)}}}
 return{p,tr}}
/** Une image de parcours ; remplace la mise à jour ordinaire tant que le combattant est accroché. */
export function majParcours(h,dt,J,D,tire){const P=h.pos,mo=J.monde,r=PARCOURS[h.nom];let p,tr=false,z=0,x=0;
 if(h.juche){const q=majGeant(h,dt,J,tire);if(!q)return;p=q.p;tr=q.tr;x=h.bascule}
 else{const m=h.mur;m.t+=dt;
  if(m.q=='rebord'){const u=Math.min(1,m.t/m.T),y=lisse(u/.62),a=lisse((u-(m.bas?.10:.34))/(m.bas?.90:.66));P.set(m.p0.x+(m.p1.x-m.p0.x)*a,m.p0.y+(m.p1.y-m.p0.y)*y+(m.bas?Math.sin(u*Math.PI)*.16:0),m.p0.z+(m.p1.z-m.p0.z)*a);h.tourner(Math.atan2(-m.n.x,-m.n.z),m.bas?6:22,dt);p=m.bas?mix(enLair(h.nom,5),lire(clipPrise(h.nom),.70),lisse((u-.55)/.4)*.7):lire(clipPrise(h.nom),Math.min(.99,u));x=h.bascule*=Math.exp(-16*dt);
   if(u>=1){h.mur=null;h.air=false;h.sauts=0;h.vy=0;h.murD=h.murV=null;P.y=m.h;h.vloc=D.actif?Math.max(h.r.marche,m.v*.92):0;h.passer('loco'+J.n++,.16);son('pas',{v:1.1});J.fx.poussiere(P,2,.12)}}
  else if(m.q=='mur'){m.v+=(r.v-m.v)*(1-Math.exp(-5*dt));m.vy-=(m.t<.45?6.5:8)*dt;m.vy=Math.max(-2.6,m.vy);if(m.vy>0&&m.h-P.y<1.05)m.vy=0;const ax=m.tx*m.sens,az=m.tz*m.sens;P.x+=ax*m.v*dt;P.z+=az*m.v*dt;P.y+=m.vy*dt;
   const c=m.face+CR,d=P.x*m.n.x+P.z*m.n.z,k=(c-d)*(1-Math.exp(-22*dt));P.x+=m.n.x*k;P.z+=m.n.z*k;const cap=Math.atan2(ax,az);h.tourner(cap,18,dt);h.dv=V(ax,0,az);h.vloc=m.v;const w=course(h,dt,m.v);p=w.p;const lx=-(m.n.x*Math.cos(cap)-m.n.z*Math.sin(cap));m.cote=Math.sign(lx);z=m.cote*.44*lisse(m.t/.12);p={...p,b:[p.b[0]*.8,p.b[1],p.b[2]],t:[p.t[0],p.t[1],p.t[2]-m.cote*10],h:[p.h[0],p.h[1],p.h[2]-m.cote*8]};const b=m.cote>0?'mr':'ml';if(h.nom!='kitsune')p[b]=[.62,-.10,p[b][2]*.4];
   if(w.pas){son('pas',{v:1.05});const q=V(P.x-m.n.x*CR,P.y+.1,P.z-m.n.z*CR);J.fx.poussiere(q,1,.08,.5);J.fx.debris(q,V(m.n.x,.5,m.n.z),2,.012,.035)}
   const s=P.x*m.tx+P.z*m.tz,fin=m.sens>0?s>m.b+.05:s<m.a-.05,av=P.clone();mo.pousser(P,.34);const bloque=Math.hypot(av.x-P.x,av.z-P.z)>.02,vn=D.actif?D.v.x*m.n.x+D.v.z*m.n.z:0,vt=D.actif?(D.v.x*ax+D.v.z*az):0;m.off=D.actif&&vt>-.25&&vn<.70?0:(m.off||0)+dt;const sol=mo.sol(P.x,P.z,P.y);
   if(P.y<=sol+.02){P.y=sol;h.mur=null;h.air=false;h.sauts=0;h.vy=0;h.murD=h.murV=null;h.passer('loco'+J.n++,.12)}else if(fin)lacher(h,J,0,Math.max(3.4,m.vy));else if(bloque)lacher(h,J,1.5,1);else if(m.off>.10)lacher(h,J,2.2,.5);else if(m.t>r.t)lacher(h,J,1.6,0)}
  else{m.vy-=6.2*dt;P.y+=m.vy*dt;const n=m.n,c=m.plat?m.face+CV:0;if(m.plat){const k=(c-(P.x*n.x+P.z*n.z))*(1-Math.exp(-20*dt));P.x+=n.x*k;P.z+=n.z*k}else{const l=m.o.r+CV,k=1-Math.exp(-20*dt);P.x+=(m.o.x+n.x*l-P.x)*k;P.z+=(m.o.z+n.z*l-P.z)*k}
   h.tourner(Math.atan2(-n.x,-n.z),26,dt);const w=course(h,dt,8);p=w.p;p={...p,h:[p.h[0]-14,p.h[1],p.h[2]]};x=h.bascule+=(-.86-h.bascule)*(1-Math.exp(-18*dt));if(w.pas){son('pas',{v:1.05});const q=V(P.x-n.x*CV,P.y+.1,P.z-n.z*CV);J.fx.poussiere(q,1,.08,.5);J.fx.debris(q,V(n.x,.2,n.z),2,.012,.035)}
   const H=m.h-P.y,vn=D.actif?D.v.x*n.x+D.v.z*n.z:1;if(!m.plat&&m.o.pv<=0)lacher(h,J,2,2);else if(H<1.35)grimper(h,{...m,pt:P.clone()},J,Math.max(4,m.v*.8));else if(m.vy<.4||vn>-.15)lacher(h,J,1.8,Math.min(1,m.vy))}}
 if(h.mur?.q=='mur'||h.juche&&h.juche.t>=h.juche.T)p=h.armer(p,dt,J,tire,Math.max(-1.4,Math.min(1.4,angle(h.cap,J.camCap))));
 h.penche+=(z-h.penche)*(1-Math.exp(-16*dt));h.piv.rotation.z=h.penche;h.piv.rotation.x=h.bascule;h.piv.position.y=h.hh;h.corps.vent=5;h.afficher(p,dt);h.tr.maj(h.lame(),tr,dt)}
