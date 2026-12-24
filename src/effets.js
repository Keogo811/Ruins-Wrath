// Effets d'impact : étoiles, ondes, éclats de pierre, poussière, traînées de lame, tirs, silhouettes d'esquive.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),HD=c=>new T.Color(c).multiplyScalar(10);
export const TON={brother:['#f2f2f2','#c0181c'],kitsune:['#ffffff','#e01e2c'],cuman:['#fff6df','#e0a030'],pierre:['#ffffff','#ffd27a']};
export function effets(s,cam){
 const fx=new T.Group();s.add(fx);const mb=(c,o={})=>new T.MeshBasicMaterial({color:HD(c),side:T.DoubleSide,transparent:true,depthWrite:false,...o});
 const etoile=(n,a,b)=>{const p=[];for(let i=0;i<n*2;i++){const t=i/(n*2)*Math.PI*2,q=i%2?b*al(.7,1.3):a*al(.55,1.15);p.push(new T.Vector2(Math.cos(t)*q,Math.sin(t)*q))}return new T.ShapeGeometry(new T.Shape(p))};
 const EC=Array.from({length:12},()=>{const g=new T.Group();g.add(new T.Mesh(etoile(9,1,.22),mb('#fff')),new T.Mesh(etoile(8,.62,.16),mb('#fff')));g.children[1].position.z=.01;g.visible=false;g.t=9;fx.add(g);return g});let ie=0;
 const ON=Array.from({length:5},()=>{const o=new T.Mesh(new T.RingGeometry(.93,1,56),mb('#fff'));o.rotation.x=-Math.PI/2;o.visible=false;o.t=9;fx.add(o);return o});let io=0;
 const TI=Array.from({length:8},()=>{const o=new T.Mesh(new T.BoxGeometry(.016,.016,1),mb('#fff'));o.visible=false;o.t=9;fx.add(o);return o});let it=0;
 const pg=new T.CircleGeometry(1,9),PO=Array.from({length:60},()=>{const m=new T.Mesh(pg,mb('#cdbfb1'));m.visible=false;m.t=9;m.v=V();fx.add(m);return m});let ip=0;
 const TR=Array.from({length:3},()=>{const m=new T.Mesh(new T.PlaneGeometry(1,1),mb('#fff'));m.visible=false;m.t=9;fx.add(m);return m});let itr=0;
 const gm=new T.DataTexture(new Uint8Array([120,120,190,255]),4,1,T.RedFormat);gm.needsUpdate=true;
 const NE=620,ecl=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),new T.MeshToonMaterial({color:'#8d8778',gradientMap:gm}),NE),EP=Array.from({length:NE},()=>({p:V(),v:V(),r:V(),a:V(),s:0,vie:0}));ecl.frustumCulled=false;ecl.castShadow=true;s.add(ecl);let ii=0;const ob=new T.Object3D();ob.scale.setScalar(0);ob.updateMatrix();EP.forEach((_,i)=>ecl.setMatrixAt(i,ob.matrix));
 const vv=V();
 const o={groupe:fx,
  eclat(p,g,ton,d=.13){const e=EC[ie++%12];e.position.copy(p);e.t=0;e.d=d;e.g=g;e.children[0].material.color.copy(HD(ton[1]));e.children[1].material.color.copy(HD(ton[0]));e.rot=al(0,6)},
  onde(p,g=2.6,d=.45){const e=ON[io++%5];e.position.copy(p);e.position.y+=.04;e.t=0;e.g=g;e.d=d},
  tir(a,b){const e=TI[it++%8],l=a.distanceTo(b);e.position.copy(a).lerp(b,.5);e.scale.set(1,1,l);e.lookAt(b);e.t=0},
  trait(p,l=6){const e=TR[itr++%3];e.position.copy(p);e.t=0;e.l=l;e.rot=al(-.5,.5)},
  poussiere(p,n,g=.2,v=1){for(let i=0;i<n;i++){const m=PO[ip++%60];m.position.copy(p).add(V(al(-.3,.3)*v,.05,al(-.3,.3)*v));m.t=0;m.g=g*al(.6,1.4);const a=al(0,6.28);m.v.set(Math.cos(a)*v,al(.2,.8),Math.sin(a)*v)}},
  debris(p,v,n,a,b,vie=1.6,e=1){for(let i=0;i<n;i++){const q=EP[ii++%NE];q.p.copy(p).add(V(al(-.09,.09)*e,al(-.09,.09)*e,al(-.09,.09)*e));q.v.copy(v).multiplyScalar(al(.4,1.3)).add(V(al(-1.4,1.4),al(-.2,2.4),al(-1.4,1.4)));q.r.set(al(-9,9),al(-9,9),al(-9,9));q.s=al(a,b);q.vie=vie+Math.random()}},
  /** Fait éclater un corps de pierre à partir de sa surface réelle. */
  briser(X,centre,n,ech,elan){const M=[];X.updateMatrixWorld(true);X.traverse(q=>q.isSkinnedMesh&&M.push(q));for(let i=0;i<n;i++){const m=M[i%M.length],c=m.geometry.attributes.position.count;m.getVertexPosition(Math.floor(Math.random()*c),vv);vv.applyMatrix4(m.matrixWorld);const q=EP[ii++%NE];q.p.copy(vv);q.v.copy(vv).sub(centre).multiplyScalar(al(1.5,4)/Math.sqrt(ech)).add(V(elan.x*al(0,1),al(.6,3.6),elan.z*al(0,1)));q.r.set(al(-8,8),al(-8,8),al(-8,8));q.s=al(.018,.066)*ech*(ech>1?.8:1);q.vie=al(3,6)}},
  maj(dt,dj){for(const e of EC){e.t+=dt;const k=e.t/(e.d||.13);e.visible=k<1;if(!e.visible)continue;e.scale.setScalar(e.g*Math.min(1,e.position.distanceTo(cam.position)/3.4)*(.55+.6*k)*(k>.6?1-(k-.6)*1.8:1));e.quaternion.copy(cam.quaternion);e.rotateZ(e.rot)}
   for(const e of ON){e.t+=dt;const k=e.t/(e.d||.45);e.visible=k<1;if(e.visible){e.scale.setScalar(.3+e.g*(1-(1-k)**3));e.material.opacity=1-k}}
   for(const e of TI){e.t+=dt;e.visible=e.t<.05}for(const e of TR){e.t+=dt;e.visible=e.t<.18;if(e.visible){e.quaternion.copy(cam.quaternion);e.rotateZ(e.rot);e.scale.set(e.l,.06*(1-e.t/.18)+.004,1)}}
   for(const m of PO){m.t+=dt;m.visible=m.t<.6;if(m.visible){m.position.addScaledVector(m.v,dt);m.v.multiplyScalar(Math.exp(-3*dt));m.quaternion.copy(cam.quaternion);const k=m.t/.6;m.scale.setScalar(m.g*(k<.25?k*4:1.1-k))}}
   EP.forEach((q,i)=>{if(q.vie<=0&&!q.vu)return;q.vu=q.vie>0;if(q.vu){q.vie-=dj;q.v.y-=11*dj;q.p.addScaledVector(q.v,dj);q.a.addScaledVector(q.r,dj);if(q.p.y<q.s*.6){q.p.y=q.s*.6;q.v.y*=-.28;q.v.x*=.6;q.v.z*=.6;q.r.multiplyScalar(.5)}}ob.position.copy(q.p);ob.rotation.set(q.a.x,q.a.y,q.a.z);const t=q.vie>0?q.s*Math.min(1,q.vie*3):0;ob.scale.set(t*(1+.5*Math.sin(i*7)),t*(.75+.3*Math.sin(i*3)),t*(1+.45*Math.sin(i*5)));ob.updateMatrix();ecl.setMatrixAt(i,ob.matrix)});ecl.instanceMatrix.needsUpdate=true}};
 return o}
/** Traînée derrière la lame : deux rubans, blanc sur couleur. */
export class Trainee{constructor(fx,ton){const NT=26,g=()=>{const q=new T.BufferGeometry(),I=[];q.setAttribute('position',new T.BufferAttribute(new Float32Array(NT*6),3));for(let i=0;i<NT-1;i++)I.push(i*2,i*2+1,i*2+2,i*2+1,i*2+3,i*2+2);q.setIndex(I);return q},m=c=>new T.Mesh(g(),new T.MeshBasicMaterial({color:HD(c),side:T.DoubleSide,transparent:true,depthWrite:false}));this.a=m('#ffffff');this.b=m(ton[1]);this.b.renderOrder=1;this.a.renderOrder=2;this.a.frustumCulled=this.b.frustumCulled=false;fx.add(this.b,this.a);this.h=[];this.NT=NT}
 maj(l,actif,dt){const H=this.h;if(dt>0&&l){const v=H.length?l[1].distanceTo(H[0].b)/dt:0;H.unshift({a:l[0],b:l[1],v:actif?v:0});if(H.length>9)H.pop()}const on=H.length>3&&Math.max(...H.slice(0,7).map(h=>h.v))>7;this.a.visible=this.b.visible=on;if(!on)return;const M=H.findIndex(h=>h.v<4),L=H.slice(0,Math.max(2,M<0?H.length:M+1)),cA=new T.CatmullRomCurve3(L.map(h=>h.a)),cB=new T.CatmullRomCurve3(L.map(h=>h.b)),p=this.a.geometry.attributes.position,q=this.b.geometry.attributes.position;
  for(let i=0;i<this.NT;i++){const k=i/(this.NT-1),a=cA.getPoint(k),b=cB.getPoint(k),lg=a.distanceTo(b),f=Math.sin(Math.PI*(1-k)**.7)*.75+(1-k)*.25,m=b.clone().lerp(a,Math.min(.8,.17/lg)*f),n=b.clone().lerp(a,Math.min(.95,.30/lg)*f);p.array.set([m.x,m.y,m.z,b.x,b.y,b.z],i*6);q.array.set([n.x,n.y,n.z,b.x,b.y,b.z],i*6)}p.needsUpdate=q.needsUpdate=true}}
