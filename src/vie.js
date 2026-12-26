// Le peuple de la cité : des passants, des marchands, des danseurs, des gardes en faction. Quand l'onde les atteint, ils restent dans leur geste.
import * as T from 'three';import{vetir,NH,PIERRE}from'./civils.js';import{chargerFoule,Lot,mat}from'./foule.js';import{angle}from'./acteur.js';import{bruit,son}from'./sons.js';
const V=(x=0,y=0,z=0)=>new T.Vector3(x,y,z),al=(a,b)=>a+(b-a)*Math.random(),PI=Math.PI;
export async function peuple(J,s,mo,eqp){const P=await chargerFoule(),geo=vetir(P),mc=mat('#ffffff',{vertexColors:true}),ms=mat('#8f979e'),lo=[new Lot(s,geo,14,mc),new Lot(s,geo,14,ms)],lg=[new Lot(s,eqp.poses2,14,mc),new Lot(s,eqp.poses2,14,ms)],la=[new Lot(s,eqp.eq,24,mc),new Lot(s,eqp.eq,24,ms)];
 let L=[],t0=0;const M=new T.Matrix4(),N=new T.Matrix4(),q=new T.Quaternion(),E=new T.Euler(),c0=new T.Color(),bl=new T.Color('#ffffff');
 const O={get liste(){return L},/** Place tout le monde : {k habit ou 'g', x, z, cap, f comportement, ...}. */
  poser(D){L=D.map((d,i)=>({k:i%NH,ech:al(.95,1.04),t:al(0,9),ph:Math.random(),i:0,tc:al(.2,1.4),y:0,etat:'vie',gel:0,v:1.25,...d,pos:V(d.x,d.y||0,d.z),cap:d.cap??al(-3,3)}))},
  ajouter(d){const o={k:L.length%NH,ech:1,t:al(0,9),ph:Math.random(),i:0,tc:.5,y:0,etat:'vie',gel:0,v:1.25,...d,pos:V(d.x,d.y||0,d.z),cap:d.cap||0};L.push(o);return o},
  vider(){L=[];O.dessiner(0)},montrer(v){for(const l of[...lo,...lg,...la])l.g.visible=v},
  /** Tous lèvent la tête vers le ciel, puis courent. */
  alerter(vers){for(const p of L)if(p.etat=='vie'){p.etat='voit';p.tv=al(.1,1.1);p.vers=vers}},fuir(z=1){for(const p of L)if(p.etat=='voit'||p.etat=='vie'){p.etat='fuit';p.tv=al(0,.8);p.af=(z>0?0:PI)+al(-.5,.5);p.vf=al(3.2,4.8)}},
  /** Tout est déjà arrivé : chacun est de pierre, là où il se trouvait. */
  figer(){for(const p of L){p.etat='pierre';p.gel=1;p.n??=p.pose||'ciel2'}},
  maj(dt){t0+=dt;for(const p of L){p.t+=dt;
    if(!p.sauf&&p.etat!='pierre'&&p.etat!='gele'&&mo.reste(p.pos.x,p.pos.z)<.2){p.etat='gele';p.gel=0;if((p.prise=J.temps-t0),Math.random()<.4)son('brise',{v:.16,h:1.4})}
    if(p.etat=='gele'){p.gel+=dt/.45;if(Math.random()<dt*10)J.fx.debris(p.pos.clone().setY(p.pos.y+al(.2,1.7)),V(0,.6,0),1,.01,.03);if(p.gel>=1){p.etat='pierre';if(Math.random()<.5)J.fx.poussiere(p.pos,2,.14)}continue}
    if(p.etat=='pierre')continue;
    if(p.etat=='voit'){if((p.tv-=dt)<0){p.n=p.k=='g'?'garde':p.nv??=Math.random()<.5?'ciel':'ciel2';if(p.vers){const a=Math.atan2(p.vers.x-p.pos.x,p.vers.z-p.pos.z);p.cap+=angle(p.cap,a)*(1-Math.exp(-7*dt))}}else O.jouer(p,dt);continue}
    if(p.etat=='fuit'){if((p.tv-=dt)>0)continue;const a=p.af+Math.sin(p.t*1.3)*.3;p.cap+=angle(p.cap,a)*(1-Math.exp(-6*dt));p.pos.x+=Math.sin(p.cap)*p.vf*dt;p.pos.z+=Math.cos(p.cap)*p.vf*dt;p.pos.y=mo.sol(p.pos.x,p.pos.z,p.pos.y+.7);mo.pousser(p.pos,.35);p.ph+=dt*p.vf*.34;p.n='f'+(((p.ph%1)+1)%1*8|0);continue}
    O.jouer(p,dt)}},
  /** Le quotidien. va : le long d'un trajet ; ronde : en danse autour d'un centre ; sinon des poses qui se suivent. */
  jouer(p,dt){if(p.f=='va'){const a=p.pts[p.i%p.pts.length],x=a[0]-p.pos.x,z=a[1]-p.pos.z,l=Math.hypot(x,z);if(p.pause>0){p.pause-=dt;p.n=p.k=='g'?'garde':'ecoute';return}if(l<.35){p.i++;if(p.arret&&Math.random()<p.arret)p.pause=al(1.2,3.5);return}p.cap+=angle(p.cap,Math.atan2(x,z))*(1-Math.exp(-6*dt));p.pos.x+=x/l*p.v*dt;p.pos.z+=z/l*p.v*dt;p.pos.y=p.y||0;p.ph+=dt*p.v/1.38;p.n=(p.set||'v')+(((p.ph%1)+1)%1*8|0);return}
   if(p.f=='ronde'){p.a=(p.a??0)+dt*p.w;p.pos.set(p.cx+Math.sin(p.a)*p.r,p.y,p.cz+Math.cos(p.a)*p.r);p.cap=p.a+(p.w>0?PI/2:-PI/2)+(p.dedans?PI/2*Math.sign(p.w):0);p.ph+=dt*1.15;p.n='d'+(((p.ph%1)+1)%1*8|0);return}
   if(p.f=='danse'){p.ph+=dt*1.15;p.cap+=dt*(p.w||0);p.n='d'+(((p.ph%1)+1)%1*8|0);return}
   const Q=p.cyc||['ecoute'];if((p.tc-=dt)<0){p.i=(p.i+1)%Q.length;p.tc=p.vite||al(.7,2.4)}p.n=Q[p.i]},
  dessiner(t,cam){for(const l of[...lo,...lg,...la])l.debut();for(const p of L){if(p.cache||!p.n)continue;if(cam&&Math.hypot(p.pos.x-cam.x,p.pos.y+1.2-cam.y,p.pos.z-cam.z)<(p.nom?.8:cam.net||.8))continue;const b=p.etat=='pierre',k=p.etat=='gele'?.02:0,r=/^(ecoute|garde|parle|vend|assis|ciel)/.test(p.n)&&!b?Math.sin(t*1.9+p.t*3)*.006:0;M.compose(V(p.pos.x+Math.sin(t*57+p.t)*k,p.pos.y+r,p.pos.z),q.setFromEuler(E.set(p.rx||0,p.cap,0,'YXZ')),V(p.ech,p.ech,p.ech));const c=p.etat=='gele'?c0.copy(bl).lerp(PIERRE,p.gel).multiplyScalar(1-.3*p.gel):bl;
    if(p.k=='g'){lg[b?1:0].mettre(p.n,M,b?bl:c);const o=P[p.n],K=eqp.K[p.n];if(!K)continue;const A=la[b?1:0];A.mettre('casque2',N.multiplyMatrices(M,K.casque),b?bl:c);A.mettre('ecu2',N.multiplyMatrices(M,K.ecu),b?bl:c);A.mettre('lance2',N.multiplyMatrices(M,K.lance[3]),b?bl:c)}else lo[b?1:0].mettre(p.k+p.n,M,b?bl:c)}for(const l of[...lo,...lg,...la])l.fin()}};return O}
