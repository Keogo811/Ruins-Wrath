// Arène : sol, plateformes, colonnes destructibles, ruines et colosse au loin.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);let gr=17;const h=()=>(gr=(gr*16807)%2147483647)/2147483647,al=(a,b)=>a+(b-a)*h();
export const RAYON=30;
export function monde(s,fx,caches){
 const gm=new T.DataTexture(new Uint8Array([120,120,190,255]),4,1,T.RedFormat);gm.needsUpdate=true;const mt=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gm,...o}),ob=new T.Object3D();
 const sol=new T.Mesh(new T.PlaneGeometry(600,600),mt('#39424a'));sol.rotation.x=-Math.PI/2;sol.receiveShadow=true;s.add(sol);
 {const N=720,im=new T.InstancedMesh(new T.BoxGeometry(1,.02,1),mt('#454f57'),N);for(let i=0;i<N;i++){const r=Math.sqrt(h())*52,a=al(0,6.283);ob.position.set(Math.cos(a)*r,-.002+(i%3)*.003,Math.sin(a)*r);ob.rotation.set(0,al(0,3),0);ob.scale.set(al(.6,2),1,al(.6,2));ob.updateMatrix();im.setMatrixAt(i,ob.matrix)}im.receiveShadow=true;s.add(im)}
 // plateformes : [x, z, largeur, profondeur, hauteur]
 const B=[[-12,9,6,5,1.0],[-15.5,12,5,5,2.2],[-15,17,6,5,3.5],[13,10,7,4,1.1],[16.5,14.5,5,6,2.5],[12,-12,5,5,1.3],[-13,-13,7,3.4,1.6],[0,20,9,3.4,1.2],[0,23.4,6,3.4,2.6]].map(([x,z,w,d,y])=>({x0:x-w/2,x1:x+w/2,z0:z-d/2,z1:z+d/2,h:y}));
 const mb=mt('#59646c'),mc=mt('#66717a');for(const b of B){const w=b.x1-b.x0,d=b.z1-b.z0,m=new T.Mesh(new T.BoxGeometry(w,b.h,d),mb);m.position.set((b.x0+b.x1)/2,b.h/2,(b.z0+b.z1)/2);const t=new T.Mesh(new T.BoxGeometry(w+.24,.16,d+.24),mc);t.position.set(m.position.x,b.h-.08,m.position.z);for(const q of[m,t]){q.castShadow=q.receiveShadow=true;s.add(q)}}
 // colonnes : tambours empilés, elles se brisent
 const cg=new T.CylinderGeometry(.5,.53,1,12),ch=new T.BoxGeometry(1.35,.28,1.35),C=[];const col=(x,z,n,r=1)=>{const m=mt('#5d6871'),g=new T.Group();for(let i=0;i<n;i++){const q=new T.Mesh(cg,m);q.scale.set(r*(1-.012*i),1.02,r*(1-.012*i));q.position.y=.5+i;q.rotation.y=i*.7;g.add(q)}for(const y of[.1,n+.1]){const q=new T.Mesh(ch,m);q.position.y=y;q.scale.set(r,1,r);g.add(q)}g.traverse(q=>q.castShadow=q.receiveShadow=true);g.position.set(x,0,z);g.rotation.y=al(0,1);s.add(g);C.push({x,z,r:.56*r,h:n+.25,g,m,pv:46,pv0:46,vis:1,ech:r})};
 for(const[x,z,n]of[[-6,-5,5],[6,-6,4],[-7,4,3],[8,3,5],[3,11,4],[-4,13,3],[-19,0,6],[19,-1,6],[-9,-20,5],[8,-21,6],[20,8,4],[-21,7,4],[0,-15,5],[15,-19,4],[-19,-9,5],[9,19,5]])col(x,z,n);
 // enceinte et lointain, fixes
 {const M=[];const add=(g,x,y,z,sx,sy,sz,ry=0,rz=0)=>M.push([g,x,y,z,sx,sy,sz,ry,rz]);for(let i=0;i<40;i++){const a=i/40*6.283,r=RAYON+al(2.2,4.5);add(1,Math.cos(a)*r,al(.2,1.4),Math.sin(a)*r,al(3,5.4),al(1.4,5.4),al(1,2),-a+Math.PI/2+al(-.12,.12),al(-.05,.05))}
  for(let i=0;i<30;i++){const a=al(0,6.283),r=al(38,95);add(0,Math.cos(a)*r,4,Math.sin(a)*r,al(1.4,3.4),al(12,34),al(1.4,3.4),0,al(-.07,.07))}for(let i=0;i<46;i++){const a=al(0,6.283),r=al(36,100);add(1,Math.cos(a)*r,1,Math.sin(a)*r,al(4,14),al(4,20),al(4,10),al(0,3),al(-.1,.1))}
  for(const k of[0,1]){const L=M.filter(m=>m[0]==k),im=new T.InstancedMesh(k?new T.BoxGeometry(1,1,1):new T.CylinderGeometry(.5,.55,1,10),mt('#56626b'),L.length);L.forEach(([,x,y,z,a,b,c,ry,rz],i)=>{ob.position.set(x,y,z);ob.rotation.set(0,ry,rz);ob.scale.set(a,b,c);ob.updateMatrix();im.setMatrixAt(i,ob.matrix)});im.receiveShadow=true;s.add(im)}
  const N=150,im=new T.InstancedMesh(new T.IcosahedronGeometry(1,0),mt('#5a656d'),N);for(let i=0;i<N;i++){const a=al(0,6.283),r=al(5,46),q=al(.06,.34)*(r>30?2:1);ob.position.set(Math.cos(a)*r,.02,Math.sin(a)*r);ob.rotation.set(al(0,3),al(0,3),0);ob.scale.setScalar(q);ob.updateMatrix();im.setMatrixAt(i,ob.matrix)}im.castShadow=im.receiveShadow=true;s.add(im)}
 const v=V(),w=V();
 return{colonnes:C,boites:B,
  /** Hauteur du sol sous un point. */
  sol(x,z,y,r=.25){let m=0;for(const b of B)if(x>b.x0-r&&x<b.x1+r&&z>b.z0-r&&z<b.z1+r&&y>=b.h-.45)m=Math.max(m,b.h);for(const c of C)if(c.pv>0&&y>=c.h-.4&&Math.hypot(x-c.x,z-c.z)<c.r+r*.5)m=Math.max(m,c.h);return m},
  pousser(p,r){for(const b of B)if(p.y<b.h-.45&&p.x>b.x0-r&&p.x<b.x1+r&&p.z>b.z0-r&&p.z<b.z1+r){const d=[p.x-b.x0+r,b.x1+r-p.x,p.z-b.z0+r,b.z1+r-p.z],i=d.indexOf(Math.min(...d));if(i==0)p.x=b.x0-r;else if(i==1)p.x=b.x1+r;else if(i==2)p.z=b.z0-r;else p.z=b.z1+r}
   for(const c of C)if(c.pv>0&&p.y<c.h-.4){const x=p.x-c.x,z=p.z-c.z,l=Math.hypot(x,z)||.01,m=c.r+r;if(l<m){p.x=c.x+x/l*m;p.z=c.z+z/l*m}}const l=Math.hypot(p.x,p.z);if(l>RAYON){p.x*=RAYON/l;p.z*=RAYON/l}},
  frapper(c,d,dir){if(c.pv<=0)return false;c.pv-=d;v.set(c.x,Math.min(1.2,c.h/2),c.z);fx.debris(v,w.set(dir.x*2,1,dir.z*2),8,.03,.09);c.g.rotation.z=dir.x*-.02;c.g.rotation.x=dir.z*.02;if(c.pv>0)return false;c.g.visible=false;for(let y=.4;y<c.h;y+=.5){v.set(c.x,y,c.z);fx.debris(v,w.set(dir.x*(1.5+y*.7),1.2,dir.z*(1.5+y*.7)),6,.06,.23,4,4)}fx.poussiere(v.set(c.x,.1,c.z),12,.6,2.2);c.retour=26;return true},
  /** Estompe les colonnes placées entre la caméra et le combattant ; elles repoussent après un temps. */
  maj(dt,cam,cible,loinDe){caches.length=0;for(const c of C){if(c.pv<=0){c.retour-=dt;if(c.retour<0&&loinDe(c)){c.pv=c.pv0;c.g.visible=true;c.g.scale.y=.01}continue}c.g.scale.y=Math.min(1,c.g.scale.y+dt*1.2);const ax=cam.x,az=cam.z,bx=cible.x-ax,bz=cible.z-az,l2=bx*bx+bz*bz||1,t=Math.max(0,Math.min(1,((c.x-ax)*bx+(c.z-az)*bz)/l2)),d=Math.hypot(ax+bx*t-c.x,az+bz*t-c.z),y=cam.y+(cible.y-cam.y)*t,g=d<c.r+.28&&y<c.h+.3&&t<.97;c.vis+=((g?.0:1)-c.vis)*(1-Math.exp(-14*dt));const f=c.vis<.96;if(f!=!!c.f){c.f=f;c.m.transparent=f;c.m.depthWrite=!f;c.m.needsUpdate=true}c.m.opacity=.22+.78*c.vis;if(f)caches.push(c.g)}}}}
