// Le plateau : ce que toutes les scènes partagent. Des mouvements de caméra continus, des coupes adoucies, et un retour au jeu sans rupture.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),cl=x=>Math.max(0,Math.min(1,x));
export const doux=x=>{x=cl(x);return x*x*x*(x*(6*x-15)+10)};
/** Une trajectoire : [instant, position, point visé, focale, roulis]. La caméra part et s'arrête en douceur, et ne marque pas les étapes. */
export function chemin(K){const F=K.map(k=>[...k[1],...k[2],k[3]??K[0][3]??46,k[4]||0]),n=K.length,D=F.map((f,i)=>f.map((_,j)=>i&&i<n-1?(F[i+1][j]-F[i-1][j])/(K[i+1][0]-K[i-1][0]):0));
 return t=>{let r=F[0];if(n>1){let i=0;while(i<n-2&&t>K[i+1][0])i++;const a=K[i][0],h=K[i+1][0]-a,u=cl((t-a)/h),v=u*u,w=v*u;r=F[i].map((f,j)=>(2*w-3*v+1)*f+(w-2*v+u)*h*D[i][j]+(3*v-2*w)*F[i+1][j]+(w-v)*h*D[i+1][j])}return{p:V(r[0],r[1],r[2]),c:V(r[3],r[4],r[5]),fov:r[6],r:r[7]}}}
/** m : le moteur ; sujet : où va la lumière. Un plan peut porter K (trajectoire), suit (repère mobile), fondu (durée), file (sens du filé). */
export function plateau(m,fx,ui,sujet){const cam=m.cam;let flou=0;
 const cadrer=(p,c,fov=46,r=0)=>{cam.position.copy(p);cam.up.set(0,1,0);cam.lookAt(c);if(r)cam.rotateZ(r);if(Math.abs(cam.fov-fov)>.01){cam.fov=fov;cam.updateProjectionMatrix()}};
 const main=(t,a)=>V(Math.sin(t*.9)*a+Math.sin(t*2.1+1)*a*.35,Math.cos(t*.75)*a+Math.sin(t*1.7+2)*a*.35,0);
 return{cadrer,
  /** À appeler juste avant de changer de plan : l'image en cours reste, et se dissout sur la suivante. */
  coupe(p){if(p?.fondu&&ui.fondu){m.rendre(sujet(),fx.groupe);ui.fondu(m.r.domElement,p.fondu)}},
  /** Le plan en cours, après que ses acteurs ont bougé. */
  plan(p,t,suivant){if(p.K){p.ch??=chemin(p.K);const q=p.ch(t),o=p.suit?.(t),a=main(t,p.main??.007);if(o){q.p.add(o);q.c.add(o)}if(p.choc){const d=t-p.choc[0];if(d>0)a.add(V(Math.sin(d*61),Math.cos(d*53),0).multiplyScalar(p.choc[1]*Math.exp(-d*5)))}cadrer(q.p.add(a),q.c.addScaledVector(a,.5),q.fov,q.r)}
   // le filé : la caméra quitte un plan en pivotant et arrive dans l'autre du même élan
   let f=0;if(suivant?.file){const r=(p.d-t)/.15;if(r<1)f=(1-r)**2*.85*suivant.file}if(p.file){const r=t/.24;if(r<1)f=-((1-r)**2)*.85*p.file}if(f)cam.rotateY(-f);const b=Math.abs(f)>.02?Math.min(46,Math.abs(f)*80):0;if(b||flou){flou=b;ui.file?.(b)}}}}
