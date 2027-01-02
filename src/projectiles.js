// Ce qui vole vers le joueur : balles des soldats et blocs lancés par les golems.
import * as T from 'three';import{son}from'./sons.js';import{TON}from'./effets.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),G=20;
export function projectiles(J,s){
 const fx=J.fx,L=[],hd=c=>new T.Color(c).multiplyScalar(10),bm=new T.MeshBasicMaterial({color:hd('#ff5a2a')}),bg=new T.BoxGeometry(.035,.035,1).translate(0,0,-.5);
 const BA=Array.from({length:12},()=>{const o=new T.Mesh(bg,bm);o.visible=false;fx.groupe.add(o);return o});let ib=0;
 // cercle au sol : là où le bloc va tomber
 const CE=Array.from({length:4},()=>{const o=new T.Group(),m=new T.MeshBasicMaterial({color:hd('#ff3a22'),transparent:true,depthWrite:false,side:T.DoubleSide}),a=new T.Mesh(new T.RingGeometry(.94,1,48),m),b=new T.Mesh(new T.RingGeometry(.90,1,48),m);a.rotation.x=b.rotation.x=-Math.PI/2;o.add(a,b);o.visible=false;fx.groupe.add(o);return o});let ic=0;
 return{liste:L,
  /** Balle tirée par k, qui passera par `vers`. */
  balle(k,de,vers,v,e=1){const o=BA[ib++%12],d=vers.clone().sub(de).normalize(),D=de.distanceTo(vers);o.visible=true;// le canon peut dépasser d'un mur : le premier pas part du corps du tireur
   o.e=e;L.push({q:'balle',k,o,p:k.centre().setY(de.y),pre:de.clone(),de:de.clone(),d,v,t:0,T:D/v,vu:false})},
  /** Bloc lancé en cloche, retombe sur `vers` après T secondes. */
  bloc(k,o,vers,T_,r,gros){const de=o.position.clone(),v=V((vers.x-de.x)/T_,(vers.y-de.y)/T_+.5*G*T_,(vers.z-de.z)/T_),c=CE[ic++%4];c.position.set(vers.x,vers.y+.05,vers.z);c.visible=true;c.r=r;L.push({q:'bloc',k,o,p:o.position,v,t:0,T:T_,r,gros,c,w:V(al(-4,4),al(-3,3),al(3,7)),vers:vers.clone()})},
  /** Le joueur a paré : la balle repart, ou le bloc s'ouvre en deux. */
  parer(k,h){for(let i=L.length;i--;){const p=L[i];if(p.k!==k)continue;L.splice(i,1);if(p.q=='balle'){p.o.visible=false}else{p.c.visible=false;s.remove(p.o);const c=h.os('spine01').addScaledVector(h.avant(V()),1.0);for(const g of[1,-1])fx.debris(c.clone().add(V(Math.cos(h.cap)*g*.5,0,-Math.sin(h.cap)*g*.5)),V(Math.cos(h.cap)*g*5,2,-Math.sin(h.cap)*g*5).addScaledVector(h.avant(V()),-3),p.gros?26:14,.06,.26,3,5);fx.poussiere(c,5,.28,2);son('brise')}return p}return null},
  de(k){return L.find(p=>p.k===k)},
  vider(){for(const p of L){p.o.visible=false;if(p.c){p.c.visible=false;s.remove(p.o)}}L.length=0},
  maj(dt){for(let i=L.length;i--;){const p=L[i],h=J.heros;p.t+=dt;
   if(p.q=='balle'){const a=p.p.clone();if(p.pre){p.p.copy(p.pre);p.pre=null}p.p.addScaledVector(p.d,p.v*dt);p.o.position.copy(p.p);p.o.lookAt(p.p.clone().add(p.d));p.o.scale.set(p.o.e,p.o.e,Math.min(2.2,p.t*p.v+.1));let fin=p.t>1.6||p.p.y<0;
    // le décor arrête les balles, et s'use
    const c=J.monde.barre(a,p.p);if(c){fin=true;son('balle',{v:.5});J.part.etincelles(c.p,p.d.clone().negate(),8);p.k.arr=0;if(c.col&&J.monde.frapper(c.col,14,p.d))son('brise')}
    else if(!p.vu){const q=h.pos,x=q.x-a.x,z=q.z-a.z,l=x*p.d.x+z*p.d.z;if(l<=p.v*dt+.25){p.vu=true;const e=Math.abs(x*p.d.z-z*p.d.x),y=a.y+p.d.y*l-q.y,r=J.subir(p.k,{l:e,port:.42,sur:e<.42&&y>-.05&&y<1.75,deg:p.k.degats,recul:.25,dir:p.d});if(r=='touche')fin=true}}
    if(fin){p.o.visible=false;if(p.p.y<0){J.part.etincelles(p.p.setY(.03),V(0,1,0),6);fx.poussiere(p.p,1,.08,.4)}L.splice(i,1)}}
   else{const a=p.p.clone();p.p.addScaledVector(p.v,dt);
    // ce qui tient debout encaisse le bloc : une colonne ou une caisse vole en éclats avec lui, un mur l'arrête
    {const b=p.p.clone().addScaledVector(V().copy(p.v).normalize(),p.gros?.8:p.r>1.5?.55:.2),c=p.t>.04?J.monde.barre(a,b):null;if(c&&c.p.y>.5){p.c.visible=false;s.remove(p.o);L.splice(i,1);p.k.arr=0;p.k.vol=false;const d=V(p.v.x,0,p.v.z).normalize(),g=p.r>1.5;if(c.col)J.monde.frapper(c.col,g?999:24,d);son(g?'geant':'brise',{v:g?.8:.6});for(let y=0;y<(g?3:1);y++)fx.debris(c.p,V(-d.x*2,2.5,-d.z*2),g?12:7,.05,g?.22:.10,3,g?4:1);fx.poussiere(c.p,g?10:3,g?.5:.2,g?2.6:1);J.part.fumee(c.p,g?4:1,g?.4:.15);if(g)J.secouer(.016*Math.max(.2,1-c.p.distanceTo(h.pos)/18));continue}}
    p.v.y-=G*dt;p.o.rotation.x+=p.w.x*dt;p.o.rotation.y+=p.w.y*dt;p.o.rotation.z+=p.w.z*dt;const k=p.t/p.T;p.c.children[0].scale.setScalar(p.r);p.c.children[1].scale.setScalar(p.r*(1+2.2*Math.max(0,1-k)));if(Math.random()<dt*40)fx.debris(p.p,V(0,0,0),1,.02,.06);
    if(p.t>=p.T){const q=p.vers;p.c.visible=false;s.remove(p.o);L.splice(i,1);son(p.gros?'geant':'brise');J.creuser(q.clone(),p.r*(p.gros?.62:.50));fx.onde(q,p.r*2,.5);fx.poussiere(q,14,.55,3.4);J.part.fissure(q,p.r*1.7);p.k.tombe?.(q,J);J.part.fumee(q,5,.5);for(let y=0;y<(p.gros?4:2);y++)fx.debris(V(q.x,q.y+.3+y*.3,q.z),V(p.v.x*.35,4.5,p.v.z*.35),10,.06,.24,3.5,4);J.secouer(.022*Math.max(.25,1-Math.hypot(h.pos.x-q.x,h.pos.z-q.z)/20));
     const l=Math.hypot(h.pos.x-q.x,h.pos.z-q.z);J.subir(p.k,{l,port:p.r,sur:l<p.r&&h.pos.y-q.y<1.6,deg:p.k.degats,recul:1.4,dir:V(h.pos.x-q.x,0,h.pos.z-q.z).normalize()});for(const e of J.ennemis)if(e.vivant&&!e.geant&&!e.scene&&!e.absente&&q.y<1.6&&Math.hypot(e.pos.x-q.x,e.pos.z-q.z)<p.r)e.blesser(40,'torse',[0,1,0],1.5,V(e.pos.x-q.x,0,e.pos.z-q.z).normalize().multiplyScalar(8),J)}}}}}}
