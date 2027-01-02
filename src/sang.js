// Le sang des duels. La gerbe est du liquide simulé d'avance (atelier/sang) : des filets qui s'étirent, se pincent et se brisent en fines gouttes.
// Autour, de vraies gouttelettes en trois dimensions, et sur le sol et les murs les éclaboussures orientées qu'elles y laissent.
// Les statues n'en ont pas ; ces effets ne servent qu'entre combattants.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),HAUT=V(0,1,0),X=V(1,0,0),Z=V(0,0,1);
/** Des carrés dessinés en un lot, chacun avec sa case de la planche : q = (case, case suivante, mélange, opacité). */
function carres(url,cols,rangs,n,geo,o={}){const t=new T.TextureLoader().load(new URL(url,import.meta.url).href);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;
 const m=new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,side:T.DoubleSide,color:new T.Color(1.45,1.2,1.2),...o});
 m.onBeforeCompile=s=>{s.vertexShader='attribute vec4 q;varying vec4 vq;\n'+s.vertexShader.replace('#include <uv_vertex>','#include <uv_vertex>\nvq=q;');
  s.fragmentShader='varying vec4 vq;\nvec2 ca(float c,vec2 u){return vec2((mod(c+.5,'+cols+'.)-.5+u.x)/'+cols+'.,1.-(floor((c+.5)/'+cols+'.)+1.-u.y)/'+rangs+'.);}\n'+s.fragmentShader.replace('#include <map_fragment>','vec2 u=clamp(vMapUv,.006,.994);vec4 A=texture2D(map,ca(vq.x,u)),B=texture2D(map,ca(vq.y,u));float al=mix(A.a,B.a,vq.z);vec3 co=mix(A.rgb*A.a,B.rgb*B.a,vq.z)/max(al,.004);diffuseColor=vec4(diffuse*co,min(1.,al*1.9)*vq.w);if(diffuseColor.a<.02)discard;')};
 m.customProgramCacheKey=()=>'carres'+cols+rangs;const i=new T.InstancedMesh(geo,m,n),q=new T.InstancedBufferAttribute(new Float32Array(n*4),4);q.setUsage(T.DynamicDrawUsage);geo.setAttribute('q',q);i.frustumCulled=false;i.q_=q;return i}
export function sang(J,fx,cam){
 const ng=520,nt=110,ns=22,M=new T.Matrix4(),Q=new T.Quaternion(),S=V(),u=V(),w=V(),c=new T.Color(),TONS=['#b80e1a','#cf1420','#950a14'],
  nul=(o,n)=>{M.makeScale(0,0,0);for(let i=0;i<n;i++)o.setMatrixAt(i,M);o.frustumCulled=false;o.instanceMatrix.needsUpdate=true;return o};
 // gouttelettes : quelques millimètres, étirées par leur vitesse
 const gg=new T.SphereGeometry(1,5,4),go=nul(new T.InstancedMesh(gg,new T.MeshBasicMaterial({color:'#ffffff',transparent:true,depthWrite:false}),ng),ng),G=Array.from({length:ng},()=>({p:V(),v:V(),e:.004,t:9,o:0}));for(let i=0;i<ng;i++)go.setColorAt(i,c.set(TONS[i%3]));let ig=0,vives=0;
 // gerbes : origine à 12 % du bord gauche de la case
 const ge=nul(carres('../modeles/gerbe.webp',12,4,ns,new T.PlaneGeometry(1,1).translate(.38,0,0)),ns),E=Array.from({length:ns},()=>({t:9,p:V(),d:V()}));let ie=0;ge.renderOrder=6;ge.userData.repere='axe';ge.geometry.setAttribute('dv',new T.InstancedBufferAttribute(new Float32Array(ns*4),4));
 // éclaboussures au sol et aux murs : 0-3 projetées, 4-5 tombées, 6-7 flaques
 const ta=nul(carres('../modeles/tache.webp',4,2,nt,new T.PlaneGeometry(1,1).rotateX(-Math.PI/2),{polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,color:new T.Color(1.15,1,1)}),nt),A=Array.from({length:nt},()=>({t:99,p:V(),q:new T.Quaternion(),g:0,w:null}));let it=0;
 fx.add(go,ge,ta);const JE=[],PL=[]; // jets qui durent, taches à venir
 /** Une tache ; `d` : le sens de la projection, sinon elle est simplement tombée. */
 const tacher=(p,n,g,m=null,d=null,k=null)=>{const i=it++%nt,o=A[i];o.t=0;o.w=m;o.p.copy(p).addScaledVector(n,.018+.00025*i);o.q.setFromUnitVectors(HAUT,n);
  if(d){u.copy(d).addScaledVector(n,-d.dot(n));if(u.lengthSq()>.001){w.copy(X).applyQuaternion(o.q);u.normalize();const a=Math.atan2(V().crossVectors(w,u).dot(n),w.dot(u));o.q.premultiply(Q.setFromAxisAngle(n,a));o.p.addScaledVector(u,g*.30)}}else o.q.multiply(Q.setFromAxisAngle(HAUT,al(0,6.283)));
  o.c=k??(d?Math.random()*4|0:4+Math.random()*2|0);o.g=g;o.k=o.c>5?1:al(.75,1)};
 const sol=(x,z,y)=>J.monde?.sol(x,z,y)??0;
 /** Une projection sur le sol, si la place est plate. */
 const auSol=(x,z,y,g,d,k)=>{const h=sol(x,z,y);if(h<-1)return;const r=g*.4;for(const[a,b]of[[r,0],[-r,0],[0,r],[0,-r]])if(Math.abs(sol(x+a,z+b,y)-h)>.05){if(g>.3)auSol(x,z,y,g*.5,d,k);return}tacher(V(x,h,z),HAUT,g,null,d,k)};
 const gouttes=(p,d,n,g,ec=1)=>{for(let k=0;k<n;k++){const i=ig++%ng,q=G[i];q.p.copy(p).add(u.set(al(-.05,.05),al(-.05,.05),al(-.05,.05)));const f=Math.random();q.v.copy(d).multiplyScalar((1.2+7.5*f*f)*(.55+.45*g)).add(u.set(al(-1.3,1.3)*ec,al(-.8,1.9)*ec,al(-1.3,1.3)*ec));q.e=.0026+.0036*Math.random()**2+(Math.random()<.04?.0022:0);q.t=0;q.o=1;go.setColorAt(i,c.set(TONS[Math.random()*3|0]))}go.instanceColor.needsUpdate=true;vives=2.5};
 const gerbe=(p,d,g,v)=>{const e=E[ie++%ns];e.p.copy(p);e.d.copy(d);e.g=Math.min(g,1.55);e.v=v;e.t=0;e.f=Math.random()<.5?1:-1;e.dur=.30+.12*g};
 const S_={
  /** p : la plaie ; d : où il part ; g : force. */
  gicler(p,d,g=1,o={}){const n=d.clone();if(n.lengthSq()<.01)n.set(0,1,0);n.normalize();
   if(!o.sec){const v=o.pointe?2:Math.random()*2|0;gerbe(p,n,(.95+.75*g)*al(.9,1.1),v);if(g>.55)gerbe(p,V(n.x+al(-.35,.35),n.y+al(-.15,.45),n.z+al(-.35,.35)).normalize(),(.75+.60*g)*al(.85,1.1),Math.random()<.5?1:0);if(g>1.15)gerbe(p,V(n.x*.4,n.y+.5,n.z*.4).normalize(),.85+.50*g,3)}
   gouttes(p,n,Math.round((o.sec?6:26)+34*g),g);const mo=J.monde;if(!mo||o.sec)return;
   // ce qui part retombe un peu plus loin, dans le même sens
   for(let k=0;k<(g>.9?2:1);k++)PL.push({t:.20+.10*k,f:()=>{const l=al(.25,.75)*(.6+.7*g)+k*.35;auSol(p.x+n.x*l+al(-.15,.15),p.z+n.z*l+al(-.15,.15),p.y+.1,al(.75,1.15)*(.65+.55*g),n)}});
   if(g>.6){u.copy(n).setY(n.y*.3).normalize();const D=u.clone(),b=mo.barre(p,p.clone().addScaledVector(D,2.6));if(b&&!b.col){const m=mo.mur(b.p.clone().addScaledVector(D,-.25),.8);if(m){const q=b.p.clone();PL.push({t:.09,f:()=>{tacher(q,m.n,al(.7,1.1)*(.6+.4*g),m.o,V(D.x,D.y+al(-.5,.6),D.z));tacher(q.clone().add(V(0,al(-.2,.2),0)),m.n,al(.6,.9)*g,m.o)}})}}}},
  /** Un jet qui suit la plaie pendant d secondes. */
  jet(f,d,dir,g=1){if(JE.length<5)JE.push({f,t:0,d,dir,g,n:0,b:0,s:0})},
  tacher(p,n,g,m){tacher(p,n,Math.max(.12,g*2.2),m)},
  /** La flaque qui s'étend sous un corps. */
  mare(p,g=.9){const h=sol(p.x,p.z,p.y+.3);if(h>-1){tacher(V(p.x,h,p.z),HAUT,g,null,null,6+Math.random()*2|0);A[(it-1)%nt].lent=1}},
  vider(){for(const q of G)q.o=0;for(const o of A)o.t=99;for(const e of E)e.t=9;JE.length=PL.length=0;nul(go,ng);nul(ta,nt);nul(ge,ns)},
  maj(dt){for(let i=PL.length;i--;)if((PL[i].t-=dt)<0){const f=PL[i].f;PL.splice(i,1);f()}
   for(let i=JE.length;i--;){const j=JE[i],k=1-j.t/j.d,pu=.55+.45*Math.sin(j.t*17)**2;j.t+=dt;j.n+=dt*190*j.g*k*pu;const m=Math.min(14,j.n|0);if(m>0){j.n-=m;gouttes(j.f(),j.dir(),m,j.g*(1-.5*(1-k)),.55)}
     if((j.b-=dt)<0&&k>.15){j.b=al(.075,.12);gerbe(j.f(),j.dir().clone().normalize(),(.60+.55*j.g)*(.5+.5*k),2)}if((j.s-=dt)<0){j.s=.22;const p=j.f(),d=j.dir();PL.push({t:.3,f:()=>auSol(p.x+d.x*.5+al(-.3,.3),p.z+d.z*.5+al(-.3,.3),p.y+.1,al(.35,.7),Math.random()<.6?d:null)})}if(j.t>=j.d)JE.splice(i,1)}
   if(vives>0){vives-=dt;for(let i=0;i<ng;i++){const q=G[i];if(!q.o)continue;q.t+=dt;/* l'air freine d'abord les plus fines */const fr=Math.exp(-dt*(.010/q.e));q.v.multiplyScalar(fr);q.v.y-=12*dt;q.p.addScaledVector(q.v,dt);const so=q.v.y<0?sol(q.p.x,q.p.z,q.p.y+.25):-9;if(q.p.y<=so+.01||q.t>1.8){if(q.t<=1.8&&so>-1&&Math.random()<.035)tacher(w.set(q.p.x,so,q.p.z),HAUT,al(.16,.34));q.o=0;M.makeScale(0,0,0);go.setMatrixAt(i,M);continue}const v=q.v.length(),e=q.e*Math.min(1,q.p.distanceTo(cam.position)/4);u.copy(q.v).normalize();M.compose(q.p,Q.setFromUnitVectors(Z,u),S.set(e,e,e*(1+Math.min(7,v*1.1))));go.setMatrixAt(i,M)}go.instanceMatrix.needsUpdate=true}
   const qa=ta.q_,qe=ge.q_,dv=ge.geometry.attributes.dv;let bt=0;
   for(let i=0;i<nt;i++){const o=A[i];if(o.t>24)continue;o.t+=dt;const v=o.t<24&&!(o.w&&(o.w.h<0||o.w.pv<=0||(o.w.vis??1)<.9)),k=o.lent?o.g*(1-.85*Math.exp(-o.t*1.1)):o.g*Math.min(1,.55+o.t/.06);if(o.t>=24)o.lent=0;M.compose(o.p,o.q,v?S.set(k,1,k*o.k):S.setScalar(0));ta.setMatrixAt(i,M);qa.setXYZW(i,o.c,o.c,0,.94*Math.min(1,(24-o.t)/3));bt=1}if(bt)ta.instanceMatrix.needsUpdate=qa.needsUpdate=true;
   bt=0;for(let i=0;i<ns;i++){const e=E[i];if(e.t>2)continue;e.t+=dt;bt=1;const k=e.t/e.dur;if(k>=1){e.t=9;M.makeScale(0,0,0);ge.setMatrixAt(i,M);continue}
     const f=V().subVectors(cam.position,e.p),l=f.length();f.divideScalar(l||1);const x=e.d.clone().addScaledVector(f,-e.d.dot(f)*.85);if(x.lengthSq()<.05)x.set(0,1,0).addScaledVector(f,-f.y);const lo=Math.min(1,.45+.55*x.length());x.normalize();const y=V().crossVectors(f,x).normalize(),z=V().crossVectors(x,y);/* la chute, dessinée vers le bas de la planche, doit rester vers le bas du monde */const s=y.y>=0?1:-1;M.makeBasis(x,y,z);Q.setFromRotationMatrix(M);M.compose(w.copy(e.p).addScaledVector(f,Math.min(.16,l*.1)),Q,S.set(e.g*lo,e.g*s,1));ge.setMatrixAt(i,M);dv.setXYZW(i,e.d.x,e.d.y,e.d.z,e.g);
     const im=Math.min(10.999,(1-(1-k)**1.5)*11.4),b=im|0;qe.setXYZW(i,e.v*12+b,e.v*12+b+1,im-b,Math.min(1,(1-k)*5))}if(bt)ge.instanceMatrix.needsUpdate=qe.needsUpdate=dv.needsUpdate=true}};return S_}
