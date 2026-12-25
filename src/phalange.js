// La Phalange : un mur de boucliers qui avance en cadence. De face, rien ne passe.
// On la saute, on la contourne, ou on pare la volée de lances pour ouvrir la ligne ; brisée, elle se piétine pour fuir.
import * as T from 'three';import{angle}from'./acteur.js';import{son,parler}from'./sons.js';import{TON}from'./effets.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),EX=.94,EZ=1.0;
export class Phalange{
 constructor(J,x,z,n=20,cols=5){this.J=J;this.cap=Math.atan2(J.heros.pos.x-x,J.heros.pos.z-z);this.c=V(x,0,z);this.cols=cols;this.etat='surgit';this.t=0;this.ph=0;this.att=1.4;this.M=[];this.averti0=0;this.rallie=0;for(let i=0;i<n;i++){const p=J.foule.libre();if(!p)break;p.naitre(x,z,this.cap);p.hoplite=true;p.etat='rang';p.arme=p.casq=true;p.pvb=3;p.sonne=0;p.chef=this;p.col=p.col;p.pas=al(0,.02);p.rang=[i%cols,i/cols|0];this.M.push(p);const q=this.place(p);p.pos.set(q.x,-2-p.rang[1]*.5,q.z);p.absente=true}this.n0=this.M.length;J.foule.troupes.push(this);son('geant',{v:.6})}
 get vivants(){return this.M.length}get rangs(){return Math.max(...this.M.map(p=>p.rang[1]),0)+1}
 place(p,o=V()){const[a,b]=p.rang,x=(a-(this.cols-1)/2)*EX,z=-b*EZ,s=Math.sin(this.cap),c=Math.cos(this.cap);return o.set(this.c.x+x*c+z*s,0,this.c.z-x*s+z*c)}
 local(p){const x=p.x-this.c.x,z=p.z-this.c.z,s=Math.sin(this.cap),c=Math.cos(this.cap);return[x*c-z*s,x*s+z*c]}
 averti(J){if(J.temps<this.averti0)return;this.averti0=J.temps+7;J.message('Boucliers fermés : saute, contourne ou pare la volée','phal')}
 /** Un vide dans la ligne : celui de derrière avance d'un pas. */
 perdu(p,J){const i=this.M.indexOf(p);if(i>=0)this.M.splice(i,1);this.compacter()}
 compacter(){const col=Array.from({length:this.cols},()=>[]);for(const p of this.M)col[p.rang[0]].push(p);for(const c of col)c.sort((a,b)=>a.rang[1]-b.rang[1]).forEach((p,i)=>p.rang=[p.rang[0],i]);
  // une colonne vide se referme
  const pl=col.filter(c=>c.length);if(pl.length<this.cols&&pl.length){pl.forEach((c,i)=>c.forEach(p=>p.rang=[i,p.rang[1]]));this.cols=pl.length}if(this.etat!='rompue'&&this.M.length&&this.M.length<=this.n0*.45)this.rompre()}
 /** La volée parée : les lances cassent, un trou s'ouvre devant le joueur. */
 ouvrir(J,h,r=2.4){let n=0;for(const p of this.M){const d=Math.hypot(p.pos.x-h.pos.x,p.pos.z-h.pos.z);if(p.rang[1]<2&&d<r+1.6){p.desarmer(J);p.sonne=2.6;n++}else p.sonne=Math.max(p.sonne,p.rang[1]<1?1.4:.6)}this.fermer();this.etat='sonnee';this.t=0;son('renvoi');son('tranche',{v:.6});J.fx.onde(h.pos,5,.4);J.message('La ligne est ouverte','parfait');return n}
 fermer(){for(const p of this.M){p.reste=0;p.pose=null}}
 rompre(){if(this.etat=='rompue')return;const J=this.J;this.fermer();this.etat='rompue';son('surprise',{v:1,h:.75});son('geant',{v:.5,h:1.3});J.message('La phalange se brise !','peur');parler('peur',{p:3,cd:3});this.fuyards=this.M;this.M=[];let i=0;for(const p of this.fuyards){p.chef=null;p.rang=null;p.etat='fuit';p.absente=false;p.peur=al(6.5,9);p.tours=0;p.pos.y=0;p.desarmer(J);p.tf=0;if(++i%7==0)p.pietine=al(.3,.9)}J.effroyer(8);this.t=0}
 maj(dt,J){const h=J.heros,v=J.dif.v;this.t+=dt;if(!isFinite(dt))return;
  if(this.etat=='rompue'){const L=this.fuyards.filter(p=>p.vivant&&!p.scene);for(const p of L)if(p.pietine&&(p.pietine-=dt)<=0){p.pietine=0;J.fx.poussiere(p.pos,4,.25);p.mourir(J,V(0,.5,0))}
   // s'il en reste assez une fois la peur passée, ils reforment les rangs
   if(!this.rallie&&L.length>=8&&this.t>8&&J.tterr<=0&&J.effroi<50){this.rallie=1;const c=V();for(const p of L)c.add(p.pos);c.divideScalar(L.length);const x=c.x-h.pos.x,z=c.z-h.pos.z,l=Math.hypot(x,z)||1;this.c.set(h.pos.x+x/l*Math.max(l,9),0,h.pos.z+z/l*Math.max(l,9));J.monde.limite.serrer(this.c,3);this.cap=Math.atan2(-x,-z);this.cols=Math.max(3,Math.ceil(L.length/3));this.M=L;this.n0=L.length;L.forEach((p,i)=>{p.etat='rang';p.chef=this;p.rang=[i%this.cols,i/this.cols|0];p.peur=0;p.sonne=0;p.pvb=2;p.aarmer=al(1.2,2)});this.etat='marche';this.att=2;J.message('Ils reforment les rangs','peur');son('pasgeant',{v:.8});return}
   if(!L.length||this.t>9&&!this.rallie||this.t>20)this.fin=true;return}
  if(!this.M.length){this.fin=true;return}
  if(J.tterr>0||J.effroi>=88&&this.etat!='surgit'){this.rompre();return}
  const[lx,lz]=this.local(h.pos),W=(this.cols-1)/2*EX,D=Math.hypot(h.pos.x-this.c.x,h.pos.z-this.c.z),cap=Math.atan2(h.pos.x-this.c.x,h.pos.z-this.c.z),da=angle(this.cap,cap);let bouge=0;
  if(this.etat=='surgit'){const k=Math.min(1,this.t/1.5);for(const p of this.M){const q=this.place(p),u=Math.max(0,Math.min(1,k*1.6-p.rang[1]*.14));p.pos.set(q.x,-(1-u*(2-u))*1.95,q.z);p.cap=this.cap;p.pose='ferme';if(Math.random()<dt*2.5&&u<1)J.fx.poussiere(V(q.x,.05,q.z),1,.16)}if(k>=1){this.etat='marche';for(const p of this.M){p.absente=false;p.pos.y=0}}return}
  if(this.etat=='marche'||this.etat=='sonnee'&&this.t>1.5){this.etat='marche';this.att-=dt;
   // elle pivote lentement : c'est sa faiblesse
   this.cap+=Math.sign(da)*Math.min(Math.abs(da),(this.cols>6?.34:this.cols>4?.42:.62)*v*dt);const s=Math.sin(this.cap),c=Math.cos(this.cap);
   if(lz>2.1&&Math.abs(da)<.9){bouge=(D>9?2.7:1.75)*v;this.c.x+=s*bouge*dt;this.c.z+=c*bouge*dt}else if(lz<1.2&&lz>-1&&Math.abs(lx)<W+1){bouge=-1.1;this.c.x+=s*bouge*dt;this.c.z+=c*bouge*dt}
   J.monde.limite.serrer(this.c,1.2);
   if(this.att<=0&&h.vivant&&lz>.2&&lz<3.9&&Math.abs(lx)<W+1.1&&h.pos.y<1.6){const p=this.proche(h);if(p&&J.jeton(p)){this.etat='leve';this.t=0;this.T=.80/v;this.lueur=false;this.meneur=p;son('surprise',{v:.35,h:1.5})}}
   // ceux du flanc et de l'arrière se retournent et piquent, un à la fois
   else if(this.att<=0&&h.vivant&&h.pos.y<1.2){const p=this.proche(h,1);if(p&&J.jeton(p)){p.seul={t:0,T:.72/v};this.att=al(.7,1.3)/v}else this.att=.25}}
  if(this.etat=='leve'){const r=this.T-this.t,m=this.meneur?.vivant&&this.meneur.chef===this?this.meneur:this.meneur=this.proche(h);if(!m){this.etat='marche'}else{m.reste=Math.max(0,r);m.allonge=5;if(!this.lueur&&r<=m.fen){this.lueur=true;son('alerte');for(const p of this.M)if(!p.rang[1])J.fx.eclat(p.os('wrist_R').addScaledVector(p.avant(V()),1.6),.30,TON.pierre,.2)}
    if(r<=0){this.etat='pique';this.t=0;m.reste=0;son('lame');son('gros',{v:.6});const s=J.subir(m,{l:Math.max(0,lz-2.2)+Math.max(0,Math.abs(lx)-W),port:.9,sur:lz>-.4&&lz<3.1&&Math.abs(lx)<W+.65&&h.pos.y<1.15,deg:19,recul:1.5,dir:V(Math.sin(this.cap),0,Math.cos(this.cap))});if(s=='touche')J.secouer(.02);else{const a=V(Math.sin(this.cap),0,Math.cos(this.cap));for(const p of this.M)if(!p.rang[1])J.part.etincelles(p.os('spine03').addScaledVector(a,2.4),a,1)}}}}
  else if(this.etat=='pique'&&this.t>.42){this.etat='marche';this.att=al(.8,1.7)/v}
  // rien de fragile ne l'arrête
  if(bouge)for(const c of J.monde.fragiles)if(c.pv>0&&c.h<2){const[x,z]=this.local(c);if(Math.abs(x)<W+c.l/2+.2&&z>-1&&z<1.3&&J.monde.frapper(c,999,V(Math.sin(this.cap),0,Math.cos(this.cap))))son('brise')}
  // pas cadencé, commun à tous
  const f0=this.ph;this.ph+=dt*(bouge?.82*Math.abs(bouge)/1.75:0)*Math.sign(bouge||1);if(Math.floor(f0*2)!=Math.floor(this.ph*2)){const k=Math.max(.12,1-D/26);son('pasgeant',{v:.34*k,h:1.55});J.secouer(.0035*k);for(let i=0;i<2;i++){const p=this.M[Math.random()*this.M.length|0];J.fx.poussiere(p.pos,1,.12,.5)}}
  for(const p of this.M){if(p.scene)continue;p.t+=dt;p.sonne-=dt;const q=this.place(p);if(p.vit.lengthSq()>.01){p.pos.addScaledVector(p.vit,dt);p.vit.multiplyScalar(Math.exp(-7*dt))}const x=q.x-p.pos.x,z=q.z-p.pos.z,l=Math.hypot(x,z),m=Math.min(l,(p.sonne>0?0:Math.max(3.2,Math.abs(bouge)*1.5))*dt);if(l>.01){p.pos.x+=x/l*m;p.pos.z+=z/l*m}J.monde.pousser(p.pos,.28,true);p.pos.y=0;
   const loin=l>.9;let c=this.cap;if(p.seul){const e=p.seul;e.t+=dt;c=Math.atan2(h.pos.x-p.pos.x,h.pos.z-p.pos.z);p.reste=Math.max(0,e.T-e.t);p.allonge=3.4;if(e.t>=e.T&&!e.f){e.f=1;p.reste=0;const d=Math.hypot(h.pos.x-p.pos.x,h.pos.z-p.pos.z);son('lame');J.subir(p,{l:d,port:2.7,sur:d<2.7&&h.pos.y<1.2,deg:11,recul:.5,dir:V(h.pos.x-p.pos.x,0,h.pos.z-p.pos.z).normalize()})}if(e.t>e.T+.35){p.seul=null}}
   p.tourner(loin&&!p.seul?Math.atan2(x,z):c,p.seul?14:7,dt);if(p.aarmer&&(p.aarmer-=dt)<=0){p.aarmer=0;p.arme=p.casq=true}
   p.pl=p.seul?0:this.etat=='leve'&&p.rang[1]<2||this.etat=='pique'&&p.rang[1]<2?0:Math.min(4,p.rang[1]);if(p.seul)p.pose=p.seul.f?'e1':'e0';else if(p.rang[1]<2&&this.etat=='leve')p.pose='e0';else if(p.rang[1]<2&&this.etat=='pique')p.pose='e1';else if(bouge||loin){p.pose=null;p.ph=loin&&!bouge?p.ph+dt:this.ph+(p.rang[0]%2)*.0+p.pas}else p.pose='ferme';
   // on ne traverse pas les boucliers
   const hx=h.pos.x-p.pos.x,hz=h.pos.z-p.pos.z,d=Math.hypot(hx,hz)||.01;if(d<.62&&h.pos.y<1.4&&!h.juche&&h.etat!='exec'&&h.etat!='plonge'&&!(h.act?.trait)&&h.tesq>h.r.tesq){const k=(.62-d);h.pos.x+=hx/d*k;h.pos.z+=hz/d*k}}}
 /** Le soldat du premier rang le plus proche ; `dos` : celui, n'importe où, que le joueur menace par le flanc. */
 proche(h,dos){let b=null,bd=dos?2.6:9;for(const p of this.M){if(p.sonne>0||!p.arme||p.scene||!dos&&p.rang[1])continue;const x=h.pos.x-p.pos.x,z=h.pos.z-p.pos.z,d=Math.hypot(x,z);if(dos&&(p.seul||Math.abs(angle(this.cap,Math.atan2(x,z)))<1.1))continue;if(d<bd){bd=d;b=p}}return b}
}
