// La foule : des dizaines de corps de pierre dessinés par lots, à partir de poses cuites (modeles/foule.json).
// Un pantin est un ennemi léger : il compte comme les autres pour les règles de combat, mais n'a pas de squelette.
import * as T from 'three';import{mergeGeometries}from'three/addons/utils/BufferGeometryUtils.js';import{angle}from'./acteur.js';import{son}from'./sons.js';import{TON}from'./effets.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),PI=Math.PI,HAUT=V(0,1,0),UN=V(1,1,1);
const gm=new T.DataTexture(new Uint8Array([112,112,186,255]),4,1,T.RedFormat);gm.needsUpdate=true;
export const mat=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gm,side:T.DoubleSide,...o});
const eu=(x,y,z)=>new T.Quaternion().setFromEuler(new T.Euler(x,y,z,'YXZ')),vers=d=>new T.Quaternion().setFromUnitVectors(HAUT,d.clone().normalize());
/** Teintes de pierre : deux corps voisins ne se confondent jamais. */
export const TEINTES=['#d6c8a8','#c2b597','#aca189','#958d7c','#e0d4bb','#b39d7c'].map(c=>new T.Color(c));
let F=null;/** Poses : géométries de même maillage, avec la place de la tête et des mains. */
export const chargerFoule=()=>F??=(async()=>{const j=await(await fetch(new URL('../modeles/foule.json',import.meta.url).href)).json(),oc=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),ix=new T.BufferAttribute(new Uint16Array(oc(j.i).buffer),1),R={};for(const n in j.p){const q=j.p[n],b=new Int16Array(oc(q.p).buffer),P=new Float32Array(b.length);for(let i=0;i<b.length;i++)P[i]=b[i]/32767*j.e;const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setIndex(ix);g.computeVertexNormals();R[n]={g,t:V(...q.t.slice(0,3)),q:new T.Quaternion(...q.t.slice(3)),gauche:V(...q.g),droite:V(...q.d),buste:V(...q.v)}}return R})();
/** Un lot : une maille instanciée par pose, créée à la première utilisation. */
export class Lot{constructor(s,poses,cap,m=mat('#ffffff')){this.s=s;this.p=poses;this.cap=cap;this.m=m;this.L={};this.g=new T.Group();s.add(this.g)}
 debut(){for(const n in this.L)this.L[n].n=0}
 mettre(n,M,c){let o=this.L[n];if(!o){const i=new T.InstancedMesh(this.p[n].g||this.p[n],this.m,this.cap);i.castShadow=i.receiveShadow=true;i.frustumCulled=false;this.g.add(i);o=this.L[n]={i,n:0}}if(o.n>=this.cap)return;o.i.setMatrixAt(o.n,M);if(c)o.i.setColorAt(o.n,c);o.n++}
 fin(){for(const n in this.L){const o=this.L[n];o.i.count=o.n;o.i.visible=o.n>0;if(o.n){o.i.instanceMatrix.needsUpdate=true;if(o.i.instanceColor)o.i.instanceColor.needsUpdate=true}}}}
// ---------------------------------------------------------------- l'équipement du rang : casque à cimier, bouclier frappé de l'oeil, longue lance
const teindre=(g,c)=>{const C=new T.Color(c),n=g.attributes.position.count,k=new Float32Array(n*3);for(let i=0;i<n;i++)k.set([C.r,C.g,C.b],i*3);g.setAttribute('color',new T.BufferAttribute(k,3));return g};
export const piece=(g,c,p=V(),q=new T.Quaternion(),s=UN)=>{g=g.index?g.toNonIndexed():g.clone();for(const k in g.attributes)if(!['position','normal'].includes(k))g.deleteAttribute(k);g.applyMatrix4(new T.Matrix4().compose(p,q,typeof s=='number'?V(s,s,s):s));return teindre(g,c)};
const BR='#7d7750',NO='#0b0a09';
function equipement(){const c=new T.Shape();for(let i=0;i<=10;i++){const t=-.5+i/10*3.3;c[i?'lineTo':'moveTo'](Math.cos(t)*.27,Math.sin(t)*.29)}for(let i=10;i>=0;i--){const t=-.5+i/10*3.3;c.lineTo(Math.cos(t)*.15,Math.sin(t)*.16)}
 const casque=mergeGeometries([piece(new T.SphereGeometry(.150,12,8,0,6.3,0,1.75),BR,V(0,.115,.01),eu(.05,0,0),V(.92,1.12,1.10)),piece(new T.BoxGeometry(.24,.17,.09),BR,V(0,0,.105),eu(-.10,0,0)),piece(new T.BoxGeometry(.21,.034,.03),NO,V(0,.085,.160)),piece(new T.BoxGeometry(.028,.15,.03),NO,V(0,0,.160)),piece(new T.ExtrudeGeometry(c,{depth:.05,bevelEnabled:false}),'#9c211d',V(.025,.13,.01),eu(0,-PI/2,0))]);
 const e=[],q=eu(PI/2-.10,.10,0),bo=(g,c,z,s)=>e.push(piece(g,c,V(0,0,z),q,s));bo(new T.SphereGeometry(.62,18,5,0,6.3,0,.80),BR,-.40,V(1.05,1,1.05));bo(new T.TorusGeometry(.455,.035,5,20).rotateX(PI/2),'#9d966c',.025);bo(new T.CylinderGeometry(.25,.25,.012,18),'#e4dac0',.205,V(1.25,1,.72));bo(new T.CylinderGeometry(.135,.135,.012,14),'#c08a22',.222);bo(new T.CylinderGeometry(.055,.055,.012,10),NO,.234);
 const l=3.9,lance=mergeGeometries([piece(new T.CylinderGeometry(.020,.026,l,5),'#5d4833',V(0,l*.26,0)),piece(new T.ConeGeometry(.060,.34,4),'#d3d7da',V(0,l*.76+.17,0),undefined,V(1,1,.45))]);return{casque,ecu:mergeGeometries(e),lance}}
// inclinaison de la lance selon le rang : les trois premiers la couchent, les autres la dressent
const PENTE=[V(.02,.05,1),V(0,.12,1),V(.03,.44,1),V(.02,2.4,1),V(.02,3.4,.6)].map(vers);
// ---------------------------------------------------------------- pantins
const HOS={head:1.60,neck01:1.45,spine01:1.32,spine03:1.15,spine05:1.0,root:.95,wrist_L:1.1,wrist_R:1.1};
export class Pantin{
 constructor(){this.type='pantin';this.geant=false;this.marques=[];this.mat=[];this.vis=1;this.g={visible:false};this.pos=V();this.vit=V();this.v3=V();this.cap=0;this.ech=1;this.corps={U:.9,choc(){},B:{}};this.fen=.46;this.fen0=.46;this.ann=1.05;this.loin=12;this.vivant=false;this.scene=null;this.arr=0;this.peur=0;this.reste=0;this.nh=0;this.dt0=0;this.cran=999;this.blinde=true;this.col=TEINTES[Math.random()*6|0]}
 get U(){return .9*this.ech}get rayon(){return .30}get haut(){return this.etat=='terre'?1.1:1.75}
 get menace(){return!this.vivant?null:this.arr>0?this.arr:this.reste>0?this.reste:null}
 os(k,o=V()){return o.set(this.pos.x,this.pos.y+(HOS[k]??1.2)*this.ech*(this.etat=='terre'?.6:1),this.pos.z)}centre(o=V()){return this.os('spine03',o)}a(y,o=V()){return o.set(this.pos.x,Math.max(.25,Math.min(y,1.55)),this.pos.z)}
 avant(o=V()){return o.set(Math.sin(this.cap),0,Math.cos(this.cap))}tourner(a,v,dt){this.cap+=angle(this.cap,a)*(1-Math.exp(-v*dt))}
 lache(){}surprendre(){}saisir(){}passer(){}afficher(){}esquiver(){return false}lame(){return null}
 naitre(x,z,cap=0){this.hoplite=false;this.pos.set(x,0,z);this.vit.set(0,0,0);this.cap=cap;this.ech=al(.97,1.05);this.vivant=true;this.g.visible=false;this.scene=null;this.etat='fuit';this.peur=0;this.reste=0;this.arr=0;this.rouge=false;this.loin=12;this.degats=12;this.fen=this.fen0;this.tpa=0;this.pv=10;this.t=al(0,3);this.ph=Math.random();this.naissance=9;this.absente=false;this.rang=null;this.arme=false;this.pvb=0;this.chef=null;this.mere=null;this.tf=0;this.af=cap;this.rot=0;this.trem=0;this.tours=0;this.seul=null;this.pose=null;this.sonne=0;this.aarmer=0;this.pietine=0;this.casq=false;this.casse=false;return this}
 /** Un corps projeté : il vole, roule, puis se relève et s'enfuit. */
 jeter(p,v,cap){this.naitre(p.x,p.z,cap);this.pos.y=p.y;this.vit.copy(v);this.etat='tombe';this.absente=true;this.wr=al(-7,7);return this}
 paniquer(J,T_){if(!this.vivant||this.scene)return;if(this.chef){this.chef.rompre();return}this.peur=Math.max(this.peur,T_)}
 maj(dt,J){if(!this.vivant||this.scene)return;this.J=J;this.t+=dt;const h=J.heros;
  if(this.etat=='rang')return; // sa troupe le mène
  if(this.etat=='tombe'){this.vit.y-=15*dt;this.pos.addScaledVector(this.vit,dt);this.rot+=this.wr*dt;const s=Math.max(0,J.monde.sol(this.pos.x,this.pos.z,this.pos.y+.4));if(this.pos.y<=s+.25&&this.vit.y<0){this.pos.y=0;if(this.casse||this.vit.y<-13&&Math.random()<.5){this.mourir(J,this.vit.clone().setY(1).multiplyScalar(.4));return}J.fx.poussiere(this.pos,2,.14);J.fx.debris(this.pos.clone().setY(.2),V(0,1.4,0),5,.012,.04);this.etat='releve';this.tr=al(.35,.8);this.rot=0;this.absente=false}return}
  if(this.etat=='releve'){if((this.tr-=dt)<0){this.etat='fuit';this.peur=Math.max(this.peur,al(6,9))}return}
  if(this.peur>0)this.peur-=dt;const dx=this.pos.x-h.pos.x,dz=this.pos.z-h.pos.z,D=Math.hypot(dx,dz)||.01;
  if(this.etat=='terre'){this.cap+=angle(this.cap,Math.atan2(-dx,-dz))*(1-Math.exp(-5*dt));if((this.tr-=dt)<0||D>5)this.etat='fuit';return}
  // une déroute ne traîne pas : au bout d'un moment, il meurt de peur
  if(!this.mere?.vivant&&(this.tpa+=dt)>11&&J.tterr<=0){J.fx.poussiere(this.pos,4,.2);this.mourir(J,V(0,.4,0));return}
  // la peur est passée : il rejoint sa troupe, ou celle dont il s'est détaché
  if(this.peur<=0&&J.tterr<=0){const M=this.mere;if(M?.vivant&&!M.scene){const x=M.pos.x-this.pos.x,z=M.pos.z-this.pos.z,l=Math.hypot(x,z);this.af=Math.atan2(x,z);if(l<M.rayon+1.0){M.reprendre(this,J);return}}
   else if(D>12||this.tours>1){this.etat='guet'}else{this.peur=al(4,6);this.tours++}}
  else if((this.tf-=dt)<0){this.tf=al(.25,.4);let b=-1e9;for(let i=0;i<10;i++){const a=i/10*6.283+this.t,x=Math.sin(a),z=Math.cos(a),l=J.monde.libre(this.pos,x,z,5),n=Math.hypot(dx+x*l,dz+z*l)+l*.25+Math.cos(angle(this.cap,a))*.5;if(n>b){b=n;this.af=a;this.lf=l}}if(D<3&&(this.lf<1.6||D<1.7&&Math.random()<.22)&&h.pos.y<1.5){this.etat='terre';this.tr=al(.8,1.5);return}}
  if(this.etat=='guet'){this.cap+=angle(this.cap,Math.atan2(-dx,-dz))*(1-Math.exp(-4*dt));this.trem+=dt;if(D<8&&this.trem<5){this.etat='fuit';this.peur=al(3,5)}else if(this.trem>5){// il meurt de peur
    J.fx.poussiere(this.pos,4,.2);this.mourir(J,V(0,.4,0))}return}
  this.tourner(this.af,9,dt);const v=this.peur>0?5.6:4.2;this.pos.addScaledVector(this.avant(this.v3),v*dt);this.ph+=dt*1.55;J.monde.pousser(this.pos,.3,true);this.pos.y=0;if(Math.random()<dt*3)J.fx.poussiere(this.pos,1,.09,.5)}
 /** Un bouclier de face arrête la lame et la balle. Sauter par-dessus, contourner ou percer le rang l'expose. */
 bloque(J,balle){if(this.etat!='rang'||!this.arme||this.sonne>0||J.perce)return false;const h=J.heros,a=Math.abs(angle(this.cap,Math.atan2(h.pos.x-this.pos.x,h.pos.z-this.pos.z)));let mur=a<=1.12;if(!mur&&this.chef){const[x,z]=this.chef.local(h.pos);mur=z>.10&&Math.abs(x)<(this.chef.cols-1)*.47+.5}if(!mur||!balle&&h.pos.y>1.5)return false;const p=this.os('spine01').addScaledVector(this.avant(V()),.42);J.part.etincelles(p,this.avant(V()).setY(.6),balle?6:14,'#ffd27a',1.1);J.fx.eclat(p,balle?.35:.7,TON.pierre,.1);son('parade',{v:balle?.25:.55,h:.85});if(!balle){this.pvb--;h.imp.addScaledVector(this.avant(V()),2.6);J.choc(.03,.007);if(this.pvb<=0){this.desarmer(J);this.sonne=1.6}}this.chef?.averti(J);return true}
 desarmer(J){if(!this.arme)return;this.arme=false;J.foule.epave('ecu',this.os('spine03'),V(al(-2,2),al(3,5),al(-2,2)));J.foule.epave('lance',this.os('spine01'),V(al(-2,2),al(2,4),al(-2,2)))}
 blesser(deg,z,dir,f,elan,J,plan){if(!this.vivant||this.scene)return false;/* un choc de zone fauche les plus proches et renverse les autres */if(J.perce&&this.etat=='rang'){const d=Math.hypot(this.pos.x-J.heros.pos.x,this.pos.z-J.heros.pos.z);if(d>1.4){this.desarmer(J);this.sonne=al(1.3,2.1);this.vit.copy(elan).multiplyScalar(.7);return false}}/* dans le rang, un coup venu du flanc ou du dos rencontre encore un bouclier : il faut l'arracher d'abord */if(this.chef?.dur&&this.etat=='rang'&&this.arme&&!(this.sonne>0)){this.desarmer(J);this.sonne=al(1.1,1.6);this.vit.copy(elan).multiplyScalar(.5);son('parade',{v:.4,h:.8});J.part.etincelles(this.os('spine01'),V(0,1,0),10,'#ffd27a',1.1);return false}this.pv-=deg;this.trem=0;if(this.pv<=0||this.peur>0){this.mourir(J,elan,plan);return true}this.vit.copy(elan);return false}
 mourir(J,elan,plan){if(!this.vivant)return;this.vivant=false;this.desarmer(J);const y=this.pos.y,d=elan.clone().multiplyScalar(.55);for(const k of['head','spine01','spine03','root'])J.fx.debris(this.os(k),V(d.x+al(-1,1),1.6,d.z+al(-1,1)),6,.02,.075,2.2,2);if(this.casq){J.foule.epave('casque',this.os('head'),V(d.x*.8+al(-1,1),al(3,5),d.z*.8+al(-1,1)));this.casq=false}J.fx.poussiere(V(this.pos.x,y+.1,this.pos.z),2,.2);son('brise',{v:.55,h:1.1});const c=this.chef;this.rang=null;this.chef=null;c?.perdu(this,J);J.mort(this)}
 /** Parade ou contre : s'il tient encore le rang, c'est toute la ligne qui s'ouvre. */
 devie(){return!this.seul&&!(this.arr>0)&&!!this.chef?.reste_}
 repondre(h,J){if(this.arr>0)return false;if(this.seul){this.seul=null;this.reste=0;this.desarmer(J);this.sonne=2;return true}if(this.etat=='rang'&&this.chef)return this.chef.parer(J,h);return false}
 /** Pour une exécution, il cède sa place à une vraie statue, au même endroit. */
 incarner(J){const q=J.incarner(this);if(!q)return null;q.hoplite=!!this.hoplite;this.vivant=false;this.desarmer(J);this.casq=false;const c=this.chef;this.rang=null;this.chef=null;c?.perdu(this,J);return q}
}
/** Tout ce qui se dessine par lots : pantins, armes tombées, équipement. */
export async function foule(J,s,n=44){const P=await chargerFoule(),lot=new Lot(s,P,n),eq=equipement(),mv=mat('#ffffff',{vertexColors:true}),arm=new Lot(s,eq,Math.max(n,60),mv),L=Array.from({length:n},()=>new Pantin()),M=new T.Matrix4(),N=new T.Matrix4(),q=new T.Quaternion(),S=V(),EP=[];
 // place des armes dans chaque pose
 const K={};for(const k in P){const o=P[k];K[k]={casque:new T.Matrix4().compose(o.t,o.q,UN),ecu:new T.Matrix4().compose(o.gauche.clone().add(V(-.03,.06,.10)),new T.Quaternion(),UN),lance:PENTE.map(r=>new T.Matrix4().compose(o.droite,r,UN))}}
 return{P,eq,mv,pantins:L,troupes:[],libre(){return L.find(p=>!p.vivant)},
  /** Une arme tombe, rebondit et reste au sol un moment. */
  epave(k,p,v){if(EP.length>54)EP.shift();EP.push({k,p:p.clone(),v,q:vers(k=='lance'?V(al(-1,1),al(.2,1),al(-1,1)):V(al(-.5,.5),1,al(-.5,.5))),w:V(al(-6,6),al(-3,3),al(-6,6)),t:0,sol:0})},
  vider(){for(const p of L){p.vivant=false;p.rang=p.chef=null;p.reste=0}for(const t of this.troupes)t.fin=true;this.troupes.length=0;EP.length=0;this.dessiner(0)},
  maj(dt){for(let i=this.troupes.length;i--;){const t=this.troupes[i];t.maj(dt,J);if(t.fin)this.troupes.splice(i,1)}for(let i=EP.length;i--;){const e=EP[i];e.t+=dt;if(e.t>11){EP.splice(i,1);continue}if(e.sol)continue;e.v.y-=13*dt;e.p.addScaledVector(e.v,dt);q.setFromAxisAngle(S.copy(e.w).normalize(),e.w.length()*dt);e.q.premultiply(q);if(e.p.y<.10&&e.v.y<0){if(e.v.y>-3){e.sol=1;e.p.y=e.k=='ecu'?-.33:e.k=='casque'?.04:.03;e.q.copy(e.k=='lance'?vers(V(Math.sin(e.w.y),0,Math.cos(e.w.y))):e.k=='ecu'?eu(-PI/2+.1+al(-.12,.12),e.w.y,0):eu(1.2,e.w.y,.4))}else{e.p.y=.10;e.v.y*=-.36;e.v.x*=.55;e.v.z*=.55;e.w.multiplyScalar(.6);if(e.t<1.5)son('sol',{v:.22,h:1.7})}}}},
  /** Remplit les lots ; `t` fait trembler ceux qui ont peur. */
  dessiner(t,cam){lot.debut();arm.debut();for(const p of L){if(!p.vivant||p.scene)continue;if(cam&&Math.hypot(p.pos.x-cam.x,p.pos.z-cam.z)<.95&&cam.y<2.2)continue;let n;const f=((p.ph%1)+1)%1*8|0;
    if(p.etat=='rang')n=p.sonne>0?'sonne':p.pose||'m'+f;else n=p.etat=='tombe'?'chute':p.etat=='releve'||p.etat=='terre'?'terre':p.etat=='guet'?'guet':'f'+f;const k=p.etat=='guet'||p.etat=='terre'?.028:p.trem2||0;
    M.compose(S.set(p.pos.x+Math.sin(t*61+p.t*9)*k,p.pos.y,p.pos.z+Math.cos(t*53+p.t*7)*k),q.setFromEuler(new T.Euler(p.etat=='tombe'?p.rot:0,p.cap,p.etat=='tombe'?p.rot*.5:0,'YXZ')),V(p.ech,p.ech,p.ech));lot.mettre(n,M,p.col);
    if(p.casq)arm.mettre('casque',N.multiplyMatrices(M,K[n].casque));if(p.arme){arm.mettre('ecu',N.multiplyMatrices(M,K[n].ecu));arm.mettre('lance',N.multiplyMatrices(M,K[n].lance[p.pl??0]))}}
   for(const e of EP){const k=Math.min(1,(11-e.t)*1.5);M.compose(e.p,e.q,S.set(k,k,k));arm.mettre(e.k,M)}lot.fin();arm.fin()}}}
