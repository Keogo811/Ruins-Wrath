// Base commune : un corps animé placé dans le monde, avec fondus entre les poses.
import * as T from 'three';import{Corps}from'./corps.js';import{mix,lisse}from'./poses.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);
export const angle=(a,b)=>{let d=(b-a)%(2*Math.PI);if(d>Math.PI)d-=2*Math.PI;if(d<-Math.PI)d+=2*Math.PI;return d};
export class Acteur{
 constructor(X,infos,nom,ech=1){this.corps=new Corps(X,structuredClone(infos),nom);this.nom=nom;this.g=new T.Group();this.piv=new T.Group();this.int=new T.Group();this.g.add(this.piv);this.piv.add(this.int);this.int.add(X);this.hh=this.corps.R.root.y;this.piv.position.y=this.hh;this.int.position.y=-this.hh;this.ech=ech;this.g.scale.setScalar(ech);
  this.pos=V();this.vit=V();this.cap=0;this.mode='';this.fk=1;this.fd=.15;this.der=null;this.M=new T.Matrix4();this.M0=null;this.maj3d()}
 get U(){return this.corps.U*this.ech}
 maj3d(){this.g.position.copy(this.pos);this.g.rotation.y=this.cap;this.g.updateMatrixWorld(true)}
 /** Change d'état avec un fondu depuis la dernière pose affichée. */
 passer(m,d=.15){if(this.mode==m)return;this.mode=m;this.de=this.der;this.fk=0;this.fd=d}
 afficher(p,dt){if(this.fk<1&&this.de){this.fk=Math.min(1,this.fk+dt/this.fd);p=mix(this.de,p,lisse(this.fk))}this.der=p;this.maj3d();
  // inertie des cheveux et des tissus : ils ressentent une partie du déplacement réel
  const N=this.int.matrixWorld;if(this.M0&&dt>0&&this.corps.ch.length){const K=N.clone().invert().multiply(this.M0),q=V();for(const c of this.corps.ch)if(c.p)for(const v of c.p){q.copy(v).applyMatrix4(K).sub(v);const l=q.length();v.addScaledVector(q,.42*Math.min(1,.12/(l+1e-6)))}}this.M0=N.clone();
  const n=Math.max(1,Math.min(3,Math.round(dt/.0125)));if(dt>0)for(let i=0;i<n;i++)this.corps.poser(p,dt/n);else this.corps.poser(p,0)}
 os(k,o=V()){return o.copy(this.corps.os(k)).applyMatrix4(this.int.matrixWorld)}
 lame(){const l=this.corps.lame();return l&&l.map(v=>v.applyMatrix4(this.int.matrixWorld))}
 lame2(){const l=this.corps.lame2?.();return l&&l.map(v=>v.applyMatrix4(this.int.matrixWorld))}
 canon(){const c=this.corps.canon();return c&&{p:c.p.applyMatrix4(this.int.matrixWorld),d:c.d.transformDirection(this.int.matrixWorld),arme:c.arme}}
 avant(o=V()){return o.set(Math.sin(this.cap),0,Math.cos(this.cap))}
 tourner(a,v,dt){const d=angle(this.cap,a);this.cap+=d*(1-Math.exp(-v*dt))}
}
