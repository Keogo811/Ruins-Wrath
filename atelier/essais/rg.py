# un rig dans le rendu du jeu : python rg.py nom ech "js de pose (R, t)" cams…
from essai import *
nom,ech,js=sys.argv[1],float(sys.argv[2]),sys.argv[3];C=[[float(x) for x in a.split(',')] for a in sys.argv[4:]]
with sync_playwright() as p:
    g=ouvrir(p,'brother',800,500);E=g.evaluate;R=[]
    E("""async([n,e,js])=>{G.decor('ruines');G.J.ecole=null;document.querySelectorAll('body>*:not(canvas)').forEach(o=>o.style.visibility='hidden');for(const q of G.EN){q.vivant=false;q.g.visible=false}const h=G.heros;h.pos.set(1.5,0,8);h.cap=Math.PI;av(.1);h.pos.set(1.5,0,8);const{Rig}=await import('/jeu/src/rig.js'),T=await import('three'),{clone}=await import('three/addons/utils/SkeletonUtils.js');const r=window.RG=new Rig(await G.charger(n),clone,e);G.J.scene.add(r.g);r.bruler(1);r.maj();(new Function('R','T','V',js))(r,T,(x,y,z)=>new T.Vector3(x,y,z));r.maj();for(let i=0;i<20;i++)h.maj(.016,G.J);window.INF=[Object.keys(r.B).length,r.mats.length]}""",[nom,ech,js])
    for c in C:
        E("""c=>{const q=G.cam;q.fov=c[6];q.position.set(c[0],c[1],c[2]);q.up.set(0,1,0);q.lookAt(c[3],c[4],c[5]);q.updateProjectionMatrix();q.updateMatrixWorld();G.m.perce=false;G.m.rendre(G.heros.pos.clone().set(c[3],0,c[5]),G.J.fx.groupe)}""",c);R.append(vue(g,''))
    planche(R,min(3,len(R)),'out/rg.jpg');print(E("INF"),g.err[:3]);g.context.browser.close()
