from essai import *
with sync_playwright() as p:
    g=recit(p,900,900);E=g.evaluate;R=[]
    E("localStorage.rw_etape='passage';document.getElementById('jouer').click()");g.wait_for_timeout(300);E("av(1)")
    E("document.getElementById('hud').hidden=true;document.getElementById('consigne').style.display='none'")
    for q,(dx,dy,dz) in(('debout',(0,1.1,2.4)),('debout',(-1.6,1.1,-1.6)),('montre',(.6,1.2,2.2))):
        E("q=>{G.recit.fa.montrer(q,G.heros.pos.clone().set(0,0,56),0);G.recit.cine=null;G.recit.avant=()=>{};av(1.2)}",q)
        E("([x,y,z])=>{G.recit.fa.maj(2);const c=G.cam;c.position.set(x,y,56+z);c.fov=34;c.updateProjectionMatrix();c.lookAt(0,.85,56);c.updateMatrixWorld();(G.rendre||G.m?.rendre||G.monde?.rendre)?.()}",[dx,dy,dz]);R.append(vue(g,q))
    print(E("Object.keys(G).join()"));planche(R,3,'out/so.jpg')
