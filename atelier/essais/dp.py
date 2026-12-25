# projectiles : balle, pierre et bloc tirés à travers chaque sorte d'obstacle
from rq import *
with sync_playwright() as p:
    g=ouvrir(p,'brother',420,340);E=g.evaluate
    print(E('''async()=>{const T=await import('three'),V=(x,y,z)=>new T.Vector3(x,y,z),O=[];const h=G.heros,J=G.J,mo=J.monde;const net=()=>{for(const q of G.EN){q.lache();q.vivant=false;q.g.visible=false}J.proj.vider();G.vagueA(0);h.raz();h.pv=100};
      const cas=(n,ob,axe,types=['balle','pierre','bloc'])=>{for(const ty of types){let r=[];for(let k=0;k<4;k++){net();const b=ob.b||ob,cx=ob.x??(b.x0+b.x1)/2,cz=ob.z??(b.z0+b.z1)/2,e=ob.b||b.x0!==undefined?((axe[0]?b.x1-b.x0:b.z1-b.z0)/2):ob.r,D=2.2;h.pos.set(cx+axe[0]*(e+D),0,cz+axe[1]*(e+D));
         const a=G.naitre(ty=='bloc'?'g':'t',cx-axe[0]*(e+3.4),cz-axe[1]*(e+3.4),false);a.naissance=9;a.att=99;const hp=h.pos.clone(),ap=a.pos.clone();G.pas(1/60);h.pos.copy(hp);a.pos.copy(ap);h.air=false;a.degats=10;const de=V(a.pos.x,ty=='bloc'?3.4:1.3,a.pos.z),but=V(h.pos.x,ty=='balle'?1.2:0,h.pos.z);a.vivant=true;a.scene=true;h.inv=0;h.tesq=h.tsaut=9;
         if(ty=='balle')J.proj.balle(a,de,but,46);else{const o=mo.rocher();o.position.copy(de);J.scene.add(o);J.proj.bloc(a,o,but,ty=='bloc'?.75:.8,ty=='bloc'?2.1:1.15,false)}
         const pv=h.pv;let t=0;while(J.proj.liste.length&&t++<200){h.tesq=h.tsaut=9;G.pas(1/60)}r.push((h.pv<pv-1?'touché':'arrêté')+(ob.pv!==undefined?':'+Math.round(ob.pv):''))}O.push(n+' '+ty+' '+r.join(' '))}};
      const pan=mo.fragiles[0],plat=mo.boites.find(b=>!b.mur&&b.h>2),col=mo.colonnes[0];cas('pan',pan,[1,0]);pan.pv=pan.pv0;pan.b.h=pan.h;cas('plateforme',plat,[0,1]);cas('colonne',col,[1,0]);
      net();return O.join('\\n')}'''),g.err)
