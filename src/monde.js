// Arène : sol, plateformes, pans de mur à courir, colonnes destructibles, ruines et colosse au loin.
import * as T from 'three';import{terrain,cg,ch}from'./terrain.js';import{mergeGeometries}from'three/addons/utils/BufferGeometryUtils.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);let gr=17;const h=()=>(gr=(gr*16807)%2147483647)/2147483647,al=(a,b)=>a+(b-a)*h();
export const RAYON=30;
export function monde(scene,fx,caches){const s=new T.Group();scene.add(s);
 const gm=new T.DataTexture(new Uint8Array([120,120,190,255]),4,1,T.RedFormat);gm.needsUpdate=true;const mt=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gm,...o}),ob=new T.Object3D();
 const sol=new T.Mesh(new T.PlaneGeometry(600,600),mt('#39424a'));sol.rotation.x=-Math.PI/2;sol.receiveShadow=true;s.add(sol);
 {const N=720,im=new T.InstancedMesh(new T.BoxGeometry(1,.02,1),mt('#454f57'),N);for(let i=0;i<N;i++){const r=Math.sqrt(h())*52,a=al(0,6.283);ob.position.set(Math.cos(a)*r,-.002+(i%3)*.003,Math.sin(a)*r);ob.rotation.set(0,al(0,3),0);ob.scale.set(al(.6,2),1,al(.6,2));ob.updateMatrix();im.setMatrixAt(i,ob.matrix)}im.receiveShadow=true;s.add(im)}
 // plateformes : [x, z, largeur, profondeur, hauteur]
 const B=[[-12,9,6,5,1.0],[-15.5,12,5,5,2.2],[-15,17,6,5,3.5],[13,10,7,4,1.1],[16.5,14.5,5,6,2.5],[12,-12,5,5,1.3],[-13,-13,7,3.4,1.6],[0,20,9,3.4,1.2],[0,23.4,6,3.4,2.6]].map(([x,z,w,d,y])=>({x0:x-w/2,x1:x+w/2,z0:z-d/2,z1:z+d/2,h:y}));
 const mb=mt('#59646c'),mc=mt('#66717a');for(const b of B){const w=b.x1-b.x0,d=b.z1-b.z0,m=new T.Mesh(new T.BoxGeometry(w,b.h,d),mb);m.position.set((b.x0+b.x1)/2,b.h/2,(b.z0+b.z1)/2);const t=new T.Mesh(new T.BoxGeometry(w+.24,.16,d+.24),mc);t.position.set(m.position.x,b.h-.08,m.position.z);for(const q of[m,t]){q.castShadow=q.receiveShadow=true;s.add(q)}}
 // colonnes : tambours empilés, elles se brisent
 const C=[];const col=(x,z,n,r=1)=>{const m=mt('#5d6871'),g=new T.Group();for(let i=0;i<n;i++){const q=new T.Mesh(cg,m);q.scale.set(r*(1-.012*i),1.02,r*(1-.012*i));q.position.y=.5+i;q.rotation.y=i*.7;g.add(q)}for(const y of[.1,n+.1]){const q=new T.Mesh(ch,m);q.position.y=y;q.scale.set(r,1,r);g.add(q)}g.traverse(q=>q.castShadow=q.receiveShadow=true);g.position.set(x,0,z);g.rotation.y=al(0,1);s.add(g);C.push({x,z,r:.56*r,h:n+.25,g,m,pv:46,pv0:46,vis:1,ech:r})};
 for(const[x,z,n]of[[-6,-5,5],[6,-6,4],[-7,4,3],[8,3,5],[3,11,4],[-4,13,3],[-19,0,6],[19,-1,6],[-9,-20,5],[8,-21,6],[20,8,4],[-21,7,4],[0,-15,5],[15,-19,4],[-19,-9,5],[9,19,5]])col(x,z,n);
 // enceinte et lointain, fixes
 {const M=[];const add=(g,x,y,z,sx,sy,sz,ry=0,rz=0)=>M.push([g,x,y,z,sx,sy,sz,ry,rz]);for(let i=0;i<40;i++){const a=i/40*6.283,r=RAYON+al(2.2,4.5);add(1,Math.cos(a)*r,al(.2,1.4),Math.sin(a)*r,al(3,5.4),al(1.4,5.4),al(1,2),-a+Math.PI/2+al(-.12,.12),al(-.05,.05))}
  for(let i=0;i<30;i++){const a=al(0,6.283),r=al(38,95);add(0,Math.cos(a)*r,4,Math.sin(a)*r,al(1.4,3.4),al(12,34),al(1.4,3.4),0,al(-.07,.07))}for(let i=0;i<46;i++){const a=al(0,6.283),r=al(36,100);add(1,Math.cos(a)*r,1,Math.sin(a)*r,al(4,14),al(4,20),al(4,10),al(0,3),al(-.1,.1))}
  for(const k of[0,1]){const L=M.filter(m=>m[0]==k),im=new T.InstancedMesh(k?new T.BoxGeometry(1,1,1):new T.CylinderGeometry(.5,.55,1,10),mt('#56626b'),L.length);L.forEach(([,x,y,z,a,b,c,ry,rz],i)=>{ob.position.set(x,y,z);ob.rotation.set(0,ry,rz);ob.scale.set(a,b,c);ob.updateMatrix();im.setMatrixAt(i,ob.matrix)});im.receiveShadow=true;s.add(im)}
  const N=150,im=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),mt('#5a656d'),N);for(let i=0;i<N;i++){const a=al(0,6.283),r=al(5,46),q=al(.06,.34)*(r>30?2:1);ob.position.set(Math.cos(a)*r,.02,Math.sin(a)*r);ob.rotation.set(al(0,3),al(0,3),0);ob.scale.setScalar(q);ob.updateMatrix();im.setMatrixAt(i,ob.matrix)}im.castShadow=im.receiveShadow=true;s.add(im)}
 // pans de mur : [x, z, largeur, profondeur, hauteur]. On court dessus, on saute de l'un à l'autre, on marche au sommet.
 const MU=[];for(const[x,z,w,d,y]of[[23,0,.9,13,4.6],[27,0,.9,10,5.4],[-24.6,-2,.9,14,4.8],[-1,-25.2,14,.9,5.2],[-1,-20.9,8,.9,4.2],[11.2,-3.5,.9,8.5,4.2],[-12,-4.6,.9,8.6,4.4],[0,27.3,11,.9,5.0]]){const o={x0:x-w/2,x1:x+w/2,z0:z-d/2,z1:z+d/2,h:y,mur:true,vis:1,pv:70},long=w>d,L=Math.max(w,d),G=[],bloc=(s,py,q,a,b,c,t)=>{const g=new T.BoxGeometry(long?a:c,b,long?c:a);g.translate(x+(long?s:q),py,z+(long?q:s));const n=g.attributes.position.count,k=new Float32Array(n*3).fill(t);g.setAttribute('color',new T.BufferAttribute(k,3));G.push(g)};
  bloc(0,y/2-.03,0,L,y-.06,.9,.92);bloc(0,.22,0,L+.16,.44,1.10,1.06);bloc(0,y-.09,0,L+.10,.18,1.02,1.12);
  const n=Math.round(L/2.6);for(let i=0;i<=n;i++){const s=-L/2+.25+(L-.5)*i/n;bloc(s,y*.5,0,.42,y-.12,1.00,1.04)}for(let i=0;i<L*3.2;i++){const s=al(-L/2+.5,L/2-.5),a=al(.5,1.1);bloc(s,al(.7,y-.5),0,a,al(.22,.36),.9+al(.03,.07),al(.78,1.0))}
  const m=mt('#66717a',{vertexColors:true}),g=new T.Mesh(mergeGeometries(G),m);g.castShadow=g.receiveShadow=true;s.add(g);o.g=g;o.m=m;MU.push(o);B.push(o)}
 const limite={hors:(x,z,m=0)=>Math.hypot(x,z)>RAYON-m,serrer(p){const l=Math.hypot(p.x,p.z);if(l>RAYON){p.x*=RAYON/l;p.z*=RAYON/l}}};
 return Object.assign(terrain({s,fx,caches,B,C,MU,limite,mt}),{groupe:s,arene:true})}
