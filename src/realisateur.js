// Le réalisateur : il reçoit un moment du combat déjà joué et décide où poser la caméra. Plusieurs plans par moment, choisis parmi une vingtaine
// d'angles essayés pour de vrai : rien ne doit boucher la vue, les deux corps doivent tenir dans le cadre, et l'axe ne se franchit pas sans raison.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),PI=Math.PI,D=PI/180,io=t=>{t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)},mel=(a,b,k)=>a+(b-a)*k;
export const hasard=g=>()=>{g|=0;g=g+0x6D2B79F5|0;let t=Math.imul(g^g>>>15,1|g);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
/** Les plans. a0→a1 : angle autour du duel, 0 dans le dos du joueur, 90 de profil. d : recul. y : hauteur de l'oeil. r : hauteur visée. qui : sujet (0 les deux, 1 lui, 2 l'autre). */
const PLANS=[
 {n:'profil',a:[84,98],d:[2.7,2.35],y:[.95,1.0],r:1.12,f:[42,39],g:1.2},
 {n:'profil bas',a:[72,86],d:[2.9,2.6],y:[.30,.36],r:1.22,f:[50,47],ro:.05,g:1.25},
 {n:'trois quarts',a:[38,52],d:[2.9,2.5],y:[.70,.80],r:1.15,f:[46,42],g:1.15},
 {n:'contre-champ',a:[142,128],d:[2.9,2.5],y:[.62,.72],r:1.18,f:[46,42],g:1.15},
 {n:'epaule',a:[20,24],d:[2.35,2.1],y:[1.52,1.46],r:1.25,f:[40,37],qui:2,g:1.0},
 {n:'epaule adverse',a:[160,156],d:[2.35,2.1],y:[1.50,1.44],r:1.22,f:[40,37],qui:1,g:1.05},
 {n:'orbite',a:[40,112],d:[3.1,2.8],y:[.95,.75],r:1.12,f:[47,44],long:1,g:1.15},
 {n:'orbite inverse',a:[132,64],d:[3.1,2.8],y:[.55,.95],r:1.14,f:[48,45],long:1,g:1.1},
 {n:'grue',a:[58,74],d:[4.4,3.2],y:[3.6,1.3],r:1.0,f:[46,42],long:1,g:.95},
 {n:'plongee',a:[96,108],d:[3.4,3.1],y:[3.5,3.2],r:.8,f:[46,43],g:.55},
 {n:'sol',a:[56,64],d:[2.5,2.3],y:[.14,.18],r:1.25,f:[60,56],ro:-.09,g:1.15},
 {n:'sol inverse',a:[128,120],d:[2.5,2.3],y:[.14,.18],r:1.25,f:[60,56],ro:.09,g:1.1},
 {n:'silhouettes',a:[90,90],d:[7.4,6.6],y:[.60,.66],r:1.35,f:[27,25],g:.95},
 {n:'large',a:[64,76],d:[6.4,5.6],y:[1.1,1.0],r:1.3,f:[40,37],g:.8},
 {n:'heros',a:[136,150],d:[1.95,1.65],y:[1.05,1.15],r:1.28,f:[36,32],qui:1,pres:1,g:.9},
 {n:'heros bas',a:[118,132],d:[2.0,1.8],y:[.42,.46],r:1.30,f:[44,40],qui:1,pres:1,ro:.06,g:.95},
 {n:'adversaire',a:[46,34],d:[2.0,1.75],y:[1.0,1.08],r:1.25,f:[38,34],qui:2,pres:1,g:.8}];
const lis=(L,i,n)=>{/* moyenne glissante, bords tenus */const x=V();let p=0;for(let k=-n;k<=n;k++){const w=Math.exp(-(k*k)/(n*n*.35+.01));x.addScaledVector(L[Math.max(0,Math.min(L.length-1,i+k))],w);p+=w}return x.divideScalar(p)};
export class Realisateur{
 constructor(F,graine,haut=.70){this.haut=haut;this.F=F;this.al=hasard(graine);this.der=null;this.vus=[];this.cote=0}
 /** Qui est en face, sur la durée d'un plan. */
 sujets(i0,i1){const F=this.F,A=[],B=[],n={};for(let i=i0;i<=i1;i++){const b=F[i].b;if(b!=null)n[b]=(n[b]||0)+1}let id=null,m=0;for(const k in n)if(n[k]>m){m=n[k];id=+k}let der=null,ub=1;
  for(let i=i0;i<=i1;i++){A.push(V(...F[i].a));const e=F[i].e.find(q=>q[0]===id);if(e){der=V(e[1],e[2],e[3]);ub=e[4]}B.push(der?.clone()||null)}const p=B.find(x=>x);for(let i=0;i<B.length&&!B[i];i++)B[i]=p?.clone();return{A,B:p?B:null,ub,id}}
 /** Un plan précis : ses positions image par image. */
 tracer(P,S,cote,axe,dt){const n=S.A.length,ua=this.F.ua||1,ub=S.B?S.ub:1,U=S.B?Math.max(ua,mel(ua,ub,P.qui==1?.15:.75)):ua,lg=Math.max(3,Math.round(.26/dt)),C=[],R=[];
  const mi=S.A.map((a,i)=>{const b=S.B?.[i]||a,k=P.qui==1?.12:P.qui==2?.80:.5,m=a.clone().lerp(b,k);m.y=mel(a.y,b.y,.5);return m});let ec=0;if(S.B)for(let i=0;i<n;i++)ec=Math.max(ec,Math.hypot(S.A[i].x-S.B[i].x,S.A[i].z-S.B[i].z,(S.A[i].y-S.B[i].y)*1.5));ec=Math.min(ec,9);
  const plus=P.pres?0:.22+Math.max(0,ec-1.4)*(P.d[0]>6?.35:.62);
  for(let i=0;i<n;i++){const u=n>1?i/(n-1):0,k=P.long?io(u):u,c=lis(mi,i,lg),r=lis(mi,i,Math.max(2,lg>>1)),an=axe+cote*mel(P.a[0],P.a[1],k)*D,d=(mel(P.d[0],P.d[1],k)+plus)*(P.pres?mel(1,U,.8):U);
   C.push(V(c.x-Math.sin(an)*d,c.y+mel(P.y[0],P.y[1],k)*mel(1,U,P.y[0]<.5?.3:.9),c.z-Math.cos(an)*d));R.push(V(r.x,r.y+P.r*(P.qui==1?ua:P.qui==2?ub:mel(1,U,.85)),r.z))}
  return{C,R,f:[P.f[0],P.f[1]],ro:(P.ro||0)*cote,P,cote}}
 /** Note un plan : vue libre, corps cadrés, caméra dans l'espace de jeu. */
 noter(q,S,mo,E){const n=q.C.length,cam=this.cam??=new T.PerspectiveCamera(50,16/9,.08,200),T_=[0,.2,.4,.6,.8,.999].map(u=>Math.floor(u*(n)));let s=0,mal=0;for(const i of T_){const c=q.C[i],r=q.R[i];const so=mo.sol?mo.sol(c.x,c.z,c.y+.4):0;if(so>-20&&c.y<so+.13)c.y=so+.13;if(mo.arene&&Math.hypot(c.x,c.z)>30||mo.sol&&mo.sol(c.x,c.z,99,.45)>c.y-.05){/* hors de l'arène, ou dans un mur */mal+=2;continue}
   cam.fov=mel(q.f[0],q.f[1],i/n);cam.position.copy(c);cam.lookAt(r);cam.updateMatrixWorld(true);cam.updateProjectionMatrix();
   const vu=(p,h,w)=>{const t=V(p.x,p.y+h,p.z);let b=mo.barre?.(t,c);if(!b&&mo.masques)for(const[x,z,r,H_]of mo.masques){const dx=t.x-c.x,dz=t.z-c.z,k=Math.max(0,Math.min(1,((x-c.x)*dx+(z-c.z)*dz)/(dx*dx+dz*dz||1)));if(Math.hypot(c.x+dx*k-x,c.z+dz*k-z)<r+.12&&c.y+(t.y-c.y)*k<H_){b=1;break}}if(b)mal+=w;const m=t.project(cam);if(m.z>1||Math.abs(m.x)>.94||Math.abs(m.y)>(h>1.4?this.haut:h>1?this.haut+.04:1.0))mal+=w*.8;return m};
   const ua=this.F.ua||1,a=vu(S.A[i],1.15*ua,q.P.qui==2?.55:1.0);if(q.P.qui!=2)vu(S.A[i],1.78*ua,.55);if(mo.masques?.some(q=>Math.hypot(q[0]-c.x,q[1]-c.z)<1.1))mal+=.8;/* un muret devant l'objectif mange le bas du cadre */if(mo.barre?.(V(S.A[i].x,S.A[i].y+.3,S.A[i].z),c))mal+=.40;if(S.B&&mo.barre?.(V(S.B[i].x,S.B[i].y+.3,S.B[i].z),c))mal+=.35;let b=null;if(S.B){b=vu(S.B[i],1.15*S.ub,q.P.qui==1?.30:.95);if(!q.P.pres)vu(S.B[i],1.8*S.ub,.40);/* deux corps l'un devant l'autre ne se lisent pas */if(!q.P.qui&&Math.abs(a.x-b.x)<.10)s-=.5}
   for(const e of E[i]||[]){const l=Math.hypot(e[1]-c.x,e[3]-c.z);if(l<.85*e[4]&&Math.abs(e[2]+1-c.y)<1.6*e[4])mal+=.8;else if(l<1.6&&e[0]!==S.id)mal+=.25}if(Math.hypot(S.A[i].x-c.x,S.A[i].z-c.z)<.75)mal+=1}
  return q.P.g*2+s/6-mal*1.1}
 /** Le meilleur plan pour ces images, en évitant de se répéter. */
 choisir(i0,i1,dt,mo,{premier,fort}={}){const S=this.sujets(i0,i1),F=this.F,E=[];for(let i=i0;i<=i1;i++)E.push(F[i].e);const k=Math.floor((i1-i0)*.35),a=S.A[k],b=S.B?.[k];let axe=b&&a.distanceTo(b)>.35?Math.atan2(b.x-a.x,b.z-a.z):F[i0+k].cap;/* l'axe suit le duel, sans tourner avec lui */let m=null,ms=-1e9;const duree=(i1-i0)*dt;
  for(const P of PLANS){if(!S.B&&(P.qui==2||P.n=='epaule adverse'))continue;if(P.long&&duree<1.25)continue;for(const c of[1,-1]){const q=this.tracer(P,S,c,axe,dt);let s=this.noter(q,S,mo,E)+this.al()*.85;const j=this.vus.lastIndexOf(P.n);if(j>=0)s-=[1.9,1.2,.7,.35][this.vus.length-1-j]||.12;if(this.der){/* franchir la ligne désoriente ; presque le même angle saute */if(this.der.cote!=c&&!premier)s-=.65;const da=Math.abs(P.a[0]-this.der.P.a[1]);if(!premier&&da<24&&this.der.cote==c&&Math.abs(P.d[0]-this.der.P.d[1])<1)s-=1.1}if(premier&&(P.long||P.d[0]>5))s+=.45;if(fort&&(P.y[0]<.6||P.pres))s+=.25;if(s>ms){ms=s;m=q}}}
  this.der=m;this.vus.push(m.P.n);m.note=ms;m.S=S;return m}
}
