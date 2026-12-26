// Lycoris radiata : la fleur rouge qui montre où aller. Elle pousse devant le joueur, le long du chemin, et tombe en poussière derrière lui.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),N=560,G=12;
/** Une fleur : tige nue, six fleurons en couronne, pétales étroits qui se recourbent, longues étamines. Unité : sa hauteur. */
export function forme(){const P=[],Q=[],tri=(a,b,c,k)=>{P.push(...a,...b,...c);Q.push(k[0],a[1],k[1],k[0],b[1],k[1],k[0],c[1],k[1])},C=[0,1,0];
 for(let i=0;i<3;i++){const a=i*2.094,b=a+2.094,r=.016,A=[Math.sin(a)*r,0,Math.cos(a)*r],B=[Math.sin(b)*r,0,Math.cos(b)*r],D=[A[0]*.7,1,A[2]*.7],E=[B[0]*.7,1,B[2]*.7];tri(A,B,D,[0,0]);tri(B,E,D,[0,0])}
 const e=new T.Euler(),v=V(),q=new T.Quaternion(),q2=new T.Quaternion(),pt=(x,y,z,o)=>{v.set(x,y,z).applyQuaternion(q);return[v.x+o.x,v.y+o.y,v.z+o.z]};
 for(let f=0;f<6;f++){const af=f/6*6.283+.3,o=V(Math.sin(af)*.075,1+.02*(f%2),Math.cos(af)*.075);q2.setFromEuler(e.set(0,af,0,'YXZ'));const inc=new T.Quaternion().setFromEuler(new T.Euler(.95+.12*(f%2),0,0));
  for(let p=0;p<5;p++){q.copy(q2).multiply(inc).multiply(new T.Quaternion().setFromEuler(new T.Euler(0,p/5*6.283,0)));const L=[[.010,0,0],[.030,.085,.05],[.026,.10,.145],[.016,.045,.205],[0,-.03,.19]];for(let i=0;i<4;i++){const[a,b]=[L[i],L[i+1]],k=[1,.35+.16*i];tri(pt(-a[0],a[1],a[2],o),pt(a[0],a[1],a[2],o),pt(b[0],b[1],b[2],o),k);if(b[0])tri(pt(-a[0],a[1],a[2],o),pt(b[0],b[1],b[2],o),pt(-b[0],b[1],b[2],o),k)}}
  for(let p=0;p<4;p++){q.copy(q2).multiply(inc).multiply(new T.Quaternion().setFromEuler(new T.Euler(0,p/4*6.283+.5,0)));const w=.0055;let a=[0,.02,.01];for(const b of[[0,.17,.07],[0,.31,.05]]){tri(pt(-w,a[1],a[2],o),pt(w,a[1],a[2],o),pt(0,b[1],b[2],o),[1,1.2]);a=b}}}
 return{P:new Float32Array(P),Q:new Float32Array(Q)}}
export function lycoris(fx,U){const F=forme(),g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.BufferAttribute(F.P,3));g.setAttribute('q',new T.BufferAttribute(F.Q,3));const at=(n,k,u=T.DynamicDrawUsage)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*k),k);a.setUsage(u);g.setAttribute(n,a);return a},iP=at('iP',4),iN=at('iN',4),iG=at('iG',4);
 const m=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{tps:U.tps,onde:{value:-99}},vertexShader:`attribute vec3 q;attribute vec4 iP,iN,iG;uniform float tps,onde;varying float k,cen,lu,on;float r(float x){return fract(sin(x*91.7)*43758.5);}
void main(){float gr=iG.x,mo=iG.y,yaw=iG.z,h=iP.w,tg=1.-pow(1.-clamp(gr*1.5,0.,1.),2.),ou=clamp(gr*1.9-.9,0.,1.);ou=ou*(1.+.55*sin(ou*3.1416)*(1.-ou));vec3 p=position;float t=q.x;
 // la tige monte, puis la couronne s'ouvre d'un coup
 vec3 c=vec3(0.,1.,0.);if(t>.5)p=c+(p-c)*vec3(ou,mix(1.4,1.,ou)*step(.02,ou),ou)*1.15;p.y*=tg;float y=clamp(p.y,0.,1.3);p.x+=y*y*(.10*sin(yaw*3.)+.05*sin(tps*1.9+iP.x+iP.z*.7));p.z+=y*y*(.10*cos(yaw*5.)+.04*sin(tps*1.4+iP.z));
 // fanée : elle s'effrite, chaque pétale part de son côté
 if(mo>0.){float id=floor(float(gl_VertexID)/3.),a=r(id)*6.283;vec3 d=vec3(cos(a),.5+r(id+7.)*.9,sin(a));if(t>.5)p+=d*mo*mo*1.1-vec3(0.,mo*mo*mo*1.1,0.);p=mix(p,vec3(p.x,p.y*(1.-mo),p.z),1.-t);}
 float cy=cos(yaw),sy=sin(yaw);p=vec3(p.x*cy+p.z*sy,p.y,-p.x*sy+p.z*cy)*h*smoothstep(1.3,2.7,distance(iP.xyz,cameraPosition));
 vec3 n=normalize(iN.xyz),x=normalize(abs(n.y)>.9?cross(n,vec3(0.,0.,1.)):cross(vec3(0.,1.,0.),n)),z=cross(x,n);vec3 w=iP.xyz+x*p.x+n*p.y+z*p.z;k=t;cen=q.z;lu=p.y/h+.35*sin(yaw*7.);on=smoothstep(2.4,0.,abs(iN.w-onde))*step(.5,gr);gl_Position=projectionMatrix*modelViewMatrix*vec4(w,1.);if(mo>=1.||gr<=0.)gl_Position=vec4(2.,2.,2.,1.);cen=mix(cen,-1.,step(.35,mo)*step(.5,r(floor(float(gl_VertexID)/3.))));}`,
  fragmentShader:`varying float k,cen,lu,on;void main(){vec3 c;if(k<.5)c=mix(vec3(.05,.10,.035),vec3(.09,.17,.05),step(.5,lu));else if(cen<-.5)c=vec3(.13,.14,.16);else{c=mix(vec3(.50,.004,.022),vec3(.86,.018,.045),step(.52,cen));if(cen>1.05)c=vec3(.95,.12,.10);c=mix(c,vec3(1.,.36,.20),on*.75);c*=10.;}gl_FragColor=vec4(c,1.);}`});
 g.instanceCount=G;const o=new T.Mesh(g,m);o.frustumCulled=false;fx.add(o);const L=[],libre=Array.from({length:N-G},(_,i)=>N-1-i);let R=null,to=0,tn=0;
 const pose=(i,p,n,h,s,y)=>{iP.setXYZW(i,p.x,p.y,p.z,h);iN.setXYZW(i,n.x,n.y,n.z,s);iG.setXYZW(i,0,0,y,0)};
 const nu=Array.from({length:G},(_,i)=>({a:i/G*6.283+al(-.2,.2),r:i<4?.10:al(.18,.34),y:al(0,6),h:al(.9,1.5)}));let ng=0;nu.forEach((q,i)=>pose(i,V(),V(0,1,0),q.h,-50,q.y));
 return{o,get tete(){return R?.tete},get reste(){return R?R.long-R.s:0},
  /** Ouvre un chemin : segments [ax,ay,az, bx,by,bz, normale?]. Ce qui restait de l'ancien se fane. */
  chemin(S,{large=.55,pas=.20,avance=15,re=0}={}){this.fin();const Q=[];let s=0;let R_fin=null;for(const[ax,ay,az,bx,by,bz,n]of S){const a=V(ax,ay,az),b=V(bx,by,bz),l=a.distanceTo(b),N_=n?V(...n):V(0,1,0),t=b.clone().sub(a).divideScalar(l||1),c=V().crossVectors(N_,t).normalize();if(R_fin)s+=R_fin.distanceTo(a);for(let u=0;u<l;u+=pas){const e=(al(-1,1)+al(-1,1))*.5*large*1.5;Q.push({p:a.clone().addScaledVector(t,u+al(-.1,.1)).addScaledVector(c,e),n:N_,s:s+u,g:0,w:0,h:al(.46,.82),y:al(0,6),i:-1})}R_fin=b;s+=l}
   R={Q,seg:S.map(q=>[V(q[0],q[1],q[2]),V(q[3],q[4],q[5])]),tete:0,s:0,long:s,avance,vit:9}},
  /** Le chemin a servi : tout ce qui est encore debout tombe. */
  fin(){if(!R)return;for(const q of R.Q)if(q.i>=0){q.f=al(0,.5);L.push(q)}R=null},
  maj(dt,p,v,geant){to+=dt;
   if(R){// où en est le joueur sur le chemin : le point le plus proche, sans revenir loin en arrière
    let s=0,b=1e9,f=null;for(const[A,B]of R.seg){if(f)s+=f.distanceTo(A);const d=V().subVectors(B,A),l=d.length(),u=Math.max(0,Math.min(1,V().subVectors(p,A).dot(d)/(l*l))),e=A.clone().addScaledVector(d,u).distanceTo(p);if(e<b-.01){b=e;R.sj=s+u*l}s+=l;f=B}R.s+=(R.sj-R.s)*(1-Math.exp(-8*dt));
    R.tete=Math.min(R.long+1,Math.max(R.tete,Math.min(R.s+R.avance,R.tete+Math.max(R.vit,v*1.9)*dt)));tn+=dt*13;if(tn>Math.max(12,R.tete-R.s+6))tn=-1;m.uniforms.onde.value=R.s+tn;
    for(const q of R.Q){if(q.w>=1)continue;if(q.i<0){if(q.s>R.tete||q.s<R.s-2)continue;if(!libre.length)break;q.i=libre.pop();pose(q.i,q.p,q.n,q.h,q.s,q.y);iP.needsUpdate=iN.needsUpdate=true}if(q.g<1){q.g=Math.min(1,q.g+dt/.62);iG.setX(q.i,q.g);iG.needsUpdate=true}else if(q.s<R.s-1.5||q.w>0){q.w=Math.min(1,q.w+dt/(v>5?.55:.95));iG.setY(q.i,q.w);iG.needsUpdate=true;if(q.w>=1)libre.push(q.i)}}}
   for(let i=0;i<L.length;i++){const q=L[i];if((q.f-=dt)>0)continue;q.w=Math.min(1,q.w+dt/.8);iG.setY(q.i,q.w);iG.needsUpdate=true;if(q.w>=1){libre.push(q.i);L[i--]=L[L.length-1];L.pop()}}
   {let n=G;if(R)for(const q of R.Q)if(q.i>=n&&q.w<1)n=q.i+1;for(const q of L)if(q.i>=n)n=q.i+1;g.instanceCount=n}
   // le point faible d'un géant : une touffe sur sa nuque
   const k=geant?1:0;if(ng!=k){ng+=Math.max(-dt*2,Math.min(dt*1.2,k-ng));if(Math.abs(ng-k)<.001)ng=k}if(geant){const a=geant.os('neck01'),d=geant.avant(V()).multiplyScalar(-1),c=V(-d.z,0,d.x),up=V(0,1,0);nu.forEach((q,i)=>{const e=geant.ech*q.r,P=a.clone().addScaledVector(c,Math.sin(q.a)*e*1.1).addScaledVector(up,(Math.cos(q.a)*.55-.10)*e).addScaledVector(d,geant.ech*.10),n=d.clone().addScaledVector(up,.75).addScaledVector(c,Math.sin(q.a)*.6).normalize();iP.setXYZW(i,P.x,P.y,P.z,q.h);iN.setXYZW(i,n.x,n.y,n.z,-50);iG.setX(i,ng)});iP.needsUpdate=iN.needsUpdate=iG.needsUpdate=true}else if(ng>0){for(let i=0;i<G;i++)iG.setX(i,ng);iG.needsUpdate=true}else if(iG.getX(0)>0){for(let i=0;i<G;i++)iG.setX(i,0);iG.needsUpdate=true}},
  net(){if(R)for(const q of R.Q)if(q.i>=0&&q.w<1){iG.setX(q.i,0);libre.push(q.i)}R=null;for(const q of L){iG.setX(q.i,0);libre.push(q.i)}L.length=0;iG.needsUpdate=true},etat:()=>({libre:libre.length,L:L.length,tris:F.P.length/9,s:R&&+R.s.toFixed(1),tete:R&&+R.tete.toFixed(1),long:R&&+R.long.toFixed(1)})}}
