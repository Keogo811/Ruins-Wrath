# portraits dans le rendu du jeu : python fg.py nom pose[,pose] angle[,angle] [d h y] 
from essai import *
def main(nom,vues,out,W=760,H=1100,cols=4,lieu='temple'):
    with sync_playwright() as p:
        g=recit(p,W,H);E=g.evaluate;R=[]
        E("()=>{document.getElementById('jouer').click()}");g.wait_for_timeout(500);E("av(.2)")
        E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
        E("""async([n])=>{const F=await import('./src/figurants.js'),SK=await import('three/addons/utils/SkeletonUtils.js');const R=G.recit;R.cine=null;G.m.ambiance();G.m.U.front.value=-99;G.m.U.cratere.value=0;G.m.U.vie.value=1;G.m.U.casse.value=0;R.avant=()=>{};R.apres_=()=>{};R.camera=()=>false;G.heros.g.visible=false;for(const q of G.EN)q.g&&(q.g.visible=false);
          window.f=await F.figurant(G.charger,SK.clone,n);G.J.scene.add(f.g);f.pos.set(0,0,76);f.cap=Math.PI;G.heros.pos.set(0,0,76)}""",[nom])
        for q,ang,d,h,y,fov in vues:
            E("""([q,a,d,h,y,fov])=>{if(f.pose!=q){f.jouer(q,.01)}for(let i=0;i<90;i++)f.maj(1/60);f.maj3d();const c=G.cam,k=a*Math.PI/180+f.cap;c.fov=fov;c.position.set(f.pos.x+Math.sin(k)*d,h,f.pos.z+Math.cos(k)*d);c.up.set(0,1,0);c.lookAt(f.pos.x,y,f.pos.z);c.updateProjectionMatrix();c.updateMatrixWorld();G.m.rendre(f.pos,G.J.fx.groupe)}""",[q,ang,d,h,y,fov])
            R.append(vue(g,f'{q} {ang}'))
        planche(R,cols,out);print(g.err)
def portrait(nom,fichier,vues):
    global vue;v0=vue
    def nue(g,n):return Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=93)))
    vue=nue;main(nom,vues,fichier,W=800,H=1200,cols=len(vues));vue=v0
if __name__=='__main__':
    if sys.argv[1]=='portraits':
        for n,D,o,q in(('soeur',1.40,.72,('debout','echarpe','montre')),('kitsune-jadis',2.02,1.02,('debout','garde','marche')),('cuman-jadis',2.42,1.2,('debout','defie','marche'))):
            portrait(n,f'out/{n}.jpg',[(q[0],22,D*2.25,o*1.1,o,30),(q[1],-35,D*2.25,o*1.1,o,30),(q[0],200,D*2.25,o*1.2,o,30),(q[0],10,D*.78,D*.92,D*.80,30)])
        sys.exit()
    n=sys.argv[1];t={'soeur':(1.40,.70),'kitsune-jadis':(1.95,.98),'cuman-jadis':(2.35,1.15)}[n];o=t[1];D=t[0]
    V=[('debout',20,D*2.35,o*1.15,o,30),('debout',160,D*2.35,o*1.2,o,30),('debout',75,D*2.35,o*1.15,o,30),('debout',12,D*.72,D*.93,D*.86,30)] if len(sys.argv)<3 else [(q,a,D*2.35,o*1.15,o,30) for q in sys.argv[2].split(',') for a in map(float,sys.argv[3].split(','))]
    main(n,V,'out/fg.jpg')
