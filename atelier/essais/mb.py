# portraits d'un ennemi dans le rendu du jeu : python mb.py modele [poses JS] [angles]
from fg import *
import json
def main(n,P,out='out/mb.jpg',W=620,H=900,cols=4):
    with sync_playwright() as p:
        g=recit(p,W,H);E=g.evaluate;R=[]
        E("()=>{document.getElementById('jouer').click()}");g.wait_for_timeout(500);E("av(.2)");E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
        E("""async([n])=>{const A=await import('./src/acteur.js'),SK=await import('three/addons/utils/SkeletonUtils.js'),C=await import('./src/corps.js'),K=await import('./src/mouvements.js'),Z=await import('./src/mobs.js');window.Z=Z;window.K=K;window.C=C;const R=G.recit;R.cine=null;G.m.ambiance();G.m.U.front.value=-99;G.m.U.cratere.value=0;G.m.U.vie.value=1;G.m.U.casse.value=0;R.avant=()=>{};R.apres_=()=>{};R.camera=()=>false;G.heros.g.visible=false;for(const q of G.EN)q.g&&(q.g.visible=false);
          const m=await G.charger(n);window.f=new A.Acteur(SK.clone(m.x),m.infos,'statue');G.J.scene.add(f.g);f.pos.set(0,0,76);f.cap=Math.PI;f.pos.y=(n=="fileuse"?.34:0);G.heros.pos.set(0,0,76)}""",[n])
        for q,ang,d,h,y,fov in P:
            E("""([q,a,d,h,y,fov])=>{const p=eval(q);for(let i=0;i<40;i++)f.afficher(p,1/60);const c=G.cam,k=a*Math.PI/180+f.cap;c.fov=fov;c.position.set(f.pos.x+Math.sin(k)*d,h,f.pos.z+Math.cos(k)*d);c.up.set(0,1,0);c.lookAt(f.pos.x,y,f.pos.z);c.updateProjectionMatrix();c.updateMatrixWorld();G.m.rendre(f.pos,G.J.fx.groupe)}""",[q,ang,d,h,y,fov])
            R.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=92))))
        planche(R,cols,out);print(g.err)
if __name__=='__main__':
    a="C.direct(K.ENNEMI.attente(.3))";b="C.direct(K.ENNEMI.marche(.3))";c="C.lire(Z.MOBS.toupie,.5)"
    main(sys.argv[1],[(a,22,5.6,1.35,1.2,30),(a,-40,5.6,1.35,1.2,30),(a,180,5.6,1.5,1.2,30),(a,14,1.9,1.75,1.55,30),(b,60,5.0,1.2,1.05,30),(c,10,5.2,1.3,1.05,30)],cols=3)
