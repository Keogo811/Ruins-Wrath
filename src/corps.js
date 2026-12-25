// Corps animé : cinématique inverse des bras et des jambes, appuis au sol, inertie des tissus et des cheveux.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),D=Math.PI/180,Y=V(0,1,0);
const eul=(a)=>new T.Quaternion().setFromEuler(new T.Euler(a[0]*D,a[1]*D,a[2]*D,'YXZ'));
const entre=(a,b)=>new T.Quaternion().setFromUnitVectors(a.clone().normalize(),b.clone().normalize());
const base=(d,u)=>{d=d.clone().normalize();u=u.clone().addScaledVector(d,-u.dot(d)).normalize();return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(d,u,V().crossVectors(d,u)))};
const baseL=(d,u)=>{u=u.clone().normalize();d=d.clone().addScaledVector(u,-d.dot(u));if(d.length()<.02)d.set(0,.01,.02).addScaledVector(u,-u.y*.01-u.z*.02);d.normalize();return new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(d,u,V().crossVectors(d,u)))};
const DOIGTS=[[62,78,52],[62,78,52]],GACH=[[14,30,22],[62,78,52]];
export class Corps{
 constructor(X,infos,nom){this.X=X;this.nom=nom;const B=this.B={},R=this.R={};X.updateMatrixWorld(true);X.traverse(o=>{if(o.isBone||o.name=='root')B[o.name]=o});for(const k in B)R[k]=B[k].getWorldPosition(V());
  this.par={};for(const k in B)this.par[k]=B[B[k].parent.name]?B[k].parent.name:null;this.ordre=[];const f=k=>{this.ordre.push(k);for(const j in B)if(this.par[j]==k)f(j)};f('root');
  this.H=infos.hand;this.pts=infos.pts||{};this.U=R.upperleg01_L.distanceTo(R.lowerleg01_L)+R.lowerleg01_L.distanceTo(R.foot_L);this.A=R.upperarm01_L.distanceTo(R.lowerarm01_L)+R.lowerarm01_L.distanceTo(R.wrist_L);
  this.cheville=R.foot_L.y;this.pied=nom=='kitsune'?.115:.155;this.hb={};for(const e of'LR'){const h=this.H[e];this.hb[e]=base(V(...h.d),V(...h.up)).invert();h.ax=V(...h.d).cross(V(...h.n)).normalize()}
  this.W={};this.P={};for(const k in B){this.W[k]=new T.Quaternion();this.P[k]=V()}
  this.ch=[];const C=(os,fin,o)=>{if(B[os[0]])this.ch.push(new Chaine(this,os,fin,o))};
  C(['chev1','chev2','chev3','chev4','chev5'],V(0,-.2,-.01),{k:46,am:6.6,g:13,r:.02,tete:1});C(B.cape3?['cape1','cape2','cape3']:['cape1','cape2'],V(0,-.42,-.05),{k:32,am:5,g:10,r:.05,bras:1});for(const s of['capg','capd'])C([s+'1',s+'2',s+'3'],V(0,-.42,-.05),{k:26,am:4.2,g:9,r:.10,jambes:1});C(['crin1','crin2'],V(-.03,-.2,-.04),{k:34,am:6,g:11,r:0});C(['robe1','robe2'],V(0,-.32,-.05),{k:42,am:6,g:11,r:.085,jambes:1});
  this.lameE=nom=='brother'?'L':'R';this.ar={L:{},R:{}};this.pli={L:0,R:0};this.mes={};this.sol={L:{s:0,r:0},R:{s:0,r:0}};this.coude={};for(const e of'LR'){const a=R['upperarm01_'+e],f=R['lowerarm01_'+e],w=R['wrist_'+e],u=w.clone().sub(a).normalize(),k=f.clone().sub(a);k.addScaledVector(u,-k.dot(u));this.coude[e]=k.length()>.004?k.normalize():V(0,0,-1)}this.membres();this.rx={t:V(),tv:V(),h:V(),hv:V(),c:V(),cv:V()}}
 /** Os de torsion : la peau du bras et de l'avant-bras vrille progressivement au lieu de casser au joint. */
 membres(){const R=this.R,B=this.B;this.vr={};const def=[];for(const e of'LR')for(const[k,n]of[['upperarm01_'+e,'lowerarm01_'+e],['lowerarm01_'+e,'wrist_'+e]]){const b=[.5,1].map((_,i)=>{const o=new T.Bone();o.name=k+'_t'+i;B[k].add(o);return o});this.vr[k]=b;def.push([k,b,R[n].clone().sub(R[k])])}
  const v=V(),so=[];this.X.traverse(o=>{if(o.isSkinnedMesh)so.push(o)});for(const o of so){const g=o.geometry=o.geometry.clone(),I=g.attributes.skinIndex,P=g.attributes.skinWeight,Q=g.attributes.position,N=Q.count,sk=o.skeleton,bs=[...sk.bones],iv=sk.boneInverses.map(m=>m.clone()),mp={};
   for(const[k,b,dv]of def){const i=bs.indexOf(B[k]);if(i<0)continue;const j=bs.length;bs.push(...b);iv.push(iv[i].clone(),iv[i].clone());mp[i]={j,inv:iv[i],l:dv.length(),d:dv.clone().normalize(),haut:k[0]=='u'}}
   const ni=new Uint16Array(N*4),nw=new Float32Array(N*4);for(let q=0;q<N;q++){let L=[];for(let c=0;c<4;c++){const i=I.getComponent(q,c),w=P.getComponent(q,c);if(!w)continue;const m=mp[i];if(!m){L.push([i,w]);continue}v.fromBufferAttribute(Q,q).applyMatrix4(o.bindMatrix).applyMatrix4(m.inv);let t=v.dot(m.d)/m.l;if(m.haut){const x=(v.addScaledVector(m.d,-t*m.l).length()-(this.nom=='cuman'?.115:this.nom=='brother'?.095:.070))/.02,k=Math.min(1,Math.max(0,x));t+=(.35-t)*k}t=Math.min(1,Math.max(0,t));if(t<.5){L.push([i,w*(1-2*t)],[m.j,w*2*t])}else L.push([m.j,w*(2-2*t)],[m.j+1,w*(2*t-1)])}
    L.sort((a,b)=>b[1]-a[1]);L=L.slice(0,4);const S=L.reduce((a,b)=>a+b[1],0)||1;L.forEach(([i,w],c)=>{ni[q*4+c]=i;nw[q*4+c]=w/S})}
   g.setAttribute('skinIndex',new T.BufferAttribute(ni,4));g.setAttribute('skinWeight',new T.BufferAttribute(nw,4));o.bind(new T.Skeleton(bs,iv),o.bindMatrix)}}
 tors(k,ax,t){this.vr[k].forEach((b,i)=>b.quaternion.setFromAxisAngle(ax,t*(i?1:.5)))}
 /** Fait encaisser un coup : impulsion sur le torse, la tête et le bassin. */
 choc(z,dir,f){const x=this.rx,a=V(dir[1],dir[0],dir[2]);if(z=='tete'){x.hv.addScaledVector(a,f*16);x.tv.addScaledVector(a,f*6)}else if(z=='ventre'){x.tv.x+=f*11;x.hv.x+=f*7;x.tv.y+=dir[0]*f*4}else{x.tv.addScaledVector(a,f*10);x.hv.addScaledVector(a,-f*4)}x.cv.z+=dir[1]*f*-.9;x.cv.x+=dir[0]*f*.5}
 reagir(dt){const x=this.rx;for(const[p,v,k,c]of[['t','tv',150,13],['h','hv',190,12],['c','cv',110,12]]){x[v].addScaledVector(x[p],-k*dt).multiplyScalar(Math.exp(-c*dt));x[p].addScaledVector(x[v],dt)}}
 poser(p,dt=0){const{R,W,P,U,A,par}=this,x=this.rx,set=(k,q)=>{W[k].copy(q);if(par[k])P[k].copy(R[k]).sub(R[par[k]]).applyQuaternion(W[par[k]]).add(P[par[k]])};
  if(dt)this.reagir(dt);const g=180/Math.PI;
  const cap=new T.Quaternion().setFromAxisAngle(Y,p.w[2]*D),pr=V(p.c[0]*U+x.c.x,p.c[1]*U,p.c[2]*U+x.c.z).applyQuaternion(cap).add(V(p.w[0]*U,R.root.y,p.w[1]*U)),Qr=cap.clone().multiply(eul(p.b));
  // appuis : cheville visée, relevée si le pied roule sur la pointe ou le talon
  const F={};for(const e of'LR'){const f=p[e=='L'?'pl':'pr'],t=f[4]*D,y=this.cheville+f[1]*U+(f[4]>0?Math.sin(Math.min(1.35,t))*this.pied:Math.sin(-t)*.055*(f[1]<.02?1:0));F[e]={p:V(f[0]*U,y,f[2]*U),q:new T.Quaternion().setFromEuler(new T.Euler(t,f[3]*D,(f[5]||0)*D,'YXZ'))}}
  const la=R.upperleg01_L.distanceTo(R.lowerleg01_L),lb=R.lowerleg01_L.distanceTo(R.foot_L),hc={L:R.upperleg01_L.clone().sub(R.root),R:R.upperleg01_R.clone().sub(R.root)};
  // le bassin descend juste assez pour que chaque pied porteur atteigne le sol, sans à-coup quand un pied quitte l'appui
  {let bas=0;const m=(la+lb)*.9985;for(const e of'LR'){const y=p[e=='L'?'pl':'pr'][1],u=T.MathUtils.clamp(1-y/.16,0,1),v=hc[e].clone().applyQuaternion(Qr).add(pr).sub(F[e].p),x=v.y-Math.sqrt(Math.max(m*m-v.x*v.x-v.z*v.z,.16*m*m)),n=.5*(x+Math.sqrt(x*x+.0004))*u*u*(3-2*u);bas=bas+n-(bas*n)/(bas+n+1e-6)}this.bas=bas;pr.y-=bas}
  P.root.copy(pr);W.root.copy(Qr);
  const part=[.30,.35,.35],tq=[p.t[0]+x.t.x*g*.1,p.t[1]+x.t.y*g*.1,p.t[2]+x.t.z*g*.1];let q=Qr.clone();['spine05','spine03','spine01'].forEach((k,i)=>{q=q.clone().multiply(eul(tq.map(a=>a*part[i])));set(k,q)});const Qc=W.spine01.clone(),ec=new T.Euler().setFromQuaternion(Qc,'YXZ'),Qm=new T.Quaternion().setFromEuler(new T.Euler(ec.x*.22,ec.y,ec.z*.5,'YXZ'));
  const hq=[p.h[0]+x.h.x*g*.1,p.h[1]+x.h.y*g*.1,p.h[2]+x.h.z*g*.1];q=Qc.clone().multiply(eul(hq.map(a=>a*.42)));set('neck01',q);set('head',q.clone().multiply(eul(hq.map(a=>a*.58))));
  const bras=(e,cib,Oq,pole,lim,tour=0)=>{const K='clavicle_'+e,a='upperarm01_'+e,f='lowerarm01_'+e,w='wrist_'+e,s=e=='L'?1:-1,rc=R[a].clone().sub(R[K]).normalize();
   set(K,Qc);const v0=cib.clone().sub(P[a]).applyQuaternion(Qc.clone().invert()).normalize(),ht=Math.max(0,v0.y)*.30+Math.max(0,v0.z)*.10+Math.max(0,-v0.x*s)*.12;set(K,Qc.clone().multiply(entre(rc,rc.clone().addScaledVector(v0,.10+ht))));set(a,Qc);const S=P[a],l1=R[a].distanceTo(R[f]),l2=R[f].distanceTo(R[w]);
   const v=cib.clone().sub(S),d=Math.min(Math.max(v.length(),.30*A),(l1+l2)*.992);v.normalize();const co=T.MathUtils.clamp((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1),si=Math.sqrt(1-co*co),pl=V(pole[0]*s,pole[1],pole[2]).normalize().applyQuaternion(Qm);pl.addScaledVector(v,-pl.dot(v));{const o=this.sol[e];if(o.p&&dt){const q=o.p.clone().applyQuaternion(Qm);q.addScaledVector(v,-q.dot(v)).normalize();pl.addScaledVector(q,.55)}pl.normalize();o.p=pl.clone().applyQuaternion(Qm.clone().invert())}
   const lm=e==this.lameE,bo=this.prise(e).map((x,i)=>i&&lm?x+(p.g||0)*26:x),U0=V(0,1,0).applyQuaternion(Oq),D0=V(1,0,0).applyQuaternion(Oq),E0=V().crossVectors(U0,D0),vp=V().crossVectors(v,pl);
   // coude, roulis de la main et prise choisis ensemble : poignet le plus droit possible, avant-bras dans son amplitude réelle
   const p1=V(),fo=V(),Dr=V(),n=V(),hu=V(),t0=V(),cx=V(),pr=tour>0?.06:lm?.45:3.5,m={};
   const essai=(so,ro)=>{p1.copy(pl).multiplyScalar(Math.cos(so)).addScaledVector(vp,Math.sin(so));fo.copy(v).multiplyScalar(d-l1*co).addScaledVector(p1,-l1*si).normalize();Dr.copy(D0).multiplyScalar(Math.cos(ro)).addScaledVector(E0,Math.sin(ro));n.crossVectors(Dr,U0);const x=fo.dot(Dr),y=fo.dot(U0),z=T.MathUtils.clamp(fo.dot(n),-1,1),an=Math.atan2(y,x),ph=T.MathUtils.clamp(an,bo[0]*D,bo[1]*D);m.ph=ph;m.dev=(an-ph)*Math.sqrt(1-z*z)/D;m.flex=Math.asin(z)/D;
    hu.copy(U0).multiplyScalar(Math.cos(ph)).addScaledVector(Dr,-Math.sin(ph));t0.copy(fo).multiplyScalar(p1.dot(fo)).sub(p1).normalize();hu.addScaledVector(fo,-hu.dot(fo));m.tau=Math.atan2(cx.crossVectors(t0,hu).dot(fo),t0.dot(hu))/D;
    return(m.flex/32)**2+(m.dev/24)**2+(m.tau/72)**4+.30*(so/.9)**2+pr*(ro/1.5)**2};
   const st=this.sol[e];let s0=0,r0=0;if(this.nom!='statue'){let b=1e9;for(let i=-6;i<=6;i++)for(let k=-7;k<=7;k++){const so=i*.2,ro=k*(lm||tour>0?.44:.07),c=essai(so,ro)+.45*(so-st.s)**2+.10*(ro-st.r)**2;if(c<b){b=c;s0=so;r0=ro}}
    // affinage local pour éviter les paliers
    for(let h=.1,i=0;i<4;i++,h/=2)for(const[q,k]of[[h,0],[-h,0],[0,h],[0,-h]]){const c=essai(s0+q,r0+k*(lm||tour>0?1:.3))+.45*(s0+q-st.s)**2+.10*(r0-st.r)**2;if(c<b){b=c;s0+=q;r0+=k*(lm||tour>0?1:.3)}}
    const g=dt?1-Math.exp(-dt*80):1;if(dt){const w=30,ac=(s0-st.s)*w*w-2*w*(st.vs||0);st.vs=(st.vs||0)+ac*Math.min(dt,.017)/(1+w*Math.min(dt,.017))**2;st.s+=st.vs*Math.min(dt,.017)}else{st.s=s0;st.vs=0}st.r+=(r0-st.r)*g}
   essai(st.s,st.r);this.mes[e]={...m,s:st.s,r:st.r};const G=v.clone().multiplyScalar(l1*co).addScaledVector(p1,l1*si),ua=G.clone().normalize();Oq=new T.Quaternion().setFromAxisAngle(U0,st.r).multiply(Oq);
   const hd=Dr.clone().multiplyScalar(Math.cos(m.ph)).addScaledVector(U0,Math.sin(m.ph)),h2=U0.clone().multiplyScalar(Math.cos(m.ph)).addScaledVector(Dr,-Math.sin(m.ph));let hq=base(hd,h2);
   const an0=Math.acos(T.MathUtils.clamp(hd.dot(fo),-1,1)),L=(lim||36)*D;this.pli[e]=an0/D;if(an0>L){const ax=hd.clone().cross(fo).normalize(),dq=new T.Quaternion().setFromAxisAngle(ax,an0-L);hq=dq.clone().multiply(hq);Oq=dq.multiply(Oq)}const oq=hq.multiply(this.hb[e]);
   // épaule sans torsion ; la torsion se répartit le long du bras, puis de l'avant-bras
   const ur=R[f].clone().sub(R[a]).normalize(),fr=R[w].clone().sub(R[f]).normalize(),pr0=this.coude[e],Qs=Qc.clone().multiply(entre(ur,ua.clone().applyQuaternion(Qc.clone().invert()))),Qa=base(ua,p1).multiply(base(ur,pr0).invert()),Qf=base(fo,p1).multiply(base(fr,pr0).invert());
   const torsion=(q0,q1,ax)=>{const q=q0.clone().invert().multiply(q1);let t=2*Math.atan2(q.x*ax.x+q.y*ax.y+q.z*ax.z,q.w);return t>Math.PI?t-2*Math.PI:t<-Math.PI?t+2*Math.PI:t};
   const ta=torsion(Qs,Qa,ur);set(a,Qs.clone().multiply(new T.Quaternion().setFromAxisAngle(ur,ta*.25)));this.tors(a,ur,ta*.75);set(f,Qf);let tf=torsion(Qf,oq,fr);if(st.t!==undefined&&dt){while(tf-st.t>Math.PI)tf-=2*Math.PI;while(tf-st.t<-Math.PI)tf+=2*Math.PI}if(Math.abs(tf)>3.6)tf-=Math.sign(tf)*2*Math.PI;st.t=tf;this.tors(f,fr,tf);set(w,oq);
   const k='arme'+e;if(this.B[k]){set(k,Oq.clone().multiply(this.hb[e]))}return Oq};
  const inert=(e,Qt)=>{ // l'arme a une masse : elle traîne, puis dépasse légèrement
   const a=this.ar[e];if(!a.q||!dt){a.q=Qt.clone();a.v=V();return Qt.clone()}const lo=e==this.lameE,k=lo?(p.k||1)*1050:2600,c=2*(lo?.62:.85)*Math.sqrt(k),n=Math.max(1,Math.ceil(dt/.004)),h=dt/n;for(let i=0;i<n;i++){const er=Qt.clone().multiply(a.q.clone().invert());if(er.w<0)er.set(-er.x,-er.y,-er.z,-er.w);const m=Math.hypot(er.x,er.y,er.z),an=2*Math.atan2(m,er.w),x=m>1e-7?V(er.x,er.y,er.z).multiplyScalar(an/m):V();a.v.addScaledVector(x,k*h).multiplyScalar(Math.exp(-c*h));const g=a.v.length()*h;if(g>1e-7)a.q.premultiply(new T.Quaternion().setFromAxisAngle(a.v.clone().normalize(),g)).normalize()}return a.q.clone()};
  const cible=(e)=>{const s=e=='L'?1:-1,m=p[e=='L'?'ml':'mr'],a='upperarm01_'+e;return V(m[0]*s,m[1],m[2]).multiplyScalar(A).applyQuaternion(Qm).add(R[a].clone().sub(R.spine01).applyQuaternion(Qc).add(P.spine01))};
  const oR=bras('R',cible('R'),inert('R',Qm.clone().multiply(p.or)),p.er,p.lim&&p.lim[1]);
  let tL=cible('L'),qL=Qm.clone().multiply(p.ol);
  if(p.deux>.001){ // main gauche sur la poignée du sabre
   const up=V(0,1,0).applyQuaternion(oR),pc=P.armeR.clone().addScaledVector(up,-.165);qL=qL.slerp(oR,p.deux);let wL=W.wrist_L.clone();const of=R.armeL.clone().sub(R.wrist_L);if(!this.lw)this.lw=this.hb.L.clone();const t2=pc.clone().sub(of.applyQuaternion(oR.clone().multiply(this.lw)));tL.lerp(t2,p.deux)}
  if(p.appui>.001){ // main au couteau calée sous le poignet armé
   const u=V(0,1,0).applyQuaternion(oR),d=V(1,0,0).applyQuaternion(oR),lat=V().crossVectors(u,d);const q=base(lat.clone().multiplyScalar(-.80).addScaledVector(d,.45).addScaledVector(u,.12),d.clone().multiplyScalar(.80).addScaledVector(lat,.55));qL=qL.slerp(q,p.appui);tL.lerp(P.wrist_R.clone().addScaledVector(u,-.072).addScaledVector(d,.0).addScaledVector(lat,.055),p.appui)}
  bras('L',tL,p.deux>.001?inert('L',qL).slerp(qL,Math.min(1,p.deux*1.6)):inert('L',qL),p.el,p.lim&&p.lim[0],Math.max(p.deux,p.rg>.4?.6:0));{const l=oR.clone().invert().multiply(W.wrist_L);this.lw=this.lw?this.lw.slerp(l,p.deux>.001?1-Math.exp(-dt*22):1):l}
  if(p.rg>.001&&this.B.armeL){const q=Qr.clone().multiply(base(V(-1,-.12,-.05),V(-.1,1,.12))).multiply(this.hb.L),po=V(.09,.055*U-.02,-.112).applyQuaternion(Qr).add(P.root);const g=p.rg;W.armeL.slerp(q,g);P.armeL.lerp(po,g);this.rgL=1}else this.rgL=0;
  for(const e of'LR'){const s=e=='L'?1:-1,h='upperleg01_'+e,k='lowerleg01_'+e,f='foot_'+e,ft=p[e=='L'?'pl':'pr'];set(h,Qr);const v=F[e].p.clone().sub(P[h]),d=Math.min(v.length(),(la+lb)*.9992);v.normalize();const co=T.MathUtils.clamp((la*la+d*d-lb*lb)/(2*la*d),-1,1),ya=ft[3]*D,pl=V(Math.sin(ya)*.75,0,Math.cos(ya)*.75).add(V(s*.16,0,1).applyQuaternion(Qr).multiplyScalar(.6));if(ft[6])pl.applyAxisAngle(V(0,0,1).applyQuaternion(Qr),ft[6]*D*-s);pl.y+=.35;pl.addScaledVector(v,-pl.dot(v)).normalize();
   const G=v.clone().multiplyScalar(la*co).addScaledVector(pl,la*Math.sqrt(1-co*co)),H=v.multiplyScalar(d).sub(G),bt=new T.Quaternion().setFromAxisAngle(Y,ya*.6+Math.atan2(2*(Qr.w*Qr.y),1-2*Qr.y*Qr.y)*.4);
   W[h].copy(entre(R[k].clone().sub(R[h]).applyQuaternion(bt),G)).multiply(bt);set(k,entre(R[f].clone().sub(R[k]).applyQuaternion(bt),H).multiply(bt));set(f,F[e].q)}
  this.B.root.position.copy(P.root);const fait=new Set(['root','spine05','spine03','spine01','neck01','head']);for(const e of'LR')for(const k of['clavicle_','upperarm01_','lowerarm01_','wrist_','upperleg01_','lowerleg01_','foot_'])fait.add(k+e);if(this.B.armeR){fait.add('armeR');fait.add('armeL')}
  const tmp=new T.Quaternion();for(const k of this.ordre)if(fait.has(k))this.B[k].quaternion.copy(par[k]?tmp.copy(W[par[k]]).invert().multiply(W[k]):W[k]);
  if(this.B.armeL)this.B.armeL.position.copy(P.armeL).sub(P.wrist_L).applyQuaternion(tmp.copy(W.wrist_L).invert());
  for(const e of'LR'){const h=this.H[e],po=(this.nom=='brother')==(e=='R')&&this.nom!='statue'&&!(p.deux>.5)?GACH:DOIGTS,f=p.f?p.f[e=='L'?0:1]:1;for(let i=2;i<6;i++)po[i==2?0:1].forEach((a,j)=>this.B[`finger${i}-${j+1}_${e}`].quaternion.setFromAxisAngle(h.ax,a*f*D));const u=V(...h.up);[[20,35],[0,30],[0,35]].forEach(([a,b],j)=>this.B[`finger1-${j+1}_${e}`].quaternion.setFromAxisAngle(u,(e=='L'?-1:1)*-b*f*D).multiply(new T.Quaternion().setFromAxisAngle(h.ax,a*f*D)))}
  this.temps=(this.temps||0)+dt;for(const c of this.ch)c.pas(dt)}
 /** Courbe de bassin d'un cycle : l'enveloppe lissée de ce que les jambes demandent, pour que le corps ne tressaute jamais. */
 onduler(cycle,T,plat=0,N=72){const b=[];for(let i=0;i<N;i++){this.poser(cycle(i/N*T),0);b.push(this.bas/this.U)}const F=(L,f)=>L.map((_,i)=>f(k=>L[((i+k)%N+N)%N])),R=Math.round(N*.075);let e=F(b,g=>{let m=0;for(let k=-R;k<=R;k++)m=Math.max(m,g(k));return m});for(let n=0;n<2;n++)e=F(e,g=>{let s=0,w=0;for(let k=-R;k<=R;k++){const q=1+Math.cos(Math.PI*k/(R+1));s+=g(k)*q;w+=q}return s/w});{const m=Math.max(...e)+(plat?.004:0);e=e.map(x=>m-(m-x)*(1-plat))}return f=>{const x=((f%1)+1)%1*N,i=Math.floor(x);return e[i%N]+(e[(i+1)%N]-e[i%N])*(x-i)}}
 point(k,q){const w=k.replace('.','_');return V(...q).sub(this.R[w]).applyQuaternion(this.W[w]).add(this.P[w])}
 lame(){const l=this.pts.lame;return l&&[this.point(l[0],l[1]),this.point(l[0],l[2])]}
 canon(){const c=this.pts.canon;return c&&{p:this.point(c[0],c[1]),d:V(...c[2]).applyQuaternion(this.W[c[0].replace('.','_')])}}
 os(k){return this.P[k]}
 /** Jeu de la prise dans la paume, en degrés : une lame s'incline vers les doigts, un pistolet presque pas. */
 prise(e){return this.nom=='statue'?[-30,40]:e==this.lameE?[-10,40]:[-12,16]}
}
/** Chaîne à inertie : chaque os suit le précédent avec retard, gravité et collisions simples. */
class Chaine{constructor(c,os,fin,o){this.c=c;this.os=os;this.o=o;const R=c.R;this.v=os.map((k,i)=>(i<os.length-1?R[os[i+1]].clone():R[k].clone().add(fin)).sub(R[k]));this.p=null}
 pas(dt){const{c,os,o,v}=this,{P,W,R,par}=c,p0=par[os[0]];const ref=k=>{P[k].copy(R[k]).sub(R[par[k]]).applyQuaternion(W[par[k]]).add(P[par[k]])};
  if(!this.p){let q=W[p0];this.p=[];this.vt=[];os.forEach((k,i)=>{W[k].copy(q);ref(k);this.p.push(v[i].clone().applyQuaternion(q).add(P[k]));this.vt.push(V())})}
  const n=Math.max(1,Math.min(6,Math.ceil(dt/.0085))),h=dt/n,mou=o.jambes?.55:.35;
  const obst=o.r?(o.tete?[[P.head,P.head.clone().add(V(0,.12,0)),.135]]:[]).concat([[P.spine03,P.spine01,.115],[P.root,P.spine03,.135]],o.jambes?[[P.upperleg01_L,P.lowerleg01_L,o.r],[P.upperleg01_R,P.lowerleg01_R,o.r],[P.lowerleg01_L,P.foot_L,o.r*.8],[P.lowerleg01_R,P.foot_R,o.r*.8]]:[],o.bras?[[P.lowerarm01_R,P.wrist_R,.06]]:[]):[];
  for(let s=0;s<n;s++)os.forEach((k,i)=>{const q0=i?W[os[i-1]]:W[p0];if(i)P[k].copy(this.p[i-1]);else ref(k);const cib=v[i].clone().applyQuaternion(i?q0:q0),L=v[i].length(),bas=V(0,-L,0);cib.lerp(bas,mou).setLength(L).add(P[k]);
   const p=this.p[i],u=this.vt[i],a=p.clone();if(h>0){u.addScaledVector(cib.sub(p),o.k*(1-.10*i)*h).addScaledVector(Y,-o.g*h).addScaledVector(V(Math.sin(c.temps*7+i)*.12,.10+.10*Math.sin(c.temps*11-i*.9),-1),(c.vent||0)*(o.tete?6.5:3)*h).addScaledVector(Y,(c.leve||0)*(o.tete?9.5:9)*(1+.35*Math.sin(c.temps*9+i))*h).multiplyScalar(Math.exp(-o.am*h));p.addScaledVector(u,h)}
   for(const[A,B,r]of obst){const ab=B.clone().sub(A),t=T.MathUtils.clamp(p.clone().sub(A).dot(ab)/ab.lengthSq(),0,1),m=A.clone().addScaledVector(ab,t),e=p.clone().sub(m),rr=r+(o.r||0)*(o.jambes?0:1),l=e.length();if(l<rr){const ar=V(0,0,-1).applyQuaternion(W[p0]);e.addScaledVector(ar,.6*(rr-l)+.001).normalize();p.copy(m).addScaledVector(e,rr)}}
   if(p.y<.05)p.y=.05;p.sub(P[k]).setLength(L);if(o.k>40&&p.y>L*.10){p.y=L*.10;p.setLength(L)}p.add(P[k]);if(h>0)u.copy(p).sub(a).divideScalar(h).clampLength(0,6);W[k].copy(q0).multiply(entre(v[i],p.clone().sub(P[k]).applyQuaternion(q0.clone().invert())))});
  const t=new T.Quaternion();os.forEach(k=>c.B[k].quaternion.copy(t.copy(W[par[k]]).invert().multiply(W[k])))}
}
// ---------------------------------------------------------------- partitions
const io=t=>t*t*(3-2*t);
export const ZERO={w:[0,0,0],c:[0,-.02,0],b:[0,0,0],t:[0,0,0],h:[0,0,0],pl:[.12,0,0,8,0],pr:[.12,0,0,8,0],ml:[.15,-.92,.12],mr:[.15,-.92,.12],ol:[[0,-1,.1],[0,.1,1]],or:[[0,-1,.1],[0,.1,1]],el:[.5,-.5,-.6],er:[.5,-.5,-.6],deux:[0],appui:[0],rg:[0],k:[1],g:[0]};
const RET={w:0,c:0,b:0,t:.012,h:.030,ml:.014,mr:.014,ol:.018,or:.018,el:.014,er:.014,pl:0,pr:0,deux:0,appui:0,rg:0,k:0,g:0};
const qo=(o,s,l)=>(l?baseL:base)(V(o[0][0]*s,o[0][1],o[0][2]),V(o[1][0]*s,o[1][1],o[1][2]));
/** Résout une pose : pieds en coordonnées du monde, orientations en quaternions. */
export function resoudre(p,lame){const r={...p},cap=p.w[2]*D,c=Math.cos(cap),s=Math.sin(cap);for(const[k,m]of[['pl',1],['pr',-1]]){const f=p[k];if(f.monde){r[k]=f;continue}const x=f[0]*m,z=f[1+1];r[k]=[p.w[0]+x*c+z*s,f[1],p.w[1]-x*s+z*c,p.w[2]+f[3]*m,f[4]||0,f[5]||0,f[6]||0]}r.ol=qo(p.ol,1,lame=='L');r.or=qo(p.or,-1,lame=='R');for(const k of['deux','appui','rg','k','g'])if(!Array.isArray(p[k]))p[k]=[p[k]??(k=='k'?1:0)];r.deux=p.deux;r.appui=p.appui;r.rg=p.rg;r.k=p.k;r.g=p.g;return r}
/** Pose directe (cycles) : scalaires prêts à l'emploi. */
export const direct=(p,lame)=>{const r=resoudre(p,lame);for(const c of['deux','appui','rg','k','g'])r[c]=r[c][0];return r};
/** Pieds : [écart vers l'extérieur, hauteur, avant, angle vers l'extérieur, pointe(+)/talon(-), roulis, genou ouvert]. */
export function compiler(cl,gardes){let pr={...ZERO};const K=[];let prev=null;for(const[t,o]of cl.k){const p={...pr,...(o.de?gardes[o.de]:{}),...o};for(const k of['de','ancre','tr','stop','plp','prp'])delete p[k];pr={...p};const r=resoudre(p);r.ol=[...p.ol[0],...p.ol[1]];r.or=[-p.or[0][0],p.or[0][1],p.or[0][2],-p.or[1][0],p.or[1][1],p.or[1][2]];if(o.ancre&&prev)for(const a of o.ancre){const k=a=='L'?'pl':'pr';r[k]=[...prev[k]];if(o[k+'p']!==undefined)r[k][4]=o[k+'p']}K.push({t,r,tr:o.tr,stop:o.stop});prev=r}
 for(const c in RET)K.forEach((k,i)=>{const n=k.r[c].length;k.m=k.m||{};k.m[c]=Array(n).fill(0);if(!i||i==K.length-1||k.stop)return;const a=K[i-1],b=K[i+1],h0=k.t-a.t,h1=b.t-k.t;for(let x=0;x<n;x++){const s0=(k.r[c][x]-(a.r[c][x]??0))/h0,s1=((b.r[c][x]??0)-k.r[c][x])/h1;if(s0*s1>0)k.m[c][x]=Math.sign(s0)*Math.min(Math.abs((s0*h1+s1*h0)/(h0+h1)),2.6*Math.min(Math.abs(s0),Math.abs(s1)))}});cl.K=K;return cl}
export function lire(cl,t){const K=cl.K,n=K.length,r={};{let i=0;while(i<n-2&&t>=K[i+1].t)i++;r.tr=!!K[Math.min(n-1,i+1)].tr}
 for(const c in RET){const u=Math.max(0,t-RET[c]);let i=0;while(i<n-2&&u>=K[i+1].t)i++;const a=K[i],b=K[Math.min(n-1,i+1)],h=Math.max(1e-6,b.t-a.t),s=T.MathUtils.clamp((u-a.t)/h,0,1),A=a.r[c],B=b.r[c];
  const pied=c=='pl'||c=='pr';if(pied&&A[1]<.03&&B[1]<.03){const e=io(s),f=A.map((x,q)=>x+(B[q]-x)*e),d=Math.hypot(B[0]-A[0],B[2]-A[2]);if(d>.03){const l=Math.sin(Math.PI*s);f[1]+=Math.min(.11,.02+d*.13)*l;f[4]+=(s<.5?20:-9)*l;const g=(c=='pl'?1:-1)*.075*Math.min(1,d/.35)*l,y=r.w[2]*D;f[0]+=g*Math.cos(y);f[2]-=g*Math.sin(y)}r[c]=f;continue}
  const s2=s*s,s3=s2*s,q=[2*s3-3*s2+1,s3-2*s2+s,-2*s3+3*s2,s3-s2];r[c]=A.map((x,k)=>q[0]*x+q[1]*h*(a.m[c][k]||0)+q[2]*B[k]+q[3]*h*(b.m[c][k]||0))}
 for(const c of['ol','or']){const o=r[c];r[c]=(cl.lame==(c=='ol'?'L':'R')?baseL:base)(V(o[0],o[1],o[2]),V(o[3],o[4],o[5]))}for(const c of['deux','appui','rg','k','g'])r[c]=r[c][0];return r}
