// Les civils : ils n'ont rien demandé. Ils courent, se cachent, se figent. La peur les change en pierre avant même qu'on les touche.
// Les statues les chassent ; la phalange, quand elle est là, se met devant eux. Brother et le Cuman peuvent les abattre. Red Kitsune, jamais.
import * as T from 'three';import{mergeGeometries}from'three/addons/utils/BufferGeometryUtils.js';import{angle}from'./acteur.js';import{direct,lire}from'./corps.js';import{ENNEMI}from'./mouvements.js';import{locale}from'./poses.js';import{chargerFoule,Lot,mat,piece}from'./foule.js';import{son}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),PI=Math.PI,C3=c=>new T.Color(c),eu=(x,y,z)=>new T.Quaternion().setFromEuler(new T.Euler(x,y,z,'YXZ'));
// peau, cheveux, haut, bas, tablier ou ceinture, coiffe
const HABITS=[['#c98f6c','#2b1c14','#8a4b32','#4a3b30','#d9c39a','foulard','#b8412f'],['#a8714f','#17120f','#4d6076','#33302c','#8a6a3a','bonnet','#3c4a5c'],['#d9a684','#6b4426','#6f7a4a','#5a4a38','#cdbb94','chapeau','#c9a765'],['#8c5a3e','#120e0c','#b58a3a','#3e3530','#6d2f27','foulard','#e2d2ac'],['#cf9a78','#8b8378','#5b4668','#3a3036','#b9a98c','capuche','#4a3a55'],['#b57f5c','#33241b','#a9a08c','#54483b','#74502f','nu','']];
const POSES=['m0','m1','m2','m3','m4','m5','m6','m7','f0','f1','f2','f3','f4','f5','f6','f7','crie','tend','recule','terre','guet'],COL=5;
/** Le corps de la foule, peint : peau, chemise longue, tablier, coiffe. */
function vetir(P){const R={},ref=P.guet,n=ref.g.attributes.position.count,p=ref.g.attributes.position,Z=new Uint8Array(n),v=V();
 for(let i=0;i<n;i++){v.fromBufferAttribute(p,i);const t=v.distanceTo(ref.t),g=Math.min(v.distanceTo(ref.gauche),v.distanceTo(ref.droite));Z[i]=t<.21&&v.y>ref.t.y-.10?(v.y>ref.t.y+.045||v.z<ref.t.z-.035?1:0):g<.12?0:v.y<.13?4:v.y<.46?3:2}
 HABITS.forEach((H,k)=>{const c=H.map(x=>x[0]=='#'?C3(x):null),pal=[c[0],c[1],c[2],c[3],C3('#2a211b')];
  for(const n_ of POSES){const o=P[n_],g=o.g.toNonIndexed(),ix=o.g.index.array,K=new Float32Array(ix.length*3);for(let i=0;i<ix.length;i++){const t=i-i%3,A=Z[ix[t]],B=Z[ix[t+1]],D=Z[ix[t+2]],q=pal[B==D?B:A];K.set([q.r,q.g,q.b],i*3)}const base=new T.BufferGeometry();base.setAttribute('position',g.attributes.position);base.setAttribute('normal',g.attributes.normal);base.setAttribute('color',new T.BufferAttribute(K,3));
   const L=[base],b=o.buste,hy=Math.max(.35,b.y),lg=n_=='terre'?.42:Math.min(.86,hy-.34),court=n_=='terre',prof=[[.150,.06],[.185,-.10],[.165,-.26],[.215,-.40],[.265,-.62],[.30,-lg]].filter(([,y])=>y>=-lg-.001).map(([r,y])=>new T.Vector2(r,y)).reverse(),pen=n_[0]=='f'&&n_!='ferme'?.16:0;
   const rob=new T.LatheGeometry(prof,12);rob.scale(1,1,.78);L.push(piece(rob,H[2],V(b.x,b.y,b.z-(court?.02:.01)),eu(pen,0,0)));const cei=new T.TorusGeometry(.172,.022,5,14).rotateX(PI/2).scale(1,1,.80);L.push(piece(cei,H[4],V(b.x,b.y-.27,b.z-.01-pen*.27),eu(pen,0,0)));
   if(k%2==0&&!court){const s=new T.PlaneGeometry(.26,.42,3,3),q=s.attributes.position;for(let i=0;i<q.count;i++)q.setZ(i,-(q.getX(i)*q.getX(i))*2.2+(q.getY(i)<0?.02:0));s.computeVertexNormals();L.push(piece(s,H[4],V(b.x,b.y-.48,b.z+.212-pen*.5),eu(pen-.12,0,0)))}
   const tete=(g,c,p=V(),q=new T.Quaternion(),s=V(1,1,1))=>{g=piece(g,c,p,q,s);g.applyMatrix4(new T.Matrix4().compose(o.t,o.q,V(1,1,1)));L.push(g)};
   if(H[5]=='foulard'){tete(new T.SphereGeometry(.132,12,8,0,6.3,0,1.9),H[6],V(0,.045,-.022),eu(-.30,0,0),V(1,1.02,1.08));tete(new T.ConeGeometry(.075,.20,6),H[6],V(0,-.10,-.125),eu(.35,0,PI),V(1,1,.5))}
   else if(H[5]=='bonnet')tete(new T.SphereGeometry(.128,12,8,0,6.3,0,1.45),H[6],V(0,.062,-.008),eu(-.12,0,0),V(1,1.05,1.12));
   else if(H[5]=='chapeau'){tete(new T.CylinderGeometry(.235,.250,.018,16),H[6],V(0,.095,0),eu(-.10,0,.05));tete(new T.CylinderGeometry(.095,.125,.11,12),H[6],V(0,.150,-.005),eu(-.10,0,.05));tete(new T.CylinderGeometry(.127,.129,.026,12),H[4],V(0,.112,0),eu(-.10,0,.05))}
   else if(H[5]=='capuche'){tete(new T.SphereGeometry(.150,12,9,.55,5.17,0,2.3).rotateY(-PI/2),H[6],V(0,.035,-.012),undefined,V(1,1.08,1.12));L.push(piece(new T.ConeGeometry(.235,.26,12,1,true),H[6],V(b.x,b.y+.09,b.z-.01),undefined,V(1,1,.82)))}
   R[k+n_]=mergeGeometries(L)}});return R}
export const PIERRE=C3('#cfc4ac');
/** Un civil. Il n'est ni ennemi ni cible : il a seulement peur. */
class Civil{
 naitre(x,z,k){Object.assign(this,{k,pos:V(x,0,z),cap:al(-3,3),ech:al(.94,1.02),vivant:true,etat:'peur',t:al(0,9),ph:Math.random(),pose:['crie','recule','tend','terre'][Math.random()*4|0],tf:0,af:0,gel:0,tst:0,v:0,part:0,froid:0,proie:0});return this}
 os(h=1.2){return V(this.pos.x,this.pos.y+h*this.ech,this.pos.z)}
}
export function civils(J,s){let geo=null,lots=null,L=[],charge=null;const M=new T.Matrix4(),q=new T.Quaternion(),E=new T.Euler(),c0=V(),teinte=new T.Color(),blanc=C3('#ffffff');let tch=0,honni=0,sauves=0,tues=0,pris=0,avis=0;
 const pret=()=>charge??=(async()=>{geo=vetir(await chargerFoule());const mm=mat('#ffffff',{vertexColors:true}),mp=mat('#cfc4ac');lots=[new Lot(s,geo,10,mm),new Lot(s,geo,10,mp)]})();
 const gentille=()=>J.heros.nom=='kitsune',C={
  get liste(){return L},get vivants(){return L.filter(c=>c.vivant&&c.etat!='statue')},get bilan(){return{sauves,tues,pris}},pret,get gentille(){return gentille()},
  centre(o=V()){let n=0;o.set(0,0,0);for(const c of L)if(c.vivant&&c.etat!='statue'&&!c.part){o.add(c.pos);n++}return n?o.divideScalar(n):null},
  async naitre(n,centre){C.vider();await pret();for(let i=0;i<n;i++){const a=i/n*6.283+al(-.3,.3),r=al(.7,2.6),p=V(centre.x+Math.sin(a)*r,0,centre.z+Math.cos(a)*r);J.monde.limite.serrer(p,1.5);J.monde.pousser(p,.5);L.push(new Civil().naitre(p.x,p.z,i%HABITS.length))}tch=.5;honni=0},
  vider(){L=[];for(const e of J.ennemis||[])if(e.proie)e.proie=null;C.dessiner()},
  /** La vague est finie : ceux qui tiennent encore debout s'en vont. */
  partir(){const V_=C.vivants.filter(c=>!c.part);for(const c of V_){c.part=1;c.etat='fuit';c.tst=0}if(V_.length){sauves+=V_.length;J.message(V_.length>1?`${V_.length} civils s’enfuient, vivants`:'Un civil s’enfuit, vivant','parfait')}},
  /** Figé par la terreur : la pierre monte, puis il ne bouge plus. */
  petrifier(c){if(c.etat=='statue'||c.etat=='gele')return;c.etat='gele';c.gel=0;c.pose=c.pose&&!/^[mf]\d/.test(c.pose)?c.pose:['crie','recule','tend'][Math.random()*3|0];pris++;son('geant',{v:.35,h:1.7});J.part.fumee?.(c.os(1),4,.18)},
  /** La lame ou la balle du joueur : il est déjà de pierre quand il éclate. */
  briser(c,d,f=1){if(!c.vivant)return;const st=c.etat=='statue';c.vivant=false;for(const y of[1.55,1.25,.9,.5,.2])J.fx.debris(c.os(y),V(d.x*3*f+al(-1,1),al(1.2,2.6),d.z*3*f+al(-1,1)),9,.02,.085,2.4,2);J.fx.poussiere(c.os(.4),7,.30,1.6);J.part.etincelles(c.os(1.2),V(d.x,.8,d.z),10,'#cfc4ac',1.1);son('brise',{v:.8,h:1.05});if(st)return;tues++;honni=9;J.heros.fureur=Math.min(100,J.heros.fureur+9);J.effroyer?.(7);J.compter?.();for(const o of L)if(o.vivant&&o!==c&&o.pos.distanceTo(c.pos)<9){o.etat='fuit';o.tf=0;if(Math.random()<.18)C.petrifier(o)}for(const t of J.foule?.troupes||[])t.venger?.(J)},
  /** Le coup du joueur passe-t-il sur quelqu'un ? */
  faucher(h,port,ang,plein){if(gentille()||!L.length)return 0;let n=0;for(const c of L){if(!c.vivant)continue;const x=c.pos.x-h.pos.x,z=c.pos.z-h.pos.z,l=Math.hypot(x,z);if(l>port+.3||h.pos.y>1.7||!plein&&Math.abs(angle(h.cap,Math.atan2(x,z)))>ang)continue;C.briser(c,V(x,0,z).normalize(),1.3);n++}return n},
  traverser(a,b,r){if(gentille())return;for(const c of L){if(!c.vivant)continue;const x=b.x-a.x,z=b.z-a.z,u=Math.max(0,Math.min(1,((c.pos.x-a.x)*x+(c.pos.z-a.z)*z)/(x*x+z*z||1)));if(Math.hypot(a.x+x*u-c.pos.x,a.z+z*u-c.pos.z)<r)C.briser(c,V(x,0,z).normalize())}},
  tir(a,b){if(!L.length)return false;const d=b.clone().sub(a),n=d.lengthSq()||1;let m=null,mu=2;for(const c of L){if(!c.vivant)continue;const p=c.os(1.0),u=Math.max(0,Math.min(1,p.sub(a).dot(d)/n)),q=a.clone().addScaledVector(d,u);if(Math.hypot(q.x-c.pos.x,q.z-c.pos.z)<.36&&q.y>0&&q.y<1.8&&u<mu){mu=u;m=c}}if(!m)return false;if(gentille()){m.etat='peur';m.pose='terre';m.tst=1.5;return false}C.briser(m,d.normalize());return true},
  maj(dt){if(!L.length)return;const h=J.heros,G=gentille(),EN=J.ennemis,A=(J.foule?.troupes||[]).find(t=>t.abri&&t.M.length);honni-=dt;
   // les statues choisissent leur proie quand le joueur regarde ailleurs
   if((tch-=dt)<0){tch=al(.7,1.5);const libres=L.filter(c=>c.vivant&&!c.part&&!c.proie&&(c.etat=='peur'||c.etat=='fuit'));if(libres.length&&EN.filter(e=>e.vivant&&e.proie).length<Math.max(1,Math.ceil(EN.filter(e=>e.vivant&&(e.type=='statue'||e.type=='danseuse')).length*.6))){let b=null,bd=22,bc=null;for(const e of EN){if(!e.vivant||e.scene||e.geant||e.fier||e.proie||e.etat!='marche'||e.peur>0||e.type!='statue'&&e.type!='danseuse'||e.naissance<e.dt0+.2||Math.hypot(e.pos.x-h.pos.x,e.pos.z-h.pos.z)<3.6)continue;for(const c of libres){const d=e.pos.distanceTo(c.pos);if(d<bd){bd=d;b=e;bc=c}}}if(b){b.proie=bc;b.tcp=0;bc.proie=1}}}
   for(const c of L){if(!c.vivant)continue;c.t+=dt;
    if(c.etat=='statue'){if((c.tst+=dt)>26)c.vivant=false;continue}
    if(c.etat=='gele'){c.gel+=dt/.8;if(Math.random()<dt*22)J.fx.debris(c.os(al(.2,1.6)),V(0,.5,0),1,.008,.022);if(c.gel>=1){c.etat='statue';c.tst=0;J.fx.poussiere(c.pos,4,.18);son('brise',{v:.3,h:.7})}continue}
    // la menace la plus proche : un monstre, ou le joueur s'il a levé la main sur eux
    let m=null,md=99;for(const e of EN){if(!e.vivant||e.absente||e.scene||e.type=='pantin')continue;const d=Math.hypot(e.pos.x-c.pos.x,e.pos.z-c.pos.z)-(e.geant?2:0)-(e.proie===c?2:0);if(d<md){md=d;m=e.pos}}const dh=Math.hypot(h.pos.x-c.pos.x,h.pos.z-c.pos.z);if(!G&&honni>0&&dh<md){md=dh;m=h.pos}
    if(c.tst>0&&!c.part){c.tst-=dt;continue}
    if(c.part){const l=Math.hypot(c.pos.x,c.pos.z);if(c.t-(c.tp0??=c.t)>4.5||l>24){c.vivant=false;J.fx.poussiere(c.pos,3,.14);continue}m??=V()}
    if(c.etat=='peur'){if(m){const a=Math.atan2(m.x-c.pos.x,m.z-c.pos.z);c.cap+=angle(c.cap,a)*(1-Math.exp(-5*dt))}if(m&&md<4.2){c.etat='fuit';c.tf=0;c.tc=al(1.6,3)}continue}
    if((c.tf-=dt)<0){c.tf=al(.22,.38);let b=-1e9;const ab=A?A.derriere():G&&h.vivant?h.pos:null;for(let i=0;i<12;i++){const a=i/12*6.283+c.t,x=Math.sin(a),z=Math.cos(a),l=J.monde.libre(c.pos,x,z,4.5),px=c.pos.x+x*Math.min(l,3),pz=c.pos.z+z*Math.min(l,3);let n=l*.5+Math.cos(angle(c.cap,a))*.4;if(c.part)n+=Math.hypot(px,pz)*1.2;else{if(m)n+=Math.min(9,Math.hypot(px-m.x,pz-m.z))*1.1;if(ab)n-=Math.hypot(px-ab.x,pz-ab.z)*(A?1.0:.45);n-=Math.max(0,Math.hypot(px,pz)-17)*1.5}if(n>b){b=n;c.af=a}}}
    c.cap+=angle(c.cap,c.af)*(1-Math.exp(-9*dt));const v=c.part?4.8:md<6?4.6:2.6;c.v+=(v-c.v)*(1-Math.exp(-8*dt));c.pos.x+=Math.sin(c.cap)*c.v*dt;c.pos.z+=Math.cos(c.cap)*c.v*dt;c.ph+=dt*c.v*.34;c.court=c.v>3.4;J.monde.pousser(c.pos,.3,true);if(!c.part)J.monde.limite.serrer(c.pos,1);if(Math.random()<dt*2.4)J.fx.poussiere(c.pos,1,.08,.4);
    if(!c.part&&md>6.5&&(c.tc=(c.tc||1)-dt)<0){c.etat='peur';c.pose=['crie','recule','tend','terre','guet'][Math.random()*5|0];c.v=0}}
   // ils ne se traversent pas
   for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){const a=L[i],b=L[j];if(!a.vivant||!b.vivant)continue;const x=b.pos.x-a.pos.x,z=b.pos.z-a.pos.z,l=Math.hypot(x,z)||.01;if(l<.62){const k=(.62-l)/2/l;if(a.etat!='statue'&&a.etat!='gele'){a.pos.x-=x*k;a.pos.z-=z*k}if(b.etat!='statue'&&b.etat!='gele'){b.pos.x+=x*k;b.pos.z+=z*k}}}
   if(avis<1&&C.vivants.length&&EN.some(e=>e.proie)){avis=1;J.message(G?'Des civils : ne laisse pas la pierre les prendre':'Des civils sont pris au milieu','phal')}},
  dessiner(t=0,cam){if(!lots)return;for(const o of lots)o.debut();for(const c of L){if(!c.vivant)continue;if(cam&&Math.hypot(c.pos.x-cam.x,c.pos.z-cam.z)<.9)continue;const f=((c.ph%1)+1)%1*8|0,n=c.k+(c.etat=='fuit'?(c.court?'f':'m')+f:c.pose),k=c.etat=='peur'?.016:c.etat=='gele'?.022*(1-c.gel):0;M.compose(V(c.pos.x+Math.sin(t*57+c.t*7)*k,J.monde.sol(c.pos.x,c.pos.z,.6),c.pos.z+Math.cos(t*49+c.t*5)*k),q.setFromEuler(E.set(0,c.cap,0)),V(c.ech,c.ech,c.ech));if(c.etat=='statue')lots[1].mettre(n,M);else{teinte.copy(blanc);if(c.etat=='gele')teinte.lerp(C3('#b8b0a0'),c.gel).multiplyScalar(1+.5*Math.sin(c.gel*9)*(1-c.gel));lots[0].mettre(n,M,teinte)}}for(const o of lots)o.fin()}};return C}
/** Une statue en chasse : elle court à sa proie, frappe, et la pierre fait le reste. Renvoie null quand elle abandonne. */
export function chasser(e,dt,J){const c=e.proie,h=J.heros;if(!c||!c.vivant||c.etat=='statue'||c.etat=='gele'||c.part||e.etat!='marche'||e.peur>0||Math.hypot(h.pos.x-e.pos.x,h.pos.z-e.pos.z)<2.4){if(c)c.proie=0;e.proie=null;e.tcp=0;return null}
 const x=c.pos.x-e.pos.x,z=c.pos.z-e.pos.z,l=Math.hypot(x,z);e.t+=dt*2;e.tourner(Math.atan2(x,z),9,dt);if(!e.tcp&&l>1.35){e.pos.addScaledVector(e.avant(V()),4.4*dt);e.passer('marche',.2);return direct(ENNEMI.marche(e.t))}
 const k=ENNEMI.frappe,t0=e.tcp||.12;e.tcp=t0+dt*1.15;e.passer('proie',.1);if(t0<k.touche&&e.tcp>=k.touche&&l<2){J.civils.petrifier(c);J.fx.eclat(c.os(1.2),.7,['#ffffff','#cfc4ac'],.12)}if(e.tcp>=k.dur-.02){c.proie=0;e.proie=null;e.tcp=0;return null}return locale(lire(k,e.tcp)).p}
