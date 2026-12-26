// La bande : l'état de la scène, trente fois par seconde. Pas une image : les matrices, les matières et les effets, assez pour rejouer le combat
// en trois dimensions sous n'importe quel angle. Le jeu continue d'écrire dans ses objets ; ici on n'en garde que ce qui a changé.
import * as T from 'three';
const nb=v=>typeof v=='number',CLEF=new Set(['tc','td','tn','res','w','ivp','cp','tm','shk']);
/** Met à plat ce qu'une matière a de variable : ses drapeaux, puis ses nombres. */
const plat=(v,L)=>{if(nb(v))L.push(v);else if(v?.isColor)L.push(v.r,v.g,v.b);else if(v?.isVector4||v?.isQuaternion)L.push(v.x,v.y,v.z,v.w);else if(v?.isVector3)L.push(v.x,v.y,v.z);else if(v?.isVector2)L.push(v.x,v.y)},
 remet=(o,k,v,F,i)=>{if(nb(v)){o[k]=F[i];return i+1}if(v?.isColor){v.setRGB(F[i],F[i+1],F[i+2]);return i+3}if(v?.isVector4||v?.isQuaternion){v.set(F[i],F[i+1],F[i+2],F[i+3]);return i+4}if(v?.isVector3){v.set(F[i],F[i+1],F[i+2]);return i+3}if(v?.isVector2){v.set(F[i],F[i+1]);return i+2}return i};
export const lireMatiere=m=>{const L=[+m.transparent,+m.depthWrite,+m.visible,m.opacity];if(m.color)plat(m.color,L);if(m.isShaderMaterial)for(const k in m.uniforms)if(!CLEF.has(k))plat(m.uniforms[k].value,L);if(m.clippingPlanes)for(const p of m.clippingPlanes)L.push(p.normal.x,p.normal.y,p.normal.z,p.constant);return L};
export const ecrireMatiere=(m,F)=>{const t=!!F[0],d=!!F[1];if(m.transparent!=t||m.depthWrite!=d){m.transparent=t;m.depthWrite=d;m.needsUpdate=true}m.visible=!!F[2];m.opacity=F[3];let i=4;if(m.color)i=remet(m,'color',m.color,F,i);if(m.isShaderMaterial)for(const k in m.uniforms)if(!CLEF.has(k)){const u=m.uniforms[k];i=remet(u,'value',u.value,F,i)}if(m.clippingPlanes)for(const p of m.clippingPlanes){p.normal.set(F[i],F[i+1],F[i+2]);p.constant=F[i+3];i+=4}};
const pareil=(a,b)=>{if(!a||a.length!=b.length)return false;for(let i=0;i<a.length;i++)if(a[i]!==b[i])return false;return true};
/** Matrice du monde → douze nombres. */
const D12=[0,1,2,4,5,6,8,9,10,12,13,14];
export class Bande{
 constructor(m,groupe){this.m=m;this.gf=groupe;this.raz();this.b1=new Float32Array(12*4096);this.i1=new Uint16Array(4096);this.st=0}
 raz(){for(const e of this.R||[])e.o._b=undefined;this.R=[];this.MR=[];this.mi=new Map();this.GR=new Map();this.F=[];this.U_=null;this.sk=new Map()}
 objet(o,fx){const e={o,i:this.R.length,fx,base:new Float32Array(12),der:null,mob:false,os:!!o.isBone,geo:o.geometry,mat:o.material,inst:!!o.isInstancedMesh,st:null,cl:null,v:o.instanceMatrix?.version,vc:o.instanceColor?.version};const E=o.matrixWorld.elements;for(let k=0;k<12;k++)e.base[k]=E[D12[k]];e.der=e.base.slice();o._b=e.i;this.R.push(e);
  if(o.isSkinnedMesh&&!this.sk.has(o.skeleton))this.sk.set(o.skeleton,{f:-1,L:o.skeleton.bones.map(b=>b._b!==undefined&&this.R[b._b]?.o===b?this.R[b._b]:this.objet(b,false))});return e}
 matiere(m){let e=this.mi.get(m);if(!e){e={m,i:this.MR.length,base:lireMatiere(m),mob:false,der:null,f:-1};e.der=e.base;this.MR.push(e);this.mi.set(m,e)}return e}
 /** Une image de la bande. t : horloge ; plus : ce que le jeu veut retenir avec elle. */
 prendre(t,plus){const n=++this.st,v=[],c=[],M=[],g=[],x=[],I=[],b1=this.b1,i1=this.i1;let k=0;const cach=new Set(this.m.caches);
  const matrice=e=>{if(e.f===n)return;e.f=n;const E=e.o.matrixWorld.elements,d=e.der;let ch=false;for(let j=0;j<12;j++){const q=E[D12[j]];if(Math.abs(d[j]-q)>1e-6){ch=true;break}}if(ch){e.mob=true;for(let j=0;j<12;j++)d[j]=E[D12[j]]}if(e.mob&&k<4096){i1[k]=e.i;b1.set(d,k*12);k++}};
  const mat=m=>{const e=this.matiere(m);if(e.f==n)return;e.f=n;const L=lireMatiere(m);if(!pareil(e.der,L)){e.der=Float32Array.from(L);e.mob=true}if(e.mob)M.push(e.i,e.der)};
  const voir=(o,fx,ca)=>{if(!o.visible)return;if(o===this.gf)fx=true;if(cach.has(o))ca=true;
   if((o.isMesh||o.isPoints||o.isLine||o.isSprite)&&!(o.isInstancedMesh&&!o.count)){const G=o.geometry;let e=this.R[o._b];if(!e||e.o!==o)e=this.objet(o,fx);
    v.push(e.i);if(ca)c.push(e.i);matrice(e);if(o.isSkinnedMesh){const s=this.sk.get(o.skeleton);if(s&&s.f!=n){s.f=n;for(const b of s.L)matrice(b)}}
    if(Array.isArray(o.material))o.material.forEach(mat);else mat(o.material);
    if(G!==e.geo||o.material!==e.mat)x.push(e.i,G,o.material);
    // ce qui est écrit à la main dans la géométrie : traînées, cases des planches
    let q=this.GR.get(G);if(!q){q={V:{},st:null};for(const a in G.attributes)q.V[a]=G.attributes[a].version;this.GR.set(G,q)}let neuf=null;for(const a in G.attributes){const A=G.attributes[a];if(A.version!==q.V[a]&&A.array&&A.array.length<16000){q.V[a]=A.version;(neuf??={...(q.st||{})})[a]=A.array.slice()}}if(neuf)q.st=neuf;if(q.st)g.push(e.i,q.st);
    if(e.inst){const im=o.instanceMatrix,ic=o.instanceColor;if(im.version!==e.v||ic&&ic.version!==e.vc||e.st&&e.st.n!==o.count){e.v=im.version;e.vc=ic?.version;const A=im.array,L=[];for(let j=0;j<o.count;j++){const p=j*16;if(A[p]||A[p+1]||A[p+2]||A[p+5]||A[p+6])L.push(j)}const f=new Float32Array(L.length*12);L.forEach((j,z)=>{for(let y=0;y<12;y++)f[z*12+y]=A[j*16+D12[y]]});let co=null;if(ic){co=new Float32Array(L.length*3);L.forEach((j,z)=>{co[z*3]=ic.array[j*3];co[z*3+1]=ic.array[j*3+1];co[z*3+2]=ic.array[j*3+2]})}e.st={n:o.count,id:Uint16Array.from(L),f,co}}if(e.st)I.push(e.i,e.st)}}
   for(const q of o.children)voir(q,fx,ca)};
  for(const o of this.m.s.children)voir(o,false,false);
  const L=[];for(const q in this.m.U)if(!CLEF.has(q))plat(this.m.U[q].value,L);for(const l of this.m.lumieres){L.push(l.intensity);plat(l.color,L);if(l.groundColor)plat(l.groundColor,L)}if(!pareil(this.U_,L))this.U_=Float32Array.from(L);
  const cv=pareil(this.v_,v)?this.v_:(this.v_=Uint16Array.from(v)),cam=this.m.cam;
  this.F.push({t,v:cv,c,mi:i1.slice(0,k),mf:b1.slice(0,k*12),M,g,x,I,U:this.U_,cp:cam.position.toArray(),cq:cam.quaternion.toArray(),fov:cam.fov,mir:this.m.miroirs,...plus})}
 /** Ne garde que les images voulues. */
 trier(f){this.F=this.F.filter(f)}
}
// ================================================================ le rejeu
const q0=new T.Quaternion(),q1=new T.Quaternion(),A4=new T.Matrix4(),X=new T.Vector3(),Y=new T.Vector3(),Z=new T.Vector3(),P=new T.Vector3(),W=new T.Vector3();
/** Remet d'équerre une matrice mélangée, en gardant son échelle. */
const equerre=(E,a,b,i,j,u)=>{for(let k=0;k<12;k++)E[D12[k]]=a[i+k]+(b[j+k]-a[i+k])*u;let ok=0;for(let c=0;c<3;c++){const la=Math.hypot(a[i+c*3],a[i+c*3+1],a[i+c*3+2]),lb=Math.hypot(b[j+c*3],b[j+c*3+1],b[j+c*3+2]),l=la+(lb-la)*u,n=Math.hypot(E[c*4],E[c*4+1],E[c*4+2]);if(n>1e-9){const s=l/n;E[c*4]*=s;E[c*4+1]*=s;E[c*4+2]*=s}}};
export class Rejeu{
 /** b : la bande, ou celle du combat précédent ; m : le moteur. */
 constructor(b,m){this.b=b;this.m=m;this.P=new Map();this.G=new Map();this.st=0;const s=this.s=new T.Scene();s.matrixWorldAutoUpdate=false;this.g1=new T.Group();this.g2=new T.Group();for(const g of[this.g1,this.g2]){g.matrixAutoUpdate=false;s.add(g)}
  // l'état du jeu, à remettre exactement en partant
  this.sauve={M:b.MR.map(e=>[e.m,Float32Array.from(lireMatiere(e.m))]),U:this.lireU(),ca:[...m.caches],cp:m.cam.position.clone(),cq:m.cam.quaternion.clone(),fov:m.cam.fov,mir:m.miroirs,perce:m.perce,enc:m.enceinte,ombres:null};this.anc=m.scene(s)}
 lireU(){const L=[];for(const q in this.m.U)if(!CLEF.has(q))plat(this.m.U[q].value,L);for(const l of this.m.lumieres){L.push(l.intensity);plat(l.color,L);if(l.groundColor)plat(l.groundColor,L)}return L}
 ecrireU(F){let i=0;for(const q in this.m.U)if(!CLEF.has(q)){const u=this.m.U[q];i=remet(u,'value',u.value,F,i)}for(const l of this.m.lumieres){l.intensity=F[i++];i=remet(l,'color',l.color,F,i);if(l.groundColor)i=remet(l,'groundColor',l.groundColor,F,i)}}
 double(e){let p=this.P.get(e.i);if(p)return p;const o=e.o,u=o.userData;o.userData={};try{p=o.clone(false)}finally{o.userData=u}p.matrixAutoUpdate=p.matrixWorldAutoUpdate=false;p.userData.r=u.repere;p.visible=true;p.geometry=e.geo;p.material=e.mat;p.st_=-1;const E=p.matrixWorld.elements;E.fill(0);E[15]=1;for(let k=0;k<12;k++)E[D12[k]]=e.base[k];if(p.isSkinnedMesh&&p.bindMode=='attached')p.bindMatrixInverse.copy(p.matrixWorld).invert();if(e.inst)p.frustumCulled=false;(e.fx?this.g2:this.g1).add(p);this.P.set(e.i,p);return p}
 /** Géométrie que la bande réécrit : une copie à soi. */
 geo(p,G){let c=this.G.get(G);if(!c){c=G.clone();c.src_=G;c.boundingSphere=null;this.G.set(G,c)}if(p.geometry!==c){p.geometry=c;p.frustumCulled=false}return c}
 /** Où sont les deux images qui encadrent t. */
 chercher(t){const F=this.b.F;let a=0,z=F.length-1;while(a<z){const k=(a+z+1)>>1;if(F[k].t<=t)a=k;else z=k-1}return a}
 /** Place toute la scène à l'instant t ; la caméra du moteur est déjà posée. */
 poser(t){const F=this.b.F,i=this.chercher(t),a=F[i],n=F[i+1],b=n&&n.t-a.t<.12?n:a,u=b===a?0:Math.max(0,Math.min(1,(t-a.t)/(b.t-a.t))),R=this.b.R,m=this.m,n_=++this.st,cam=m.cam;
  q0.fromArray(a.cq).invert().premultiply(cam.quaternion);// du regard d'avant au nouveau
  for(let j=0;j<a.M.length;j+=2){const x=this.b.MR[a.M[j]].m;ecrireMatiere(x,a.M[j+1]);/* estompé pour dégager la vue du joueur : ici il est plein */if(x.userData.plein&&x.transparent){x.transparent=false;x.depthWrite=true;x.opacity=1;x.needsUpdate=true}if(x.uniforms?.ce?.value?.isVector3)x.uniforms.ce.value.set(cam.position.x,0,cam.position.z)}
  for(const id of a.v){const p=this.double(R[id]);p.st_=n_;p.visible=true}
  for(const[,p]of this.P)if(p.st_!==n_)p.visible=false;
  // places : celles de l'image, mêlées à la suivante quand le même objet y est
  let j=0;const bi=b.mi,Ib=this.ib??=new Int32Array(65536).fill(-1);for(let k=0;k<bi.length;k++)Ib[bi[k]]=k;const tel=new Set;
  for(let k=0;k<a.mi.length;k++){const id=a.mi[k],e=R[id],E=(e.os?e.o:this.double(e)).matrixWorld.elements,z=Ib[id];let v=z<0?0:u;if(v){const dx=b.mf[z*12+9]-a.mf[k*12+9],dy=b.mf[z*12+10]-a.mf[k*12+10],dw=b.mf[z*12+11]-a.mf[k*12+11];if(dx*dx+dy*dy+dw*dw>2.2)v=0}if(v)equerre(E,a.mf,b.mf,k*12,z*12,v);else for(let y=0;y<12;y++)E[D12[y]]=a.mf[k*12+y];E[3]=E[7]=E[11]=0;E[15]=1;
   if(!e.os){const p=this.P.get(id);if(p.isSkinnedMesh&&p.bindMode=='attached')p.bindMatrixInverse.copy(p.matrixWorld).invert();if(p.userData.r=='face')this.tourner(E)}}
  for(let k=0;k<bi.length;k++)Ib[bi[k]]=-1;
  // géométries ou matières changées en route
  for(const id of this.chg||[]){const p=this.P.get(id),e=R[id];p.geometry=e.geo;p.material=e.mat}this.chg=[];for(let k=0;k<a.x.length;k+=3){const p=this.P.get(a.x[k]);p.geometry=a.x[k+1];p.material=a.x[k+2];this.chg.push(a.x[k])}
  const gb=new Map;for(let k=0;k<b.g.length;k+=2)gb.set(b.g[k],b.g[k+1]);
  for(let k=0;k<a.g.length;k+=2){const p=this.P.get(a.g[k]);if(!p)continue;const st=a.g[k+1],s2=gb.get(a.g[k])||st,c=this.geo(p,p.geometry.src_||p.geometry);for(const q in st){const A=c.attributes[q],x=st[q],y=s2[q];if(!A||A.array.length!=x.length)continue;if(u&&y!==x&&y?.length==x.length&&q!='q')for(let z=0;z<x.length;z++)A.array[z]=x[z]+(y[z]-x[z])*u;else A.array.set(x);A.needsUpdate=true}}
  const ib=new Map;for(let k=0;k<b.I.length;k+=2)ib.set(b.I[k],b.I[k+1]);
  for(let k=0;k<a.I.length;k+=2){const p=this.P.get(a.I[k]);if(!p)continue;const st=a.I[k+1],s2=ib.get(a.I[k]),A=p.instanceMatrix.array,C=p.instanceColor?.array,co=st.co,f=st.f,r=p.userData.r;A.fill(0);const J_=this.jb??=new Int32Array(65536).fill(-1),mele=u&&s2&&s2!==st;if(mele)s2.id.forEach((q,z)=>J_[q]=z);
   st.id.forEach((q,z)=>{const o=q*16,w=mele?J_[q]:-1;if(w>=0&&Math.abs(s2.f[w*12+9]-f[z*12+9])+Math.abs(s2.f[w*12+11]-f[z*12+11])<1.6)for(let y=0;y<12;y++)A[o+D12[y]]=f[z*12+y]+(s2.f[w*12+y]-f[z*12+y])*u;else for(let y=0;y<12;y++)A[o+D12[y]]=f[z*12+y];A[o+15]=1;if(co&&C){C[q*3]=co[z*3];C[q*3+1]=co[z*3+1];C[q*3+2]=co[z*3+2]}if(r=='face')this.tourner(A,o);else if(r=='axe')this.axer(A,o,st,q,p)});
   if(mele)s2.id.forEach(q=>J_[q]=-1);p.count=st.n;p.instanceMatrix.needsUpdate=true;if(C)p.instanceColor.needsUpdate=true}
  this.ecrireU(a.U);m.miroirs=a.mir;m.caches.length=0;for(const id of a.c){const p=this.P.get(id);if(p&&!p.material?.userData?.plein)m.caches.push(p)}
  return a}
 /** Un effet plat qui regardait l'ancienne caméra regarde la nouvelle. */
 tourner(E,o=0){for(let c=0;c<3;c++){X.set(E[o+c*4],E[o+c*4+1],E[o+c*4+2]).applyQuaternion(q0);E[o+c*4]=X.x;E[o+c*4+1]=X.y;E[o+c*4+2]=X.z}}
 /** Une gerbe : elle garde son sens dans le monde et présente sa face. */
 axer(E,o,st,q,p){const d=p.geometry.attributes.dv;if(!d)return;const cp=this.m.cam.position,g=Math.hypot(E[o+4],E[o+5],E[o+6]);W.set(d.array[q*4],d.array[q*4+1],d.array[q*4+2]);const G=d.array[q*4+3];P.set(E[o+12],E[o+13],E[o+14]);Z.subVectors(cp,P).normalize();X.copy(W).addScaledVector(Z,-W.dot(Z)*.85);if(X.lengthSq()<.05)X.set(0,1,0).addScaledVector(Z,-Z.y);const lo=Math.min(1,.45+.55*X.length());X.normalize();Y.crossVectors(Z,X).normalize();const s=Y.y>=0?1:-1;Z.crossVectors(X,Y);E[o]=X.x*G*lo;E[o+1]=X.y*G*lo;E[o+2]=X.z*G*lo;E[o+4]=Y.x*G*s;E[o+5]=Y.y*G*s;E[o+6]=Y.z*G*s;E[o+8]=Z.x;E[o+9]=Z.y;E[o+10]=Z.z}
 /** Fauche les fleurs qui se dresseraient entre la caméra et les corps pendant tout un plan : aucune ne disparaît en cours de route. */
 degager(C,S){for(const[id,p]of this.P)if(p.userData.r=='plante'&&p.visible){const e=this.b.R[id],o=e.geo.attributes.iP.array,c=this.geo(p,e.geo),A=c.attributes.iP;A.array.set(o);for(let k=0;k<C.length;k+=3)for(const L of S){const q=L?.[k],a=C[k];if(!q)continue;const dx=q.x-a.x,dz=q.z-a.z,l2=dx*dx+dz*dz||1,l=Math.sqrt(l2);for(let i=0;i<o.length;i+=4){const t=((o[i]-a.x)*dx+(o[i+1]-a.z)*dz)/l2;if(t<-.05||t>1-.45/l)continue;const x=o[i]-a.x-dx*t,z=o[i+1]-a.z-dz*t,h=a.y+(q.y+.45-a.y)*t;if(x*x+z*z<.20&&h<o[i+2]*1.35+.15)A.array[i+2]=0}}A.needsUpdate=true}}
 /** Rend la main au jeu : tout redevient comme avant. */
 finir(){const S=this.sauve,m=this.m;for(const[x,F]of S.M)ecrireMatiere(x,F);this.ecrireU(S.U);m.caches.length=0;m.caches.push(...S.ca);m.cam.position.copy(S.cp);m.cam.quaternion.copy(S.cq);m.cam.fov=S.fov;m.cam.updateProjectionMatrix();m.miroirs=S.mir;m.perce=S.perce;m.percee=null;m.enceinte=S.enc;m.scene(this.anc);for(const[,c]of this.G)c.dispose();for(const[,p]of this.P)if(p.isInstancedMesh)p.dispose();this.P.clear();this.G.clear()}
}
