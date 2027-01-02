// L'entrée en duel : trois plans, deux secondes et demie. Un clic ou une touche les passe.
import * as T from 'three';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),io=t=>{t=Math.max(0,Math.min(1,t));return t*t*(3-2*t)};
export function entree(J,m,k,fini){const h=J.heros,c=m.cam,mo=J.enr?.ouvrir('entree',8,0);let t=0;const fin=()=>{J.enr?.clore(mo,0,2.6);J.prise=null;J.entree=null;document.body.classList.remove('plan');fini?.()};document.body.classList.add('plan');J.entree={fin};
 const libre=(a,b)=>!J.monde.barre(a,b);
 J.prise=dt=>{t+=dt;if(!k.vivant||!h.vivant||t>2.55){fin();return}const a=Math.atan2(h.pos.x-k.pos.x,h.pos.z-k.pos.z),f=V(Math.sin(a),0,Math.cos(a)),s=V(f.z,0,-f.x),P=k.pos.clone(),pt=(x,y,z)=>P.clone().addScaledVector(f,z).addScaledVector(s,x).setY(P.y+y);let p,r,fv,ro=0;
  if(t<1.0){/* au ras du sol, dans son dos : lui, immense ; toi, au loin entre ses bottes */const u=io(t/1.0);p=pt(.78-.10*u,.20+.05*u,-1.35);r=pt(-.10,.92+.10*u,2.2);fv=66-4*u;ro=-.05}
  else if(t<1.95){/* de face, d'en bas : il te regarde */const u=io((t-1)/.95);p=pt(-.62+.20*u,.34,1.75-.18*u);r=pt(.02,1.22+.10*u,0);fv=52-3*u;ro=.07-.03*u}
  else{/* le masque */const u=io((t-1.95)/.6),q=k.os('head');p=pt(.24,1.42,1.22-.16*u);r=q.setY(q.y+.02);fv=32-3*u}
  if(!libre(pt(0,1.2,0),p)&&t<1.0){t=1.0;return}c.position.copy(p);c.lookAt(r);if(ro)c.rotateZ(ro);c.fov=fv;c.updateProjectionMatrix()}}
