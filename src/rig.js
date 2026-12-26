// Les corps qui ne sont pas des hommes : un squelette libre, tourné os par os, avec une cinématique inverse à deux os.
// Les os sont exportés sans rotation propre : une rotation donnée ici se lit dans les axes du modèle, relativement au parent.
import * as T from 'three';import{jeuMat}from'./rendu.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),D=Math.PI/180,Q=()=>new T.Quaternion(),E=new T.Euler(0,0,0,'YXZ'),a_=V(),b_=V(),c_=V(),q_=Q(),q2=Q(),m_=new T.Matrix4();
/** Le feu : sa couleur tremble, elle appartient à chaque monstre. */
export const feux=[];
export class Rig{
 constructor({x,brut,infos},cloner,ech=1){this.infos=infos;this.ech=ech;this.X=cloner(x);this.g=new T.Group();this.g.add(this.X);this.g.scale.setScalar(ech);this.B={};this.R={};this.mats=[];this.feu=[new T.MeshBasicMaterial({color:new T.Color('#ff6a14')}),new T.MeshBasicMaterial({color:new T.Color('#ffb02e')})];this.bois={};
  this.X.traverse(o=>{if(o.isMesh){const b=brut[o.name];o.castShadow=o.receiveShadow=true;o.frustumCulled=false;o.nom=b.name;if(/^feu/.test(b.name)){o.material=this.feu[b.name=='feu2'?1:0];o.castShadow=false}else{o.material=jeuMat(b.clone());this.mats.push(o.material)}(this.bois[b.name]??=[]).push(o)}if(o.isBone||o.name=='root'){this.B[o.name]??=o;this.R[o.name]??=o.position.clone()}});
  this.k=1;this.ch=1}
 /** Rotation en degrés, dans les axes du parent ; decal : déplacement en unités du modèle. */
 set(n,x=0,y=0,z=0,dx=0,dy=0,dz=0){const b=this.B[n];if(!b)return;b.quaternion.setFromEuler(E.set(x*D,y*D,z*D,'YXZ'));const r=this.R[n];b.position.set(r.x+dx,r.y+dy,r.z+dz)}
 /** Rapproche doucement un os de la rotation demandée. */
 vers(n,x,y,z,k){const b=this.B[n];if(b)b.quaternion.slerp(q_.setFromEuler(E.set(x*D,y*D,z*D,'YXZ')),k)}
 ech_(n,s){const b=this.B[n];b&&b.scale.setScalar(s)}
 maj(){this.g.updateMatrixWorld(true)}
 os(n,o=V(),x=0,y=0,z=0){const b=this.B[n]||this.B.root;return o.set(x,y,z).applyMatrix4(b.matrixWorld)}
 /** Amène le bout de la chaîne h → c → f sur la cible (monde) ; pole : vers où pointe l'articulation. main : l'os du bout garde-t-il son orientation du monde ? */
 ik(h,c,f,cible,pole,k=1,bout=null){const H=this.B[h],C=this.B[c],F=this.B[f];H.updateWorldMatrix(true,false);const s=this.ech*this.g.scale.x/this.ech||1,L1=this.R[c].length()*H.getWorldScale(a_).x,L2=(bout||this.R[f]).length()*H.getWorldScale(a_).x;const P=H.getWorldPosition(V()),d=V().subVectors(cible,P);let l=d.length();const M=(L1+L2)*.999;if(l>M){d.multiplyScalar(M/l);l=M}l=Math.max(l,Math.abs(L1-L2)*1.02+1e-4);d.normalize();const a=(L1*L1-L2*L2+l*l)/(2*l),r=Math.sqrt(Math.max(0,L1*L1-a*a)),p=V().copy(pole).addScaledVector(d,-pole.dot(d));if(p.lengthSq()<1e-6)p.set(0,1,0);p.normalize();const K=V().copy(P).addScaledVector(d,a).addScaledVector(p,r),T_=V().copy(P).addScaledVector(d,l);
  const vise=(B,rest,dir,kk)=>{const pw=B.parent.getWorldQuaternion(Q()).invert(),v=dir.clone().applyQuaternion(pw).normalize(),q=q2.setFromUnitVectors(b_.copy(rest).normalize(),v);kk<1?B.quaternion.slerp(q,kk):B.quaternion.copy(q);B.updateWorldMatrix(false,false)};
  vise(H,this.R[c],V().subVectors(K,P),k);const Kr=C.getWorldPosition(V());vise(C,bout||this.R[f],V().subVectors(T_,Kr),k);if(F)F.updateWorldMatrix(false,true)}
 /** L'os prend cette orientation dans le monde (axes : devant z, haut y). */
 orienter(n,z,y,k=1){const B=this.B[n],zz=z.clone().normalize(),x=V().crossVectors(y,zz).normalize(),yy=V().crossVectors(zz,x);m_.makeBasis(x,yy,zz);const q=Q().setFromRotationMatrix(m_).premultiply(B.parent.getWorldQuaternion(Q()).invert());k<1?B.quaternion.slerp(q,k):B.quaternion.copy(q);B.updateWorldMatrix(false,true)}
 /** t : le temps ; k : la force du feu. */
 bruler(t,k=1){const f=.92+.10*Math.sin(t*13)+.06*Math.sin(t*29+1);this.feu[0].color.set('#ff5a10').multiplyScalar(1.15*f*k);this.feu[1].color.set('#ffb02e').multiplyScalar(1.25*f*k)}
}
