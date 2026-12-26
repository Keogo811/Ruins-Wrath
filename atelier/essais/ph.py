from fg import *
def main():
    with sync_playwright() as p:
        g=recit(p,900,520);E=g.evaluate;R=[]
        E("()=>{document.getElementById('jouer').click()}");g.wait_for_timeout(500);E("av(.2)");E("()=>{for(const i of document.body.children)if(i.tagName!='CANVAS'&&!i.querySelector?.('canvas'))i.style.display='none'}")
        print(E("""async()=>{const F=await import('./src/phare.js');const R=G.recit;R.cine=null;G.m.ambiance();G.m.U.front.value=-99;G.m.U.cratere.value=0;G.m.U.vie.value=0;G.m.U.casse.value=1;G.m.U.od.value.set(.06,.36,-.93).normalize();G.m.U.oR.value=.36;G.m.U.pup.value=.16;R.avant=()=>{};R.apres_=()=>{};R.camera=()=>false;G.heros.g.visible=false;for(const q of G.EN)q.g&&(q.g.visible=false);R.mo.groupe.visible=false;const t=performance.now();window.ph=F.phare(G.J.scene,G.J.fx,G.m.caches,G.m.U);ph.groupe.visible=true;let n=0;ph.groupe.traverse(o=>{if(o.isMesh)n+=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3});return [performance.now()-t,n]}"""))
        for q in V:
            E("""([p,c,fov,pa,vu])=>{const k=G.cam;G.m.U.paup.value=pa||0;G.m.U.vu.value=vu||0;k.fov=fov;k.position.set(...p);k.up.set(0,1,0);k.lookAt(...c);k.updateProjectionMatrix();k.updateMatrixWorld();G.heros.pos.set(c[0],0,c[2]);const v=G.heros.pos.clone();G.m.rendre(v,G.J.fx.groupe)}""",q)
            R.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))))
        planche(R,2,'out/ph.jpg');print(g.err)
V=[[[1.2,2.3,8],[0,3.5,-30],60],[[0,2.4,-34],[0,3,-70],60,.75],[[-2,2.4,-60],[1,3,-90],60,.0,1],[[0,2.4,-80],[0,6,-110],60,1.],[[0,3,-140],[0,6,-200],60],[[0,2.6,-184],[0,12,-236],62],[[40,30,-60],[0,0,-130],58],[[24,9,-200],[0,3,-215],55]]
main()
